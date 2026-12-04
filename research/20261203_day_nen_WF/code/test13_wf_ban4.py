import sys; sys.path.insert(0, "/home/claude/rr")
import runpy, io, contextlib, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("/home/claude/rr/test8_full.py")
t1 = g["t1"]; C, H, L = t1.C, t1.H, t1.L
pct = C / H.rolling(250, min_periods=200).max()
VR = t1.VR; clv = (C - L) / (H - L); ma = lambda k: C.rolling(k).mean()
base = (clv >= .65) & (clv <= .85) & (C > C.shift(1)) & (ma(5) > ma(20)) & (t1.sc >= 2) & t1.U & t1.VNIup & t1.gapok
vni = pd.read_pickle("bang_chung_full.pkl")[1]
P_GRID = [0, .75, .80, .85, .88, .90, .95]; V_GRID = [1.0, 1.15, 1.3]
yrs = list(range(2013, 2027))
ACC, HR, NL = {}, {}, {}
for p in P_GRID:
    for v in V_GRID:
        cand = base & (VR >= v) & ((pct >= p) if p > 0 else True)
        d = g["lst"](t1.pick(cand), "ATO"); d["nen"] = g["nen_ato"].reindex(d.ngay).values; d["x"] = d.r - d.nen
        ay, _ = g["account"](d)
        ACC[(p, v)] = ay.reindex(yrs).fillna(0)
        gr = d.groupby("nam"); HR[(p, v)] = (gr.x.sum(), gr.size())
        NL[(p, v)] = len(d)
        print(p, v, len(d), round(((1 + ACC[(p, v)]).prod() ** (1 / 13.9) - 1) * 100, 2), flush=True)
A = pd.DataFrame(ACC)   # index nam, cot (p,v)
def pick_best(Y, how):
    prev = [y for y in yrs if y < Y]
    if how == "tk":
        s = (1 + A.loc[prev]).prod()
    else:
        s = pd.Series({k: HR[k][0].reindex(prev).sum() / max(HR[k][1].reindex(prev).sum(), 1) for k in A.columns})
    return s.idxmax()
rows = []
for Y in range(2016, 2027):
    k1 = pick_best(Y, "tk"); k2 = pick_best(Y, "hr")
    rows.append((Y, k1, A.at[Y, k1] * 100, k2, A.at[Y, k2] * 100, A.at[Y, (.88, 1.0)] * 100, A.at[Y, (0, 1.3)] * 100, vni.get(Y, np.nan)))
W = pd.DataFrame(rows, columns=["nam", "chon_theo_TK", "WF_TK", "chon_theo_hon_ro", "WF_hon_ro", "Ban4", "V5", "VNI"])
pd.set_option("display.width", 250); print(W.round(1).to_string(index=False))
cg = lambda s: (((1 + s / 100).prod()) ** (1 / len(s)) - 1) * 100
print("2016-2026 /nam: WF_TK %.1f  WF_hon_ro %.1f  Ban4 %.1f  V5 %.1f  VNI %.1f" % tuple(cg(W[c]) for c in ["WF_TK", "WF_hon_ro", "Ban4", "V5", "VNI"]))
# do nhay
cg2 = lambda s: (((1 + s).prod()) ** (1 / len(s)) - 1) * 100
S1 = pd.DataFrame({(p, v): cg2(A.loc[2013:2018, (p, v)]) for p in P_GRID for v in V_GRID}, index=[0]).T[0].unstack()
S2 = pd.DataFrame({(p, v): cg2(A.loc[2019:2026, (p, v)]) for p in P_GRID for v in V_GRID}, index=[0]).T[0].unstack()
print("\nDo nhay 2013-18 (hang = nguong dinh, cot = VR)\n", S1.round(1)); print("\nDo nhay 2019-26\n", S2.round(1))
pd.to_pickle((A, W, S1, S2, NL), "t13.pkl")
