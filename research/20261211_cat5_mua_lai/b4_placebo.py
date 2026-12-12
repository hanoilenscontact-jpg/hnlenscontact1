exec(open("/home/claude/repo/research/20261211_cat5_mua_lai/b4_cat.py").read().split("RES, YY = {}, {}")[0])
OUT3 = "/home/claude/repo/research/20261211_cat5_mua_lai/out"
P = plan(.05, .02, d0.hv.values); g = P.groupby("goc")
pat = []   # (so phien tu e den luc ban dau tien, so phien o ngoai hoac None)
for gi, S in g:
    r = d0.loc[gi]; S = S.sort_values("e")
    if len(S) == 1 and S.x.iloc[0] == r.x: continue
    x1 = S.x.iloc[0] - r.e; out_ = (S.e.iloc[1] - S.x.iloc[0]) if len(S) > 1 else None; pat.append((x1, out_))
print("so lenh bi cat:", len(pat), "| co mua lai:", sum(p[1] is not None for p in pat), flush=True)
hv_idx = np.where(d0.hv.values)[0]; base = plan(.05, .02, np.zeros(len(d0), bool)); pl = []
def apply(r, j, x1, out_):
    m = r.e + x1
    while m < r.x and not np.isfinite(Ov[m, j]): m += 1
    if m >= r.x: return [(r.e, r.x, r.gia_vao, r.gia_ra)]
    S = [(r.e, m, r.gia_vao, Ov[m, j])]
    if out_ is not None:
        m2 = m + out_
        while m2 < r.x and not (np.isfinite(Ov[m2, j]) and Ov[m2, j] < Cv[m2-1, j]*1.068): m2 += 1
        if m2 < r.x: S.append((m2, r.x, Ov[m2, j], r.gia_ra))
    return S
for sd in range(50):
    rng = np.random.default_rng(sd); pick = rng.choice(hv_idx, size=len(pat), replace=False); rows = []
    asg = {int(ii): pat[k] for k, ii in enumerate(pick)}
    for r in d0.itertuples():
        j = syms.get_loc(r.ma); S = apply(r, j, *asg[r.Index]) if r.Index in asg else [(r.e, r.x, r.gia_vao, r.gia_ra)]
        for e, x, a, b in S: rows.append(dict(ngay=r.ngay, ma=r.ma, e=e, x=x, gia_vao=a, gia_ra=b, w=1.0, ka=-1, pa=np.nan))
    pl.append(summ(accx(pd.DataFrame(rows)))[1]["bo2021"])
pl = np.array(pl); np.savetxt(OUT3 + "/b4_placebo.csv", pl, fmt="%.3f")
print("placebo bo2021 TV", round(float(np.median(pl)), 2), "| ban chinh 9.31 hon", int((pl < 9.31).sum()), "/50", flush=True)
