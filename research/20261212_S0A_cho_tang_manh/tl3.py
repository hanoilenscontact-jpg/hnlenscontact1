import sys, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/s0"); import factor_lab as fl
DATA = "/home/claude/data_gop"; rule = "W-FRI"; TOL = 0.03
def tl3(w, k=2, tol=TOL, npiv=8):
    """Duong ho tro 3 diem: noi 2 day (day sau cao hon), chi CO HIEU LUC khi co day thu 3 cham gan duong (low trong khoang +-tol)
    va giua cac lan cham khong co dong cua tuan nao thung duong. Moi tuan chi dung thong tin den tuan do (day xac nhan sau k tuan).
    Tra ve: gia tri duong co hieu luc moi tuan (NaN = chua co duong), danh sach (a,b,c) cac lan xac nhan."""
    L, C = np.log(w.low.values), np.log(w.close.values); n = len(C); lows, out, act, found = [], np.full(n, np.nan), None, []
    for i in range(n):
        t = i - k
        if t - k >= 0 and L[t] <= L[t-k:t+k+1].min():
            lows.append(t); P = lows[-npiv:]
            if len(P) >= 3:
                c = P[-1]; best = None
                for ia in range(len(P) - 2):
                    for ib in range(ia + 1, len(P) - 1):
                        a, b = P[ia], P[ib]
                        if L[b] <= L[a]: continue
                        m = (L[b] - L[a]) / (b - a); lv = lambda x: L[a] + m*(x - a)
                        if abs(L[c] - lv(c)) > tol: continue
                        if any(C[x] < lv(x) - tol for x in range(a, c + 1)): continue
                        if best is None or a > best[0]: best = (a, b, c, m)
                if best: act = best; found.append(best[:3])
        if act is not None:
            a, b, c, m = act; v = L[a] + m*(i - a); out[i] = np.exp(v)
            if C[i] < v: act = None   # gay -> het hieu luc
    return pd.Series(out, index=w.index), found
if __name__ == "__main__":
    exec(open("tl_kiem.py").read().split("rule = \"W-FRI\"")[0])
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    ex = [("HUT", "2014-04-14", "2014-05-12", -38.6), ("VHG", "2013-12-02", "2013-12-09", -16.7), ("AGM", "2022-03-21", "2022-04-28", -37.7)]
    fig, axs = plt.subplots(3, 1, figsize=(7, 12))
    for ax, (m, b, s, l) in zip(axs, ex):
        d = fl.load(f"{DATA}/stocks_long/{m}.csv"); w = d.resample(rule).agg({"high": "max", "low": "min", "close": "last"}).dropna()
        old, _ = gate_trace(w); new, found = tl3(w); b, s = pd.Timestamp(b), pd.Timestamp(s)
        sel = (w.index >= b - pd.Timedelta(weeks=60)) & (w.index <= s + pd.Timedelta(weeks=8)); win = w[sel]
        ax.vlines(win.index, win.low, win.high, color="#999", lw=2); ax.plot(win.index, win.close, ".", color="#333", ms=4)
        ax.plot(win.index, old.sup[sel], "--", color="#bbb", lw=1.2, label="Đường cũ (nối 2 đáy gần nhất)")
        ax.plot(win.index, new[sel], color="#1f77b4", lw=2, label="Đường mới (đã có lần chạm thứ 3)")
        for a, bb, c in found:
            idx = [w.index[x] for x in (a, bb, c)]
            ii = [x for x in (a, bb, c) if w.index[x] in win.index]
            if w.index[c] in win.index: ax.plot(w.index[ii], w.low.iloc[ii], "o", mfc="none", mec="#d62728", ms=9)
        pb = d.open.loc[d.index >= b].iloc[0]; ps = d.open.loc[d.index >= s].iloc[0]
        ax.plot([b], [pb], "o", color="green", ms=9, label="Mua"); ax.plot([s], [ps], "X", color="red", ms=10, label="Bán (luật cũ)")
        ax.set_title(f"{m}: mua {b:%d/%m/%Y}, lãi {l}% — vòng đỏ: 3 điểm chạm xác nhận đường", fontsize=10); ax.grid(alpha=.3)
    axs[0].legend(fontsize=8, loc="upper left"); plt.tight_layout(); plt.savefig("out/trendline_3_diem.png", dpi=110)
