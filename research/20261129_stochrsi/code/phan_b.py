"""Phan B: Stochastic RSI / cat lo MA lam bo loc cho chien luoc chuan (tgG_shrink(2) + er2, LUAT muc 3).
Chay: python3 phan_b.py /home/claude/repo/data"""
import sys, os, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
R0 = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(R0, "lib")); sys.path.insert(0, os.path.join(R0, "20261128_loc_MA40_VNI", "code")); sys.path.insert(0, HERE)
import numpy as np, pandas as pd
import factor_lab as fl, daily_exec as de, exit_rules as er
from vn_gate import swing_gate
import stochrsi as SR

N = 20
data = sys.argv[1]
OUT = os.path.join(HERE, "..", "out"); os.makedirs(OUT, exist_ok=True)
rule = "W-FRI"
idx = pd.read_csv(f"{data}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:fl.END]
days = idx["2012-01-01":].index
wk_full = idx.resample(rule).last().dropna()
weeks = wk_full["2012-01-01":].index
C, HI, LIQ, TL, sup, KD, M20, M50, XU = {}, {}, {}, {}, {}, {}, {}, {}, {}
for f in os.listdir(f"{data}/stocks_long"):
    d = fl.load(f"{data}/stocks_long/{f}")
    if len(d) < 60: continue
    s = f[:-4]
    w = d.resample(rule).agg({"high": "max", "low": "min", "close": "last"}).dropna()
    C[s], HI[s] = w["close"], w["high"]
    LIQ[s] = d["value"].rolling(20).mean().resample(rule).last()
    TL[s] = swing_gate(w, k=2)
    sup[s] = er.weekly_support(w)
    cl = d["close"].values[:, None]
    k = pd.Series(SR.stoch_k(cl)[:, 0], index=d.index)
    KD[s] = k
    M20[s] = pd.Series(SR.sma(cl, 20)[:, 0], index=d.index); M50[s] = pd.Series(SR.sma(cl, 50)[:, 0], index=d.index)
    kp = k.shift(1); XU[s] = ((kp <= 50) & (k > 50)).astype(float).rolling(5, min_periods=1).max()
R = lambda D: pd.DataFrame(D).reindex(weeks)
C, HI, LIQ, TL = R(C), R(HI), R(LIQ), R(TL)
SUP = R(sup); SUP.index = SUP.index + pd.Timedelta(days=1)
KD, XU = pd.DataFrame(KD), pd.DataFrame(XU)
Kw = KD.reindex(KD.index.union(weeks)).ffill().reindex(weeks)       # %K ngay cuoi cung <= cuoi tuan
XUw = XU.reindex(XU.index.union(weeks)).ffill().reindex(weeks)
O, Cl = de.daily_panels([f"{data}/stocks_long"], days)
MAd = {20: pd.DataFrame(M20).reindex(days), 50: pd.DataFrame(M50).reindex(days)}
u = pd.read_csv(f"{data}/universe_history.csv")
lim = {r.symbol: de.LIMIT.get(str(r.exchange).strip(), 0.07) for r in u.itertuples()}
sc = C / HI.rolling(52, min_periods=52).max(); elig = (LIQ >= 1e9) & C.notna()
ok40 = (wk_full >= wk_full.rolling(40).mean()).reindex(weeks).fillna(True)
print("loaded", flush=True)


def buy_ok(t, x, mode):
    if mode == 0: return True
    kv = Kw.at[t, x] if x in Kw.columns else np.nan
    if not np.isfinite(kv) or kv <= 50: return False
    if mode == 1: return True
    return XUw.at[t, x] == 1 if x in XUw.columns else False


def tgG_shrink(k=2, mode=0):
    """Y nguyen tgG_shrink(2) cua phien 28/11; chi them dieu kien buy_ok cho ma MOI."""
    cur, out, prev = set(), {}, set()
    for t in C.index:
        s = sc.loc[t][elig.loc[t]].dropna()
        if len(s) < 2 * N: cur = set()
        else:
            cur = {x for x in cur if x in s.index}
            if ok40.loc[t]:
                if not cur:
                    cur = set()
                    for x in s.sort_values(ascending=False).index:
                        if len(cur) >= N: break
                        if buy_ok(t, x, mode): cur.add(x)
                else:
                    cur -= set(s[list(cur)].nsmallest(k).index)
                    for x in s.sort_values(ascending=False).index:
                        if len(cur) >= N: break
                        if x in cur or buy_ok(t, x, mode): cur.add(x)
            else:
                if cur: cur -= set(s[list(cur)].nsmallest(k).index)
        tl = TL.loc[t]; o = {x for x in cur if tl.get(x, 0) == 1}
        if not ok40.loc[t]: o &= prev
        out[t] = o; prev = o
    return out


def simulate(tgt_by_week, cost, ma=None):
    """Ban sao er2.simulate (rule_floor=True) + cat lo ngay: dong cua < MA -> ban ATO phien sau."""
    Cf = Cl.ffill()
    last_day = Cl.apply(lambda s: s.last_valid_index())
    dser = pd.Series(days, index=days)
    day_list = list(days); pos = {d: i for i, d in enumerate(day_list)}
    exec_plan = {}
    for wk, tg in tgt_by_week.items():
        x = dser[(dser <= wk) & (dser > wk - pd.Timedelta(days=7))]
        if len(x) and pos[x.iloc[-1]] + 1 < len(day_list):
            exec_plan[day_list[pos[x.iloc[-1]] + 1]] = tg
    MA = MAd[ma] if ma else None
    held, pend_buy, pend_sell, stopped = set(), set(), set(), set()
    rets, expo, n_trades = [0.0], [0.0], 0
    lim_of = lambda s: lim.get(s, 0.07)
    for i in range(1, len(day_list)):
        d, prev = day_list[i], day_list[i - 1]
        if d in exec_plan:
            tg = exec_plan[d]; stopped = set(); pend_sell = held - tg; pend_buy = tg - held
        for s in list(held):
            if last_day[s] is not None and d > last_day[s]:
                held.discard(s); pend_sell.discard(s)
        r, trades, sold, bought = 0.0, 0, {}, {}
        h0 = len(held)
        for s in list(pend_sell):
            if s not in held: pend_sell.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or px <= ref * (1 - lim_of(s)) * 1.003: continue
            sold[s] = px; held.discard(s); pend_sell.discard(s); trades += 1
        for s in list(pend_buy):
            if s in stopped: pend_buy.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref) or px >= ref * (1 + lim_of(s)) * 0.997: continue
            bought[s] = px; pend_buy.discard(s); trades += 1
        for s in held:
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if not pd.isna(c) and not pd.isna(cp): r += (c / cp - 1) / N
        for s, px in sold.items(): r += (px / Cf.at[prev, s] - 1) / N
        for s, px in bought.items(): r += (Cl.at[d, s] / px - 1) / N; held.add(s)
        r -= trades * cost / N; n_trades += trades
        rets.append(r); expo.append(max(h0, len(held)) / N)
        for s in list(held):
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if pd.isna(c) or pd.isna(cp): continue
            hit = c <= cp * (1 - lim_of(s)) * 1.003
            if ma is not None:
                m = MA.at[d, s] if s in MA.columns else np.nan
                if np.isfinite(m) and c < m: hit = True
            if hit: pend_sell.add(s); stopped.add(s); pend_buy.discard(s)
    return pd.Series(rets, index=days), pd.Series(expo, index=days), n_trades


res = {}
tgs = {mode: tgG_shrink(2, mode) for mode in (0, 1, 2)}
for mode in (0, 1, 2):
    for ma in (None, 20, 50):
        name = f"M{mode}_C{0 if ma is None else (1 if ma == 20 else 2)}"
        for cost in (0.0015, 0.0025):
            res[(name, cost)] = simulate(tgs[mode], cost, ma)
        print("xong", name, "lenh", res[(name, 0.0015)][2], flush=True)
pickle.dump(res, open(f"{OUT}/raw_b.pkl", "wb"))
print("done")
