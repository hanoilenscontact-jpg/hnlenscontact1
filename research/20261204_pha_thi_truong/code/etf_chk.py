import io, contextlib
src = open("s0_missed.py").read().split("def stats(")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import pandas as pd
k=[]
for t,s in S0.items():
    if t<pd.Timestamp("2013-01-01"): continue
    e=[x for x in s if x.startswith(("E1VF","FUE","FUC"))]
    if e: k.append((t,len(e),sorted(e)))
D=pd.DataFrame(k,columns=["tuan","so_etf","ma"])
print("tuan co ETF:",len(D)," tuan co >=2 ETF:",(D.so_etf>=2).sum()," toi da:",D.so_etf.max())
print(D[D.so_etf>=2].head(8).to_string(index=False))
