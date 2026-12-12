exec(open("/home/claude/repo/research/20261211_RSI_BB_sau_mua/ema_cat.py").read().split("PA = [")[0])
rows = []
for nm, f, cm, cb, cs, cx, hi, W, L, cost in [("S0+A", "lenh_S0A.csv", "ngay_mua", "ngay_ban", "gia_mua", "gia_ban", 3.0, .30, -.15, .002), ("Ban 4", "lenh_Ban4.csv", None, None, "gia_vao", "gia_ra", 2.5, .15, -.10, .0015)]:
    T = pd.read_csv(SRC + f)
    if nm == "Ban 4": T["b"] = [V[e] for e in T.e]; T["s"] = [V[x] for x in T.x]
    else: T["b"] = pd.to_datetime(T[cm]); T["s"] = pd.to_datetime(T[cb])
    T = T[T.DD60 >= hi].copy(); new, ncut, nreb = [], [], []
    for _, t in T.iterrows():
        d = px(t.ma); h = d[(d.index >= t.b) & (d.index < t.s)]; c, o = h.close.values, h.open.values
        ent, val, inpos, k, cuts, rebs, last = t[cs], 1.0, True, 2, 0, 0, t[cs]
        while k < len(h) - 1:
            if inpos and c[k] <= ent*.95: val *= o[k+1]*(1-cost)/(last*(1+cost)); inpos = False; cuts += 1; k += 1; continue
            if not inpos and c[k] >= ent*1.02: last = o[k+1]; inpos = True; rebs += 1; k += 1; continue
            k += 1
        if inpos: val *= t[cx]*(1-cost)/(last*(1+cost)) if cuts else (1 + t.lai)
        new.append(val - 1); ncut.append(cuts > 0); nreb.append(rebs)
    T["moi"], T["cat"], T["mua_lai"] = new, ncut, nreb
    for g, m in [("thang lon", T.lai >= W), ("thang khac", (T.lai > 0) & (T.lai < W)), ("thua khac", (T.lai <= 0) & (T.lai > L)), ("thua lon", T.lai <= L), ("TAT CA", T.lai > -9)]:
        z = T[m]; zc = z[z.cat]
        rows.append(dict(cl=nm, nhom=g, n=len(z), n_bi_cat=len(zc), n_mua_lai=int((zc.mua_lai > 0).sum()), lai_cu_lenh_bi_cat=round(zc.lai.mean()*100, 1) if len(zc) else None,
                         lai_moi_lenh_bi_cat=round(zc.moi.mean()*100, 1) if len(zc) else None, dong_gop_thay_doi=round((z.moi - z.lai).sum()*100, 0)))
pd.set_option("display.width", 250); D = pd.DataFrame(rows); print(D.to_string()); D.to_csv("out/tach_nhom.csv", index=False)
