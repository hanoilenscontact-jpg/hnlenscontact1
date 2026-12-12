import time; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read())
import sys; sys.path.insert(0, "/home/claude/repo/research/20261212_ra_soat")
exec(open("/home/claude/repo/research/20261212_ra_soat/dung_lai_gia_that.py").read().split('if __name__ == "__main__":')[0])
LR = {}
for f in os.listdir(f"{data}/stocks_long"):
    s = f[:-4]
    if s not in C.columns: continue
    d = fl.load(f"{data}/stocks_long/{f}"); Fs, unit = F_series(s, d)
    LR[s] = (d["value"] * Fs).rolling(20).mean().resample(rule).last()
LIQr = pd.DataFrame(LR).reindex(index=C.index, columns=C.columns)
elig_cu = elig.copy(); elig_that = (LIQr >= 1e9) & C.notna()
print("nap", round(time.time()-t0), flush=True)
n = pd.DataFrame({"du_dieu_kien_cu": elig_cu.sum(1), "du_dieu_kien_that": elig_that.sum(1)}); n = n.groupby(n.index.year).mean().round(0).loc[2013:2026]; print(n.to_string(), flush=True)
base = simw(TG); RB = per(base); yb = yr(base)
elig = elig_that; TGr = tg2(sc52, A); xr = simw(TGr); RR = per(xr); yrr = yr(xr)
print("MOC (thanh khoan tinh tu gia dieu chinh)", RB); print("S0+A thanh khoan THAT", RR)
Y = pd.DataFrame({"cu": yb, "thanh_khoan_that": yrr}).loc[2013:2026].round(1); print(Y.to_string())
# ma duoc mua: bao nhieu % la ma truoc day khong du dieu kien
newb = sum(len(v - TG.get(k, set())) for k, v in TGr.items()); print("so lan-ma trong danh muc moi khong co trong danh muc cu:", newb, "/", sum(len(v) for v in TGr.values()))
pd.to_pickle({"LIQr": LIQr, "xr": xr, "base": base}, "out/s0a_thanh_khoan_that.pkl"); Y.to_csv("out/s0a_thanh_khoan_that_nam.csv"); n.to_csv("out/so_ma_du_dieu_kien_s0.csv")
