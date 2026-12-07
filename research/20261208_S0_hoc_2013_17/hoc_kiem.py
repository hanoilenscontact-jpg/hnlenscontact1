"""Hoc dac diem lenh S0+A 2013-17, kiem 2018-22 va 2023-26. Luat: research/20261208_S0_hoc_2013_17/LUAT_CHOT_TRUOC_hoc_kiem.md"""
import io, contextlib
src = open("s0_20w_rs.py").read().split("\nR = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
P = Cl.ffill(); r = P.pct_change(fill_method=None)
BD = r.shift(21).rolling(40, min_periods=30).std() / r.shift(81).rolling(60, min_periods=45).std()
hot = P.pct_change(20, fill_method=None) > 0.30
wk = lambda X: X.resample(rule).last().reindex(index=C.index, columns=C.columns)
OKA = ~(wk(hot).fillna(False).astype(bool) & ~(wk(BD) <= 1.1).fillna(True))
T = tg2(sc52, OKA)
# dac diem theo tuan
rank = sc52.where(elig).rank(axis=1, ascending=False)
F = {"hang_52t": rank, "gia_dinh_52t": sc52, "tang_4t": C / C.shift(4) - 1, "tang_12t": C / C.shift(12) - 1,
     "tang_52t": C / C.shift(52) - 1, "bien_dong_20p": wk(r.rolling(20).std()), "BD": wk(BD), "gtgd20": LIQ, "gia": C}
vw = wk_full.reindex(weeks)
M = {"vni_cach_MA40": (wk_full / wk_full.rolling(40).mean() - 1).reindex(weeks), "vni_tang_4t": (wk_full / wk_full.shift(4) - 1).reindex(weeks),
     "do_rong": (sc52.where(elig) >= 0.9).sum(axis=1) / elig.sum(axis=1)}
wl = list(C.index)
def nxt(t):
    k = days.searchsorted(t, side="right"); return days[k] if k < len(days) else None
Cc = Cl.ffill(); vni = idx.reindex(days).ffill()
rows, cur = [], {}
for t in wl:
    s = T[t]
    for x in list(cur):
        if x not in s: rows.append((x, cur.pop(x), t))
    for x in s:
        if x not in cur: cur[x] = t
out = []
for x, a, b in rows:
    d1, d2 = nxt(a), nxt(b)
    if d1 is None or d2 is None: continue
    p1 = O.at[d1, x] if pd.notna(O.at[d1, x]) else Cc.at[d1, x]
    p2 = O.at[d2, x] if pd.notna(O.at[d2, x]) else Cc.loc[:d2, x].dropna().iloc[-1]
    row = dict(ma=x, tuan=a, vao=d1, ra=d2, r=(p2 / p1 - 1 - 0.004) * 100, vni=(vni[d2] / vni[d1] - 1) * 100)
    for k, X in F.items(): row[k] = X.at[a, x]
    for k, X in M.items(): row[k] = X.get(a, np.nan)
    out.append(row)
D = pd.DataFrame(out); D["hon_vni"] = D.r - D.vni; D["nam"] = D.vao.dt.year
D = D[D.nam >= 2013]
D["ky"] = np.where(D.nam <= 2017, "hoc 13-17", np.where(D.nam <= 2022, "kiem 18-22", "kiem 23-26"))
D.to_csv("/home/claude/er/hoc_kiem_lenh.csv", index=False)
print("so lenh:", D.ky.value_counts().to_dict())
H = D[D.ky == "hoc 13-17"]
def tdiff(a, b):
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b)) if len(a) > 5 and len(b) > 5 else np.nan
res, bang = [], {}
for k in list(F) + list(M):
    q = H[k].dropna().quantile([.2, .4, .6, .8]).values
    if len(np.unique(q)) < 4: continue
    D["q_" + k] = np.digitize(D[k], q) + 1
    D.loc[D[k].isna(), "q_" + k] = np.nan
    tab = D.pivot_table(index="q_" + k, columns="ky", values="hon_vni", aggfunc="mean")
    bang[k] = tab
    row = {"dac_diem": k}
    for ky in ["hoc 13-17", "kiem 18-22", "kiem 23-26"]:
        X = D[D.ky == ky]; a, b = X[X["q_" + k] == 5].hon_vni, X[X["q_" + k] == 1].hon_vni
        row[ky] = round(a.mean() - b.mean(), 2); row["t " + ky] = round(tdiff(a, b), 2)
    X = D[D.ky != "hoc 13-17"]; a, b = X[X["q_" + k] == 5].hon_vni, X[X["q_" + k] == 1].hon_vni
    row["t kiem 18-26"] = round(tdiff(a, b), 2)
    row["la_quy_luat"] = abs(row["t hoc 13-17"]) >= 3
    sg = np.sign(row["hoc 13-17"])
    row["con_tac_dung"] = bool(row["la_quy_luat"] and np.sign(row["kiem 18-22"]) == sg and np.sign(row["kiem 23-26"]) == sg and sg * row["t kiem 18-26"] >= 2)
    res.append(row)
R = pd.DataFrame(res).set_index("dac_diem")
print("\nChenh lech lai hon VNI moi lenh (%): nhom 5 (cao nhat) tru nhom 1 (thap nhat)")
print(R.to_string())
for k, tab in bang.items():
    print("\n", k); print(tab.round(2).to_string())
R.to_csv("/home/claude/er/hoc_kiem_tong.csv")
pd.concat(bang).round(2).to_csv("/home/claude/er/hoc_kiem_nhom.csv")
