import os
OUT0 = os.path.abspath("out"); os.makedirs(OUT0, exist_ok=True)
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
OUT = OUT0
from scipy import stats as st
E20 = C.ewm(span=20, adjust=False, ignore_na=True).mean(); E200 = C.ewm(span=200, adjust=False, ignore_na=True, min_periods=200).mean()
CROSS = (E20 > E200) & (E20.shift(1) <= E200.shift(1))
RS30r = (1 + C.ffill().pct_change(30, fill_method=None)).div(1 + vc.pct_change(30), axis=0)
def tr(M):
    A = M.values.copy(); A[:start_i] = False; last = {}; out = []; Rv = RS30r.values
    for i in range(start_i, N - 16):
        js = [j for j in np.where(A[i])[0] if not (j in last and (days[i] - last[j]).days <= 15)]
        js = sorted(js, key=lambda j: -np.nan_to_num(Rv[i, j], nan=-9))[:3]
        for j in js:
            last[j] = days[i]; e = i + 1
            if not np.isfinite(Ov[e, j]) or Ov[e, j] >= Cv[i, j] * 1.068: continue
            x = e + 15; px = Ov[x, j]
            if not np.isfinite(px):
                k = x
                while k > 0 and not np.isfinite(Cv[k, j]): k -= 1
                px, x = Cv[k, j], k
            out.append(dict(ngay=days[i], ma=syms[j], e=e, x=x, gia_vao=Ov[e, j], gia_ra=px, lai=net(Ov[e, j], px), ro=basket(i, e, x)))
    d = pd.DataFrame(out); d["hon_ro"] = d.lai - d.ro; d["nam"] = pd.to_datetime(d.ngay).dt.year; return d
vy = vc.groupby(vc.index.year).last(); vny = (vy.pct_change()*100).loc[2013:2026]
def vcg(a, b, skip=None):
    r = vc.pct_change().fillna(0)[a:b]
    if skip: r = r[r.index.year != skip]
    y = (r.index[-1]-r.index[0]).days/365.25 - (1 if skip else 0); return round(((1+r).prod()**(1/y)-1)*100, 2)
print("VNI", dict(ca_ky=vcg("2013", "2026"), bo2021=vcg("2013", "2026", 2021), h1=vcg("2013", "2019"), h2=vcg("2020", "2026")))
res, Ys = {}, {}
for nm, M in [("EMA20 cat EMA200 + RS30>1", ELIG & CROSS & (RS30r > 1)), ("Tham khao: chi EMA20 cat EMA200", ELIG & CROSS)]:
    d = tr(M); eq = account(d); X = d[d.nam != 2021]
    yy = eq.groupby(eq.index.year).last(); ya = ((yy/yy.shift(1).fillna(1)) - 1)*100
    g = d.groupby("nam").agg(so_lenh=("lai", "size"), lai_tb=("lai", "mean"), hon_ro=("hon_ro", "mean")); g[["lai_tb", "hon_ro"]] *= 100
    g["tai_khoan"] = ya; g["VNI"] = vny; Ys[nm] = g.loc[2013:2026].round(2)
    r = dict(lenh=len(d), lai_tb=round(d.lai.mean()*100, 2), hon_ro_bo2021=round(X.hon_ro.mean()*100, 2), t=round(st.ttest_1samp(X.hon_ro, 0).statistic, 2),
             hon_ro_1319=round(X[X.nam <= 2019].hon_ro.mean()*100, 2), hon_ro_2026=round(X[X.nam >= 2020].hon_ro.mean()*100, 2), co_lai=round((d.lai > 0).mean()*100, 1),
             tk_ca_ky=stats(eq)[0], tk_bo2021=stats(eq, skip=2021)[0], tk_1319=stats(eq, "2013", "2019")[0], tk_2026=stats(eq, "2020", "2026")[0], sut=stats(eq)[1])
    res[nm] = r; print(nm, r, flush=True); print(Ys[nm].to_string(), flush=True); d.to_csv(f"{OUT}/lenh_{len(res)}.csv", index=False)
pd.DataFrame(res).T.to_csv(f"{OUT}/tong.csv")
for k, v in Ys.items(): v.to_csv(f"{OUT}/nam_{list(Ys).index(k)+1}.csv")
