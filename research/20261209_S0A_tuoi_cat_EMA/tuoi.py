import os, io, contextlib
OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)
L = "/home/claude/repo/research/20261209_goc_thang_thua/out/s0a_lenh.csv"
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
T = pd.read_csv(L, parse_dates=["ngay_mua", "ngay_ban"]); P = Cl.ffill()
dl = list(days); pos = {d: i for i, d in enumerate(dl)}
def age(a, b):
    ea = P.ewm(span=a, adjust=False, ignore_na=True).mean(); eb = P.ewm(span=b, adjust=False, ignore_na=True).mean()
    above = (ea > eb) & P.notna()
    # so phien lien tiep o tren
    grp = (~above).cumsum(); run_ = above.astype(int).groupby(grp).cumsum() if False else None
    A = above.values; R = np.zeros(A.shape, int)
    for i in range(1, len(A)): R[i] = np.where(A[i], R[i-1] + 1, 0)
    return pd.DataFrame(R, index=P.index, columns=P.columns)
bins = [-1, 0, 11, 31, 61, 121, 10**6]; lab = ["0 duoi", "1: 0-10", "2: 11-30", "3: 31-60", "4: 61-120", "5: >120"]
out = []
for a, b in [(20, 50), (9, 21)]:
    R = age(a, b); col = f"EMA{a}/{b}"
    v = []
    for t in T.itertuples():
        i = pos.get(t.ngay_mua)
        v.append(R.at[dl[i-1], t.ma] - 1 if i and t.ma in R.columns else np.nan)
    T[col] = v   # -1 = dang duoi; 0 = cat dung phien truoc ngay mua
    T[col+"_nhom"] = pd.cut(T[col], [-2, -0.5, 10.5, 30.5, 60.5, 120.5, 1e9], labels=lab)
T["nam"] = T.ngay_mua.dt.year; T["gd"] = np.where(T.nam <= 2019, "2013-19", "2020-26"); T.to_csv(f"{OUT}/lenh_tuoi.csv", index=False)
X = T[T.nam != 2021]
def tb(g): return pd.Series(dict(so_lenh=len(g), lai_tb=round(g.lai.mean()*100, 2), trung_vi=round(g.lai.median()*100, 2), co_lai=round((g.lai > 0).mean()*100, 1)))
from scipy import stats as st
for a, b in [(20, 50), (9, 21)]:
    col = f"EMA{a}/{b}_nhom"
    print(f"\n=== EMA{a}/{b} (bo 2021) ===")
    for nm, D in [("ca ky", X), ("2013-19", X[X.gd == "2013-19"]), ("2020-26", X[X.gd == "2020-26"])]:
        g = D.groupby(col, observed=False).apply(tb); g["gd"] = nm; g["cap"] = f"EMA{a}/{b}"; out.append(g.reset_index())
        n1 = D[D[col] == lab[1]].lai; n5 = D[D[col] == lab[5]].lai; n45 = D[D[col].isin(lab[4:])].lai
        t15 = st.ttest_ind(n1, n5, equal_var=False).statistic; t145 = st.ttest_ind(n1, n45, equal_var=False).statistic
        print(nm); print(g.drop(columns=["gd", "cap"]).to_string()); print(f"t(nhom1 vs nhom5)={t15:.2f}  t(nhom1 vs nhom4+5)={t145:.2f}")
pd.concat(out).to_csv(f"{OUT}/bang_nhom.csv", index=False)
