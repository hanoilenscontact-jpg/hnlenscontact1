"""S0 (52 tuan, 20 ma, thay 2 ma/tuan, MA40 bo dan): ma bo lo vs ma mua moi; va danh muc giu du top 20 moi tuan. 04/12/2026 toi."""
import sys, os
sys.path.insert(0, "/home/claude/s0")
import numpy as np, pandas as pd
import factor_lab as fl, daily_exec as de, exit_rules as er, er2
from vn_gate import swing_gate
N = 20; data = os.environ.get("DATA", "/home/claude/repo/data"); rule = "W-FRI"
idx = pd.read_csv(f"{data}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"][:fl.END]
days = idx["2012-01-01":].index
wk_full = idx.resample(rule).last().dropna(); weeks = wk_full["2012-01-01":].index
C, HI, LIQ, TL, sup = {}, {}, {}, {}, {}
for f in os.listdir(f"{data}/stocks_long"):
    d = fl.load(f"{data}/stocks_long/{f}")
    if len(d) < 60: continue
    s = f[:-4]
    w = d.resample(rule).agg({"high": "max", "low": "min", "close": "last"}).dropna()
    C[s], HI[s] = w["close"], w["high"]
    LIQ[s] = d["value"].rolling(20).mean().resample(rule).last()
    TL[s] = swing_gate(w, k=2); sup[s] = er.weekly_support(w)
R = lambda D: pd.DataFrame(D).reindex(weeks)
C, HI, LIQ, TL = R(C), R(HI), R(LIQ), R(TL)
SUP = R(sup); SUP.index = SUP.index + pd.Timedelta(days=1)
O, Cl = de.daily_panels([f"{data}/stocks_long"], days)
u = pd.read_csv(f"{data}/universe_history.csv")
lim = {r.symbol: de.LIMIT.get(str(r.exchange).strip(), 0.07) for r in u.itertuples()}
sc = C / HI.rolling(52, min_periods=52).max(); elig = (LIQ >= 1e9) & C.notna()
ok40 = (wk_full >= wk_full.rolling(40).mean()).reindex(weeks).fillna(True)
print("loaded", flush=True)

def tg_shrink(k_above=2, k=2, topn=N):
    cur, out, prev = set(), {}, set()
    for t in C.index:
        s = sc.loc[t][elig.loc[t]].dropna()
        if len(s) < 2 * N: cur = set()
        else:
            cur = {x for x in cur if x in s.index}
            if ok40.loc[t]:
                if not cur or k_above >= topn: cur = set(s.nlargest(topn).index)
                else:
                    cur -= set(s[list(cur)].nsmallest(k_above).index)
                    for x in s.sort_values(ascending=False).index:
                        if len(cur) >= topn: break
                        cur.add(x)
            else:
                if cur: cur -= set(s[list(cur)].nsmallest(k).index)
        tl = TL.loc[t]; o = {x for x in cur if tl.get(x, 0) == 1}
        if not ok40.loc[t]: o &= prev
        out[t] = o; prev = o
    return out

S0 = tg_shrink(2); FULL = tg_shrink(20)

def stats(rets, expo, a="2016-01-01"):
    r = rets[rets.index >= a]; eq = (1+r).cumprod()
    yrs = (r.index[-1]-r.index[0]).days/365.25
    cagr = eq.iloc[-1]**(1/yrs)-1; dd = (eq/eq.cummax()-1).min()
    sh = r.mean()/r.std()*np.sqrt(250)
    return dict(CAGR=round(cagr*100, 2), sut=round(dd*100, 1), Sharpe=round(sh, 2), von_dung=round(expo[expo.index >= a].mean()*100, 0))
res = {}
for nm, tg in [("S0", S0), ("Giu du top20 moi tuan", FULL)]:
    for cost in (0.0015, 0.002):
        er2.COST = cost
        r, e = er2.simulate(days, O, Cl, tg, lim, SUP, rule_floor=True)
        res[(nm, cost)] = (r, e)
        print(nm, cost, "2016-26", stats(r, e), "| 2013-26", stats(r, e, "2013-01-01"), flush=True)
yr = {}
for k, (r, e) in res.items():
    y = (1+r).groupby(r.index.year).prod()-1; yr[f"{k[0]} phi {k[1]*100:.2f}%/chieu"] = y*100
    yr[f"von dung {k[0]} phi {k[1]*100:.2f}"] = e.groupby(e.index.year).mean()*100
Y = pd.DataFrame(yr).loc[2013:2026]
vn = idx.resample("YE").last().pct_change()*100; vn.index = vn.index.year; Y["VN-Index"] = vn.reindex(Y.index)
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 30)
print(Y.round(1).to_string()); Y.to_csv("s0_tung_nam.csv")

# ---- su kien: ma moi mua vs ma bo lo (moi lot top 20, qua trendline, S0 khong mua) ----
Cf = Cl.ffill(); dl = list(days); dpos = {d: i for i, d in enumerate(dl)}
dser = pd.Series(days, index=days)
def exec_day(wk):
    x = dser[(dser <= wk) & (dser > wk - pd.Timedelta(days=7))]
    if len(x) and dpos[x.iloc[-1]]+1 < len(dl): return dpos[x.iloc[-1]]+1
    return None
H20 = 20
rows = []; prev_sig, prev_s0 = set(), set()
for t in C.index:
    s = sc.loc[t][elig.loc[t]].dropna()
    tl = TL.loc[t]
    sig = {x for x in s.nlargest(N).index if tl.get(x, 0) == 1} if (len(s) >= 2*N and ok40.loc[t]) else set()
    s0 = S0[t]; e = exec_day(t)
    if e is None or e+H20-1 >= len(dl) or t < pd.Timestamp("2013-01-01"):
        prev_sig, prev_s0 = sig, s0; continue
    # ro: moi ma du dieu kien thanh khoan trong tuan
    univ = [x for x in s.index if x in O.columns]
    ent = O.iloc[e][univ]; ex = Cf.iloc[e+H20-1][univ]; prc = Cf.iloc[e-1][univ]
    lim_s = pd.Series({x: lim.get(x, 0.07) for x in univ})
    okfill = ent.notna() & (ent < prc*(1+lim_s)*0.997)
    rr = (ex/ent-1-0.003).where(okfill)
    nen_t = rr.mean()
    for x in s0 - prev_s0:
        if x in rr.index and pd.notna(rr[x]): rows.append(dict(tuan=t, ma=x, loai="mua_moi", r=rr[x], x=rr[x]-nen_t))
    for x in (sig - s0) - prev_sig:
        if x in rr.index and pd.notna(rr[x]): rows.append(dict(tuan=t, ma=x, loai="bo_lo", r=rr[x], x=rr[x]-nen_t))
    prev_sig, prev_s0 = sig, s0
E = pd.DataFrame(rows); E["nam"] = E.tuan.dt.year
def tab(E):
    out = []
    for y in range(2013, 2027):
        z = E[E.nam == y]; a, b = z[z.loai == "mua_moi"], z[z.loai == "bo_lo"]
        out.append(dict(nam=y, mua_moi=len(a), bo_lo=len(b), lai_tb_mua=a.r.mean()*100, lai_tb_bo_lo=b.r.mean()*100,
                        lai_tv_mua=a.r.median()*100, lai_tv_bo_lo=b.r.median()*100, hon_ro_mua=a.x.mean()*100, hon_ro_bo_lo=b.x.mean()*100,
                        cu_lon_mua=(a.r >= .15).mean()*100 if len(a) else np.nan, cu_lon_bo_lo=(b.r >= .15).mean()*100 if len(b) else np.nan))
    return pd.DataFrame(out).set_index("nam")
T = tab(E); print(T.round(2).to_string()); T.to_csv("s0_bo_lo_tung_nam.csv"); E.to_csv("s0_su_kien.csv", index=False)
a, b = E[E.loai == "mua_moi"], E[E.loai == "bo_lo"]
print("Tong: mua moi", len(a), "TB", round(a.r.mean()*100, 2), "TV", round(a.r.median()*100, 2), "cu lon", round((a.r >= .15).mean()*100, 1),
      "| bo lo", len(b), "TB", round(b.r.mean()*100, 2), "TV", round(b.r.median()*100, 2), "cu lon", round((b.r >= .15).mean()*100, 1))
pd.to_pickle(res, "s0_res.pkl")
