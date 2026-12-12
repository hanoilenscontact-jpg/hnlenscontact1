exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_b4.py").read())
import json; OUT3 = "/home/claude/repo/research/20261211_cat5_mua_lai/out"
d0 = trades(B4); J = np.array([syms.get_loc(m) for m in d0.ma]); d0["hv"] = DD60.values[d0.e.values - 1, J] >= 2.5; d0["nam"] = pd.to_datetime(d0.ngay).dt.year
def seg(r, j, cut, reb):
    """Tra ve list doan (e, x, gia_vao, gia_ra) theo luat cat/mua lai."""
    out, ent, k, inpos, e0, p0 = [], r.gia_vao, r.e + 2, True, r.e, r.gia_vao
    while k < r.x - 1:
        c = Cv[k, j]
        if np.isfinite(c):
            if inpos and k >= r.e + 1 and c <= ent*(1-cut):
                m = k + 1
                while m < r.x and not np.isfinite(Ov[m, j]): m += 1
                if m >= r.x: break
                out.append((e0, m, p0, Ov[m, j])); inpos = False; k = m; continue
            if not inpos and c >= ent*(1+reb):
                m = k + 1
                while m < r.x and not (np.isfinite(Ov[m, j]) and Ov[m, j] < Cv[m-1, j]*1.068): m += 1
                if m >= r.x: break
                e0, p0, inpos = m, Ov[m, j], True; k = m; continue
        k += 1
    if inpos: out.append((e0, r.x, p0, r.gia_ra))
    return out
def plan(cut, reb, sel):
    rows = []
    for r in d0.itertuples():
        j = syms.get_loc(r.ma)
        S = seg(r, j, cut, reb) if sel[r.Index] else [(r.e, r.x, r.gia_vao, r.gia_ra)]
        tot = np.prod([(b*(1-COST))/(a*(1+COST)) for _, _, a, b in S]) - 1 if S else 0.0
        for e, x, a, b in S: rows.append(dict(ngay=r.ngay, ma=r.ma, e=e, x=x, gia_vao=a, gia_ra=b, w=1.0, ka=-1, pa=np.nan, goc=r.Index))
        d0.at[r.Index, f"lai_{cut}_{reb}"] = tot; d0.at[r.Index, f"vong_{cut}_{reb}"] = len(S)
    return pd.DataFrame(rows)
RES, YY = {}, {}
yb, RB = summ(accx(prep(d0))); RES["MOC"] = RB; YY["MOC"] = yb
for cut, reb in [(.05, .02), (.07, .02), (.10, .02), (.05, .05)]:
    y, R = summ(accx(plan(cut, reb, d0.hv.values))); dd = (y - yb).loc[2013:2026].drop(2021); R["nam_hon"] = f"{int((dd > 0).sum())}/13"
    R["a_dat"] = bool(R["bo2021"] > RB["bo2021"] and R["h1"] > RB["h1"] and R["h2_bo2021"] > RB["h2_bo2021"]); RES[f"cat {int(cut*100)}% mua lai +{int(reb*100)}%"] = R; YY[f"cat {int(cut*100)}% mua lai +{int(reb*100)}%"] = y
    print(f"cat {cut} mua lai {reb}", R, flush=True)
z = d0[d0.hv & (d0.nam != 2021)]; L = {}
for g, zz in [("ca ky", z), ("13-19", z[z.nam <= 2019]), ("20-26", z[z.nam >= 2020])]:
    L[g] = dict(n=len(zz), lai_cu=round(zz.lai.mean()*100, 2), lai_moi=round(zz["lai_0.05_0.02"].mean()*100, 2), pct_co_cat=round((zz["vong_0.05_0.02"] != 1).mean()*100, 1))
print("danh sach lenh", L, flush=True)
pd.DataFrame(RES).T.to_csv(OUT3 + "/b4_tong.csv"); pd.DataFrame(YY).loc[2013:2026].to_csv(OUT3 + "/b4_nam.csv"); json.dump(L, open(OUT3 + "/b4_danh_sach.json", "w"), default=str, indent=1)
# A. mo ta (dung dong cua, tu phien mua)
rows = []
for nm, f, cs, hi, W in [("Ban 4", None, None, 2.5, .15)]:
    pass
