import sys, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/s0"); sys.path.insert(0, "."); import factor_lab as fl
from tl3_lib import _valid3
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D = "/home/claude/data_gop/stocks_long/"
def trace(bars, k=2, tol=0.03, npiv=8):
    """Gia tri duong 3 diem dang hieu luc tung nen + danh sach (a,b,c,ngay_gay)."""
    Lg, Cg = np.log(bars.low.values), np.log(bars.close.values); n = len(Cg); lows, act, val, segs = [], None, np.full(n, np.nan), []
    for i in range(n):
        t = i - k
        if t - k >= 0 and Lg[t] <= Lg[t-k:t+k+1].min():
            lows.append(t); P = lows[-npiv:]
            if len(P) >= 3:
                v = _valid3(Lg, Cg, P, tol)
                if v and (act is None or v[:3] != act[:3]): act = v; segs.append([v[0], v[1], v[2], i, None])
        if act is not None:
            lv = Lg[act[0]] + act[3]*(i - act[0]); val[i] = np.exp(lv)
            if Cg[i] < lv: segs[-1][4] = i; act = None
    return val, segs
def ve(ax, m, mua, ban, lai, khung, tieu_de):
    d = fl.load(D + m + ".csv")
    bars = d if khung == "ngay" else d.resample("W-FRI").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
    val, segs = trace(bars); mua, ban = pd.Timestamp(mua), pd.Timestamp(ban)
    pad = pd.Timedelta(days=120 if khung == "ngay" else 420); post = pd.Timedelta(days=40 if khung == "ngay" else 120)
    sel = (bars.index >= mua - pad) & (bars.index <= ban + post); w = bars[sel]; iw = np.where(sel)[0]
    ax.vlines(w.index, w.low, w.high, color="#9a9a9a", lw=1.2 if khung == "ngay" else 2.2); ax.plot(w.index, w.close, ".", color="#333", ms=2.5 if khung == "ngay" else 4)
    ax.plot(w.index, val[sel], color="#1f77b4", lw=2, label="Đường 3 điểm đang hiệu lực")
    for a, b, c, i0, ig in segs:
        if c in iw: ax.plot(bars.index[[a, b, c]], bars.low.iloc[[a, b, c]], "o", mfc="none", mec="#d62728", ms=8)
    pb = d.open.loc[d.index >= mua].iloc[0]; ps = d.open.loc[d.index >= ban].iloc[0]
    ax.plot([mua], [pb], "o", color="green", ms=9, label="Mua"); ax.plot([ban], [ps], "X", color="red", ms=10, label="Bán")
    ax.set_title(tieu_de + f"\n{m}: mua {mua:%d/%m/%Y}, bán {ban:%d/%m/%Y}, lãi {lai:+.1f}%", fontsize=9.5); ax.grid(alpha=.3); ax.tick_params(labelsize=8)
L = pd.read_csv("out/lenh_ban1.csv", parse_dates=["ngay_mua", "ngay_ban"]); B2 = pd.read_csv("out/lenh_ban2.csv", parse_dates=["ngay_mua", "ngay_ban"])
L = L[L.nam != 2021]
# Khung tuan: lenh ban vi gay duong 3 diem tuan
wk = L[L.ly_do == "gay trendline tuan"]
w_win = wk.sort_values("lai").iloc[-3]; w_los = wk.sort_values("lai").iloc[2]
# Khung ngay: lenh ban vi thung duong ngay, ghep Ban 2 de biet neu giu thi ra sao
dy = L[L.ly_do == "thung duong ngay"].merge(B2[["ma", "ngay_mua", "lai"]], on=["ma", "ngay_mua"], suffixes=("", "_neu_giu"))
d_cut = dy.sort_values("lai_neu_giu").iloc[-2]; d_save = dy.sort_values("lai_neu_giu").iloc[1]
fig, axs = plt.subplots(2, 1, figsize=(7, 10))
ve(axs[0], w_win.ma, w_win.ngay_mua, w_win.ngay_ban, w_win.lai*100, "tuan", "NẾN TUẦN — lệnh THẮNG, bán khi gãy đường 3 điểm tuần")
ve(axs[1], w_los.ma, w_los.ngay_mua, w_los.ngay_ban, w_los.lai*100, "tuan", "NẾN TUẦN — lệnh THUA, bán khi gãy đường 3 điểm tuần")
axs[0].legend(fontsize=8, loc="upper left"); plt.tight_layout(); plt.savefig("out/vi_du_tuan.png", dpi=110); plt.close()
fig, axs = plt.subplots(2, 1, figsize=(7, 10))
ve(axs[0], d_save.ma, d_save.ngay_mua, d_save.ngay_ban, d_save.lai*100, "ngay", f"NẾN NGÀY — bán khi thủng đường ngày: CỨU lệnh thua (nếu giữ: {d_save.lai_neu_giu*100:+.1f}%)")
ve(axs[1], d_cut.ma, d_cut.ngay_mua, d_cut.ngay_ban, d_cut.lai*100, "ngay", f"NẾN NGÀY — bán khi thủng đường ngày: CẮT MẤT lệnh thắng (nếu giữ: {d_cut.lai_neu_giu*100:+.1f}%)")
axs[0].legend(fontsize=8, loc="upper left"); plt.tight_layout(); plt.savefig("out/vi_du_ngay.png", dpi=110); plt.close()
print(w_win.ma, w_los.ma, d_save.ma, d_cut.ma)
