"""Kiem engine moi vs er3 (engine cu) tren cung tap muc tieu: top20 gan dinh 52 tuan, xet cuoi tuan."""
import sys, time, os
sys.path.insert(0, "../../lib")
import numpy as np, pandas as pd
import panel, engine as E, signals as G
import er3, daily_exec as de
P = panel.get(); t0=time.time(); M = E.Mkt(P); print("mkt", time.time()-t0)
sc = G.high52(M)
wk = sorted(M.week_end)
plan = E.plan_rank(M, sc, wk)
t0=time.time(); r_new, ex, ntr = E.simulate(M, plan, cost=0.0015); print("sim", time.time()-t0, ntr)
# er3 voi cung muc tieu
tg = {}
for t in wk:
    if t+1 in plan:
        lab = M.days[t].to_period("W-FRI").end_time.normalize()
        tg[lab] = set(M.syms[plan[t+1]])
days = M.days
O = pd.DataFrame(M.O, index=days, columns=M.syms); Cl = pd.DataFrame(M.C, index=days, columns=M.syms)
u = pd.read_csv("/home/claude/repo/data/universe_history.csv")
lim = {r.symbol: de.LIMIT.get(str(r.exchange).strip(), 0.07) for r in u.itertuples()}
er3.N = 20; er3.COST = 0.0015
t0=time.time(); r_old, _, tl = er3.simulate(days, O, Cl, tg, lim); print("er3", time.time()-t0, len(tl))
for a,b in [("2012","2015"),("2016","2026")]:
    print(a,b, E.stats(r_new,a,b), E.stats(r_old,a,b))
y = pd.DataFrame({"new":E.yearly(r_new),"old":E.yearly(r_old)}); print(y.round(3))
print("corr daily 2016+", r_new["2016":].corr(r_old["2016":]))
