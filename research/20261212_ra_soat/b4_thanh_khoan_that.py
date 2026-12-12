import time; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_b4.py").read())
exec(open("/home/claude/repo/research/20261212_ra_soat/dung_lai_gia_that.py").read().split('if __name__ == "__main__":')[0])
VR_ = {}
for s in syms:
    try: d = fl.load(files[s])
    except Exception: continue
    Fs, unit = F_series(s, d); VR_[s] = d["value"] * Fs
Vr = pd.DataFrame(VR_).reindex(index=days, columns=syms); LIQr = Vr.rolling(20, min_periods=15).mean()
ELIGr = HOSE & (LIQr >= LIQ_MIN) & C.notna() & (n_obs >= 220)
print("nap", round(time.time()-t0), flush=True)
n = pd.DataFrame({"du_dieu_kien_cu": ELIG.sum(1), "du_dieu_kien_that": ELIGr.sum(1)}); n = n.groupby(n.index.year).mean().round(0).loc[2013:2026]; print(n.to_string(), flush=True)
B4r = B4 & ~ELIG | ELIGr   # placeholder (khong dung)
src = open("/home/claude/repo/research/20261209_goc_S0A_Ban4/goc_b4.py").read()
cond = src.split("B4 = ELIG & ")[1].split("\n")[0]
B4r = eval("ELIGr & " + cond)
d0 = trades(B4); dr = trades(B4r)
y0, R0 = summ(accx(prep(d0))); y1, R1 = summ(accx(prep(dr)))
print("Ban 4 cu", R0, len(d0)); print("Ban 4 thanh khoan THAT", R1, len(dr))
print(pd.DataFrame({"cu": y0, "thanh_khoan_that": y1}).loc[2013:2026].round(1).to_string())
pd.DataFrame({"cu": y0, "thanh_khoan_that": y1}).to_csv("/home/claude/repo/research/20261212_ra_soat/out/b4_thanh_khoan_that_nam.csv"); n.to_csv("/home/claude/repo/research/20261212_ra_soat/out/so_ma_du_dieu_kien_b4.csv")
