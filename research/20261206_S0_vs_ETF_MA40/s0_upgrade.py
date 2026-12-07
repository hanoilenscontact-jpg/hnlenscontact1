"""S0 chuan sua + N1..N4 (LUAT_CHOT_TRUOC_S0_nang_cap.md)."""
import io, contextlib
src = open("s0_missed.py").read().split("S0 = tg_shrink(2)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
ISETF = lambda x: x.startswith(("E1VF", "FUE", "FUC"))

def tg(etf_cap=False):
    cur, out, prev = set(), {}, set()
    def fill(cur, s):
        for x in s.sort_values(ascending=False).index:
            if len(cur) >= N: break
            if x in cur: continue
            if etf_cap and ISETF(x) and any(ISETF(y) for y in cur): continue
            cur.add(x)
        return cur
    for t in C.index:
        s = sc.loc[t][elig.loc[t]].dropna()
        if len(s) < 2 * N: cur = set()
        else:
            cur = {x for x in cur if x in s.index}
            if ok40.loc[t]:
                if cur: cur -= set(s[list(cur)].nsmallest(2).index)
                cur = fill(cur, s)
            else:
                if cur: cur -= set(s[list(cur)].nsmallest(2).index)
        tl = TL.loc[t]; o = {x for x in cur if tl.get(x, 0) == 1}
        if not ok40.loc[t]: o &= prev
        out[t] = o; prev = o
    return out

import os as _os
if _os.environ.get("LIMHIST"):
    _ls = pd.read_csv(f"{data}/lich_su_san.csv", parse_dates=["tu_ngay", "den_ngay"])
    _LS = {}
    for r_ in _ls.itertuples():
        _LS.setdefault(r_.symbol, []).append((r_.tu_ngay, r_.den_ngay, de.LIMIT.get(str(r_.exchange).strip(), 0.07)))
    def LIMD(s, d):
        for a, b, v in _LS.get(s, []):
            if (pd.isna(a) or d >= a) and (pd.isna(b) or d <= b): return v
        return lim.get(s, 0.07)
def simulate(tgt, cost, fix=True):
    Cf = Cl.ffill(); last_day = Cl.apply(lambda s: s.last_valid_index())
    dser = pd.Series(days, index=days); dl = list(days); pos = {d: i for i, d in enumerate(dl)}
    plan = {}
    for wk, tg_ in tgt.items():
        x = dser[(dser <= wk) & (dser > wk - pd.Timedelta(days=7))]
        if len(x) and pos[x.iloc[-1]]+1 < len(dl): plan[dl[pos[x.iloc[-1]]+1]] = (tg_, bool(ok40.loc[wk]))
    held, pb, ps, stopped = set(), set(), set(), set(); rets, expo = [0.0], [0.0]
    if os.environ.get("LIMHIST"):
        lo = lambda s: LIMD(s, d)
    else:
        lo = lambda s: lim.get(s, 0.07)
    for i in range(1, len(dl)):
        d, prev = dl[i], dl[i-1]
        if d in plan:
            tg_, ok = plan[d]; stopped = set(); ps = held - tg_; pb = tg_ - held
            if fix and not ok: pb = set()
        for s in list(held):
            if last_day[s] is not None and d > last_day[s]: held.discard(s); ps.discard(s)
        r, tr, sold, bought = 0.0, 0, {}, {}
        for s in list(ps):
            if s not in held: ps.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or px <= ref*(1-lo(s))*1.003: continue
            sold[s] = px; held.discard(s); ps.discard(s); tr += 1
        for s in list(pb):
            if s in stopped: pb.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref) or px >= ref*(1+lo(s))*0.997: continue
            bought[s] = px; pb.discard(s); tr += 1
        for s in held:
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if not pd.isna(c) and not pd.isna(cp): r += (c/cp-1)/N
        for s, px in sold.items(): r += (px/Cf.at[prev, s]-1)/N
        for s, px in bought.items(): r += (Cl.at[d, s]/px-1)/N; held.add(s)
        r -= tr*cost/N; rets.append(r); expo.append(len(held)/N)
        for s in list(held):
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if pd.isna(c) or pd.isna(cp): continue
            if c <= cp*(1-lo(s))*1.003: ps.add(s); stopped.add(s); pb.discard(s)
    return pd.Series(rets, index=days), pd.Series(expo, index=days)

DR = lambda rate: (1+rate)**(1/250)-1
def stat(r, a, b):
    x = r[(r.index >= a) & (r.index <= b)]; eq = (1+x).cumprod(); yrs = (x.index[-1]-x.index[0]).days/365.25
    return round((eq.iloc[-1]**(1/yrs)-1)*100, 2), round(((eq/eq.cummax())-1).min()*100, 1), round(x.mean()/x.std()*np.sqrt(250), 2)
def yearly(r, e=None):
    y = (1+r).groupby(r.index.year).prod()-1
    dd = r.groupby(r.index.year).apply(lambda z: (((1+z).cumprod()/(1+z).cumprod().cummax())-1).min())
    out = pd.DataFrame({"lai": y*100, "sut": dd*100})
    if e is not None: out["von_dung"] = e.groupby(e.index.year).mean()*100
    return out.loc[2013:2026]

R = {}
R["S0 goc (phi 0,15%)"] = simulate(tg(False), 0.0015, fix=False)
r0, e0 = simulate(tg(False), 0.002, fix=True); R["S0 sua"] = (r0, e0)
R["N1 toi da 1 ETF"] = simulate(tg(True), 0.002, fix=True)
for rate in (0.03, 0.04, 0.05):
    R[f"N2 S0 sua + lai {int(rate*100)}%"] = (r0 + (1-e0)*DR(rate), e0)
# N4 vol scaling
sig = r0.rolling(60).std()
wk_end = [d for d in r0.index if d in set(pd.Series(r0.index, index=r0.index).groupby(r0.index.to_period("W-FRI")).max())]
m = pd.Series(np.nan, index=r0.index); hist = []; cur_m = 1.0; mser = {}
wk_set = set(wk_end)
for i, d in enumerate(r0.index):
    mser[d] = cur_m
    if d in wk_set and not np.isnan(sig.loc[d]):
        hist.append(sig.loc[d]); tgt_ = np.median(hist)
        cur_m = min(1.0, tgt_/sig.loc[d]) if sig.loc[d] > 0 else 1.0
mm = pd.Series(mser)
r4 = mm*r0 - 0.002*mm.diff().abs().fillna(0); e4 = mm*e0
R["N4 giam ty trong khi bien dong"] = (r4, e4)
# N3 ghep
b4 = pd.read_pickle("b4_runs.pkl")
def ghep(ra, rb):
    idx_ = ra.index.intersection(rb.index); ra, rb = ra.reindex(idx_).fillna(0), rb.reindex(idx_).fillna(0)
    A = B = 0.5; out = []; yr = None
    for d in idx_:
        if yr is not None and d.year != yr: tot = A+B; A = B = tot/2
        yr = d.year; tot0 = A+B; A *= 1+ra[d]; B *= 1+rb[d]; out.append((A+B)/tot0-1)
    return pd.Series(out, index=idx_)
rb0 = b4["Ban 4 thuc te hon (9b)"].pct_change().fillna(0)
rb4 = b4["9b + lai tien nham roi 4%/nam (minh hoa)"].pct_change().fillna(0)
R["Ban 4 thuc te"] = (rb0, None); R["Ban 4 thuc te + lai 4%"] = (rb4, None)
R["N3 ghep 50/50"] = (ghep(r0, rb0), None)
R["N3 ghep 50/50 + lai 4%"] = (ghep(r0 + (1-e0)*DR(0.04), rb4), None)

pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40)
S = []
for k, (r, e) in R.items():
    row = {"chien_luoc": k}
    for lab, a, b in [("13-19", "2013-01-01", "2019-12-31"), ("20-26", "2020-01-01", "2026-12-31"), ("13-26", "2013-01-01", "2026-12-31")]:
        c, dd, sh = stat(r, a, b); row[f"lai_{lab}"] = c; row[f"sut_{lab}"] = dd; row[f"Sharpe_{lab}"] = sh
    S.append(row)
S = pd.DataFrame(S).set_index("chien_luoc"); print(S.to_string())
Y = pd.concat({k: yearly(r, e)["lai"] for k, (r, e) in R.items()}, axis=1)
D = pd.concat({k: yearly(r, e)["sut"] for k, (r, e) in R.items()}, axis=1)
V = pd.concat({k: yearly(r, e)["von_dung"] for k, (r, e) in R.items() if e is not None}, axis=1)
print("\nLAI NAM"); print(Y.round(1).to_string()); print("\nSUT TRONG NAM"); print(D.round(1).to_string()); print("\nVON DUNG"); print(V.round(0).to_string())
# danh gia N1
d1 = Y["N1 toi da 1 ETF"]-Y["S0 sua"]
print("\nN1: nam >= S0 sua", int((d1 >= -1e-9).sum()), "/14; nua1", int((d1.loc[:2019] >= -1e-9).sum()), "/7; nua2", int((d1.loc[2020:] >= -1e-9).sum()), "/7; tv chenh", round(d1.median(), 2),
      "; sut te nhat", round(D["N1 toi da 1 ETF"].min(), 1), "vs", round(D["S0 sua"].min(), 1))
S.to_csv("s0_nc_tong.csv"); Y.to_csv("s0_nc_lai_nam.csv"); D.to_csv("s0_nc_sut_nam.csv"); V.to_csv("s0_nc_von_dung.csv")
