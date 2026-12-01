"""FIP + HVRP walk-forward den 2022 (luat: ../LUAT_CHOT_TRUOC.md)."""
import os, sys, json, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path[:0] = [os.path.join(R, "lib"), os.path.join(R, "20261128_ssrn", "code"), os.path.join(R, "20261129_ssrn_dot2", "code")]
import khoa_va_so as K
os.environ["VN_DATA"] = K.DATA
os.environ["VN_CACHE"] = "/home/claude/cache/panel_long.npz"
import numpy as np, pandas as pd
import panel, engine as E, signals2 as G2, common2 as C2

LUAT = os.path.join(HERE, "..", "LUAT_CHOT_TRUOC.md")
COST = 0.0015
NRAND = 30
np.seterr(all="ignore")


def cut(P):
    days = pd.DatetimeIndex(P["days"])
    k = days <= pd.Timestamp(K.NGAY_KHOA)
    Q = {}
    for key, v in P.items():
        if key in ("days",): Q[key] = v[k]
        elif key == "syms": Q[key] = v
        else: Q[key] = v[k]
    assert pd.DatetimeIndex(Q["days"]).max() <= pd.Timestamp(K.NGAY_KHOA), "LOT DE THI"
    return Q


P = cut(panel.get())
M = E.Mkt(P)
c = G2.Ctx(M)
ME = c.ME
T, S = M.C.shape
up = (M.r > 0).astype(float); dn = (M.r < 0).astype(float); ok = np.isfinite(M.r).astype(float)
cu, cd, co = [np.vstack([np.zeros((1, S)), np.cumsum(np.nan_to_num(x), axis=0)]) for x in (up, dn, ok)]


def fip(L, n):
    pret = G2.ret_m(c, L, 1)                       # K x S: cuoi thang k-L-1 -> k-1
    sc = np.full((T, S), np.nan)
    for k, t in enumerate(ME):
        if k - L - 1 < 0: continue
        a, b = ME[k - L - 1] + 1, ME[k - 1] + 1    # cac phien trong cua so
        nn = co[b] - co[a]
        idv = np.sign(pret[k]) * ((cd[b] - cd[a]) - (cu[b] - cu[a])) / np.where(nn > 0, nn, np.nan)
        el = M.elig[t] & np.isfinite(pret[k]) & np.isfinite(idv) & (nn >= 0.8 * (b - a))
        if el.sum() < 20: continue
        thr = np.nanquantile(pret[k][el], 0.7)
        m = el & (pret[k] >= thr)
        sc[t, m] = -idv[m]
    return C2.plan_rank2(M, sc, ME, n=n)


Vf = np.nan_to_num(M.V)
cv = np.vstack([np.zeros((1, S)), np.cumsum(Vf, axis=0)])


def hvrp(W, filt, n):
    sc = np.full((T, S), np.nan)
    for t in ME:
        if t - W - 50 < 0: continue
        now = (cv[t + 1] - cv[t + 1 - W]) / W
        ref = (cv[t + 1 - W] - cv[t + 1 - W - 50]) / 50
        ratio = np.where(ref > 0, now / ref, np.nan)
        el = M.elig[t] & np.isfinite(ratio)
        if el.sum() < 20: continue
        if filt:
            rw = M.Cf[t] / M.Cf[t - W] - 1
            lo, hi = np.nanquantile(rw[el], [0.2, 0.8])
            el &= (rw >= lo) & (rw <= hi)
        sc[t, el] = ratio[el]
    return C2.plan_rank2(M, sc, ME, n=n)


VARS = {}
for L in (6, 12):
    for n in (10, 20):
        VARS[f"FIP_L{L}_N{n}"] = ("FIP", n, lambda L=L, n=n: fip(L, n))
for W in (1, 5):
    for f in (1, 0):
        for n in (10, 20):
            VARS[f"HVRP_W{W}_{'loc' if f else 'khong'}_N{n}"] = ("HVRP", n, lambda W=W, f=f, n=n: hvrp(W, f, n))

plans, rets = {}, {}
for name, (fam, n, fn) in VARS.items():
    plans[name] = fn()
    r, ex, ntr, used = E.simulate(M, plans[name], cost=COST, n=n, full=True)
    rets[name] = (r, used)
    yr = E.yearly(r)
    K.ghi_so(fam, name, LUAT, {"so_bien_the": 1}, {"cagr_2009_2022": round(E.stats(r, "2009", "2022")["cagr"], 4)}, "chay toan bo bien the de walk-forward chon")
    print(name, {y: round(v, 3) for y, v in yr.items() if y >= 2009})

days = M.days
yrs = list(range(2012, 2023))


def cagr(r, a, b):
    x = r[str(a):str(b)]
    return (1 + x).prod() ** (250 / max(len(x), 1)) - 1


out = {}
for fam in ("FIP", "HVRP"):
    names = [k for k in VARS if VARS[k][0] == fam]
    chosen = {}
    plan = {}
    for Y in yrs:
        best = max(names, key=lambda nm: cagr(rets[nm][0], Y - 3, Y - 1))
        chosen[Y] = best
        for e, tg in plans[best].items():
            if days[e - 1].year == Y:
                plan[e] = tg
    nmax = max(VARS[nm][1] for nm in names)
    # mo phong voi N cua bien the duoc chon tung nam: tg da co dung so ma; dung n = so ma toi da trong ke hoach de ty trong 1/N dung
    # (bien the N10 nam trong nam N20 -> ty trong 1/N cua nam do): mo phong rieng tung nam roi ghep
    parts, used_parts = [], []
    for Y in yrs:
        nY = VARS[chosen[Y]][1]
        r, ex, ntr, used = E.simulate(M, plan, cost=COST, n=nY, full=True)
        parts.append(r[str(Y)]); used_parts.append(used[str(Y)])
    rw = pd.concat(parts); uw = pd.concat(used_parts)
    rng = np.random.default_rng(20261202)
    rr = []
    for i in range(NRAND):
        pr = C2.plan_random_matched(M, plan, rng, n=nmax)
        ps = []
        for Y in yrs:
            ps.append(E.simulate(M, pr, cost=COST, n=VARS[chosen[Y]][1])[0][str(Y)])
        rr.append(pd.concat(ps))
    R = pd.concat(rr, axis=1)
    out[fam] = dict(chosen=chosen, r=rw, used=uw, rand=R)
    K.ghi_so(fam, f"{fam}_walkforward", LUAT, {"so_bien_the": 0, "chon": chosen}, {"cagr_wf": round(cagr(rw, 2012, 2022), 4)}, "chuoi walk-forward (khong cong them bien the)")

# moc
el = M.elig
basket = pd.Series(np.where(el.sum(1) > 0, np.nansum(np.where(el, M.r, 0), 1) / np.maximum(el.sum(1), 1), 0), index=days)
vni = pd.read_csv(os.path.join(K.DATA, "VNINDEX.csv"), parse_dates=["date"]).set_index("date")["close"]
vni = vni[vni.index <= K.NGAY_KHOA].pct_change().fillna(0)
etf = pd.read_csv(os.path.join(K.DATA, "stocks_long", "E1VFVN30.csv"), parse_dates=["date"]).set_index("date")["close"]
etf = etf[etf.index <= K.NGAY_KHOA].pct_change().fillna(0)
pickle.dump(dict(out=out, basket=basket, vni=vni, etf=etf), open(os.path.join(HERE, "..", "out", "kq.pkl"), "wb"))
print("XONG")
