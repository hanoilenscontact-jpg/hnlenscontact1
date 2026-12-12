exec(open("ema_cat.py").read().split("PA = [")[0])
XS = [.05, .07, .10, .12, .15, .20]
def sl(t, d, h, X, cx, cs):
    stop = t[cs] * (1 - X)
    for k, (dt, r) in enumerate(h.iterrows()):
        if k < 2: continue
        if r.low <= stop: return (1 + t.lai) * min(r.open, stop) / t[cx] - 1
    return t.lai
OUTS = {}
for nm, f, cm, cb, cs, cx, hi, W, L in [("S0+A", "lenh_S0A.csv", "ngay_mua", "ngay_ban", "gia_mua", "gia_ban", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", None, None, "gia_vao", "gia_ra", 2.5, .15, -.10)]:
    T = pd.read_csv(SRC + f)
    if nm == "Ban 4": T["b"] = [V[e] for e in T.e]; T["s"] = [V[x] for x in T.x]
    else: T["b"] = pd.to_datetime(T[cm]); T["s"] = pd.to_datetime(T[cb])
    mae, mfe, hits, sls = [], [], {X: [] for X in XS}, {}
    H = []
    for _, t in T.iterrows():
        d = px(t.ma); h = d.loc[(d.index >= t.b) & (d.index < t.s)]; H.append(h)
        mae.append(h.low.min() / t[cs] - 1); mfe.append(h.high.max() / t[cs] - 1)
        for X in XS:  # lai phan con lai neu ban dung muc -X (tu b+2, theo T+2)
            con = np.nan; stop = t[cs] * (1 - X)
            for k, (dt, r) in enumerate(h.iterrows()):
                if k < 2: continue
                if r.low <= stop: con = t[cx] / min(r.open, stop) - 1; break
            hits[X].append(con)
    T["MAE"], T["MFE"] = mae, mfe
    for X in XS: T[f"con{int(X*100)}"] = hits[X]
    T["W"], T["L"], T["hi"] = W, L, hi; T["H"] = H; T["cs"], T["cx"] = cs, cx
    OUTS[nm] = T
rA, rB, rC = [], [], []
for nm, T in OUTS.items():
    W, L, hi = T.W.iloc[0], T.L.iloc[0], T.hi.iloc[0]
    for mau, Z0 in [("dao dong manh", T[T.DD60 >= hi]), ("tat ca", T)]:
        for gg, mm in [("thang", Z0.lai > 0), ("thua", Z0.lai <= 0), ("thang lon", Z0.lai >= W), ("thua lon", Z0.lai <= L)]:
            Z = Z0[mm]; q = lambda s, p: round(s.quantile(p)*100, 1)
            rA.append(dict(cl=nm, mau=mau, nhom=gg, n=len(Z), MAE_tv=q(Z.MAE, .5), MAE_p10=q(Z.MAE, .1), MAE_p25=q(Z.MAE, .25), MFE_tv=q(Z.MFE, .5), MFE_p75=q(Z.MFE, .75)))
        for X in XS:
            for g, Z in [("ca ky", Z0), ("2013-19", Z0[Z0.nam <= 2019]), ("2020-26", Z0[Z0.nam >= 2020])]:
                c = Z[f"con{int(X*100)}"]; m = c.notna()
                rB.append(dict(cl=nm, mau=mau, X=f"-{int(X*100)}%", gd=g, n_cham=int(m.sum()), pct_cham=round(m.mean()*100, 1),
                    pct_ket_thuc_lai=round((Z.lai[m] > 0).mean()*100, 1), lai_cuoi_TB=round(Z.lai[m].mean()*100, 2),
                    con_lai_TB=round(c[m].mean()*100, 2), con_TV=round(c[m].median()*100, 2), t_con=round(st.ttest_1samp(c[m], 0).statistic, 2) if m.sum() > 2 else np.nan))
        Xin = -Z0[(Z0.nam <= 2019) & (Z0.lai > 0)].MAE.quantile(.10)
        for lab, X in [("ngoai mau (chon tu 2013-19)", Xin), ("co dinh 7%", .07), ("co dinh 10%", .10), ("co dinh 15%", .15)]:
            new = np.array([sl(t, None, t.H, X, t.cx, t.cs) for _, t in Z0.iterrows()]); Z0 = Z0.assign(new=new)
            for g, Z in [("ca ky", Z0), ("2013-19", Z0[Z0.nam <= 2019]), ("2020-26", Z0[Z0.nam >= 2020])]:
                dl = Z.new - Z.lai; ch = dl.abs() > 1e-12
                o = dict(cl=nm, mau=mau, sl=lab, X=round(X*100, 1), gd=g, n=len(Z), pct_cat=round(ch.mean()*100, 1), cu=round(Z.lai.mean()*100, 2), moi=round(Z.new.mean()*100, 2),
                         t=round(st.ttest_1samp(dl, 0).statistic, 2), sut_lenh_cu=round(Z.lai.min()*100, 1), sut_lenh_moi=round(Z.new.min()*100, 1))
                for gg, mm in [("thua lon", Z.lai <= L), ("thang lon", Z.lai >= W), ("khac", (Z.lai > L) & (Z.lai < W))]:
                    h = mm & ch; o[gg] = f"{int(h.sum())}/{int(mm.sum())}: {Z.lai[h].mean()*100:.1f}->{Z.new[h].mean()*100:.1f}" if h.any() else f"0/{int(mm.sum())}"
                rC.append(o)
pd.set_option("display.width", 320); pd.set_option("display.max_columns", 30)
for n, R in [("A", rA), ("B", rB), ("C", rC)]:
    R = pd.DataFrame(R); R.to_csv(f"out/mae_{n}.csv", index=False); print(R.to_string())
