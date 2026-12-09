import numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, sys, os
sys.path.insert(0, "/home/claude/hanoilenscontact-jpg/hnlenscontact1/research/lib"); import factor_lab as fl
S = pd.read_csv("out17/tang_nong_lenh.csv", parse_dates=["ngay"]); L_ = S[S.ky == "18-22"]
pick = pd.concat([L_.nlargest(6, "lai").assign(nh="THẮNG"), L_.nsmallest(6, "lai").assign(nh="THUA")])
def path(m):
    for d in ("/home/claude/hanoilenscontact-jpg/hnlenscontact1/data/stocks_long", "/home/claude/hdata/data/stocks_delisted"):
        if os.path.exists(f"{d}/{m}.csv"): return f"{d}/{m}.csv"
fig, axs = plt.subplots(6, 2, figsize=(9, 17))
for k, t in enumerate(pick.itertuples()):
    ax = axs[k % 6, k // 6]; d = fl.load(path(t.ma)); i0 = d.index.get_loc(t.ngay)
    w = d.iloc[max(0, i0-40): i0 + min(t.so_phien, 40) + 2]; e50 = d.close.ewm(span=50, adjust=False).mean().loc[w.index]
    x = np.arange(len(w))
    for xi, (o, h, l, c) in zip(x, w[["open","high","low","close"]].values):
        col = "#2a9d55" if c >= o else "#d1495b"; ax.vlines(xi, l, h, color=col, lw=0.8); ax.add_patch(plt.Rectangle((xi-0.35, min(o,c)), 0.7, max(abs(c-o), 1e-9), color=col))
    ax.plot(x, e50.values, color="#555", lw=1, label="EMA50"); s = w.index.get_loc(t.ngay)
    ax.axvline(s, color="#1f6feb", ls="--", lw=1); ax.axvspan(s+1, min(s+1+t.so_phien, len(w)-1), color="#1f6feb", alpha=0.07)
    ax.set_title(f"{t.nh}  {t.ma} {t.ngay:%d/%m/%Y}  {t.lai*100:+.0f}%", fontsize=10, color="#2a9d55" if t.nh=="THẮNG" else "#d1495b")
    ax.set_xticks([]); ax.tick_params(labelsize=7)
fig.suptitle("F17, mã tăng >10%/5 phiên, 2018–22: 6 thắng đậm nhất (trái) / 6 thua đậm nhất (phải)\nĐường đứt = ngày tín hiệu; vùng xanh = thời gian giữ (cắt ở 40 phiên)", fontsize=10)
plt.tight_layout(rect=[0,0,1,0.97]); plt.savefig("out17/nen_thang_thua_tang_nong.png", dpi=110)
