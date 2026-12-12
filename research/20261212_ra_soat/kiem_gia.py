# Kiem 1: gia stocks_long da dieu chinh -> gia tri giao dich (gia x KL) bi tinh thap o qua khu?
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/s0"); import factor_lab as fl
D = "/home/claude/data_gop/stocks_long/"
K = pd.read_csv("/home/claude/repo/data/khoi_ngoai/khoi_ngoai_2018.csv", parse_dates=["ngay"])
K = K[(K.kl_mua + K.kl_ban) > 0].copy(); K["gia_that"] = (K.gt_mua + K.gt_ban) / (K.kl_mua + K.kl_ban)
K = K[K.ngay <= "2018-09-28"]
rows = []
for m, g in K.groupby("ma"):
    f = D + m + ".csv"
    if not os.path.exists(f): continue
    d = fl.load(f); unit = 1000 if d.close.max() < 1000 else 1
    z = g.set_index("ngay").gia_that.reindex(d.index).dropna()
    if len(z) < 3: continue
    adj = (d.close * unit).reindex(z.index); hi = (d.high * unit).reindex(z.index); lo = (d.low * unit).reindex(z.index)
    ok = (z >= lo*0.98) & (z <= hi*1.02)   # gia that nam trong bien do ngay (neu du lieu khong dieu chinh)
    rows.append(dict(ma=m, n=len(z), ty_le_that_chia_dieu_chinh=float((z / adj).median()), pct_ngay_khop_bien_do=float(ok.mean())))
R = pd.DataFrame(rows); R.to_csv("out/gia_that_vs_dieu_chinh_2018.csv", index=False)
print("so ma:", len(R)); print(R.ty_le_that_chia_dieu_chinh.describe(percentiles=[.1, .25, .5, .75, .9]).round(2))
print("ma co ty le > 1,1:", int((R.ty_le_that_chia_dieu_chinh > 1.1).sum()), "| > 1,5:", int((R.ty_le_that_chia_dieu_chinh > 1.5).sum()), "| > 3:", int((R.ty_le_that_chia_dieu_chinh > 3).sum()))
print(R.sort_values("ty_le_that_chia_dieu_chinh", ascending=False).head(8).round(2).to_string())
for m in ["HPG", "VNM", "SSI", "FLC", "MWG", "VIC"]:
    print(m, R[R.ma == m].round(2).to_dict("records"))
# Kiem 2: ma co gia dong cua lon nhat < 1000 (bi nhan 1000 khi tinh gia tri)
small = []
for f in os.listdir(D):
    d = pd.read_csv(D + f)
    if d.close.max() < 1000: small.append((f[:-4], round(d.close.max(), 2), round(d.close.iloc[-1], 2)))
print("ma co gia max < 1000 (don vi nghin?):", len(small), small[:15])
