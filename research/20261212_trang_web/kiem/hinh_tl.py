import json, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.dates as md, pandas as pd, numpy as np
X = json.load(open("hinh_tl.json"))
for khung in ("tuan", "ngay"):
    P = [x for x in X if x["khung"] == khung]; fig, axs = plt.subplots(3, 2, figsize=(13, 13)); 
    for ax, x in zip(axs.flat, P):
        r = pd.DataFrame(x["rows"], columns=["d", "o", "h", "l", "c", "v", "gt"]); r["d"] = pd.to_datetime(r.d)
        g = x["seg"]; a = pd.Timestamp(g["line"][0][0]); e = pd.Timestamp(g["ket"] or g["line"][-1][0]); pad = (e - a) * 0.35 + pd.Timedelta(days=60 if khung == "ngay" else 200)
        w = r[(r.d >= a - pad) & (r.d <= e + pad)]; wd = 0.6 if khung == "ngay" else 4
        for _, q in w.iterrows():
            col = "#00a05a" if q.c >= q.o else "#e6261f"; ax.vlines(q.d, q.l, q.h, color=col, lw=0.7); ax.vlines(q.d, min(q.o, q.c), max(q.o, q.c), color=col, lw=2.2 if khung == "ngay" else 3.5)
        for s in x["all"]:
            L = pd.DataFrame(s["line"], columns=["d", "v"]); L["d"] = pd.to_datetime(L.d); L = L[(L.d >= w.d.min()) & (L.d <= w.d.max())]
            if not len(L): continue
            hl = s is g or s == g; ax.plot(L.d, L.v, color="#0a5cff" if hl else "#999", lw=2 if hl else 1, ls="--" if s["het_han"] else "-")
            for d, v in s["diem"]:
                d = pd.Timestamp(d)
                if w.d.min() <= d <= w.d.max(): ax.plot(d, v, "o", color="#0a5cff" if hl else "#999", ms=6)
            if s["ket"] and not s["het_han"] and w.d.min() <= pd.Timestamp(s["ket"]) <= w.d.max(): ax.annotate("Gãy", (pd.Timestamp(s["ket"]), w[w.d == pd.Timestamp(s["ket"])].h.max()), color="#e6261f", fontsize=9, ha="center", va="bottom")
        ax.set_yscale("log"); ax.set_title(f'{x["ma"]} nến {khung}: đường {g["line"][0][0]} → {g["ket"] or "đang hiệu lực"}{" (hết hạn)" if g["het_han"] else ""}, {g["cham"]} chạm', fontsize=10)
        ax.xaxis.set_major_formatter(md.DateFormatter("%m/%y")); ax.tick_params(labelsize=8)
    fig.tight_layout(); fig.savefig(f"/tmp/shots/kiem_tl_{khung}.png", dpi=70)
print("xong")
