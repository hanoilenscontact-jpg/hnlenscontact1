import io, contextlib, os
src = open("s0_20w_rs.py").read().split("\nR = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
r,e=simulate(tg2(sc52,RSok),0.002,fix=True); r=r+(1-e)*DR(0.04)
x=r[r.index>="2013-01-01"]; eq=(1+x).cumprod(); yrs=(x.index[-1]-x.index[0]).days/365.25
fr=[(~RSok.loc[t].reindex(sc52.loc[t][elig.loc[t]].dropna().index).fillna(False)).mean() for t in C.index if len(sc52.loc[t][elig.loc[t]].dropna())]
print(os.environ["RSN"], round((eq.iloc[-1]**(1/yrs)-1)*100,2), round(((eq/eq.cummax())-1).min()*100,1), "chan%", round(np.mean(fr)*100))
