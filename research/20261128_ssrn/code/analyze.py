"""Walk-forward theo ho + tieu chi P1-P3 + nhan 'bu 52 tuan'. Doc ../out/raw.pkl"""
import pickle, numpy as np, pandas as pd
import engine as E

D = pickle.load(open("../out/raw.pkl", "rb"))
res, rand, V = D["res"], D["rand"], D["V"]
YEARS = list(range(2012, 2027))
idx = pd.read_csv("/home/claude/repo/data/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:"2026-11-26"]
vni = idx.pct_change().fillna(0)
vni_y = E.yearly(vni)


def sel_metric(r):
    return r.mean() / r.std() if r.std() > 0 else -np.inf


def wf(fam, cost):
    names = [k for k, v in V.items() if v["fam"] == fam]
    parts, chosen = [], {}
    for y in YEARS:
        tr = {n: sel_metric(res[(n, cost)][str(y - 3):str(y - 1)]) for n in names}
        best = max(tr, key=tr.get); chosen[y] = best
        parts.append(res[(best, cost)][str(y)])
    return pd.concat(parts), chosen


def rand_key(name):
    v = V[name]
    if v["kind"] == "event": return name
    return "W" if v["H"] == 5 else "M"


def rand_wf(chosen):
    """Ngau nhien ghep theo dung kieu ky xet cua bien the duoc chon moi nam."""
    nseed = min(len(rand[rand_key(n)]) for n in chosen.values())
    out = []
    for k in range(nseed):
        out.append(pd.concat([rand[rand_key(chosen[y])][k][str(y)] for y in YEARS]))
    return out


def wf_used(chosen):
    parts = []
    for y in YEARS:
        parts.append(D["info"][chosen[y]]["used"][str(y)])
    return pd.concat(parts)


fams = sorted(set(v["fam"] for v in V.values()))
r52 = res[("HIGH52_ref", 0.0015)]
m52 = (1 + r52).resample("ME").prod() - 1
rows, ytab = [], {}
for fam in fams:
    r, ch = wf(fam, 0.0015)
    r5, _ = wf(fam, 0.0025)
    rs = rand_wf(ch)
    st = E.stats(r); st5 = E.stats(r5)
    su = E.stats_used(r, wf_used(ch))
    rc = np.array([E.stats(x)["cagr"] for x in rs])
    y = E.yearly(r); ry = pd.concat([E.yearly(x) for x in rs], axis=1)
    med = ry.median(axis=1)
    beat = int((y > med.reindex(y.index)).sum())
    vni_c = E.stats(vni, "2012", "2026")["cagr"]
    P1 = st["cagr"] > np.quantile(rc, 0.95)
    P2 = beat >= 10
    P3 = st5["cagr"] > vni_c
    mm = (1 + r).resample("ME").prod() - 1
    corr = mm.corr(m52.reindex(mm.index))
    c2326 = E.stats(r, "2023", "2026")["cagr"]; c52 = E.stats(r52, "2023", "2026")["cagr"]
    rows.append(dict(ho=fam, von_dung_tb=su['von_dung_tb'], cagr_tren_von_dung=su['cagr'], cagr03=st["cagr"], sharpe=st["sharpe"], mdd=st["mdd"], cagr05=st5["cagr"],
                     rand_p95=np.quantile(rc, 0.95), rand_med=np.median(rc), nam_hon_ngau_nhien=beat,
                     P1=P1, P2=P2, P3=P3, DAT=P1 and P2 and P3, tuong_quan_52=corr, cagr_2023_2026=c2326,
                     bu_52=(corr < 0.7) and (c2326 > c52), chon=",".join(sorted(set(ch.values())))))
    ytab[fam] = y; ytab[fam + "_rand_med"] = med
T = pd.DataFrame(rows)
pd.set_option("display.width", 250)
fmt = T.copy()
for c in ["cagr03", "mdd", "cagr05", "rand_p95", "rand_med", "cagr_2023_2026", "cagr_tren_von_dung"]:
    fmt[c] = (fmt[c] * 100).round(1)
for c in ["sharpe", "tuong_quan_52", "von_dung_tb"]:
    fmt[c] = fmt[c].round(2)
print("WALK-FORWARD 2012-2026 (den 26/11/2026), chi phi 0,3% ca vong mua+ban (0,15%/chieu) tru khi ghi khac")
print(fmt.to_string(index=False))
print("\nDoi chung (2012-2026): VN-Index", round(E.stats(vni, "2012", "2026")["cagr"] * 100, 1),
      "| 52 tuan cung engine 0,3%:", {k: round(v * 100, 1) if k != "sharpe" else round(v, 2) for k, v in E.stats(r52, "2012", "2026").items()},
      "| 52 tuan 2023-2026:", round(E.stats(r52, "2023", "2026")["cagr"] * 100, 1),
      "| VN-Index 2023-2026:", round(E.stats(vni, "2023", "2026")["cagr"] * 100, 1))
Y = pd.DataFrame(ytab).loc[2012:2026]
Y["VNINDEX"] = vni_y; Y["HIGH52_ref"] = E.yearly(r52)
print("\nTHEO NAM (%), walk-forward, chi phi 0,3% ca vong")
print((Y * 100).round(1).to_string())
# trong mau tung bien the (chi mo ta)
print("\nTRONG MAU (chi mo ta, KHONG phai ung vien) 2012-2026, chi phi 0,3% ca vong; lai tren tong von | lai tren von thuc dung: lai/nam, sharpe, sut max, so lenh")
for n in V:
    s = E.stats(res[(n, 0.0015)], "2012", "2026")
    su = E.stats_used(res[(n, 0.0015)], D['info'][n]['used'], "2012", "2026")
    print(f"  {n:12s} {s['cagr']*100:6.1f} | {su['cagr']*100:6.1f}   sharpe {s['sharpe']:5.2f}  sut max {s['mdd']*100:6.1f}  lenh={D['info'][n]['ntr']}  von dung TB={su['von_dung_tb']:.2f}")
T.to_csv("../out/wf_tong_hop.csv", index=False); Y.to_csv("../out/wf_theo_nam.csv")
pickle.dump(dict(T=T, Y=Y), open("../out/wf.pkl", "wb"))
