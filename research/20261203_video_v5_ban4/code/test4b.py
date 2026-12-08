# Kiem tra: nhom bien dong thap cua tin hieu co hon CHINH nhom bien dong thap cua ca ro khong?
import sys; sys.path.insert(0,"/home/claude/rr")
import numpy as np,pandas as pd,warnings;warnings.filterwarnings("ignore")
import test1_rr as t1
from test4_features import F
out=pd.read_pickle("t4_out.pkl")
C=t1.C; vol=F["bien_dong20"]
r15=(C.ffill().shift(-16)/t1.O.shift(-1)-1-t1.COST).where(t1.U & t1.gapok)
pct=vol.where(r15.notna()).rank(axis=1,pct=True)           # hang biep dong trong ro cung ngay
for nm,(S,res) in out.items():
    S=S.copy(); S["pct"]=pct.values[S.t.values,S.j.values]
    print("\n==",nm)
    rows=[]
    for lo,hi,lab in [(0,.2,"20% it bien dong nhat"),(.2,.6,"giua"),(.6,1.01,"40% bien dong nhat")]:
        nen=r15.where((pct>lo)&(pct<=hi)).mean(axis=1).values
        for g,y in list(S[(S.pct>lo)&(S.pct<=hi)].groupby("gd"))+[("TAT CA",S[(S.pct>lo)&(S.pct<=hi)])]:
            b=nen[y.t.values]
            rows.append(dict(nhom=lab,gd=g,lenh=len(y),thang=(y.r15>0).mean()*100,lai=y.r15.mean()*100,
                             nen_cung_nhom=np.nanmean(b)*100,hon_nen_cung_nhom=np.nanmean(y.r15.values-b)*100))
    print(pd.DataFrame(rows).round(2).to_string(index=False))
