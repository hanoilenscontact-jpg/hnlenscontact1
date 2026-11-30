"""39 tin hieu dot 2 (dinh nghia theo danh muc Chen-Zimmermann, chi tiet o LUAT_CHOT_TRUOC.md muc 3 va 9).
Moi ham tra ve mang T x S, chi co gia tri o hang cuoi thang, da nhan dau theo bai goc (diem cao = mua).
Chi dung du lieu den chinh ngay cuoi thang do."""
import numpy as np, pandas as pd

NaN = np.nan


class Ctx:
    """Tinh san cac bang dung chung tu Mkt."""
    def __init__(self, M, first_date=None):
        self.M = M
        T, S = M.C.shape
        self.T, self.S = T, S
        self.ME = np.array(sorted(M.month_end))
        K = len(self.ME)
        self.K = K
        # lai thang
        Cm = M.Cf[self.ME]
        valid = ~np.isnan(M.C)
        self.mid = np.searchsorted(self.ME, np.arange(T))        # ngay t thuoc thang co ME >= t dau tien
        cnt = np.zeros((K, S))
        np.add.at(cnt, self.mid, valid.astype(float))
        self.cnt = cnt
        RM = Cm / np.vstack([np.full(S, NaN), Cm[:-1]]) - 1
        RM[cnt == 0] = NaN
        self.Cm, self.RM = Cm, RM
        # thi truong deu (ngay, thang) tren ro du dieu kien
        r = M.r.copy()
        rr = np.where(M.elig, r, NaN)
        n = np.sum(np.isfinite(rr), axis=1)
        with np.errstate(all="ignore"):
            self.mkt_d = np.where(n >= 10, np.nansum(rr, axis=1) / np.maximum(n, 1), NaN)
            eligm = M.elig[self.ME]
            rm = np.where(eligm, RM, NaN); nm = np.sum(np.isfinite(rm), axis=1)
            self.mkt_m = np.where(nm >= 10, np.nansum(rm, axis=1) / np.maximum(nm, 1), NaN)
        self.mkt_d[np.isnan(self.mkt_d)] = 0.0   # ngay thi truong thieu (rat it, dau ky) coi la 0
        # GTGD thang
        V = np.nan_to_num(M.V)
        vm = np.zeros((K, S)); np.add.at(vm, self.mid, V)
        vm[cnt == 0] = NaN
        self.VM = vm
        self.first_date = first_date

    def put(self, X):
        out = np.full((self.T, self.S), NaN)
        out[self.ME] = X
        return out


# ---------- cong cu cua so truot bang tong luy ke (nhanh, khong nhin truoc) ----------
def _roll_sum(X, W):
    c = np.cumsum(np.vstack([np.zeros((1,) + X.shape[1:]), X]), axis=0)
    return c[W:] - c[:-W] if X.shape[0] >= W else np.zeros((0,) + X.shape[1:])


def roll(X, W):
    """Tong cua so W ket thuc tai moi hang (hang < W-1: tong tu dau)."""
    c = np.cumsum(np.vstack([np.zeros((1,) + X.shape[1:]), X]), axis=0)
    idx = np.arange(X.shape[0]) + 1
    lo = np.maximum(idx - W, 0)
    return c[idx] - c[lo]


def roll_pair(x, y, W):
    """Thong ke cap (x: T x S co NaN; y: T, khong NaN) tren cac ngay x hop le trong cua so W."""
    y = np.asarray(y, float)
    m = (np.isfinite(x) & np.isfinite(y)[:, None]).astype(float)
    x0 = np.where(m > 0, np.nan_to_num(x), 0.0)
    Y = np.nan_to_num(y)[:, None] * m
    n = roll(m, W)
    sx, sy = roll(x0, W), roll(Y, W)
    sxx, syy, sxy = roll(x0 * x0, W), roll(Y * Y, W), roll(x0 * Y, W)
    sxyy, syyy = roll(x0 * Y * Y, W), roll(Y * Y * Y, W)
    with np.errstate(all="ignore"):
        mx, my = sx / n, sy / n
        vx = sxx / n - mx ** 2; vy = syy / n - my ** 2; cxy = sxy / n - mx * my
        exyy = sxyy / n
        eyy = syy / n
    return dict(n=n, mx=mx, my=my, vx=vx, vy=vy, cxy=cxy, exyy=exyy, eyy=eyy)


def _roll_monthly_beta(Y, x, W, minn):
    """Beta va alpha cua Y (K x S) theo x (K) trong W thang, can >= minn thang."""
    st = roll_pair(Y, x, W)
    with np.errstate(all="ignore"):
        b = st["cxy"] / st["vy"]
        a = st["mx"] - b * st["my"]
    b[st["n"] < minn] = NaN; a[st["n"] < minn] = NaN
    return b, a, st


# ---------------- tin hieu ----------------
def ret_m(c, a, b):
    """Lai tich luy tu cuoi thang k-a-1 den cuoi thang k-b (cac thang k-a..k-b)."""
    Cm = c.Cm
    K = c.K
    out = np.full_like(Cm, NaN)
    for k in range(K):
        i0, i1 = k - a - 1, k - b
        if i0 < 0: continue
        out[k] = Cm[i1] / Cm[i0] - 1
    return out


def mom12m(c): return c.put(ret_m(c, 11, 1))
def mom6m(c): return c.put(ret_m(c, 5, 1))
def intmom(c): return c.put(ret_m(c, 11, 6))
def lrreversal(c): return c.put(-ret_m(c, 35, 12))
def mrreversal(c): return c.put(-ret_m(c, 17, 12))
def streversal(c): return c.put(-c.RM)


def _quint_mask(c, X, top):
    eligm = c.M.elig[c.ME]
    out = np.zeros_like(X, bool)
    for k in range(c.K):
        e = eligm[k] & np.isfinite(X[k])
        if e.sum() < 25: continue
        q = np.nanquantile(X[k, e], 0.8 if top else 0.2)
        out[k] = e & ((X[k] >= q) if top else (X[k] <= q))
    return out


def momrev(c):
    m6 = ret_m(c, 5, 1); m36 = ret_m(c, 35, 12)
    both = np.isfinite(m6) & np.isfinite(m36)
    a = _quint_mask(c, np.where(both, m6, NaN), True) & _quint_mask(c, np.where(both, m36, NaN), False)
    return c.put(np.where(a, m6, NaN))


def high52(c):
    M = c.M
    hi = pd.DataFrame(M.C).rolling(250, min_periods=200).max().values
    return c.put((M.C / hi)[c.ME])


def residual_momentum(c):
    b, a, _ = _roll_monthly_beta(c.RM, c.mkt_m, 36, 36)
    e = c.RM - a - b * np.nan_to_num(c.mkt_m)[:, None]
    # TB / do lech chuan phan rieng thang k-11..k-1
    es = np.vstack([np.full((1, c.S), NaN), e[:-1]])
    m = np.isfinite(es).astype(float); e0 = np.nan_to_num(es)
    n = roll(m, 11); s1 = roll(e0, 11); s2 = roll(e0 * e0, 11)
    with np.errstate(all="ignore"):
        mu = s1 / n; sd = np.sqrt(np.maximum(s2 / n - mu ** 2, 0) * n / np.maximum(n - 1, 1))
        out = mu / sd
    out[n < 11] = NaN
    return c.put(out)


def trend_factor(c):
    M = c.M
    Ls = [3, 5, 10, 20, 50, 100, 200, 400, 600, 800, 1000]
    P = pd.DataFrame(M.Cf)
    valid_hist = M.nhist[c.ME] >= 1000
    A = np.stack([(P.rolling(L, min_periods=L).mean().values[c.ME] / M.Cf[c.ME]) for L in Ls], axis=2)  # K x S x 11
    eligm = M.elig[c.ME]
    betas = np.full((c.K, len(Ls) + 1), NaN)
    for j in range(1, c.K):
        X = A[j - 1]; y = c.RM[j]
        ok = eligm[j - 1] & valid_hist[j - 1] & np.all(np.isfinite(X), axis=1) & np.isfinite(y)
        if ok.sum() < 30: continue
        Xr = np.column_stack([np.ones(ok.sum()), X[ok]])
        betas[j] = np.linalg.lstsq(Xr, y[ok], rcond=None)[0]
    out = np.full((c.K, c.S), NaN)
    for k in range(12, c.K):
        bk = betas[k - 11:k + 1]
        if np.isnan(bk).any(): continue
        bb = bk.mean(axis=0)
        X = A[k]; ok = valid_hist[k] & np.all(np.isfinite(X), axis=1)
        out[k, ok] = bb[0] + X[ok] @ bb[1:]
    return c.put(out)


def _age_months(c):
    fd = c.first_date
    days = c.M.days[c.ME]
    out = np.full((c.K, c.S), NaN)
    for j, s in enumerate(c.M.syms):
        d = fd.get(str(s))
        if d is None or pd.isna(d): continue
        out[:, j] = (days.year - d.year) * 12 + (days.month - d.month)
    return out


def firm_age(c):
    return c.put(-_age_months(c))


def firm_age_mom(c):
    age = _age_months(c)
    age = np.where(age >= 12, age, NaN)
    young = _quint_mask(c, age, False)
    m6 = ret_m(c, 5, 1)
    return c.put(np.where(young, m6, NaN))


def ind_ipo(c, seed=1):
    age = _age_months(c)
    ipo = (age >= 6) & (age <= 36)
    rng = np.random.default_rng(seed)
    tie = rng.random(age.shape)
    return c.put(np.where(np.isfinite(age) & ~ipo, tie, NaN))   # nhom khong IPO, xep phu ngau nhien co dinh


def _season(c, years, need_all=True, off=False, min_n=None):
    RM = c.RM; K = c.K
    out = np.full_like(RM, NaN)
    for k in range(K):
        if not off:
            lags = [k + 1 - 12 * y for y in years]
        else:
            lo, hi = k + 1 - 12 * years[-1], k + 1 - 12 * years[0] + 11  # khoang thang cua cac nam do
            seas = {k + 1 - 12 * y for y in years}
            lags = [l for l in range(lo, hi + 1) if l not in seas and l <= k]
        if min(lags) < 1: continue
        X = RM[lags]
        nn = np.isfinite(X).sum(axis=0)
        with np.errstate(all="ignore"):
            v = np.nanmean(X, axis=0)
        need = len(lags) if need_all else min_n
        v[nn < need] = NaN
        out[k] = v
    return out


def mom_season(c): return c.put(_season(c, [2, 3, 4, 5]))
def mom_season_short(c): return c.put(_season(c, [1]))
def mom_season_06(c): return c.put(_season(c, [6, 7, 8, 9, 10]))


def mom12m_offseason(c):
    RM = c.RM; out = np.full_like(RM, NaN)
    for k in range(11, c.K):
        X = RM[k - 10:k + 1]; nn = np.isfinite(X).sum(axis=0)
        with np.errstate(all="ignore"): v = np.nanmean(X, axis=0)
        v[nn < 8] = NaN; out[k] = v
    return c.put(out)


def mom_offseason(c): return c.put(-_season(c, [2, 3, 4, 5], need_all=False, off=True, min_n=30))
def mom_offseason_06(c): return c.put(-_season(c, [6, 7, 8, 9, 10], need_all=False, off=True, min_n=40))


def _within_month(c, fn, minobs=15):
    """Tinh fn(r_thang (ngay x S), mkt_thang (ngay)) cho tung thang."""
    M = c.M; out = np.full((c.K, c.S), NaN)
    starts = np.r_[0, c.ME[:-1] + 1]
    for k in range(c.K):
        a, b = starts[k], c.ME[k] + 1
        r = M.r[a:b]; m = c.mkt_d[a:b]
        nn = np.isfinite(r).sum(axis=0)
        with np.errstate(all="ignore"):
            v = fn(r, m)
        v[nn < minobs] = NaN
        out[k] = v
    return out


def _capm_resid(r, m):
    mask = np.isfinite(r)
    n = mask.sum(axis=0)
    M_ = np.where(mask, m[:, None], NaN)
    mx = np.nanmean(r, axis=0); my = np.nanmean(M_, axis=0)
    b = np.nansum((r - mx) * (M_ - my), axis=0) / np.nansum((M_ - my) ** 2, axis=0)
    return r - mx - b * (M_ - my)


def _skew(x):
    mu = np.nanmean(x, axis=0); d = x - mu
    m2 = np.nanmean(d ** 2, axis=0); m3 = np.nanmean(d ** 3, axis=0)
    return m3 / m2 ** 1.5


def max_ret(c): return c.put(-_within_month(c, lambda r, m: np.nanmax(r, axis=0)))
def realized_vol(c): return c.put(-_within_month(c, lambda r, m: np.nanstd(r, axis=0, ddof=1)))
def idiovol3f(c): return c.put(-_within_month(c, lambda r, m: np.nanstd(_capm_resid(r, m), axis=0, ddof=1)))
def return_skew(c): return c.put(-_within_month(c, lambda r, m: _skew(r)))
def return_skew3f(c): return c.put(-_within_month(c, lambda r, m: _skew(_capm_resid(r, m))))


def idiovol_aht(c):
    st = roll_pair(c.M.r, c.mkt_d, 250)
    with np.errstate(all="ignore"):
        v = st["vx"] - st["cxy"] ** 2 / st["vy"]
        out = np.sqrt(np.maximum(v, 0))
    out[st["n"] < 100] = NaN
    return c.put(-out[c.ME])


def coskew_acx(c):
    lr = np.log1p(c.M.r); lm = np.log1p(c.mkt_d)
    st = roll_pair(lr, lm, 250)
    with np.errstate(all="ignore"):
        num = st["exyy"] - st["mx"] * st["eyy"] - 2 * st["my"] * st["cxy"]   # E[(x-mx)(y-my)^2]
        out = num / (np.sqrt(st["vx"]) * st["vy"])
    out[st["n"] < 150] = NaN
    return c.put(-out[c.ME])


def coskewness(c):
    st = roll_pair(c.RM, c.mkt_m, 60)
    with np.errstate(all="ignore"):
        num = st["exyy"] - st["mx"] * st["eyy"] - 2 * st["my"] * st["cxy"]
        out = num / (np.sqrt(st["vx"]) * st["vy"])
    out[st["n"] < 36] = NaN
    return c.put(-out)


def beta(c):
    b, a, st = _roll_monthly_beta(c.RM, c.mkt_m, 60, 20)
    return c.put(b)


def beta_fp(c):
    M = c.M
    lr = np.log1p(M.r); lm = np.log1p(c.mkt_d)
    r3 = pd.DataFrame(lr).rolling(3, min_periods=3).sum().values
    m3 = pd.Series(lm).rolling(3, min_periods=3).sum().fillna(0).values
    st5 = roll_pair(r3, m3, 1250)
    st1 = roll_pair(lr, lm, 250)
    with np.errstate(all="ignore"):
        rho = st5["cxy"] / np.sqrt(st5["vx"] * st5["vy"])
        out = rho * np.sqrt(st1["vx"] / st1["vy"])
    out[(st5["n"] < 750) | (st1["n"] < 120)] = NaN
    return c.put(out[c.ME])


def beta_tail(c):
    M = c.M; tail = np.full(c.K, NaN)
    starts = np.r_[0, c.ME[:-1] + 1]
    for k in range(c.K):
        a, b = starts[k], c.ME[k] + 1
        r = np.where(M.elig[a:b], M.r[a:b], NaN).ravel(); r = r[np.isfinite(r)]
        if len(r) < 200: continue
        p5 = np.quantile(r, 0.05)
        if p5 >= 0: continue
        x = r[r < p5]
        tail[k] = np.mean(np.log(x / p5))
    b, a, st = _roll_monthly_beta(c.RM, tail, 60, 36)
    return c.put(b)


def beta_liq(c):
    M = c.M
    with np.errstate(all="ignore"):
        am = np.abs(M.r) / np.where(M.V > 0, M.V, NaN) * 1e9
    am = np.where(M.elig, am, NaN)
    s = np.zeros((c.K, c.S)); n = np.zeros((c.K, c.S))
    np.add.at(s, c.mid, np.nan_to_num(am)); np.add.at(n, c.mid, np.isfinite(am))
    with np.errstate(all="ignore"):
        illiq_stock = s / n
        mkt_illiq = np.nanmean(illiq_stock, axis=1)
    L = -np.log(mkt_illiq)
    dL = np.r_[NaN, np.diff(L)]
    b, a, st = _roll_monthly_beta(c.RM, dL, 60, 36)
    return c.put(b)


def dolvol(c):
    v = np.vstack([np.full((1, c.S), NaN), c.VM[:-1]])
    with np.errstate(all="ignore"):
        return c.put(-np.log(np.where(v > 0, v, NaN)))


def illiquidity(c):
    M = c.M
    with np.errstate(all="ignore"):
        am = np.abs(M.r) / np.where(M.V > 0, M.V, NaN)
    msk = np.isfinite(am).astype(float)
    n = roll(msk, 250); s = roll(np.nan_to_num(am), 250)
    with np.errstate(all="ignore"):
        out = s / n
    out[n < 200] = NaN
    return c.put(out[c.ME])


def volsd(c):
    X = c.VM; m = np.isfinite(X).astype(float); x0 = np.nan_to_num(X)
    n = roll(m, 36); s1 = roll(x0, 36); s2 = roll(x0 * x0, 36)
    with np.errstate(all="ignore"):
        mu = s1 / n; sd = np.sqrt(np.maximum(s2 / n - mu ** 2, 0) * n / np.maximum(n - 1, 1))
    sd[n < 24] = NaN
    return c.put(-sd)


def volume_trend(c):
    X = c.VM
    t = np.arange(c.K, dtype=float)
    st = roll_pair(X, t, 60)
    with np.errstate(all="ignore"):
        slope = st["cxy"] / st["vy"]
        out = slope / st["mx"]
    out[st["n"] < 30] = NaN
    return c.put(-out)


def bid_ask(c):
    M = c.M
    H, L = M.H, M.L
    with np.errstate(all="ignore"):
        hl = np.log(H / L) ** 2
        b = hl + np.vstack([np.full((1, c.S), NaN), hl[:-1]])     # cap (t-1, t)
        Hm = np.fmax(H, np.vstack([np.full((1, c.S), NaN), H[:-1]]))
        Lm = np.fmin(L, np.vstack([np.full((1, c.S), NaN), L[:-1]]))
        g = np.log(Hm / Lm) ** 2
        k = 3 - 2 * np.sqrt(2)
        al = (np.sqrt(2 * b) - np.sqrt(b)) / k - np.sqrt(g / k)
        Sd = 2 * (np.exp(al) - 1) / (1 + np.exp(al))
        Sd = np.where(np.isfinite(Sd), np.maximum(Sd, 0), NaN)
    # cap dau thang dung ngay cuoi thang truoc -> bo cap dau tien moi thang
    starts = np.r_[0, c.ME[:-1] + 1]
    Sd[starts] = NaN
    s = np.zeros((c.K, c.S)); n = np.zeros((c.K, c.S))
    np.add.at(s, c.mid, np.nan_to_num(Sd)); np.add.at(n, c.mid, np.isfinite(Sd))
    with np.errstate(all="ignore"):
        out = s / n
    out[n < 10] = NaN
    return c.put(out)


def _price_delay_all(c):
    """Moi cuoi thang 6: hoi quy 250 phien gan nhat. Tra ve 3 mang K x S (Rsq, Slope, Tstat)."""
    M = c.M
    m = c.mkt_d
    X5 = np.column_stack([np.r_[np.full(l, 0.0), m[:len(m) - l]] for l in range(5)])
    R = [np.full((c.K, c.S), NaN) for _ in range(3)]
    june = [k for k in range(c.K) if c.M.days[c.ME[k]].month == 6]
    for k in june:
        t1 = c.ME[k] + 1; t0 = max(0, t1 - 250)
        if t1 - t0 < 250: continue
        Y = M.r[t0:t1]; Xw = X5[t0:t1]
        vals = np.full((3, c.S), NaN)
        for j in range(c.S):
            ok = np.isfinite(Y[:, j])
            if ok.sum() < 150: continue
            y = Y[ok, j]; X = np.column_stack([np.ones(ok.sum()), Xw[ok]])
            beta_, res, rk, _ = np.linalg.lstsq(X, y, rcond=None)
            e = y - X @ beta_
            sst = ((y - y.mean()) ** 2).sum()
            if sst <= 0: continue
            r2f = 1 - (e @ e) / sst
            X1 = X[:, :2]; b1 = np.linalg.lstsq(X1, y, rcond=None)[0]; e1 = y - X1 @ b1
            r2r = 1 - (e1 @ e1) / sst
            d1 = 1 - r2r / r2f if r2f > 0 else NaN
            bb = beta_[1:]
            den = bb.sum()
            d2 = (np.arange(1, 5) * bb[1:]).sum() / den if den != 0 else NaN
            s2 = (e @ e) / max(len(y) - 6, 1)
            try:
                cov = s2 * np.linalg.inv(X.T @ X)
                tt = bb / np.sqrt(np.diag(cov)[1:])
                d3 = (np.arange(1, 5) * tt[1:]).sum() / tt.sum() if tt.sum() != 0 else NaN
            except np.linalg.LinAlgError:
                d3 = NaN
            vals[:, j] = (d1, d2, d3)
        # cat 10/90% cho Tstat
        v3 = vals[2]; f = np.isfinite(v3)
        if f.sum() > 20:
            lo, hi = np.quantile(v3[f], [0.1, 0.9]); vals[2] = np.clip(v3, lo, hi)
        for kk in range(k, min(k + 12, c.K)):
            for i in range(3): R[i][kk] = vals[i]
    return R


_PD = {}
def _pd(c, i):
    key = id(c)
    if key not in _PD: _PD[key] = _price_delay_all(c)
    return c.put(_PD[key][i])
def price_delay_rsq(c): return _pd(c, 0)
def price_delay_slope(c): return _pd(c, 1)
def price_delay_tstat(c): return _pd(c, 2)


SIGNALS = {
    "Mom12m": mom12m, "Mom6m": mom6m, "IntMom": intmom, "LRreversal": lrreversal, "MRreversal": mrreversal,
    "STreversal": streversal, "MomRev": momrev, "ResidualMomentum": residual_momentum, "High52": high52,
    "TrendFactor": trend_factor, "FirmAgeMom": firm_age_mom,
    "MomSeason": mom_season, "MomSeasonShort": mom_season_short, "MomSeason06YrPlus": mom_season_06,
    "Mom12mOffSeason": mom12m_offseason, "MomOffSeason": mom_offseason, "MomOffSeason06YrPlus": mom_offseason_06,
    "MaxRet": max_ret, "RealizedVol": realized_vol, "IdioVol3F": idiovol3f, "IdioVolAHT": idiovol_aht,
    "ReturnSkew": return_skew, "ReturnSkew3F": return_skew3f, "CoskewACX": coskew_acx, "Coskewness": coskewness,
    "Beta": beta, "BetaFP": beta_fp, "BetaTailRisk": beta_tail, "BetaLiquidityPS": beta_liq,
    "DolVol": dolvol, "Illiquidity": illiquidity, "VolSD": volsd, "VolumeTrend": volume_trend,
    "BidAskSpread": bid_ask, "PriceDelayRsq": price_delay_rsq, "PriceDelaySlope": price_delay_slope,
    "PriceDelayTstat": price_delay_tstat, "FirmAge": firm_age, "IndIPO": ind_ipo,
}
assert len(SIGNALS) == 39
