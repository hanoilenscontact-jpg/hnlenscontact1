"""Thong ke dot 2 theo LUAT_CHOT_TRUOC muc 5-6. Doc ../out/raw2.pkl -> bang + CSV."""
import pickle, numpy as np, pandas as pd
from scipy.stats import norm
import common2 as C, engine as E

D = pickle.load(open("../out/raw2.pkl", "rb"))
R = D["res"]; days = D["days"]
names = list(R)
vni = pd.read_csv(f"{C.DATA}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:"2026-11-26"].pct_change().fillna(0)
cat = pd.read_csv("../out/BAO_PHU_212_chien_luoc.csv").set_index("ma")
r52 = R["High52"][0.0015]
m52 = (1 + r52).resample("ME").prod() - 1


def cagr(r):
    return E.stats(r)["cagr"]


def start_year(name):
    used = R[name]["used"]
    y = used.groupby(used.index.year).mean()
    ok = y[(y > 0.2) & (y.index >= 2012)]
    # nam dau tien ma tu do ve sau nam nao cung co vi the
    for yy in ok.index:
        if all(y.get(z, 0) > 0.2 for z in range(yy, 2027)): return int(yy)
    return None


rows, yearly = [], {}
for n in names:
    Y0 = start_year(n)
    if Y0 is None:
        rows.append(dict(ma=n, nam_bat_dau=None)); continue
    w = slice(str(Y0), "2026")
    r = R[n][0.0015][w]; r5 = R[n][0.0025][w]; r0 = R[n][0.0][w]
    rnd = pd.DataFrame(R[n]["rand"].T, index=days)[w]
    rc = np.array([cagr(rnd[k]) for k in rnd.columns])
    c_ = cagr(r)
    mu, sd = rc.mean(), rc.std(ddof=1)
    z = (c_ - mu) / sd if sd > 0 else np.nan
    p = 1 - norm.cdf(z)
    yr = E.yearly(r); ry = rnd.groupby(rnd.index.year).apply(lambda x: (1 + x).prod() - 1)
    med = ry.median(axis=1)
    beat = int((yr > med).sum()); ny = len(yr)
    su = E.stats_used(R[n][0.0015], R[n]["used"], str(Y0), "2026")
    st = E.stats(r)
    vc = cagr(vni[w])
    mm = (1 + r).resample("ME").prod() - 1
    rows.append(dict(ma=n, kieu=cat.loc[n, "trang_thai"].replace("THỬ – ", ""), chieu=int(cat.loc[n, "chieu"]),
                     tac_gia=f"{cat.loc[n,'tac_gia']} {int(cat.loc[n,'nam'])}", nam_bat_dau=Y0,
                     lai_tong_von=c_, lai_von_dung=su["cagr"], von_dung_TB=su["von_dung_tb"], lai_phi05=cagr(r5),
                     lai_phi0=cagr(r0), sut_max=st["mdd"], sharpe=st["sharpe"],
                     ngau_nhien_TB=mu, ngau_nhien_p95=np.quantile(rc, 0.95), so_ngau_nhien_hon=int((rc >= c_).sum()),
                     z=z, p=p, nam_hon_ngau_nhien=beat, so_nam=ny, vni=vc,
                     lai_2023_2026=cagr(R[n][0.0015]["2023":"2026"]), tq_52=mm.corr(m52.reindex(mm.index)),
                     doi_TB_thang=R[n]["doi_TB_thang"], so_ma_TB=R[n]["so_ma_TB"], so_lenh=R[n]["ntr"]))
    yearly[n] = yr; yearly[n + "|ngau_nhien_TV"] = med
T = pd.DataFrame(rows)
# Benjamini-Hochberg 10%
ok = T.p.notna()
pv = T.loc[ok, "p"].values; m = len(pv)
order = np.argsort(pv); thr = 0.10 * (np.arange(1, m + 1)) / m
passed = np.zeros(m, bool)
below = np.where(pv[order] <= thr)[0]
if len(below): passed[order[:below.max() + 1]] = True
T.loc[ok, "S1_BH10"] = passed
T["S2"] = T.nam_hon_ngau_nhien >= np.ceil(T.so_nam * 2 / 3)
T["S3"] = T.lai_phi05 > T.vni
T["DAT"] = T.S1_BH10.fillna(False).astype(bool) & T.S2 & T.S3
T = T.sort_values("p")
T.to_csv("../out/dot2_tong_hop.csv", index=False)
Y = pd.DataFrame(yearly); Y["VNINDEX"] = E.yearly(vni)
Y.loc[2012:].to_csv("../out/dot2_theo_nam.csv")

pd.set_option("display.width", 300); pd.set_option("display.max_columns", 40)
show = T.copy()
for col in ["lai_tong_von", "lai_von_dung", "lai_phi05", "lai_phi0", "sut_max", "ngau_nhien_TB", "ngau_nhien_p95", "vni", "lai_2023_2026"]:
    show[col] = (show[col] * 100).round(1)
for col in ["sharpe", "z", "tq_52", "von_dung_TB", "doi_TB_thang", "so_ma_TB"]:
    show[col] = show[col].round(2)
show["p"] = show["p"].map(lambda x: f"{x:.4f}")
print("DOT 2 — 39 chien luoc, phi 0,3% ca vong (0,15%/chieu), tu nam bat dau den 2026 (26/11); sap theo p")
print(show[["ma", "kieu", "chieu", "nam_bat_dau", "lai_tong_von", "lai_von_dung", "von_dung_TB", "lai_phi05", "lai_phi0", "sut_max", "sharpe",
            "ngau_nhien_TB", "ngau_nhien_p95", "so_ngau_nhien_hon", "z", "p", "S1_BH10", "nam_hon_ngau_nhien", "so_nam", "S2", "vni", "S3", "DAT",
            "lai_2023_2026", "tq_52", "doi_TB_thang", "so_ma_TB"]].to_string(index=False))
print("\nSo chien luoc DAT:", int(T.DAT.sum()), "| qua BH10:", int(T.S1_BH10.fillna(False).sum()), "| S2:", int(T.S2.sum()), "| S3:", int(T.S3.sum()))
print("So chien luoc lai tong von > ngau nhien TB:", int((T.lai_tong_von > T.ngau_nhien_TB).sum()), "/", len(T))
print("So p < 0,05 (chua hieu chinh):", int((T.p < 0.05).sum()), "- ky vong do may voi 39 phep thu ~", round(39 * 0.05, 1))

# ---------------- walk-forward cap danh muc ----------------
print("\nWALK-FORWARD CAP DANH MUC: moi nam chon chien luoc co (lai TB ngay / do lech chuan) cao nhat 3 nam truoc")
SY = {n: start_year(n) for n in names}
def wf(top):
    parts, rparts, pick = [], [], {}
    for y in range(2015, 2027):
        cands = [n for n in names if SY[n] is not None and SY[n] <= y - 3]
        sc = {}
        for n in cands:
            x = R[n][0.0015][str(y - 3):str(y - 1)]
            sc[n] = x.mean() / x.std() if x.std() > 0 else -np.inf
        best = sorted(sc, key=sc.get, reverse=True)[:top]; pick[y] = best
        parts.append(pd.concat([R[n][0.0015][str(y)] for n in best], axis=1).mean(axis=1))
        rparts.append(np.mean([pd.DataFrame(R[n]["rand"].T, index=days).loc[str(y)].values for n in best], axis=0))
    r = pd.concat(parts)
    rnd = pd.DataFrame(np.vstack(rparts), index=r.index)
    return r, rnd, pick
out_wf = {}
for top in (1, 3):
    r, rnd, pick = wf(top)
    rc = np.array([cagr(rnd[k]) for k in rnd.columns]); c_ = cagr(r)
    z = (c_ - rc.mean()) / rc.std(ddof=1); p = 1 - norm.cdf(z)
    yr = E.yearly(r); ry = rnd.groupby(rnd.index.year).apply(lambda x: (1 + x).prod() - 1); med = ry.median(axis=1)
    st = E.stats(r)
    print(f"  WF{top} (2015–2026): lai/nam {c_*100:.1f}%  sut max {st['mdd']*100:.1f}%  Sharpe {st['sharpe']:.2f} | ngau nhien TB {rc.mean()*100:.1f}% | z {z:.2f} p {p:.4f} | hon trung vi ngau nhien {int((yr>med).sum())}/{len(yr)} nam | VN-Index {cagr(vni['2015':'2026'])*100:.1f}% | High52 co dinh {cagr(R['High52'][0.0015]['2015':'2026'])*100:.1f}%")
    print("     chon:", {y: ",".join(v) for y, v in pick.items()})
    out_wf[top] = pd.DataFrame({"WF": yr, "ngau_nhien_TV": med})
W = pd.concat({f"WF{k}": v for k, v in out_wf.items()}, axis=1)
W[("so_sanh", "VNINDEX")] = E.yearly(vni)
W[("so_sanh", "High52")] = E.yearly(R["High52"][0.0015])
print("\n  Theo nam (%), phi 0,3% ca vong:"); print((W.loc[2015:] * 100).round(1).to_string())
W.to_csv("../out/dot2_walkforward.csv")
pickle.dump(dict(T=T, Y=Y, W=W), open("../out/dot2.pkl", "wb"))
