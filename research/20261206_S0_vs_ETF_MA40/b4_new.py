"""Ban 4 thuc te (du lieu moi, HOSE theo lich_su_san) + Phep 1 (loc bang top 20 S0). Chay voi cwd=/home/claude/rr."""
import sys; sys.path.insert(0, "/home/claude/vn/research/20261204_pha_thi_truong/code")
from h_common import *
import pickle
RD = "/home/claude/repo2/data"; Cv = C.values
ls = pd.read_csv(f"{RD}/lich_su_san.csv", parse_dates=["tu_ngay", "den_ngay"]).dropna(subset=["symbol"])
Hm = pd.DataFrame(False, index=cal, columns=C.columns)
for r in ls[ls.exchange == "HOSE"].itertuples():
    if r.symbol in Hm.columns:
        Hm.loc[(cal >= r.tu_ngay) & ((cal <= r.den_ngay) if pd.notna(r.den_ngay) else True), r.symbol] = True
U2 = (t1.val20 >= 3e9) & C.notna() & Hm
B4R = (clv >= .65)&(clv <= .85)&(C > C.shift(1))&(ma(5) > ma(20))&(t1.sc >= 2)&U2&t1.VNIup&(VR >= 1.0)&(pct >= .88)
gap_next = (O.shift(-1)/C-1)
def floor_exit(d):
    d = d.copy()
    for k, x in enumerate(d.itertuples()):
        j, ri = int(x.j), int(x.ri)
        if ri >= n or np.isnan(Cv[ri, j]) or Cv[ri, j] > Ca[ri-1, j]*0.93*1.003: continue
        e = ri+1
        while e < n and (np.isnan(Oa[e, j]) or Oa[e, j] <= Ca[e-1, j]*0.93*1.003): e += 1
        if e >= n: continue
        d.at[k, "ri"] = e; d.at[k, "px"] = Oa[e, j]; d.at[k, "r"] = Oa[e, j]/x.gv-1-COST
    return d
def acct(d, cost=0.004):
    ev = {}
    for x in d.itertuples(): ev.setdefault(int(x.vi), []).append(x)
    eq = np.ones(n); cash = 1.0; op = []
    for i in range(n):
        for x in ev.get(i, []):
            if len(op) >= 10 or any(p["j"] == int(x.j) for p in op): continue
            tot = cash+sum(p["amt"]*Ca[i-1, p["j"]]/p["gv"] for p in op); amt = min(0.1*tot, cash)
            if amt <= 1e-12: continue
            op.append(dict(amt=amt, j=int(x.j), gv=x.gv, ri=int(x.ri), px=x.px)); cash -= amt
        keep = []
        for p in op:
            if i == p["ri"]: cash += p["amt"]*(p["px"]/p["gv"]-cost)
            else: keep.append(p)
        op = keep
        eq[i] = cash+sum(p["amt"]*Ca[i, p["j"]]/p["gv"] for p in op if i < p["ri"])
    s = pd.Series(eq, index=cal)
    y = s.resample("YE").last().pct_change(); y.index = y.index.year
    def cg(a, b="2026-12-31"):
        z = s[(s.index >= a) & (s.index <= b)]; return ((z.iloc[-1]/z.iloc[0])**(365.25/(z.index[-1]-z.index[0]).days)-1)*100
    return y.reindex(YRS)*100, cg("2013-01-01"), cg("2023-01-01"), (s[s.index >= "2013-01-01"]/s[s.index >= "2013-01-01"].cummax()-1).min()*100
pk = t1.pick(B4R); pk["gap"] = [gap_next.at[x.ngay, x.ma] for x in pk.itertuples()]
d0 = floor_exit(trades(pk[pk.gap < 0.068][["ngay", "ma"]]))
# top 20 S0 tuan da dong truoc ngay tin hieu
W = C.resample("W-FRI").agg("last"); HW = t1.H.resample("W-FRI").max()
LIQ = t1.val20.resample("W-FRI").last() if hasattr(t1, "val20") else None
L20 = (t1.C*0).add(1)  # placeholder
val = pickle.load(open("panel.pkl", "rb"))["P"]["value"].rolling(20).mean().resample("W-FRI").last()
sc = W / HW.rolling(52, min_periods=52).max(); el = (val >= 1e9) & W.notna()
top = {t: set(sc.loc[t][el.loc[t]].dropna().nlargest(20).index) for t in sc.index}
wks = sc.index
def in_top(dt, ma_):
    k = wks.searchsorted(dt) - 1      # tuan ket thuc truoc ngay tin hieu
    return k >= 0 and ma_ in top[wks[k]]
d0["top20"] = [in_top(x.ngay, x.ma) for x in d0.itertuples()]
print("Ban 4 thuc te (du lieu moi):", len(d0), "lenh; trong top20:", int(d0.top20.sum()))
ys = pd.DataFrame({"giu_n": d0[d0.top20].groupby("nam").size(), "giu_tv": d0[d0.top20].groupby("nam").r.median()*100,
                   "bo_n": d0[~d0.top20].groupby("nam").size(), "bo_tv": d0[~d0.top20].groupby("nam").r.median()*100}).reindex(YRS)
ys["giu_tot_hon"] = ys.giu_tv > ys.bo_tv
print(ys.round(2).to_string()); print("nam lenh giu tot hon:", int(ys.giu_tot_hon.sum()), "/14")
rng = np.random.default_rng(7)
def jit(d, k=200):
    out = []
    for _ in range(k):
        out.append(acct(d[rng.random(len(d)) > 0.05].reset_index(drop=True)))
    Y = pd.DataFrame([o[0] for o in out]); return Y.median(), np.median([o[1] for o in out]), np.median([o[2] for o in out]), np.median([o[3] for o in out])
B = jit(d0); F = jit(d0[d0.top20].reset_index(drop=True))
print("Goc  : CAGR %.2f, 23-26 %.2f, sut %.1f" % B[1:]); print("Loc  : CAGR %.2f, 23-26 %.2f, sut %.1f" % F[1:])
print(pd.DataFrame({"goc": B[0], "loc": F[0]}).round(1).T.to_string())
nb = d0[~d0.top20].groupby("nam").size()
pl = []
for s_ in range(50):
    r2 = np.random.default_rng(1000+s_); drop = set()
    for y_, k_ in nb.items():
        ids = d0.index[d0.nam == y_]; drop |= set(r2.choice(ids, size=k_, replace=False))
    o = acct(d0.drop(index=list(drop)).reset_index(drop=True)); pl.append((o[1], o[2]))
pl = np.array(pl)
print("Ngau nhien: CAGR trung vi %.2f (min %.2f max %.2f); Loc hon %d/50; 23-26 trung vi %.2f" % (np.median(pl[:, 0]), pl[:, 0].min(), pl[:, 0].max(), (pl[:, 0] < F[1]).sum(), np.median(pl[:, 1])))
pickle.dump(dict(B4R=B4R), open("/home/claude/b4r_new.pkl", "wb"))
