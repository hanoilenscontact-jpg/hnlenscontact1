"""S0+A: chi mua khi gia dong cua tren EMA5/EMA10. Luat: LUAT_CHOT_TRUOC_vuot_EMA.md"""
import io, contextlib, os, sys, pickle
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
OKA = OK["A"]; TGT = tg2(sc52, OKA)
# panel gia thap nhat
Lw = {}
for f in os.listdir(f"{data}/stocks_long"):
    d = fl.load(f"{data}/stocks_long/{f}")
    if len(d) >= 60: Lw[f[:-4]] = d["low"]
Lo = pd.DataFrame(Lw).reindex(index=days, columns=Cl.columns)
EMA = {k: Cl.ewm(span=k, adjust=False, ignore_na=True).mean().ffill() for k in (5, 10)}

def sim2(tgt, mode="goc", k=5, cost=0.002, prob=None, rng=None):
    Cf = Cl.ffill(); last_day = Cl.apply(lambda s: s.last_valid_index())
    dser = pd.Series(days, index=days); dl = list(days); pos = {d: i for i, d in enumerate(dl)}
    plan = {}
    for wk_, tg_ in tgt.items():
        x = dser[(dser <= wk_) & (dser > wk_ - pd.Timedelta(days=7))]
        if len(x) and pos[x.iloc[-1]]+1 < len(dl): plan[dl[pos[x.iloc[-1]]+1]] = (tg_, bool(ok40.loc[wk_]))
    held, pb, ps, stopped = set(), set(), set(), set(); rets, expo = [0.0], [0.0]
    wait, filled_wait, n_skip, n_order = {}, [], 0, 0; rand_k = {}
    lo = lambda s: LIMD(s, d)
    E = EMA.get(k)
    for i in range(1, len(dl)):
        d, prev = dl[i], dl[i-1]
        if d in plan:
            tg_, ok = plan[d]; stopped = set(); ps = held - tg_; newpb = tg_ - held
            if not ok: newpb = set()
            for s in list(wait):
                if s not in newpb: wait.pop(s); n_skip += 1; rand_k.pop(s, None)
            for s in newpb:
                if s not in wait:
                    wait[s] = 0; n_order += 1
                    if mode == "rand":
                        rand_k[s] = -1 if rng.random() < prob[0] else int(rng.choice(prob[1]))
            pb = set(newpb)
        for s in list(held):
            if last_day[s] is not None and d > last_day[s]: held.discard(s); ps.discard(s)
        r, tr, sold, bought = 0.0, 0, {}, {}
        for s in list(ps):
            if s not in held: ps.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or px <= ref*(1-lo(s))*1.003: continue
            sold[s] = px; held.discard(s); ps.discard(s); tr += 1
        for s in list(pb):
            if s in stopped: pb.discard(s); wait.pop(s, None); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref): wait[s] = wait.get(s, 0) + 1; continue
            ceil_ok = px < ref*(1+lo(s))*0.997
            w = wait.get(s, 0); fill = None
            if mode == "goc":
                if ceil_ok: fill = px
            elif mode == "rand":
                kk = rand_k.get(s, 0)
                if kk >= 0 and w >= kk and ceil_ok: fill = px
            elif mode in ("vuot", "vuot5"):
                if ceil_ok and pd.notna(E.at[prev, s]) and Cf.at[prev, s] > E.at[prev, s]: fill = px
                elif mode == "vuot5" and w >= 5 and ceil_ok: fill = px
            else:
                lim_ = E.at[prev, s]; lw = Lo.at[d, s]
                if pd.notna(lim_):
                    if px <= lim_: fill = px
                    elif pd.notna(lw) and lw <= lim_: fill = lim_
                if fill is None and mode == "cap" and w >= 5 and ceil_ok: fill = px
            if fill is None: wait[s] = w + 1; continue
            bought[s] = fill; pb.discard(s); filled_wait.append(w); wait.pop(s, None); rand_k.pop(s, None); tr += 1
        for s in held:
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if not pd.isna(c) and not pd.isna(cp): r += (c/cp-1)/N
        for s, px in sold.items(): r += (px/Cf.at[prev, s]-1)/N
        for s, px in bought.items():
            c = Cl.at[d, s]
            if pd.notna(c): r += (c/px-1)/N
            held.add(s)
        r -= tr*cost/N; rets.append(r); expo.append(len(held)/N)
        for s in list(held):
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if pd.isna(c) or pd.isna(cp): continue
            if c <= cp*(1-lo(s))*1.003: ps.add(s); stopped.add(s); pb.discard(s); wait.pop(s, None)
    rr, e = pd.Series(rets, index=days), pd.Series(expo, index=days)
    return rr + (1-e)*DR(0.04), e, dict(lenh=n_order, bo=n_skip, cho=filled_wait)

def per(x): return dict(lai=cg(x)[0], sut=cg(x)[1], n1319=cg(x, b="2019-12-31")[0], n2026=cg(x, "2020-01-01")[0], n2326=cg(x, "2023-01-01")[0])
RES, Y, INFO = {}, {}, {}
for nm, mode, k in [("S0+A", "goc", 5), ("V5-cho", "vuot", 5), ("V10-cho", "vuot", 10), ("V5-5p", "vuot5", 5), ("V10-5p", "vuot5", 10)]:
    x, e, inf = sim2(TGT, mode, k); RES[nm] = per(x); Y[nm] = yr(x).loc[2013:2026]; INFO[nm] = inf
    RES[nm]["von_dung%"] = round(e["2013":].mean()*100); RES[nm]["ty_le_bo%"] = round(inf["bo"]/max(inf["lenh"], 1)*100, 1)
    RES[nm]["cho_TB_phien"] = round(np.mean(inf["cho"]), 2)
    print(nm, RES[nm], flush=True)
Y = pd.DataFrame(Y); T = pd.DataFrame(RES).T
for nm in T.index[1:]: T.loc[nm, "nam_hon"] = f"{int((Y[nm] > Y['S0+A']).sum())}/14"
print(Y.round(1).to_string()); print(T.to_string())
Y.to_csv("vuot_ema_lai_nam.csv"); T.to_csv("vuot_ema_tong.csv"); pickle.dump(INFO, open("vuot_ema_info.pkl", "wb"))
