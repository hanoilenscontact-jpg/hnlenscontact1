"""Kiem cheo: (1) LV250 chon ma gi (co phai ETF/chung chi quy?); (2) sap xep lai tuong lai doc lap voi engine."""
import sys; sys.path.insert(0,"../../lib")
import numpy as np, pandas as pd, collections
import panel, engine as E, signals as G
M = E.Mkt(panel.get())
ME = sorted(M.month_end)
cnt = collections.Counter()
for nm, sc in [("LV250", G.lowvol(M,250))]:
    plan = E.plan_rank(M, sc, ME)
    for t,tg in plan.items():
        if M.days[t].year>=2012: cnt.update(M.syms[tg])
    print(nm, "ma chon nhieu nhat (so thang):", cnt.most_common(30))
    last = max(plan); print("thang gan nhat:", M.days[last].date(), list(M.syms[plan[last]]))
etf = [s for s in M.syms if s.startswith(("E1","FUE","FUC"))]
print("ETF/CCQ trong du lieu:", etf)
# (2) phan vi theo diem, lai 20 phien sau (dong cua->dong cua, khong phi), 2012-2026
fwd = pd.DataFrame(M.Cf).shift(-20).values / M.Cf - 1
for nm, sc in [("LV250", G.lowvol(M,250)), ("REV_L20", -G.ret_L(M,20)), ("HIGH52", G.high52(M)), ("MOM12_1", G.mom(M,250))]:
    rows=[]
    for t in ME:
        if M.days[t].year<2012 or t+21>=len(M.days): continue
        e = M.elig[t] & np.isfinite(sc[t]) & np.isfinite(fwd[t])
        if e.sum()<50: continue
        q = pd.qcut(pd.Series(sc[t,e]).rank(method="first"), 5, labels=False)
        rows.append(pd.Series(fwd[t,e]).groupby(q.values).mean())
    Q = pd.DataFrame(rows)*100
    print(nm, "lai TB 20 phien sau theo nhom diem (0=thap nhat,4=cao nhat) %:", Q.mean().round(2).to_dict(), "| nhom cao - thap duong o", f"{(Q[4]>Q[0]).mean():.0%}", "so thang")
