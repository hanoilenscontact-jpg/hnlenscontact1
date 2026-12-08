import sys; sys.path.insert(0,"/home/claude/rr")
import runpy,io,contextlib,numpy as np,pandas as pd
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path("/home/claude/rr/test8_full.py")
from test6_tstat import tm
rows=[]
for nm,d in [("V5",g["v5"]),("V6",g["v6"]),("NT",g["nt"]),("V6+NT",g["gop"])]:
    d=d.copy();d["x"]=d.r-d.nen
    r={"cl":nm}
    for lab,z in [("2013-18",d[d.nam<=2018]),("2019-26",d[d.nam>=2019])]:
        t,_=tm(z.x,z.ngay);r[lab+" lenh"]=len(z);r[lab+" lai"]=z.r.mean()*100;r[lab+" hon_ro"]=z.x.mean()*100;r[lab+" t"]=t
    # tai khoan ca giai doan
    ev={}
    for _,x in d.iterrows(): ev.setdefault(int(x.vi),[]).append(x)
    rows.append(r)
print(pd.DataFrame(rows).round(2).to_string(index=False))
# CAGR & sut max ca giai doan 2013-2026
import numpy as np
cal=g["cal"]
for nm,d in [("V5",g["v5"]),("V6",g["v6"]),("NT",g["nt"]),("V6+NT",g["gop"])]:
    y,_=g["account"](d)
    y=y.reindex(range(2013,2027))/1
    tot=(1+y).prod();print(nm,"lai/nam 2013-11/2026 %.1f%%"%((tot**(1/13.9)-1)*100),"so nam lo:",(y<0).sum())
