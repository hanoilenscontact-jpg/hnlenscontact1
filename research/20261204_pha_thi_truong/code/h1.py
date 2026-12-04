"""Huong 1: giu lau / mua them (LUAT_CHOT_TRUOC_huong1_giu_lau_mua_them.md)."""
from h_common import *
d0 = trades(t1.pick(B4))
# kiem: account cua minh khop account goc
y_goc, _ = g["account"](d0)
y0, dd0, _ = account(d0)
print("lenh Ban 4:", len(d0), "| lech account so voi goc (max, diem %):", round(float((y_goc.reindex(YRS)*100 - y0).abs().max()), 6))
print("Ban 4 lai/nam (CAGR 2013-2026):", round(((1+y0/100).prod()**(1/13.9)-1)*100, 2))

MA20 = pd.DataFrame(Ca).rolling(20).mean().values

def extend(d, thr):
    d = d.copy(); d["ri0"] = d.ri; d["r0"] = d.r; d["giu_lau"] = False; d["chua_dong"] = False
    for k, x in enumerate(d.itertuples()):
        j, ri0, gv, vi = int(x.j), int(x.ri), x.gv, int(x.vi)
        if not (Ca[ri0, j]/gv-1 >= thr and Ca[ri0, j] >= MA20[ri0, j]): continue
        limit = vi+119; ri_new, px = None, None; kk = ri0+1
        while kk <= min(limit, n-1):
            if Ca[kk, j] < MA20[kk, j]:
                e = kk+1
                while e < n:
                    if np.isnan(Oa[e, j]): e += 1; continue
                    fl = Ca[e-1, j]*0.93
                    if Oa[e, j] <= fl*1.002 and (np.isnan(Craw[e, j]) or Craw[e, j] <= fl*1.002): e += 1; continue
                    ri_new, px = e, Oa[e, j]; break
                break
            kk += 1
        if ri_new is None:
            if limit <= n-1: ri_new, px = limit, Ca[limit, j]
            else: ri_new, px = n-1, Ca[n-1, j]; d.at[k, "chua_dong"] = True
        d.at[k, "ri"] = ri_new; d.at[k, "px"] = px; d.at[k, "r"] = px/gv-1-COST; d.at[k, "giu_lau"] = True
    d["them"] = d.r - d.r0; d["phien_them"] = d.ri - d.ri0
    return d

def addons(d, thr):
    out, rows = {}, []
    for k, x in enumerate(d.itertuples()):
        j, vi, gv = int(x.j), int(x.vi), x.gv
        if vi+5 >= n or vi+5 >= x.ri: continue
        c5 = Ca[vi+4, j]
        if not (c5 >= gv*(1+thr) and c5 >= np.nanmax(Ca[vi:vi+5, j])-1e-12): continue
        ga = Oa[vi+5, j]
        if np.isnan(ga) or ga >= c5*1.068: continue
        out[k] = (vi+5, ga); rows.append(dict(nam=x.nam, r_add=x.px/ga-1-COST))
    return out, pd.DataFrame(rows, columns=["nam", "r_add"])

res, summ = {}, []
def report(name, d, add=None, extra=None):
    y, dd, n_add = account(d, add)
    T = year_stats(d); T["tk_nam"] = y; T["sut"] = dd
    if extra is not None: T = T.join(extra)
    T["B4_tk_nam"] = y0; T["chenh"] = y - y0; T["VNI"] = (vni*100).reindex(YRS)
    c = criteria(y, y0, dd, dd0); c["bien_the"] = name; c["so_lan_mua_them_thuc_hien"] = n_add
    res[name] = T; summ.append(c)

report("Ban4", d0)
for nm, thr, chinh in [("1a +10%", .10, True), ("1a +5% (do nhay)", .05, False), ("1a +15% (do nhay)", .15, False)]:
    e = extend(d0, thr); gl = e[e.giu_lau].groupby("nam")
    ex = pd.DataFrame({"so_giu_lau": gl.size(), "them_tb": gl.them.mean()*100, "them_tv": gl.them.median()*100,
                       "phien_them_tb": gl.phien_them.mean()}).reindex(YRS)
    report(nm, e, extra=ex)
    if chinh: e1a = e
for nm, thr in [("1b +5%", .05), ("1b +3% (do nhay)", .03), ("1b +8% (do nhay)", .08)]:
    ad, rr = addons(d0, thr); ga = rr.groupby("nam").r_add
    ex = pd.DataFrame({"dk_mua_them": ga.size(), "mua_them_tb": ga.mean()*100, "mua_them_tv": ga.median()*100}).reindex(YRS)
    report(nm, d0, ad, ex)
ad, rr = addons(e1a, .05); ga = rr.groupby("nam").r_add
report("1c = 1a+1b", e1a, ad, pd.DataFrame({"dk_mua_them": ga.size(), "mua_them_tb": ga.mean()*100, "mua_them_tv": ga.median()*100}).reindex(YRS))

pd.set_option("display.width", 260); pd.set_option("display.max_columns", 30)
S = pd.DataFrame(summ).set_index("bien_the"); print(S.to_string())
for nm, T in res.items(): print("\n==", nm); print(T.round(2).to_string())
pd.to_pickle((S, res), "h1.pkl"); S.to_csv("h1_tieu_chi.csv")
pd.concat(res, axis=0).to_csv("h1_tung_nam.csv")
print("1a lenh chua dong cuoi du lieu:", int(e1a.chua_dong.sum()))
