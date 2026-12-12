# Tinh trendline v2.1 bang code Python goc (tl_v2.support_v2) tren CHINH du lieu cua trang (giai ma tu file goi) -> so voi JS
import sys, json, gzip, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/repo/research/20261212_trendline_3_diem"); from tl_v2 import support_v2
W = "/home/claude/web/data/"; ix = json.load(open(W + "index.json")); cal = pd.to_datetime(ix["lich"])
def stocks():
    for f in ix["files"]:
        raw = gzip.decompress(open(W + f["file"].replace(".txt", ".bin.gz"), "rb").read())
        for s, i0, n, off in f["ma"]:
            p = off
            def take(dt, cnt):
                nonlocal p; a = np.frombuffer(raw, dtype=dt, count=cnt, offset=p); p += a.nbytes; return a
            dc = take(np.int32, n); od = take(np.int32, n); hd = take(np.int32, n); ld = take(np.int32, n); v = take(np.uint32, n); F = take(np.float32, n); has = take(np.uint8, n); ex = take(np.uint8, n)
            ci = np.cumsum(dc.astype(np.int64)); M = -2147483648
            def px(d): x = (ci + d) / 100.0; x[d == M] = np.nan; return x
            df = pd.DataFrame({"high": px(hd), "low": px(ld), "close": ci / 100.0}, index=cal[i0:i0 + n])[has.astype(bool)]
            yield s, df
def segs_out(segs): return [[g["a"], g["b"], g["c"], g["start"], g["end"], g["het_han"], g["touch_idx"], g["m"]] for g in segs]
out = {}
for s, d in stocks():
    _, _, brk_d, sd = support_v2(np.log(d.low.values), np.log(d.close.values), 0.02, 2, 2, min_span=20, stale=120)
    w = d.resample("W-FRI").agg({"high": "max", "low": "min", "close": "last"}).dropna()
    _, _, brk_w, sw = support_v2(np.log(w.low.values), np.log(w.close.values), 0.03, 1, 2, min_span=10, stale=52)
    out[s] = {"ngay": segs_out(sd), "tuan": segs_out(sw), "nb_ngay": len(d), "nb_tuan": len(w), "tuan_ngay": [str(x.date()) for x in w.index[:3]]}
json.dump(out, open("tl_py.json", "w"), default=lambda o: int(o) if isinstance(o, np.integer) else float(o))
print("so ma", len(out), "doan ngay", sum(len(v["ngay"]) for v in out.values()), "doan tuan", sum(len(v["tuan"]) for v in out.values()))
