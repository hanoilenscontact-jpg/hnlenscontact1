# Tach tung nam: Khong cham (khong em / em), HOSE va 3 san; kem VN-Index vs ro chia deu. Bo nam khoa.
import sys; sys.path.insert(0,"/home/claude/rr")
import runpy,io,contextlib,numpy as np,pandas as pd
f=io.StringIO()
with contextlib.redirect_stdout(f): g=runpy.run_path("/home/claude/rr/test7_khongcham.py")
t1,ex,C,r15,tm=g["t1"],g["ex"],g["C"],g["r15"],g["tm"]
HELD=(2016,2018,2024);rows=[]
for san,mask in [("HOSE",ex.eq("HOSE")),("3 san",ex.isin(["HOSE","HNX","UPCOM"]))]:
    U=(g["val20"]>=10e9)&(g["nobs"]>=60)&C.notna()&r15.notna()&mask.reindex(C.columns).values
    bm=r15.where(U).mean(axis=1)
    b=(g["L"]>C.shift(1))&(t1.RSI>70)&(C/C.shift(1)-1<0.065)&U
    for nm,c in [("khong em",b),("em",b&g["em"])]:
        tr=g["pick"](c);tr["nam"]=tr.ngay.dt.year;tr=tr[~tr.nam.isin(HELD)&(tr.nam>=2013)]
        tr["r"]=r15.stack().reindex(pd.MultiIndex.from_arrays([tr.ngay,tr.ma])).values
        tr["bm"]=bm.reindex(tr.ngay).values;tr=tr.dropna(subset=["r"]);tr["x"]=tr.r-tr.bm
        for y,z in tr.groupby("nam"):
            rows.append(dict(ro=san,he=nm,nam=y,lenh=len(z),lai=z.r.mean()*100,nen=z.bm.mean()*100,hon_nen=z.x.mean()*100,
                             thang=(z.r>0).mean()*100,so_thang_hon_nen=f"{(z.groupby(z.ngay.dt.month).x.mean()>0).sum()}/{z.ngay.dt.month.nunique()}"))
T=pd.DataFrame(rows)
for san in ["HOSE","3 san"]:
    a=T[T.ro==san].pivot(index="nam",columns="he",values=["lenh","lai","hon_nen","so_thang_hon_nen"])
    print("\n==",san);print(a.round(2).to_string())
# VN-Index vs ro chia deu (moi ma HOSE >=10 ty, lai ngay chia deu)
vni=t1.idx["close"];R1=C.pct_change(fill_method=None)
U=(g["val20"]>=10e9).shift(1)&ex.eq("HOSE").reindex(C.columns).values
ew=R1.where(U).mean(axis=1)
yr=lambda s:(1+s).groupby(s.index.year).prod()-1
Y=pd.DataFrame({"VNI":vni.resample("YE").last().pct_change().values},index=vni.resample("YE").last().index.year)
Y["ro_chia_deu_HOSE"]=yr(ew.fillna(0)).reindex(Y.index)
Y["so_ma_>=10ty"]=U.sum(1).groupby(U.index.year).median()
Y=Y[(Y.index>=2013)&~Y.index.isin(HELD)]
print("\n== VN-Index vs ro chia deu (%)");print((Y.assign(VNI=Y.VNI*100,ro_chia_deu_HOSE=Y.ro_chia_deu_HOSE*100)).round(1).to_string())
T.to_csv("khongcham_theo_nam.csv",index=False)
