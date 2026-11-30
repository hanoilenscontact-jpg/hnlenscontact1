"""Engine nhanh (numpy) — cung luat khop nhu er3: tin hieu dong cua T, khop mo cua T+1,
chan mua o tran / ban o san (thu lai phien sau), ty trong 1/N moi ngay, tien mat lai 0."""
import numpy as np, pandas as pd

N = 20


class Mkt:
    def __init__(self, P):
        self.days = pd.DatetimeIndex(P["days"])
        self.syms = P["syms"]
        self.O, self.H, self.L, self.C, self.V, self.LIM = P["O"], P["H"], P["L"], P["C"], P["V"], P["LIM"]
        self.Cf = pd.DataFrame(self.C).ffill().values
        T, S = self.C.shape
        valid = ~np.isnan(self.C)
        last = np.full(S, -1)
        for j in range(S):
            w = np.where(valid[:, j])[0]
            if len(w): last[j] = w[-1]
        self.last = last
        self.nhist = np.cumsum(valid, axis=0)
        self.liq20 = pd.DataFrame(self.V).rolling(20, min_periods=15).mean().values
        fund = np.array([str(x).startswith(("E1VF", "FUE", "FUC")) for x in self.syms])   # ETF / chung chi quy: loai (sua sau, xem KET_LUAN)
        self.elig = (self.liq20 >= 1e9) & valid & (self.nhist >= 250) & ~fund[None, :]
        self.r = self.C / pd.DataFrame(self.C).shift(1).values - 1   # lai ngay (nan neu thieu)
        prevC = np.vstack([np.full(S, np.nan), self.Cf[:-1]])
        self.prevC = prevC
        self.ceil_hit = valid & (self.C >= prevC * (1 + self.LIM * 0.93))
        self.floor_hit = valid & (self.C <= prevC * (1 - self.LIM * 0.93))
        self.month_end = self._period_end(self.days.to_period("M"))
        self.week_end = self._period_end(self.days.to_period("W-FRI"))

    def _period_end(self, per):
        s = pd.Series(np.arange(len(self.days)), index=per)
        return set(s.groupby(level=0).max().values)


def plan_rank(M, score, sig_days, n=N, rng=None):
    """Moi ngay tin hieu: top n theo diem trong ro du dieu kien -> ke hoach khop ngay sau."""
    plan = {}
    T, S = M.C.shape
    for t in sig_days:
        if t + 1 >= T: continue
        e = M.elig[t] & np.isfinite(score[t]) if rng is None else M.elig[t]
        idx = np.where(e)[0]
        tg = np.zeros(S, bool)
        if len(idx) >= n:
            sc = score[t, idx] if rng is None else rng.random(len(idx))
            tg[idx[np.argsort(-sc)[:n]]] = True
        plan[t + 1] = tg
    return plan


def plan_event(M, event, H, n=N):
    """Su kien trong H phien gan nhat (ma du dieu kien tai ngay su kien); qua n thi uu tien su kien moi, GTGD lon."""
    T, S = event.shape
    ev = event & M.elig
    plan = {}
    for t in range(1, T - 1):
        tg = np.zeros(S, bool); k = 0
        for lag in range(H):
            if t - lag < 0: break
            idx = np.where(ev[t - lag] & ~tg)[0]
            if len(idx) == 0: continue
            idx = idx[np.argsort(-M.liq20[t - lag, idx])]
            take = idx[: n - k]; tg[take] = True; k += len(take)
            if k >= n: break
        plan[t + 1] = tg
    return plan


def simulate(M, plan, cost=0.0015, n=N, full=False):
    O, C, Cf, LIM = M.O, M.C, M.Cf, M.LIM
    T, S = C.shape
    held = np.zeros(S, bool); pb = np.zeros(S, bool); ps = np.zeros(S, bool)
    rets = np.zeros(T); expo = np.zeros(T); used = np.zeros(T); ntr = 0
    for t in range(1, T):
        if t in plan:
            tg = plan[t]; ps = held & ~tg; pb = tg & ~held
        dl = held & (M.last < t)            # ngung giao dich: coi nhu ban o gia cuoi
        held &= ~dl; ps &= ~dl
        ref = Cf[t - 1]; o = O[t]
        okS = ps & held & np.isfinite(o) & (o > ref * (1 - LIM[t]) * 1.003)
        okB = pb & ~held & np.isfinite(o) & np.isfinite(ref) & (o < ref * (1 + LIM[t]) * 0.997)
        room = n - (held.sum() - okS.sum())
        if okB.sum() > room:
            ib = np.where(okB)[0]; okB[:] = False
            if room > 0: okB[ib[:room]] = True
        stay = held & ~okS
        c = C[t]
        rs = np.where(stay & np.isfinite(c), c / ref - 1, 0.0)
        r = np.nansum(rs) / n
        r += np.nansum(np.where(okS, o / ref - 1, 0.0)) / n
        r += np.nansum(np.where(okB, c / o - 1, 0.0)) / n
        h0 = held.sum()
        k = okS.sum() + okB.sum(); ntr += k
        r -= k * cost / n
        held = stay | okB; ps &= ~okS; pb &= ~okB
        used[t] = max(h0, held.sum()) / n          # von dang dung trong ngay t: lay so lon hon giua dau ngay va cuoi ngay (khong dem trung ma ban roi mua lai)
        rets[t] = r; expo[t] = held.sum() / n
    if full: return pd.Series(rets, index=M.days), pd.Series(expo, index=M.days), ntr, pd.Series(used, index=M.days)
    return pd.Series(rets, index=M.days), pd.Series(expo, index=M.days), ntr


def stats(r, start=None, end=None):
    r = r[start:end]
    if len(r) < 20: return dict(cagr=np.nan, vol=np.nan, sharpe=np.nan, mdd=np.nan)
    eq = (1 + r).cumprod(); yrs = len(r) / 250
    cagr = eq.iloc[-1] ** (1 / yrs) - 1
    vol = r.std() * np.sqrt(250)
    sh = r.mean() / r.std() * np.sqrt(250) if r.std() > 0 else np.nan
    mdd = (eq / eq.cummax() - 1).min()
    return dict(cagr=cagr, vol=vol, sharpe=sh, mdd=mdd)


def yearly(r):
    return r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)


def stats_used(r, used, start=None, end=None):
    """Lai tren VON THUC DUNG (anh chot 29/11): lai/nam tren tong von chia ty le von dung TB trong cung khoang.
    Vi du: von 100, dung TB 30, lai 10/nam -> 33%/nam. (Ban cu chia theo tung ngay, KHONG tinh duoc nhung thang cam tien mat -> sai, bo.)"""
    r = r[start:end]; u = used[start:end]
    st = stats(r)
    ub = u.mean()
    return dict(cagr=st["cagr"] / ub if ub > 0 else np.nan, mdd=st["mdd"], von_dung_tb=ub)
