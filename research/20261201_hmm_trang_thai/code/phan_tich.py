"""Phan B: kiem S0 khop handoff, walk-forward 2016-2026, tieu chi T1-T4, bootstrap."""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261128_ssrn", "code"))
import numpy as np, pandas as pd
import engine as E

res = pickle.load(open(os.path.join(HERE, "..", "out", "raw_hmm.pkl"), "rb"))
names = ["S0", "H1", "H2", "H3"]   # KL (khong loc) chi la doi chung, khong vao walk-forward
allnames = names + ["KL"]
desc = {"S0": "chuẩn (MA40)", "H1": "HMM yên thay MA40", "H2": "MA40 VÀ HMM yên", "H3": "MA40 HOẶC HMM yên", "KL": "không lọc thị trường (đối chứng)"}
r = lambda n, c=0.0015: res[(n, c)][0]
u = lambda n: res[(n, 0.0015)][1]


def m_handoff(x):   # cach do cua shrink_report.py (lai kep theo ngay lich)
    eq = (1 + x).cumprod(); yrs = (x.index[-1] - x.index[0]).days / 365.25
    return eq.iloc[-1] ** (1 / yrs) - 1, x.mean() * 250 / (x.std() * np.sqrt(250)), (eq / eq.cummax() - 1).min()


a, b, c = m_handoff(r("S0")["2016":"2026"])
print(f"KIEM S0 (2016–2026, cach do handoff): lai/nam {a*100:.1f}%  Sharpe {b:.2f}  sut max {c*100:.1f}%   [handoff: 17,0% / 1,32 / −30,1%]")

sh = lambda x: x.mean() / x.std() * np.sqrt(250)
cg = lambda x: E.stats(x)["cagr"]
pick, parts, parts5, partsu = {}, [], [], []
for y in range(2016, 2027):
    scs = {n: (lambda x: x.mean() / x.std())(r(n)[str(y - 3):str(y - 1)]) for n in names}
    bst = max(scs, key=scs.get); pick[y] = bst
    parts.append(r(bst)[str(y)]); parts5.append(r(bst, 0.0025)[str(y)]); partsu.append(u(bst)[str(y)])
wf, wf5, wfu = pd.concat(parts), pd.concat(parts5), pd.concat(partsu)
s0 = r("S0")["2016":"2026"]; s0u = u("S0")["2016":"2026"]


def boot(a, b, n=2000, block=21, seed=1):
    a, b = a.values, b.values; T = len(a); nb = int(np.ceil(T / block)); g = np.random.default_rng(seed); ds, dc = [], []
    for _ in range(n):
        st = g.integers(0, T - block, nb); idx = (st[:, None] + np.arange(block)).ravel()[:T]
        x, y = a[idx], b[idx]
        ds.append(sh(pd.Series(x)) - sh(pd.Series(y))); dc.append(np.prod(1 + x) ** (250 / T) - np.prod(1 + y) ** (250 / T))
    return np.quantile(ds, [0.05, 0.95]), np.quantile(dc, [0.05, 0.95])


print("\nTUNG TO HOP CO DINH (2016–2026, phi 0,3% ca vong; chon to hop tot nhat o day la TRONG MAU, chi mo ta)")
rows = []
for n in allnames:
    x = r(n)["2016":"2026"]; uu = u(n)["2016":"2026"]; st = E.stats(x)
    (lo, hi), _ = boot(x, s0, n=500)
    rows.append(dict(to_hop=n, mo_ta=desc[n], lai_tong_von=st["cagr"], von_dung=uu.mean(),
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
print(f"  S0 : lai/nam {st0['cagr']*100:.1f}% | von dung {s0u.mean()*100:.0f}% -> {st0['cagr']/s0u.mean()*100:.1f}% | phi 0,5% {cg(r('S0',0.0025)['2016':'2026'])*100:.1f}% | sut {st0['mdd']*100:.1f}% | Sharpe {sh(s0):.2f}")
print(f"  chenh Sharpe {dS:+.2f} [90%: {s_lo:+.2f}..{s_hi:+.2f}] | chenh lai {dC*100:+.1f} diem % [90%: {c_lo*100:+.1f}..{c_hi*100:+.1f}] | sut max {dM*100:+.1f} diem % (duong = tot hon) | hon S0 {beat}/11 nam, bang {int((yr == y0).sum())}")
print(f"  T1 {t1} T2 {t2} T3 {t3} T4 {t4} => {'DANG THEM VAO CHUAN' if all([t1,t2,t3,t4]) else 'KHONG THEM'}")
print("  chon:", pick)
Y = pd.DataFrame({"WF": yr, "S0_chuan": y0, **{n: E.yearly(r(n)) for n in allnames if n != "S0"}}).loc[2016:2026]
Y["von_dung_S0"] = u("S0").groupby(u("S0").index.year).mean()
print("\nTHEO NAM (%), phi 0,3% ca vong"); print((Y * 100).round(1).to_string())
T.to_csv(os.path.join(HERE, "..", "out", "A_tong_hop.csv"), index=False); Y.to_csv(os.path.join(HERE, "..", "out", "A_theo_nam.csv"))

vni = pd.read_csv("/home/claude/repo/data/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"]
vy = vni.groupby(vni.index.year).last().pct_change()
print("\nVN-Index mua giu theo nam (%):", (vy.loc[2016:2026] * 100).round(1).to_dict())
vr = vni.pct_change()["2016":"2026"]; print(f"VN-Index 2016–2026: lai/nam {E.stats(vr)['cagr']*100:.1f}%  sut max {E.stats(vr)['mdd']*100:.1f}%  Sharpe {sh(vr):.2f}")

# PHAN B: cat S0 theo trang thai HMM cua ngay hom truoc (mo ta)
Hm = pd.read_csv(os.path.join(HERE, "..", "out", "hmm_loc_theo_ngay.csv"), parse_dates=[0], index_col=0)["p_cang"]
x0, u0 = r("S0")["2016":"2026"], u("S0")["2016":"2026"]
st_prev = (Hm.reindex(x0.index).ffill().shift(1) >= 0.5).map({True: "cang", False: "yen"})
def blk(mask):
    xx, uu = x0[mask], u0[mask]
    return dict(ngay=int(mask.sum()), pct_tg=mask.mean(), lai_nam_tong=xx.mean() * 250, von_dung=uu.mean(),
                lai_nam_von_dung=xx.mean() * 250 / uu.mean() if uu.mean() > 0 else np.nan, sharpe=sh(xx) if xx.std() > 0 else np.nan)
rows = []
for per, a_, b_ in [("2016–2026", "2016", "2026"), ("2016–2020", "2016", "2020"), ("2021–2026", "2021", "2026")]:
    m_per = (x0.index >= a_) & (x0.index <= b_ + "-12-31")
    for stt in ["yen", "cang"]:
        mk = pd.Series(m_per, index=x0.index) & (st_prev == stt)
        rows.append(dict(giai_doan=per, trang_thai=stt, **blk(mk)))
B = pd.DataFrame(rows)
print("\nPHAN B — S0 theo trang thai HMM hom truoc (lai/nam = TB ngay x 250, so hoc; mo ta)")
Bf = B.copy()
for c_ in ["pct_tg", "lai_nam_tong", "von_dung", "lai_nam_von_dung"]: Bf[c_] = (Bf[c_] * 100).round(1)
Bf["sharpe"] = Bf["sharpe"].round(2); print(Bf.to_string(index=False))
yy = []
for y in range(2016, 2027):
    for stt in ["yen", "cang"]:
        mk = (x0.index.year == y) & (st_prev == stt).values
        yy.append(dict(nam=y, trang_thai=stt, ngay=int(mk.sum()), lai_ngay_TB_bp=x0[mk].mean() * 1e4 if mk.sum() else np.nan,
                       von_dung=u0[mk].mean() if mk.sum() else np.nan))
YY = pd.DataFrame(yy).pivot(index="nam", columns="trang_thai")
print("\nTheo nam: so ngay, lai TB/ngay (phan van, tong von), von dung"); print(YY.round(2).to_string())
B.to_csv(os.path.join(HERE, "..", "out", "B_theo_trang_thai.csv"), index=False); YY.to_csv(os.path.join(HERE, "..", "out", "B_theo_nam.csv"))
