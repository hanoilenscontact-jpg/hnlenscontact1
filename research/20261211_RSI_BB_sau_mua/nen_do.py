exec(open("ema_cat.py").read().split("PA = [")[0])
def nen(d):
    if "n1" not in d:
        c, o, h, l, v = d.close, d.open, d.high, d.low, d.volume; rg = (h - l).replace(0, np.nan); clv = (c - l) / rg
        vr = v / v.rolling(20, min_periods=15).mean(); r = c.pct_change(); mv = r.abs().rolling(20).mean().shift(1)
        d["n1"] = (c < c.shift(1)) & (clv >= .15) & (clv <= .35) & (vr >= 1)
        d["n2"] = (c < o) & ((o - c) / rg >= .7) & (clv <= .15) & (-r >= mv) & (vr >= 1)
    return d
PA = ["n1", "n2"]; rows = []
for nm, f, cm, cb, cx, hi, W, L in [("S0+A", "lenh_S0A.csv", "ngay_mua", "ngay_ban", "gia_ban", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", None, None, "gia_ra", 2.5, .15, -.10)]:
    T = pd.read_csv(SRC + f)
    if nm == "Ban 4": T["b"] = [V[e] for e in T.e]; T["s"] = [V[x] for x in T.x]
    else: T["b"] = pd.to_datetime(T[cm]); T["s"] = pd.to_datetime(T[cb])
    new = {p: [] for p in PA}
    for _, t in T.iterrows():
        d = nen(px(t.ma)); m = (d.index >= t.b) & (d.index < t.s); pos = np.where(m)[0]
        for p in PA:
            lai = t.lai; ev = d[p].values
            for i in pos:
                if ev[i]:
                    j = i + 1
                    if j < len(d) and d.index[j] < t.s: lai = (1 + t.lai) * d.open.values[j] / t[cx] - 1
                    break
            new[p].append(lai)
    for p in PA: T[p] = new[p]
    for mau, Z0 in [("dao dong manh", T[T.DD60 >= hi]), ("tat ca", T)]:
        for p in PA:
            for g, Z in [("ca ky", Z0), ("2013-19", Z0[Z0.nam <= 2019]), ("2020-26", Z0[Z0.nam >= 2020])]:
                dlt = Z[p] - Z.lai; ch = dlt.abs() > 1e-12
                o = dict(cl=nm, mau=mau, pa=p, gd=g, n=len(Z), pct_ban_som=round(ch.mean()*100, 1), cu=round(Z.lai.mean()*100, 2), moi=round(Z[p].mean()*100, 2), t=round(st.ttest_1samp(dlt, 0).statistic, 2))
                if g == "ca ky":
                    for gg, mm in [("thua lon", Z.lai <= L), ("thang lon", Z.lai >= W), ("khac", (Z.lai > L) & (Z.lai < W))]:
                        h = mm & ch; o[gg] = f"{int(h.sum())}/{int(mm.sum())}: {Z.lai[h].mean()*100:.1f}->{Z[p][h].mean()*100:.1f}" if h.any() else f"0/{int(mm.sum())}"
                rows.append(o)
R = pd.DataFrame(rows); R.to_csv("out/nen_do.csv", index=False); pd.set_option("display.width", 300); print(R.to_string())
