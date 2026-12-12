exec(open("tl_kiem.py").read().split("rule = \"W-FRI\"")[0]); rule = "W-FRI"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ex = [("HUT", "2014-04-14", "2014-05-12", -38.6, "gãy trendline"), ("VHG", "2013-12-02", "2013-12-09", -16.7, "rớt khỏi top 20"), ("AGM", "2022-03-21", "2022-04-28", -37.7, "nằm sàn")]
fig, axs = plt.subplots(3, 1, figsize=(7, 12))
for ax, (m, b, s, l, why) in zip(axs, ex):
    d = fl.load(f"{DATA}/stocks_long/{m}.csv"); w = d.resample(rule).agg({"high": "max", "low": "min", "close": "last"}).dropna()
    tr, lows = gate_trace(w); b, s = pd.Timestamp(b), pd.Timestamp(s)
    win = w[(w.index >= b - pd.Timedelta(weeks=45)) & (w.index <= s + pd.Timedelta(weeks=8))]; t = tr.loc[win.index]
    ax.vlines(win.index, win.low, win.high, color="#888", lw=2); ax.plot(win.index, win.close, ".", color="#333", ms=4, label="Đóng cửa tuần")
    ax.plot(t.index, t.sup, color="#1f77b4", lw=1.5, label="Đường hỗ trợ (nối 2 đáy gần nhất)")
    pv = [w.index[i] for i, _ in lows if w.index[i] in win.index]; ax.plot(pv, w.low.loc[pv], "^", color="#1f77b4", ms=7, label="Đáy đã xác nhận")
    pb = d.open.loc[d.index >= b].iloc[0]; ps = d.open.loc[d.index >= s].iloc[0]
    ax.plot([b], [pb], "o", color="green", ms=9, label="Mua"); ax.plot([s], [ps], "X", color="red", ms=10, label="Bán")
    ax.set_title(f"{m}: mua {b:%d/%m/%Y}, bán {s:%d/%m/%Y}, lãi {l}% — lý do bán: {why}", fontsize=10); ax.grid(alpha=.3)
axs[0].legend(fontsize=8, loc="upper left"); plt.tight_layout(); plt.savefig("out/vi_du_thua_lon.png", dpi=110)
