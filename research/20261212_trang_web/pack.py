import os, sys, json, gzip, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/s0"); import factor_lab as fl
exec(open("/home/claude/repo/research/20261212_ra_soat/dung_lai_gia_that.py").read().split('if __name__ == "__main__":')[0])
D = "/home/claude/data_gop/"; OUT = "/home/claude/web/data/"; os.makedirs(OUT, exist_ok=True)
vn = pd.read_csv(D + "VNINDEX.csv", parse_dates=["date"]).drop_duplicates("date").set_index("date").sort_index()
cal = vn.index[vn.index >= "2011-01-01"]; NC = len(cal)
EXC = {"HOSE": 0, "HNX": 1, "UPCOM": 2, "UPCoM": 2}
LS = pd.read_csv(D + "lich_su_san.csv", keep_default_na=False, na_values={"tu_ngay": [""], "den_ngay": [""]}, parse_dates=["tu_ngay", "den_ngay"])
U = pd.read_csv(D + "universe_history.csv", keep_default_na=False); ucur = {r.symbol: EXC.get(str(r.exchange).strip(), 0) for r in U.itertuples()}
LSg = {s: g for s, g in LS.groupby("symbol")}
syms = open("ds_ma.txt").read().split()
meta, blobs = [], []
for s in syms:
    d = fl.load(D + "stocks_long/" + s + ".csv"); unit = 1000 if d.close.max() < 1000 else 1
    Fs, _ = F_series(s, d)
    d = d.reindex(cal); Fs = Fs.reindex(cal)
    ok = d.close.notna().values
    if not ok.any(): continue
    i0, i1 = int(np.argmax(ok)), int(len(ok) - 1 - np.argmax(ok[::-1])); z = d.iloc[i0:i1+1]; F = Fs.iloc[i0:i1+1].ffill().fillna(1.0).values
    c = z.close.ffill().values * unit; n = len(z)
    ci = np.round(c * 100).astype(np.int64); dc = np.diff(ci, prepend=0).astype(np.int32)            # gia dong cua x100, sai phan
    def rel(x):  # chenh lech so voi gia dong cua, don vi 0,01 dong, chinh xac (v2)
        xi = np.round(x.values * unit * 100); r = xi - ci; r[~np.isfinite(xi)] = -2147483648; return r.astype(np.int32)
    o, h, l = rel(z.open), rel(z.high), rel(z.low)
    v = np.nan_to_num(z.volume.values, nan=0).clip(0, 4.29e9).astype(np.uint32)
    has = z.close.notna().values.astype(np.uint8)            # 1 = co giao dich that phien do
    ex = np.full(n, ucur.get(s, 3), np.uint8)
    for r in LSg.get(s, pd.DataFrame()).itertuples() if s in LSg else []:
        a = 0 if pd.isna(r.tu_ngay) else int(np.searchsorted(cal[i0:i1+1], r.tu_ngay)); b = n if pd.isna(r.den_ngay) else int(np.searchsorted(cal[i0:i1+1], r.den_ngay, side="right"))
        ex[a:b] = EXC.get(str(r.exchange).strip(), 0)
    f32 = F.astype(np.float32)
    blobs.append(dc.tobytes() + o.tobytes() + h.tobytes() + l.tobytes() + v.tobytes() + f32.tobytes() + has.tobytes() + ex.tobytes())
    meta.append([s, i0, n])
# VN-Index
z = vn.reindex(cal); vblob = np.round(z.close.ffill().values * 100).astype(np.int64)
# chia nhom file ~ duoi 25 MB nen
parts, cur, sz = [], [], 0
for m, b in zip(meta, blobs):
    cur.append((m, b)); sz += len(b)
    if sz > 26e6: parts.append(cur); cur, sz = [], 0
if cur: parts.append(cur)
index = {"lich": [x.strftime("%Y-%m-%d") for x in cal], "vnindex_x100": vblob.tolist(), "files": [], "bo_cuc": "dc:int32 x n (close*100 sai phan) | open,high,low: int32 x n (gia x100 tru close x100, -2147483648 = thieu) | volume: uint32 | F gia that/gia dieu chinh: float32 | co_gd: uint8 | san: uint8 (0 HOSE 1 HNX 2 UPCOM 3 khong ro)"}
for k, P in enumerate(parts):
    raw = b"".join(b for _, b in P); off, ms = 0, []
    for m, b in P: ms.append(m + [off]); off += len(b)
    fn = f"gia_{k}.bin.gz"; open(OUT + fn, "wb").write(gzip.compress(raw, 9))
    index["files"].append({"file": fn, "ma": ms}); print(fn, len(P), "ma", round(len(raw)/1e6, 1), "MB ->", round(os.path.getsize(OUT + fn)/1e6, 1), "MB")
json.dump(index, open(OUT + "index.json", "w"), separators=(",", ":")); print("index.json", round(os.path.getsize(OUT + "index.json")/1e6, 2), "MB; lich", NC, "phien", cal[0].date(), "->", cal[-1].date())
