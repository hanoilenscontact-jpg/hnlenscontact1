"""Kiem tra sau 6 chien luoc dat (khong phai phep thu moi, khong chon tham so):
giai doan con, giai doan co du ma huy niem yet (2020-2026), thanh khoan ma duoc chon, suc chua von, trung voi High52."""
import pickle, numpy as np, pandas as pd
from scipy.stats import norm, spearmanr
import common2 as C, signals2 as G2, engine as E

D = pickle.load(open("../out/raw2.pkl", "rb")); R = D["res"]; days = D["days"]
T = pd.read_csv("../out/dot2_tong_hop.csv")
WIN = T[T.DAT].ma.tolist()
print("6 chien luoc dat:", WIN)
vni = pd.read_csv(f"{C.DATA}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:"2026-11-26"].pct_change().fillna(0)
cg = lambda r: E.stats(r)["cagr"]

print("\n(a) THEO GIAI DOAN — lai/nam phi 0,3% ca vong | TB ngau nhien cung vong quay | VN-Index | z")
for n in WIN:
    rnd = pd.DataFrame(R[n]["rand"].T, index=days)
    line = f"  {n:22s}"
    for a, b in [("2012", "2016"), ("2017", "2021"), ("2022", "2026"), ("2020", "2026"), ("2023", "2026")]:
        r = R[n][0.0015][a:b]
        if r.abs().sum() == 0: line += f" | {a}-{b}: -"; continue
        rc = np.array([cg(rnd[k][a:b]) for k in rnd.columns])
        z = (cg(r) - rc.mean()) / rc.std(ddof=1)
        line += f" | {a}-{b}: {cg(r)*100:5.1f} / {rc.mean()*100:5.1f} / {cg(vni[a:b])*100:5.1f} z={z:4.1f}"
    print(line)

M, c = C.market()
plans = {n: C.plan_rank2(M, G2.SIGNALS[n](c), c.ME) for n in WIN}
liq = M.liq20
print("\n(b) THANH KHOAN MA DUOC CHON (GTGD TB 20 phien tai ngay ra tin hieu, ty dong), 2012-2026")
eligmed = []
for e in sorted(plans[WIN[0]]):
    t = e - 1
    if M.days[t].year >= 2012: eligmed.append(np.nanmedian(liq[t][M.elig[t]]))
print(f"  ca ro (trung vi cac thang cua trung vi ro): {np.median(eligmed)/1e9:.1f}")
for n in WIN:
    meds, small, cap5, cap20 = [], [], [], []
    for e, tg in plans[n].items():
        t = e - 1
        if M.days[t].year < 2012 or tg.sum() == 0: continue
        L = liq[t][tg]
        meds.append(np.median(L)); small.append(np.mean(L < 3e9))
        cap5.append(np.mean(5e9 / 20 > 0.10 * L)); cap20.append(np.mean(20e9 / 20 > 0.10 * L))
    print(f"  {n:22s} trung vi {np.median(meds)/1e9:6.1f} | ma < 3 ty: {np.mean(small)*100:4.0f}% | von 5 ty: {np.mean(cap5)*100:4.0f}% lenh vuot 10% GTGD | von 20 ty: {np.mean(cap20)*100:4.0f}%")

print("\n(c) TRUNG VOI HIGH52 (ty le ma giong nhau moi thang, TB 2012-2026) va tuong quan hang voi quy mo thanh khoan")
p52 = C.plan_rank2(M, G2.SIGNALS["High52"](c), c.ME)
lv = np.log(liq)
for n in WIN:
    ov = [ (plans[n][e] & p52[e]).sum() / max(plans[n][e].sum(), 1) for e in plans[n] if M.days[e].year >= 2012 and plans[n][e].sum() > 0]
    sc = G2.SIGNALS[n](c)
    rho = []
    for t in c.ME[40:]:
        e_ = M.elig[t] & np.isfinite(sc[t]) & np.isfinite(lv[t])
        if e_.sum() > 30: rho.append(spearmanr(sc[t, e_], lv[t, e_])[0])
    print(f"  {n:22s} trung High52 {np.mean(ov)*100:4.0f}% | tuong quan hang diem vs log GTGD: {np.nanmean(rho):+.2f}")
