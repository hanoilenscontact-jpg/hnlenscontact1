import pandas as pd,numpy as np
R=pd.read_pickle("t1_rows.pkl")
pf=lambda r:r[r>0].sum()/-r[r<0].sum()
a=R[R.rule=="A"]
print("so lenh/nam:",a.groupby("nam").size().to_dict())
x=a[(a.ngay>="2019-01-01")&(a.ngay<"2025-11-01")]; r6=x.r-0.003
print("kiem tra voi so cu (2019-10/2025, phi 0,6%): lenh",len(x),"lai/lenh %.2f%% PF %.2f"%(r6.mean()*100,pf(r6)))
