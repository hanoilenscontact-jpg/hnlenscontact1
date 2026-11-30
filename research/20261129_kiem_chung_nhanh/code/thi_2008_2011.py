"""A: thi tren giai doan de rieng 2008-2011 (LUAT muc A)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ["20261128_ssrn", "20261129_ssrn_dot2"]: sys.path.insert(0, os.path.join(HERE, "..", "..", p, "code"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import numpy as np, pandas as pd
import factor_lab as fl
import panel, engine as E, common2 as C, signals2 as G2

DATA = "/home/claude/repo/data"
CACHE = "/home/claude/cache/panel_2007.npz"
if not os.path.exists(CACHE):
    O, H, L, Cc, V = {}, {}, {}, {}, {}
    for f in sorted(os.listdir(f"{DATA}/stocks_long")):
        d = fl.load(f"{DATA}/stocks_long/{f}")
        if len(d) < 60: continue
        s = f[:-4]; O[s], H[s], L[s], Cc[s], V[s] = d["open"], d["high"], d["low"], d["close"], d["value"]
    Cc = pd.DataFrame(Cc); cnt = Cc.notna().sum(axis=1)
    days = cnt[(cnt >= 30) & (cnt.index >= "2007-01-01") & (cnt.index <= "2012-06-30")].index
    syms = list(Cc.columns)
    mk = lambda D: pd.DataFrame(D).reindex(index=days, columns=syms).values.astype(np.float64)
    u = pd.read_csv(f"{DATA}/universe_history.csv"); ex = {r.symbol: str(r.exchange).strip().upper() for r in u.itertuples()}
    LIM = np.column_stack([panel.limit_series(ex.get(s, "HOSE"), days) for s in syms])
    np.savez_compressed(CACHE, O=mk(O), H=mk(H), L=mk(L), C=Cc.reindex(days).values, V=mk(V), LIM=LIM, days=np.array(days.values), syms=np.array(syms))
z = np.load(CACHE, allow_pickle=True); P = {k: z[k] for k in z.files}
M = E.Mkt(P); c = G2.Ctx(M, C.first_dates())
print("ngay dau", M.days[0].date(), "| so ma du dieu kien TB/thang 2008–2011:", int(np.mean([M.elig[t].sum() for t in c.ME if 2008 <= M.days[t].year <= 2011])))

sc = G2.SIGNALS["High52"](c)
plan = C.plan_rank2(M, sc, c.ME)
# chi so tu dung: TB deu lai ngay ca ro; MA40 tuan tren chi so do
idx = pd.Series(np.cumprod(1 + c.mkt_d), index=M.days)
wk = idx.resample("W-FRI").last()
up = {}
for t in c.ME:
    w = wk[:M.days[t]]
    if len(w) >= 40: up[t] = bool(idx.iloc[t] > w.iloc[-40:].mean())
S = M.C.shape[1]
plan_ma = {e: (tg if up.get(e - 1, True) else np.zeros(S, bool)) for e, tg in plan.items()}
W = ("2008", "2011")
cg = lambda r: E.stats(r[W[0]:W[1]])["cagr"]
res = {}
for nm, pl in [("H", plan), ("H+MA40", plan_ma)]:
    r, ex, ntr, used = E.simulate(M, pl, cost=0.0015, full=True)
    rng = np.random.default_rng(2008)
    rr = [E.simulate(M, C.plan_random_matched(M, pl, rng), cost=0.0015)[0] for _ in range(100)]
    rc = np.array([cg(x) for x in rr]); z = (cg(r) - rc.mean()) / rc.std(ddof=1)
    u_ = used[W[0]:W[1]].mean(); st = E.stats(r[W[0]:W[1]])
    yr = E.yearly(r[W[0]:W[1]]); ry = pd.concat([E.yearly(x[W[0]:W[1]]) for x in rr], axis=1).median(axis=1)
    res[nm] = dict(r=r, yr=yr, ry=ry)
    print(f"{nm:7s} 2008–2011: lai/nam {st['cagr']*100:5.1f}% | von dung {u_*100:3.0f}% -> {st['cagr']/u_*100:5.1f}% | sut max {st['mdd']*100:5.1f}% | ngau nhien TB {rc.mean()*100:5.1f}% (p95 {np.quantile(rc,.95)*100:5.1f}%) | z {z:4.2f} | so ngau nhien hon: {int((rc>=cg(r)).sum())}/100")
ri = pd.Series(c.mkt_d, index=M.days)
print(f"Chi so tu dung (giu ca ro) 2008–2011: lai/nam {cg(ri)*100:.1f}% | sut max {E.stats(ri[W[0]:W[1]])['mdd']*100:.1f}%")
Y = pd.DataFrame({"H": res["H"]["yr"], "H+MA40": res["H+MA40"]["yr"], "ngau_nhien_TV(H)": res["H"]["ry"], "chi_so_tu_dung": E.yearly(ri[W[0]:W[1]])})
print("\nTHEO NAM (%):"); print((Y * 100).round(1).to_string())
Y.to_csv(os.path.join(HERE, "..", "out", "thi_2008_2011_theo_nam.csv"))
