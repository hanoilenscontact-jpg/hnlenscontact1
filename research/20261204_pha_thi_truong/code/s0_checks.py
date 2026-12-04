import io, contextlib
src = open("s0_missed.py").read().split("def stats(")[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
import numpy as np, pandas as pd
# (a) ETF va san trong danh muc S0
uex = u.set_index("symbol")["exchange"].astype(str).str.upper().to_dict()
rows = []
for t, s in S0.items():
    if t < pd.Timestamp("2013-01-01"): continue
    for x in s: rows.append(dict(tuan=t, ma=x, etf=x.startswith(("E1VF", "FUE", "FUC")), san=uex.get(x, "?")))
P = pd.DataFrame(rows); P["nam"] = P.tuan.dt.year
print("(a) vi the-tuan S0 2013-2026:", len(P), "| ETF:", int(P.etf.sum()), f"({P.etf.mean()*100:.1f}%)", "| ma ETF:", sorted(P[P.etf].ma.unique()))
print("    theo san hien tai (%):", (P.san.value_counts(normalize=True)*100).round(1).to_dict())
print("    ETF theo nam:", P[P.etf].groupby("nam").size().to_dict())
# (b) lo 100 cp voi von 200 trieu va 1 ty (20 ma -> moi ma 1/20)
dl = list(days); dpos = {d: i for i, d in enumerate(dl)}
dser = pd.Series(days, index=days)
def exec_day(wk):
    x = dser[(dser <= wk) & (dser > wk - pd.Timedelta(days=7))]
    return dpos[x.iloc[-1]]+1 if len(x) and dpos[x.iloc[-1]]+1 < len(dl) else None
out = []
for t, s in S0.items():
    if t < pd.Timestamp("2024-01-01"): continue
    e = exec_day(t)
    if e is None: continue
    for x in s:
        px = O.iloc[e].get(x, np.nan)
        if pd.isna(px): continue
        vnd = px*1000 if px < 1000 else px
        for von in (200e6, 1e9):
            tgt = von/20; sh = np.floor(tgt/(vnd*100))*100
            out.append(dict(von=von, gia=vnd, ty_le=sh*vnd/tgt))
B = pd.DataFrame(out)
for von, z in B.groupby("von"):
    print(f"(b) von {von/1e6:.0f} trieu, moi ma {von/20/1e6:.0f} trieu (2024-2026, {len(z)} vi the-tuan): khong mua noi 1 lo: {(z.ty_le == 0).mean()*100:.1f}% | mua < 80% so tien: {(z.ty_le < .8).mean()*100:.1f}% | trung vi ty le mua duoc: {z.ty_le.median()*100:.0f}% | trung binh: {z.ty_le.mean()*100:.0f}%")
print("    gia trung vi cac ma S0 2024-2026:", round(B.gia.median()), "dong")
# (c) tuong quan S0 va Ban 4
s0r = pd.read_pickle("s0_res.pkl")[("S0", 0.0015)][0]
s0eq = (1+s0r).cumprod()
b4 = pd.read_pickle("b4_runs.pkl")
m = lambda s: s.resample("ME").last().pct_change()
M = pd.DataFrame({"S0": m(s0eq), "B4_goc": m(b4["Ban 4 goc"]), "B4_thuc_te": m(b4["Ban 4 thuc te hon (9b)"]), "ETF_VN30": m(b4["ETF VN30"])}).loc["2013-02":]
print("(c) tuong quan lai thang 2013-2026:"); print(M.corr().round(2).to_string())
y = lambda s: s.resample("YE").last().pct_change()*100
Yr = pd.DataFrame({"S0": y(s0eq), "B4_thuc_te": y(b4["Ban 4 thuc te hon (9b)"]), "ETF_VN30": y(b4["ETF VN30"])})
Yr.index = Yr.index.year; print(Yr.loc[2013:2026].round(1).to_string())
# thang ca hai cung lo
mm = M.dropna(subset=["S0", "B4_thuc_te"])
print("    so thang ca hai cung lo > 3%:", int(((mm.S0 < -.03) & (mm.B4_thuc_te < -.03)).sum()), "/ thang S0 lo > 3%:", int((mm.S0 < -.03).sum()))
