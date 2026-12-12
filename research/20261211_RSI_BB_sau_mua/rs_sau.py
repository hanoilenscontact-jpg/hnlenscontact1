exec(open("ema_cat.py").read().split("PA = [")[0])
VN = pd.read_csv("/home/claude/repo/data/VNINDEX.csv", parse_dates=["date"]).drop_duplicates("date").set_index("date").sort_index().close
PA = {"R5": -.05, "R10": -.10}; rows, rowsA = [], []
for nm, f, cm, cb, cs, cx, hi, W, L in [("S0+A", "lenh_S0A.csv", "ngay_mua", "ngay_ban", "gia_mua", "gia_ban", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", None, None, "gia_vao", "gia_ra", 2.5, .15, -.10)]:
    T = pd.read_csv(SRC + f)
    if nm == "Ban 4": T["b"] = [V[e] for e in T.e]; T["s"] = [V[x] for x in T.x]
    else: T["b"] = pd.to_datetime(T[cm]); T["s"] = pd.to_datetime(T[cb])
    new = {p: [] for p in PA}; vni_hold = []
    for _, t in T.iterrows():
        d = px(t.ma); h = d.loc[(d.index >= t.b) & (d.index < t.s)]
        v0 = VN.loc[:t.b - pd.Timedelta(days=1)].iloc[-1]; vs = VN.loc[:t.s - pd.Timedelta(days=1)].iloc[-1]
        vni_hold.append(vs / v0 - 1)
        rs = (h.close / t[cs] - 1) - (VN.reindex(h.index).ffill() / v0 - 1)
        for p, th in PA.items():
            lai = t.lai; hit = np.where(rs.values <= th)[0]
            if len(hit):
                i = d.index.get_loc(h.index[hit[0]]) + 1
                if i < len(d) and d.index[i] < t.s: lai = (1 + t.lai) * d.open.values[i] / t[cx] - 1
            new[p].append(lai)
    T["vni"] = vni_hold
    for p in PA: T[p] = new[p]
    for mau, Z0 in [("dao dong manh", T[T.DD60 >= hi]), ("tat ca", T)]:
        for gg, mm in [("thang lon", Z0.lai >= W), ("thua lon", Z0.lai <= L), ("khac", (Z0.lai > L) & (Z0.lai < W)), ("tat ca", Z0.lai > -9)]:
            Z = Z0[mm]
            for g, ZZ in [("ca ky", Z), ("2013-19", Z[Z.nam <= 2019]), ("2020-26", Z[Z.nam >= 2020])]:
                rowsA.append(dict(cl=nm, mau=mau, nhom=gg, gd=g, n=len(ZZ), lai_ma=round(ZZ.lai.mean()*100, 2), lai_VNI=round(ZZ.vni.mean()*100, 2),
                                  chenh=round((ZZ.lai - ZZ.vni).mean()*100, 2), pct_VNI_giam=round((ZZ.vni < 0).mean()*100, 1)))
        for p in PA:
            for g, Z in [("ca ky", Z0), ("2013-19", Z0[Z0.nam <= 2019]), ("2020-26", Z0[Z0.nam >= 2020])]:
                dlt = Z[p] - Z.lai; ch = dlt.abs() > 1e-12
                o = dict(cl=nm, mau=mau, pa=p, gd=g, n=len(Z), pct_ban_som=round(ch.mean()*100, 1), cu=round(Z.lai.mean()*100, 2), moi=round(Z[p].mean()*100, 2), t=round(st.ttest_1samp(dlt, 0).statistic, 2))
                if g == "ca ky":
                    for gg, mm in [("thua lon", Z.lai <= L), ("thang lon", Z.lai >= W), ("khac", (Z.lai > L) & (Z.lai < W))]:
                        h = mm & ch; o[gg] = f"{int(h.sum())}/{int(mm.sum())}: {Z.lai[h].mean()*100:.1f}->{Z[p][h].mean()*100:.1f}" if h.any() else f"0/{int(mm.sum())}"
                rows.append(o)
pd.set_option("display.width", 300)
A = pd.DataFrame(rowsA); A.to_csv("out/rs_sau_A.csv", index=False); print(A[A.gd == "ca ky"].to_string())
print(A[(A.mau == "dao dong manh") & (A.gd != "ca ky")].to_string())
R = pd.DataFrame(rows); R.to_csv("out/rs_sau_B.csv", index=False); print(R.to_string())
