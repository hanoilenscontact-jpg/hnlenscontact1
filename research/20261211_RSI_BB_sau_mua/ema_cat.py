import os, numpy as np, pandas as pd
from scipy import stats as st
SRC = "/home/claude/repo/research/20261210_dao_dong_so_dinh/out/"
P1, P2 = "/home/claude/repo/data/stocks_long/", "/home/claude/hm/data/stocks_delisted/"
cache = {}
def px(m):
    if m not in cache:
        f = P1 + m + ".csv" if os.path.exists(P1 + m + ".csv") else P2 + m + ".csv"
        d = pd.read_csv(f, parse_dates=["date"]).drop_duplicates("date").set_index("date").sort_index(); c = d.close
        dl = c.diff(); au = dl.clip(lower=0).ewm(alpha=1/14, adjust=False, min_periods=14).mean(); ad = (-dl.clip(upper=0)).ewm(alpha=1/14, adjust=False, min_periods=14).mean()
        d["rsi"] = 100 - 100/(1 + au/ad)
        for n in (5, 9, 20, 21): d[f"e{n}"] = c.ewm(span=n, adjust=False).mean()
        cache[m] = d
    return cache[m]
V = pd.read_csv("/home/claude/repo/data/VNINDEX.csv", parse_dates=["date"]).set_index("date").sort_index()["2012-01-01":"2026-11-26"].index
PA = [(5, 20, "ngay"), (5, 20, "khong hoi 3p"), (9, 21, "ngay"), (9, 21, "khong hoi 3p")]
rows = []
for nm, f, cm, cb, cx, hi, W, L in [("S0+A", "lenh_S0A.csv", "ngay_mua", "ngay_ban", "gia_ban", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", None, None, "gia_ra", 2.5, .15, -.10)]:
    T = pd.read_csv(SRC + f)
    if nm == "Ban 4": T["b"] = [V[e] for e in T.e]; T["s"] = [V[x] for x in T.x]
    else: T["b"] = pd.to_datetime(T[cm]); T["s"] = pd.to_datetime(T[cb])
    new = {p: [] for p in PA}
    for _, t in T.iterrows():
        d = px(t.ma); pos = d.index.get_indexer(d.index[(d.index >= t.b) & (d.index < t.s)])
        for p in PA:
            a, b_, mode = p; es, el = d[f"e{a}"].values, d[f"e{b_}"].values; r = d.rsi.values; lai = t.lai
            for i in pos:
                if i < 5: continue
                if es[i] < el[i] and es[i-1] >= el[i-1] and r[i] < r[i-5]:
                    j = i + 1 if mode == "ngay" else i + 4
                    if mode != "ngay" and not (i + 3 < len(d) and es[i+3] < el[i+3]): break   # da hoi -> giu nhu cu
                    if j < len(d) and d.index[j] < t.s: lai = (1 + t.lai) * d.open.values[j] / t[cx] - 1   # ban som o mo cua phien j
                    break
            new[p].append(lai)
    for p in PA: T[str(p)] = new[p]
    for mau, Z0 in [("dao dong manh", T[T.DD60 >= hi]), ("tat ca", T)]:
        for p in PA:
            for g, Z in [("ca ky", Z0), ("2013-19", Z0[Z0.nam <= 2019]), ("2020-26", Z0[Z0.nam >= 2020])]:
                dlt = Z[str(p)] - Z.lai; ch = dlt.abs() > 1e-12
                o = dict(cl=nm, mau=mau, pa=f"EMA{p[0]}/{p[1]} {p[2]}", gd=g, n=len(Z), pct_ban_som=round(ch.mean()*100, 1),
                         cu=round(Z.lai.mean()*100, 2), moi=round(Z[str(p)].mean()*100, 2), t=round(st.ttest_1samp(dlt, 0).statistic, 2))
                if g == "ca ky":
                    for gg, m in [("thua lon", Z.lai <= L), ("thang lon", Z.lai >= W), ("khac", (Z.lai > L) & (Z.lai < W))]:
                        h = m & ch; o[gg] = f"{int(h.sum())}/{int(m.sum())}: {Z.lai[h].mean()*100:.1f}->{Z[str(p)][h].mean()*100:.1f}" if h.any() else f"0/{int(m.sum())}"
                rows.append(o)
R = pd.DataFrame(rows); R.to_csv("out/ema_cat_xuong.csv", index=False); pd.set_option("display.width", 300); pd.set_option("display.max_colwidth", 40); print(R.to_string())
