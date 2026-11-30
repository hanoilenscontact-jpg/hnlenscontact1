"""Phan B: kiem S0 khop handoff, walk-forward 2016-2026, tieu chi T1-T4, bootstrap."""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261128_ssrn", "code"))
import numpy as np, pandas as pd
import engine as E

res = pickle.load(open(os.path.join(HERE, "..", "out", "raw_b.pkl"), "rb"))
names = sorted({k[0] for k in res})
desc = {"M0": "không lọc mua", "M1": "mua khi %K > 50", "M2": "mua khi %K vừa cắt lên 50",
        "C0": "không cắt lỗ MA", "C1": "cắt lỗ dưới MA20", "C2": "cắt lỗ dưới MA50"}
r = lambda n, c=0.0015: res[(n, c)][0]
u = lambda n: res[(n, 0.0015)][1]


def m_handoff(x):   # cach do cua shrink_report.py (lai kep theo ngay lich)
    eq = (1 + x).cumprod(); yrs = (x.index[-1] - x.index[0]).days / 365.25
    return eq.iloc[-1] ** (1 / yrs) - 1, x.mean() * 250 / (x.std() * np.sqrt(250)), (eq / eq.cummax() - 1).min()


a, b, c = m_handoff(r("M0_C0")["2016":"2026"])
print(f"KIEM S0 (2016–2026, cach do handoff): lai/nam {a*100:.1f}%  Sharpe {b:.2f}  sut max {c*100:.1f}%   [handoff: 17,0% / 1,32 / −30,1%]")

sh = lambda x: x.mean() / x.std() * np.sqrt(250)
cg = lambda x: E.stats(x)["cagr"]
pick, parts, parts5, partsu = {}, [], [], []
for y in range(2016, 2027):
    scs = {n: (lambda x: x.mean() / x.std())(r(n)[str(y - 3):str(y - 1)]) for n in names}
    bst = max(scs, key=scs.get); pick[y] = bst
    parts.append(r(bst)[str(y)]); parts5.append(r(bst, 0.0025)[str(y)]); partsu.append(u(bst)[str(y)])
wf, wf5, wfu = pd.concat(parts), pd.concat(parts5), pd.concat(partsu)
s0 = r("M0_C0")["2016":"2026"]; s0u = u("M0_C0")["2016":"2026"]


def boot(a, b, n=2000, block=21, seed=1):
    a, b = a.values, b.values; T = len(a); nb = int(np.ceil(T / block)); g = np.random.default_rng(seed); ds, dc = [], []
    for _ in range(n):
        st = g.integers(0, T - block, nb); idx = (st[:, None] + np.arange(block)).ravel()[:T]
        x, y = a[idx], b[idx]
        ds.append(sh(pd.Series(x)) - sh(pd.Series(y))); dc.append(np.prod(1 + x) ** (250 / T) - np.prod(1 + y) ** (250 / T))
    return np.quantile(ds, [0.05, 0.95]), np.quantile(dc, [0.05, 0.95])


print("\nTUNG TO HOP CO DINH (2016–2026, phi 0,3% ca vong; chon to hop tot nhat o day la TRONG MAU, chi mo ta)")
rows = []
for n in names:
    x = r(n)["2016":"2026"]; uu = u(n)["2016":"2026"]; st = E.stats(x)
    (lo, hi), _ = boot(x, s0, n=500)
    rows.append(dict(to_hop=n, mo_ta=desc[n[:2]] + " + " + desc[n[3:]], lai_tong_von=st["cagr"], von_dung=uu.mean(),
                     lai_von_dung=st["cagr"] / uu.mean(), lai_phi05=cg(r(n, 0.0025)["2016":"2026"]), sut_max=st["mdd"], sharpe=sh(x),
                     chenh_sharpe_vs_S0=sh(x) - sh(s0), ci90=f"{lo:+.2f}..{hi:+.2f}", so_lenh=res[(n, 0.0015)][2]))
T = pd.DataFrame(rows)
F = T.copy()
for col in ["lai_tong_von", "von_dung", "lai_von_dung", "lai_phi05", "sut_max"]: F[col] = (F[col] * 100).round(1)
for col in ["sharpe", "chenh_sharpe_vs_S0"]: F[col] = F[col].round(2)
pd.set_option("display.width", 250); print(F.to_string(index=False))

st, st0 = E.stats(wf), E.stats(s0)
(s_lo, s_hi), (c_lo, c_hi) = boot(wf, s0)
yr, y0 = E.yearly(wf), E.yearly(s0)
beat = int((yr > y0).sum())
dS = sh(wf) - sh(s0); dC = st["cagr"] - st0["cagr"]; dM = st["mdd"] - st0["mdd"]
t1 = dS >= 0.10 or dM >= 0.05; t2 = dC >= -0.02; t3 = s_lo > -0.05; t4 = beat >= 6
print("\nWALK-FORWARD (2016–2026, phi 0,3% ca vong) vs S0")
print(f"  WF : lai/nam {st['cagr']*100:.1f}% | von dung {wfu.mean()*100:.0f}% -> {st['cagr']/wfu.mean()*100:.1f}% | phi 0,5% {cg(wf5)*100:.1f}% | sut {st['mdd']*100:.1f}% | Sharpe {sh(wf):.2f}")
print(f"  S0 : lai/nam {st0['cagr']*100:.1f}% | von dung {s0u.mean()*100:.0f}% -> {st0['cagr']/s0u.mean()*100:.1f}% | phi 0,5% {cg(r('M0_C0',0.0025)['2016':'2026'])*100:.1f}% | sut {st0['mdd']*100:.1f}% | Sharpe {sh(s0):.2f}")
print(f"  chenh Sharpe {dS:+.2f} [90%: {s_lo:+.2f}..{s_hi:+.2f}] | chenh lai {dC*100:+.1f} diem % [90%: {c_lo*100:+.1f}..{c_hi*100:+.1f}] | sut max {dM*100:+.1f} diem % (duong = tot hon) | hon S0 {beat}/11 nam")
print(f"  T1 {t1} T2 {t2} T3 {t3} T4 {t4} => {'DANG THEM VAO CHUAN' if all([t1,t2,t3,t4]) else 'KHONG THEM'}")
print("  chon:", pick)
Y = pd.DataFrame({"WF": yr, "S0_chuan": y0, **{n: E.yearly(r(n)) for n in names if n != "M0_C0"}}).loc[2016:2026]
Y["von_dung_S0"] = u("M0_C0").groupby(u("M0_C0").index.year).mean()
print("\nTHEO NAM (%), phi 0,3% ca vong"); print((Y * 100).round(1).to_string())
T.to_csv(os.path.join(HERE, "..", "out", "phan_b_tong_hop.csv"), index=False); Y.to_csv(os.path.join(HERE, "..", "out", "phan_b_theo_nam.csv"))
