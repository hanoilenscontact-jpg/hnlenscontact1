import sys, os, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/s0"); import factor_lab as fl
from vn_gate import line, swing_gate
DATA = "/home/claude/data_gop"; OUT4 = "out"
def gate_trace(w, k=2):   # giong swing_gate nhung ghi them gia tri duong ho tro/khang cu moi tuan
    H, L, C = np.log(w.high.values), np.log(w.low.values), np.log(w.close.values); n = len(C)
    highs, lows, st_, sup, res, s = [], [], np.zeros(n), np.full(n, np.nan), np.full(n, np.nan), 0
    for i in range(n):
        t = i - k
        if t - k >= 0:
            if H[t] >= H[t-k:t+k+1].max(): highs.append((t, H[t]))
            if L[t] <= L[t-k:t+k+1].min(): lows.append((t, L[t]))
        if lows: sup[i] = np.exp(line(lows, i, "up"))
        if highs: res[i] = np.exp(line(highs, i, "down"))
        if s == 0 and highs and C[i] > np.log(res[i]): s = 1
        elif s == 1 and lows and C[i] < np.log(sup[i]): s = 0
        st_[i] = s
    return pd.DataFrame({"state": st_, "sup": sup, "res": res, "low_piv": [any(p[0] == i for p in lows) for i in range(n)]}, index=w.index), lows
rule = "W-FRI"
rows = []
for k in ("moc", "T1"):
    z = pd.read_csv(f"{OUT4}/lenh_{k}.csv", parse_dates=["ngay_mua", "ngay_ban"]); z = z[z.nam != 2021]
    for g, zz in [("dao dong manh", z[z.hv]), ("tat ca", z)]:
        bl = zz[zz.lai <= -.15]
        rows.append(dict(ban=k, mau=g, so_lenh=len(zz), lai_TB=round(zz.lai.mean()*100, 2), so_thua_lon=len(bl), pct_thua_lon=round(len(bl)/len(zz)*100, 1),
                         so_thang_lon=int((zz.lai >= .30).sum()), ly_do_thua_lon=bl.ly_do.value_counts().to_dict()))
print(pd.DataFrame(rows).to_string())
# kiem tren lenh thua lon dao dong manh cua moc
z = pd.read_csv(f"{OUT4}/lenh_moc.csv", parse_dates=["ngay_mua", "ngay_ban"]); z = z[(z.nam != 2021) & z.hv & (z.lai <= -.15)].copy()
cache, det = {}, []
for r in z.itertuples():
    if r.ma not in cache:
        d = fl.load(f"{DATA}/stocks_long/{r.ma}.csv"); w = d.resample(rule).agg({"high": "max", "low": "min", "close": "last"}).dropna()
        tr, lows = gate_trace(w); chk = swing_gate(w, k=2); assert (chk.values == tr.state.values).all(); cache[r.ma] = (w, tr, d)
    w, tr, d = cache[r.ma]
    wb = tr[tr.index < r.ngay_mua].iloc[-1]   # tuan truoc ngay mua (tuan ra tin hieu)
    hold = tr[(tr.index >= r.ngay_mua) & (tr.index < r.ngay_ban)]
    brk = hold[hold.state == 0]
    det.append(dict(ma=r.ma, ngay_mua=r.ngay_mua.date(), ngay_ban=r.ngay_ban.date(), lai=round(r.lai*100, 1), ly_do=r.ly_do,
                    ho_tro_luc_mua_cach_gia=round((wb.sup / r.gia_mua - 1)*100, 1),
                    tuan_giu=len(hold), lo_luc_dong_cua_tuan_gay=round((w.close.loc[brk.index[0]] / r.gia_mua - 1)*100, 1) if len(brk) else np.nan,
                    thap_nhat_trong_luc_giu=round((d.low[(d.index >= r.ngay_mua) & (d.index < r.ngay_ban)].min() / r.gia_mua - 1)*100, 1)))
D = pd.DataFrame(det); D.to_csv(f"{OUT4}/thua_lon_moc_chi_tiet.csv", index=False)
print(D.to_string()); print(D[["lai", "ho_tro_luc_mua_cach_gia", "lo_luc_dong_cua_tuan_gay", "tuan_giu"]].median())
