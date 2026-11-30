"""Bieu do: VN-Index (tren) + do rong B50 (duoi), 2 bang chung truc thoi gian; danh dau cac dot rua sach."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
D = pd.read_csv("out/chi_bao_thi_truong_theo_ngay.csv", parse_dates=[0], index_col=0)
v = pd.read_csv("/home/claude/repo/data/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"]["2012":"2026-11-26"]
E = pd.read_csv("out/su_kien_W20.csv", parse_dates=["ngay"])
BLUE, ORANGE, TXT, TXT2, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2})
fig, (a1, a2) = plt.subplots(2, 1, figsize=(9, 7.5), sharex=True, gridspec_kw={"height_ratios": [1.3, 1]})
a1.plot(v.index, v.values, color=BLUE, lw=1.4)
a1.scatter(E.ngay, E.VNI, s=40, color=ORANGE, edgecolor="white", linewidth=1.5, zorder=3)
a1.set_title("VN-Index (điểm) — chấm cam: đợt ≥ 70% cổ phiếu quá bán (Stochastic < 20)", loc="left", color=TXT, fontsize=10.5)
a1.grid(axis="y", color=GRID, lw=0.8); a1.spines[["top", "right"]].set_visible(False)
b = D["B50"]["2012":].rolling(20).mean()
a2.plot(b.index, b.values, color=BLUE, lw=1.0)
for y in (20, 50, 80): a2.axhline(y, color=TXT2 if y == 50 else GRID, lw=0.8, ls="--" if y != 50 else "-")
a2.set_ylim(0, 100)
a2.set_title("Độ rộng: % cổ phiếu (GTGD ≥ 1 tỷ) có Stochastic(14,3,3) > 50, TB 20 phiên", loc="left", color=TXT, fontsize=10.5)
a2.grid(axis="y", color=GRID, lw=0.8); a2.spines[["top", "right"]].set_visible(False)
last = D.iloc[-1]
a2.scatter([b.index[-1]], [b.iloc[-1]], s=30, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
a2.text(0.99, 0.97, f"26/11/2026: TB 20 phiên {b.iloc[-1]:.0f}%, riêng phiên cuối {last.B50:.0f}%", transform=a2.transAxes, ha="right", va="top", color=TXT, fontsize=9.5)
fig.text(0.01, 0.005, "Nguồn: dữ liệu repo (đến 26/11/2026). Vùng 20–40: VN-Index 20 phiên sau kém TB 0,9 điểm % (2012–2026, đúng ở cả hai nửa).", color=TXT2, fontsize=8)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig("out/do_rong_stochastic_VNI.png", dpi=160)
print("ok")
