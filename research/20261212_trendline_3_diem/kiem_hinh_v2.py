import sys, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/s0"); sys.path.insert(0, "."); import factor_lab as fl
from tl_v2 import gate_v2, daily_break_v2
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D = "/home/claude/data_gop/stocks_long/"
L = pd.read_csv("out/lenh_moc.csv", parse_dates=["ngay_mua", "ngay_ban"]); L = L[L.nam != 2021]
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
pick = pd.concat([L[L.lai > 0].sample(4, random_state=rng.integers(1e9)), L[L.lai <= 0].sample(4, random_state=rng.integers(1e9))])
def panel(ax, m, mua, lai, khung):
    d = fl.load(D + m + ".csv")
    if khung == "tuan":
        bars = d.resample("W-FRI").agg({"high": "max", "low": "min", "close": "last"}).dropna(); g, val, segs = gate_v2(bars); pad, post = 500, 200
    else:
        bars = d; b, val, segs = daily_break_v2(d); pad, post = 150, 90
    sel = (bars.index >= mua - pd.Timedelta(days=pad)) & (bars.index <= mua + pd.Timedelta(days=post)); w = bars[sel]; iw = set(np.where(sel)[0])
    ax.vlines(w.index, w.low, w.high, color="#9a9a9a", lw=1.0 if khung == "ngay" else 2); ax.plot(w.index, w.close, ".", color="#333", ms=2 if khung == "ngay" else 3.5)
    for sg in segs:
        end = sg["end"] if sg["end"] is not None else len(bars) - 1
        idx = [i for i in range(sg["start"], end + 1) if i in iw]
        if not idx: continue
        ax.plot(bars.index[idx], np.exp(np.log(bars.low.iloc[sg["a"]]) + sg["m"]*(np.array(idx) - sg["a"])), color="#1f77b4", lw=2)
        ti = [i for i in sg["touch_idx"] if i in iw]; ax.plot(bars.index[ti], bars.low.iloc[ti], "o", mfc="none", mec="#d62728", ms=8)
        if sg["end"] is not None and sg["end"] in iw:
            if sg.get("het_han") is None: ax.plot(bars.index[sg["end"]], bars.close.iloc[sg["end"]], "X", color="black", ms=9)
            else: ax.plot(bars.index[sg["end"]], np.exp(np.log(bars.low.iloc[sg["a"]]) + sg["m"]*(sg["end"] - sg["a"])), "s", mfc="none", mec="purple", ms=8)
    ax.axvline(mua, color="green", lw=1, ls="--"); ax.set_title(f"{khung.upper()} {m} quanh ngày mua {mua:%d/%m/%Y} (lệnh {lai*100:+.1f}%)", fontsize=9); ax.grid(alpha=.3); ax.tick_params(labelsize=7)
for khung in ("tuan", "ngay"):
    fig, axs = plt.subplots(4, 2, figsize=(12, 13))
    for ax, r in zip(axs.flat, pick.itertuples()): panel(ax, r.ma, r.ngay_mua, r.lai, khung)
    plt.tight_layout(); plt.savefig(f"out/kiem_v2_{khung}_{sys.argv[1] if len(sys.argv) > 1 else 1}.png", dpi=85); plt.close()
print(pick[["ma", "ngay_mua", "lai"]].to_string())
