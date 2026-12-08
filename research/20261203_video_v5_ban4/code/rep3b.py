import pandas as pd,numpy as np
S=pd.read_pickle("t3b_rows.pkl")
pf=lambda r:r[r>0].sum()/-r[r<0].sum()
per=lambda y:"2013-17" if y<=2017 else ("2019-22" if y<=2022 else "2023-26")
S["gd"]=S.nam.map(per)
def tstat(x):
    m=x.groupby(x.index.to_period("M")).mean()   # gom theo thang de khong dem trung lenh cung thoi diem
    return m.mean()/m.std()*np.sqrt(len(m))
def tab(D,lab):
    rows=[]
    for g,y in list(D.groupby("gd"))+[("TAT CA",D)]:
        h=y.set_index("ngay")
        rows.append(dict(nhom=lab,gd=g,lenh=len(y),lai15=y.r15.mean()*100,PF15=pf(y.r15),thang15=(y.r15>0).mean()*100,
                         nen=y.bm.mean()*100,hon_nen=y.hon_nen.mean()*100,t_hon_nen=tstat(h.hon_nen)))
    return rows
pd.set_option("display.width",220)
T=pd.DataFrame(tab(S,"tat ca")+tab(S[S.vni_up],"VNI>MA50"));print(T.round(2).to_string(index=False))
print("\nThoat theo video:", S.skip.value_counts().to_dict(), S.why.value_counts().to_dict())
v=S[S.r.notna()]
rows=[]
for nm,D in [("tat ca",v),("VNI>MA50",v[v.vni_up])]:
    for g,y in list(D.groupby("gd"))+[("TAT CA",D)]:
        rows.append(dict(nhom=nm,gd=g,lenh=len(y),lai_lenh=y.r.mean()*100,PF=pf(y.r),thang=(y.r>0).mean()*100,phien=y.days.mean(),
                         lai_moi_phien=y.r.sum()/y.days.sum()*100, hon_nen15_cung_lenh=y.hon_nen.mean()*100))
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("\nso tin hieu/nam:",S.groupby("nam").size().to_dict())
