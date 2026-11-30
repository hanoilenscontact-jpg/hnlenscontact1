"""Phan 1: ban do du bao (LUAT muc 2) + kiem nhin truoc."""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, pandas as pd
import market_ind as MI

OUT = os.path.join(HERE, "..", "out"); os.makedirs(OUT, exist_ok=True)
v = MI.vni_ohlc()
sd = MI.stoch_series(v)
sw = MI.vni_stoch_week_asof(v)
B = MI.breadth().reindex(v.index)
# ---- kiem nhin truoc
bad = 0
for cut in ["2015-06-30", "2019-10-31", "2024-03-29"]:
    vt = v[:cut]
    a1 = MI.stoch_series(vt); a2 = MI.vni_stoch_week_asof(vt)
    for x, y in [(a1, sd[:cut]), (a2, sw[:cut])]:
        f = x.notna() & y.notna(); bad += int((x[f] - y[f]).abs().max() > 1e-9) + int((x.notna() != y.notna()).sum() > 0)
print("loi nhin truoc VNI (ngay, tuan):", bad, "| do rong tinh tu engine dot 2 (da kiem nhin truoc o dot 2)")

S0 = pickle.load(open(os.path.join(HERE, "..", "..", "20261129_stochrsi", "out", "raw_b.pkl"), "rb"))[("M0_C0", 0.0015)]
r0, u0 = S0[0].reindex(v.index).fillna(0), S0[1].reindex(v.index).fillna(0)

px = v["close"]
D = pd.DataFrame({"VNI_ngay": sd, "VNI_tuan": sw, "B50": B["B50"], "W20": B["W20"], "O80": B["O80"]})
for h in (20, 60):
    D[f"vni_{h}"] = px.shift(-h) / px - 1
    lr = np.log1p(r0)
    cs = lr.cumsum()
    tot = np.exp(cs.shift(-h) - cs) - 1                         # lai S0 h phien toi (tong von)
    um = u0[::-1].rolling(h, min_periods=h).mean()[::-1].shift(-1)   # von dung TB h phien toi
    D[f"s0_{h}"] = (tot / um).where(um >= 0.2)
D = D["2012-01-01":]
D.to_csv(f"{OUT}/chi_bao_thi_truong_theo_ngay.csv")

ZONES = {"VNI_ngay": [0, 20, 50, 80, 101], "VNI_tuan": [0, 20, 50, 80, 101], "B50": [0, 20, 40, 60, 80, 101]}
LAB = {4: ["<20", "20–50", "50–80", ">80"], 5: ["<20", "20–40", "40–60", "60–80", ">80"]}


def boot_diff(y, mask, block=60, n=2000, seed=1):
    y = y.values; m = mask.values; T = len(y); nb = int(np.ceil(T / block)); g = np.random.default_rng(seed); out = []
    for _ in range(n):
        st = g.integers(0, T - block, nb); idx = (st[:, None] + np.arange(block)).ravel()[:T]
        yy, mm = y[idx], m[idx]
        if mm.sum() < 5: continue
        out.append(np.nanmean(yy[mm]) - np.nanmean(yy))
    return np.quantile(out, [0.05, 0.95])


rows = []
for ind, edges in ZONES.items():
    labs = LAB[len(edges) - 1]
    z = pd.cut(D[ind], edges, labels=labs, right=False)
    for tgt in ("vni_20", "vni_60", "s0_20", "s0_60"):
        h = int(tgt.split("_")[1])
        ok = D[tgt].notna() & z.notna()
        y = D.loc[ok, tgt]; zz = z[ok]
        base = y.mean()
        for lab in labs:
            m = zz == lab
            if m.sum() < 20: rows.append(dict(chi_bao=ind, du_bao=tgt, vung=lab, so_ngay=int(m.sum()))); continue
            lo, hi = boot_diff(y, m)
            d1 = y[m & (y.index < "2019")].mean() - y[y.index < "2019"].mean()
            d2 = y[m & (y.index >= "2019")].mean() - y[y.index >= "2019"].mean()
            info = (lo > 0 or hi < 0) and np.sign(d1) == np.sign(d2) and np.sign(d1) == np.sign(y[m].mean() - base)
            rows.append(dict(chi_bao=ind, du_bao=tgt, vung=lab, so_ngay=int(m.sum()), doan_doc_lap=round(m.sum() / h, 1),
                             ty_le_thoi_gian=m.mean(), lai_TB=y[m].mean(), TB_moi_ngay=base, chenh=y[m].mean() - base,
                             ci_lo=lo, ci_hi=hi, chenh_2012_2018=d1, chenh_2019_2026=d2, ty_le_duong=(y[m] > 0).mean(), CO_THONG_TIN=info))
T = pd.DataFrame(rows)
T.to_csv(f"{OUT}/ban_do_du_bao.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
F = T.copy()
for c in ["ty_le_thoi_gian", "lai_TB", "TB_moi_ngay", "chenh", "ci_lo", "ci_hi", "chenh_2012_2018", "chenh_2019_2026", "ty_le_duong"]:
    F[c] = (F[c] * 100).round(1)
print("BAN DO DU BAO 2012–2026 (%, lai VN-Index / lai S0 tren von dung, h phien toi)")
print(F.to_string(index=False))
print("\nSo vung CO THONG TIN:", int(T.CO_THONG_TIN.fillna(False).sum()), "/", int(T.CO_THONG_TIN.notna().sum()))

# ---- su kien rua sach / hung phan
def events(col, thr):
    s = D[col]; ev = []; last = -999
    for i, (d, x) in enumerate(s.items()):
        if x >= thr and i - last >= 20: ev.append(d); last = i
    return ev
for col, name in [("W20", "RUA SACH (>=70% co phieu Stoch<20)"), ("O80", "HUNG PHAN (>=70% co phieu Stoch>80)")]:
    ev = events(col, 70)
    E = pd.DataFrame({"ngay": [d.date() for d in ev], "VNI": [px[d] for d in ev], col: [D.at[d, col] for d in ev],
                      "vni_20": [D.at[d, "vni_20"] for d in ev], "vni_60": [D.at[d, "vni_60"] for d in ev],
                      "s0_vondung_60": [D.at[d, "s0_60"] for d in ev]})
    print(f"\n{name}: {len(E)} lan (2012–2026)")
    F2 = E.copy()
    for c in ["vni_20", "vni_60", "s0_vondung_60"]: F2[c] = (F2[c] * 100).round(1)
    F2[col] = F2[col].round(0)
    print(F2.to_string(index=False))
    for h in (20, 60):
        x = E[f"vni_{h}"].dropna()
        print(f"  VN-Index {h} phien sau: TB {x.mean()*100:.1f}% (TB moi ngay {D[f'vni_{h}'].mean()*100:.1f}%), duong {int((x>0).sum())}/{len(x)}, trung vi {x.median()*100:.1f}%")
    E.to_csv(f"{OUT}/su_kien_{col}.csv", index=False)
print("\nHien tai (26/11/2026):", D.iloc[-1][["VNI_ngay", "VNI_tuan", "B50", "W20", "O80"]].round(1).to_dict())
