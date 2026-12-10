"""T1: trong nhom >=80% dinh 52 tuan, xep theo RS N phien. LUAT_CHOT_TRUOC_RS_xep_hang.md"""
import os, io, contextlib, sys, time, json
OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
NPL = int(os.environ.get("NPL", 50))
def cg2(x, skip=None):
    z = x["2013":]
    if skip: z = z[z.index.year != skip]
    eq = (1+z).cumprod(); y = (x["2013":].index[-1]-x["2013":].index[0]).days/365.25 - (1 if skip else 0)
    return round((eq.iloc[-1]**(1/y)-1)*100, 2)
def go(score, bo):
    t = tg2(score, bo); rr, e = simulate(t, 0.002, fix=True); return rr + (1-e)*DR(0.04), t
def per(x): return dict(cagr=cg(x)[0], sut=cg(x)[1], h1=cg(x, b="2019-12-31")[0], h2=cg(x, "2020-01-01")[0], bo2021=cg2(x, 2021))
A = OK["A"]; t0 = time.time()
base, tb = go(sc52, A); Yb = yr(base).loc[2013:2026]; S = {"S0+A": per(base)}; Y = {"S0+A": Yb}
print("S0+A", S["S0+A"], round(time.time()-t0), "s", flush=True)
POOL = (sc52 >= 0.80) & elig
def score_from(v):  # v: DataFrame gia tri xep hang trong nhom uu tien
    pr = v.where(POOL).rank(axis=1, pct=True)
    return sc52.where(~POOL, 2 + pr)
P = Cl.ffill()
for n in [30, 45, 60]:
    rs = P.pct_change(n, fill_method=None).sub(vni_d.pct_change(n), axis=0)
    RSw = rs.resample(rule).last().reindex(index=C.index, columns=C.columns)
    sc = score_from(RSw)
    x, tn = go(sc, A); k = f"RS{n}"
    Y[k] = yr(x).loc[2013:2026]; S[k] = per(x)
    ov = [len(tn[w] & tb[w])/len(tb[w]) for w in tb if len(tb[w])]
    S[k]["trung%"] = round(np.mean(ov)*100, 1)
    yy = Y[k].drop(2021) - Yb.drop(2021); S[k]["thang_nam"] = f"{int((yy>0).sum())}/13"
    print(k, S[k], round(time.time()-t0), "s", flush=True)
    pl = []
    for sd in range(NPL):
        rng = np.random.default_rng(1000*n+sd)
        R_ = pd.DataFrame(rng.random(sc52.shape), index=sc52.index, columns=sc52.columns)
        z, _ = go(score_from(R_), A); pl.append(cg2(z, 2021))
    pl = np.array(pl); S[k]["pl_tv"] = round(float(np.median(pl)), 2); S[k]["pl_max"] = round(float(pl.max()), 2)
    S[k]["hon_pl"] = f"{int((pl < S[k]['bo2021']).sum())}/{NPL}"
    np.savetxt(f"{OUT}/placebo_RS{n}.csv", pl, fmt="%.3f")
    print(k, "placebo", S[k]["pl_tv"], S[k]["hon_pl"], round(time.time()-t0), "s", flush=True)
Y = pd.DataFrame(Y); Y["VNI"] = yr(idx.pct_change().fillna(0)).loc[2013:2026]
T = pd.DataFrame(S).T
print(Y.round(1).to_string()); print(T.to_string())
Y.to_csv(f"{OUT}/lai_tung_nam.csv"); T.to_csv(f"{OUT}/tong_hop.csv")
