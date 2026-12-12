import time, json; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read())
exec(open(HERE + "ev.py").read())
RES, YY = {}, {}
base = simw(TG); RB = per(base); yb = yr(base); RES["MOC S0+A (simw)"] = RB; YY["MOC S0+A (simw)"] = yb; print("MOC", RB, flush=True)
def chk(nm, x, extra=None):
    R = per(x); y = yr(x); dd = (y - yb).loc[2013:2026].drop(2021, errors="ignore"); R["nam_hon"] = f"{int((dd > 0).sum())}/{len(dd)}"
    R["hon_moc_bo2021"] = R["bo2021"] > RB["bo2021"]
    if extra: R.update(extra)
    RES[nm] = R; YY[nm] = y; print(nm, R, round(time.time()-t0), flush=True); return R
HVd = (DD60d >= 3.0)
whv = lambda s, prev: 0.5 if HVd.at[prev, s] else 1.0
# ---------------- HUONG 1 ----------------
lb = []; x = simw(TG, wfun=whv, addX=.05, logbuy=lb); n_half = sum(1 for _, _, w in lb if w < 1)
R1 = chk("H1 mua 2 lan X=5% (dao dong manh)", x, dict(so_lan_mua_50=n_half, so_lan_mua_them=x.attrs["nadd"]))
h = x.attrs["nadd"] / max(1, x.attrs["halfdays"])
for X in (.03, .07, .10): chk(f"H1 mua 2 lan X={int(X*100)}% (dao dong manh)", simw(TG, wfun=whv, addX=X))
chk("H1 tham khao: X=5% moi lenh", simw(TG, wfun=lambda s, p: 0.5, addX=.05))
pl, na = [], []
for sd in range(50):
    z = simw(TG, wfun=whv, addp=h, rng=np.random.default_rng(sd)); pl.append(cg2(z, 2021)); na.append(z.attrs["nadd"])
pl = np.array(pl); R1.update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < R1['bo2021']).sum())}/50", pl_so_lan_mua_them_tv=int(np.median(na)))
print("H1 placebo", R1, round(time.time()-t0), flush=True)
# ---------------- HUONG 2 ----------------
SFw = {w: sell_flags(C.index, C.columns, w) for w in (15, 30, 60)}
HVw = (DD60d.resample(rule).last().reindex(index=C.index, columns=C.columns) >= 3.0).fillna(False)
SFd30 = sell_flags(days, Cl.columns, 30)
for w in (30, 15, 60):
    BL = (HVw & SFw[w]).fillna(False)
    chk(f"H2 chan ban{w} (dao dong manh)", simw(tg2(sc52, A & ~BL)))
chk("H2 phu: 50% von ban30", simw(TG, wfun=lambda s, prev: 0.5 if (HVd.at[prev, s] and SFd30.at[prev, s]) else 1.0))
chk("H2 tham khao: chan ban30 moi lenh", simw(tg2(sc52, A & ~SFw[30].fillna(False))))
BL = (HVw & SFw[30]).fillna(False); blocked = {}
for t in C.index:
    s_ = sc52.loc[t][elig.loc[t]].dropna().index; hv_ = [m for m in s_ if HVw.at[t, m]]
    blocked[t] = (hv_, int(BL.loc[t].reindex(s_).fillna(False).sum()))
k2 = "H2 chan ban30 (dao dong manh)"; pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); rows = {}
    for t, (hv_, kk) in blocked.items():
        m = pd.Series(True, index=C.columns)
        if kk and len(hv_): m[list(rng.choice(hv_, size=min(kk, len(hv_)), replace=False))] = False
        rows[t] = m
    BO = pd.DataFrame(rows).T.reindex(index=C.index, columns=C.columns).fillna(True).astype(bool)
    pl.append(cg2(simw(tg2(sc52, A & BO)), 2021))
pl = np.array(pl); RES[k2].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < RES[k2]['bo2021']).sum())}/50")
print("H2 placebo", RES[k2], round(time.time()-t0), flush=True)
T = pd.DataFrame(RES).T; T.to_csv(OUT + "/s0a_tong.csv"); Y = pd.DataFrame(YY).loc[2013:2026]; Y.to_csv(OUT + "/s0a_nam.csv")
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 30); print(T.to_string()); print(Y.round(1).to_string())
