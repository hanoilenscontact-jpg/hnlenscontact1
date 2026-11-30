"""Ghep High52 + IdioVolAHT theo LUAT_CHOT_TRUOC.md. Chay: python3 run_ghep.py (tu thu muc code/)."""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261129_ssrn_dot2", "code"))
import numpy as np, pandas as pd
from scipy.stats import norm
import common2 as C, signals2 as G2, engine as E

OUT = os.path.join(HERE, "..", "out"); os.makedirs(OUT, exist_ok=True)
M, c = C.market()
days = M.days
vni_px = pd.read_csv(f"{C.DATA}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:"2026-11-26"]
vni = vni_px.pct_change().fillna(0)

# --- MA40 tuan tai moi cuoi thang (chi dung du lieu den ngay do)
up = {}
for t in c.ME:
    d = days[t]
    px = vni_px[:d]
    if len(px) < 5: continue
    wk = px.resample("W-FRI").last().dropna()
    if len(wk) < 40: continue
    up[t] = bool(wk.iloc[-1] > wk.iloc[-40:].mean())
print("so thang co MA40:", len(up), "tu", days[min(up)].date(), "| ty le thang tren MA40:", round(np.mean(list(up.values())), 2))

s52 = G2.SIGNALS["High52"](c); siv = G2.SIGNALS["IdioVolAHT"](c)
p52 = C.plan_rank2(M, s52, c.ME); piv = C.plan_rank2(M, siv, c.ME)
S = M.C.shape[1]
p_sw, p_ma = {}, {}
for e in sorted(p52):
    t = e - 1
    if t not in up: p_sw[e] = np.zeros(S, bool); p_ma[e] = np.zeros(S, bool); continue
    p_sw[e] = p52[e] if up[t] else piv[e]
    p_ma[e] = p52[e] if up[t] else np.zeros(S, bool)

COSTS = [0.0015, 0.0025]
res = {}
for nm, pl in [("High52", p52), ("IdioVolAHT", piv), ("G2_doi_MA40", p_sw), ("B_High52_MA40_tien_mat", p_ma)]:
    for cost in COSTS:
        r, ex, ntr, used = E.simulate(M, pl, cost=cost, full=True)
        res[(nm, cost)] = (r, used, ntr)
for cost in COSTS:
    r = 0.5 * res[("High52", cost)][0] + 0.5 * res[("IdioVolAHT", cost)][0]
    u = 0.5 * res[("High52", cost)][1] + 0.5 * res[("IdioVolAHT", cost)][1]
    res[("G1_chia_doi", cost)] = (r, u, res[("High52", cost)][2] + res[("IdioVolAHT", cost)][2])

# --- ngau nhien cung vong quay
rng = np.random.default_rng(20261129)
rand = {k: [] for k in ["High52", "IdioVolAHT", "G2_doi_MA40", "B_High52_MA40_tien_mat"]}
for k in range(100):
    for nm, pl in [("High52", p52), ("IdioVolAHT", piv), ("G2_doi_MA40", p_sw), ("B_High52_MA40_tien_mat", p_ma)]:
        rand[nm].append(E.simulate(M, C.plan_random_matched(M, pl, rng), cost=0.0015)[0])
rand["G1_chia_doi"] = [0.5 * a + 0.5 * b for a, b in zip(rand["High52"], rand["IdioVolAHT"])]
pickle.dump(dict(res=res, rand=rand, up=up), open(f"{OUT}/raw_ghep.pkl", "wb"))

W = ("2013", "2026")
NAMES = ["G1_chia_doi", "G2_doi_MA40", "B_High52_MA40_tien_mat", "High52", "IdioVolAHT"]
cg = lambda r: E.stats(r)["cagr"]


def sharpe(r):
    return r.mean() / r.std() * np.sqrt(250)


def boot(a, b, n=2000, block=21, seed=1):
    """Chenh lech Sharpe va lai/nam (a - b), bootstrap khoi ghep cap."""
    a = a.values; b = b.values; T = len(a); nb = int(np.ceil(T / block))
    g = np.random.default_rng(seed); ds, dc = [], []
    for _ in range(n):
        st = g.integers(0, T - block, nb)
        idx = (st[:, None] + np.arange(block)).ravel()[:T]
        x, y = a[idx], b[idx]
        ds.append(x.mean() / x.std() * np.sqrt(250) - y.mean() / y.std() * np.sqrt(250))
        dc.append(np.prod(1 + x) ** (250 / T) - np.prod(1 + y) ** (250 / T))
    return np.quantile(ds, [0.05, 0.95]), np.quantile(dc, [0.05, 0.95])


rows = []
for nm in NAMES:
    r = res[(nm, 0.0015)][0][W[0]:W[1]]; u = res[(nm, 0.0015)][1]
    r5 = res[(nm, 0.0025)][0][W[0]:W[1]]
    st = E.stats(r); su = E.stats_used(res[(nm, 0.0015)][0], u, *W)
    rc = np.array([cg(x[W[0]:W[1]]) for x in rand[nm]])
    z = (st["cagr"] - rc.mean()) / rc.std(ddof=1)
    rows.append(dict(ten=nm, lai_tong_von=st["cagr"], lai_von_dung=st["cagr"] / su["von_dung_tb"], von_dung_TB=su["von_dung_tb"],
                     lai_phi05=cg(r5), sut_max=st["mdd"], sharpe=sharpe(r), ngau_nhien_TB=rc.mean(), z=z,
                     so_lenh=res[(nm, 0.0015)][2]))
T = pd.DataFrame(rows).set_index("ten")
vc = cg(vni[W[0]:W[1]]); vs = E.stats(vni[W[0]:W[1]])
pd.set_option("display.width", 250)
F = T.copy()
for col in ["lai_tong_von", "lai_von_dung", "lai_phi05", "sut_max", "ngau_nhien_TB"]: F[col] = (F[col] * 100).round(1)
for col in ["sharpe", "z", "von_dung_TB"]: F[col] = F[col].round(2)
print(f"\nTONG HOP 2013–2026 (den 26/11), phi 0,3% ca vong | VN-Index: lai/nam {vc*100:.1f}%, sut max {vs['mdd']*100:.1f}%, Sharpe {sharpe(vni[W[0]:W[1]]):.2f}")
print(F.to_string())

print("\nSO SANH + BOOTSTRAP 90% (2.000 lan, khoi 21 phien)")
verdict = {}
for g in ["G1_chia_doi", "G2_doi_MA40"]:
    for ref in ["B_High52_MA40_tien_mat", "High52"]:
        a = res[(g, 0.0015)][0][W[0]:W[1]]; b = res[(ref, 0.0015)][0][W[0]:W[1]]
        (s_lo, s_hi), (c_lo, c_hi) = boot(a, b)
        dS = T.loc[g, "sharpe"] - T.loc[ref, "sharpe"]; dC = T.loc[g, "lai_tong_von"] - T.loc[ref, "lai_tong_von"]
        dM = T.loc[g, "sut_max"] - T.loc[ref, "sut_max"]
        t1 = (dS >= 0.10) or (dM >= 0.05); t2 = dC >= -0.02; t3 = s_lo > -0.05
        t4 = (T.loc[g, "lai_phi05"] > vc) and (T.loc[g, "z"] >= 2)
        print(f"  {g} vs {ref}: Sharpe {dS:+.2f} [90%: {s_lo:+.2f} .. {s_hi:+.2f}] | lai/nam {dC*100:+.1f} diem % [90%: {c_lo*100:+.1f} .. {c_hi*100:+.1f}] | sut max {dM*100:+.1f} diem % (duong = tot hon)"
              f" | T1 {t1} T2 {t2} T3 {t3} T4 {t4}")
        if ref == "B_High52_MA40_tien_mat": verdict[g] = all([t1, t2, t3, t4])
print("\nKET LUAN THEO LUAT (so voi ban dang dung B):", {k: ("DANG THEM" if v else "KHONG") for k, v in verdict.items()})

Y = pd.DataFrame({nm: E.yearly(res[(nm, 0.0015)][0]) for nm in NAMES})
Y["VNINDEX"] = E.yearly(vni)
Y["ty_le_thang_tren_MA40"] = pd.Series({y: np.mean([v for t, v in up.items() if days[t].year == y]) for y in range(2013, 2027)})
VD = pd.DataFrame({nm: res[(nm, 0.0015)][1].groupby(res[(nm, 0.0015)][1].index.year).mean() for nm in NAMES})
print("\nVON DUNG TB THEO NAM (%)"); print((VD.loc[2013:2026] * 100).round(0).to_string())
print("\nTHEO NAM (%), phi 0,3% ca vong (tren tong von)")
print((Y.loc[2013:2026] * 100).round(1).to_string())
print("\nTHEO GIAI DOAN (lai/nam %, sut max %)")
for a, b in [("2013", "2016"), ("2017", "2021"), ("2022", "2026")]:
    print(f"  {a}-{b}: " + " | ".join(f"{nm} {cg(res[(nm,0.0015)][0][a:b])*100:5.1f} (von dung {cg(res[(nm,0.0015)][0][a:b])/res[(nm,0.0015)][1][a:b].mean()*100:5.1f}) / {E.stats(res[(nm,0.0015)][0][a:b])['mdd']*100:5.1f}" for nm in NAMES)
          + f" | VNI {cg(vni[a:b])*100:5.1f} / {E.stats(vni[a:b])['mdd']*100:5.1f}")
T.to_csv(f"{OUT}/tong_hop.csv"); Y.to_csv(f"{OUT}/theo_nam.csv")
