"""
PHEP THU 12 (03/12/2026): V5 ket hop gan dinh 52 tuan. Du 2013-2026, cung cach do voi BAO_CAO_4_CHIEN_LUOC.
  pct_dinh = gia dong cua / gia cao nhat 250 phien (tinh ca hom nay).
  1 V5 goc
  2 V5 + gia >= 75% dinh 52 tuan          (luat 16/11)
  3 V5 + gia >= 88% dinh 52 tuan
  4 V5 noi VR >= 1,0 (thay 1,3) + gia >= 88% dinh
  5 BONG: dieu kien V5 nhung 1,0 <= VR < 1,3, gia >= 88% dinh, co em   (luat 26/11)
Top 3/ngay, cooldown 15 ngay, mua ATO phien sau, giu 15 phien, phi 0,3%. Tai khoan 10%/lenh, toi da 10 lenh.
"""
import sys; sys.path.insert(0,"/home/claude/rr")
import runpy,io,contextlib,numpy as np,pandas as pd
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path("/home/claude/rr/test8_full.py")
from test6_tstat import tm
t1=g["t1"];C,H,L=t1.C,t1.H,t1.L
pct=C/H.rolling(250,min_periods=200).max()
VR=t1.VR;clv=(C-L)/(H-L);ma=lambda k:C.rolling(k).mean()
base=(clv>=.65)&(clv<=.85)&(C>C.shift(1))&(ma(5)>ma(20))&(t1.sc>=2)&t1.U&t1.VNIup&t1.gapok
V={"1 V5 goc":base&(VR>=1.3),
   "2 V5 + >=75% dinh":base&(VR>=1.3)&(pct>=.75),
   "3 V5 + >=88% dinh":base&(VR>=1.3)&(pct>=.88),
   "4 VR>=1,0 + >=88% dinh":base&(VR>=1.0)&(pct>=.88),
   "5 BONG (VR 1-1,3, >=88%, em)":base&(VR>=1.0)&(VR<1.3)&(pct>=.88)&g["em"]}
vni=pd.read_pickle("bang_chung_full.pkl")[1]
out={};summ=[]
for nm,cand in V.items():
    d=g["lst"](t1.pick(cand),"ATO");d["nen"]=g["nen_ato"].reindex(d.ngay).values;d["x"]=d.r-d.nen
    ay,_=g["account"](d);gr=d.groupby("nam")
    T=pd.DataFrame({"lenh":gr.size(),"lai_lenh":gr.r.mean()*100,"thang":gr.r.apply(lambda r:(r>0).mean()*100),
                    "hon_ro":gr.x.mean()*100,"tk_nam":ay*100}).reindex(range(2013,2027));T["VNI"]=vni;out[nm]=T
    y=ay.reindex(range(2013,2027))
    r={"chien_luoc":nm,"lenh":len(d),"lai_lenh":d.r.mean()*100,"thang":(d.r>0).mean()*100,
       "tk_nam":(((1+y).prod())**(1/13.9)-1)*100,"nam_lo":int((y<0).sum())}
    for lab,z in [("13-18",d[d.nam<=2018]),("19-26",d[d.nam>=2019])]:
        r[lab+"_lenh"]=len(z);r[lab+"_lai"]=z.r.mean()*100;r[lab+"_hon_ro"]=z.x.mean()*100;r[lab+"_t"]=tm(z.x,z.ngay)[0]
    summ.append(r)
pd.set_option("display.width",250)
S=pd.DataFrame(summ);print(S.round(2).to_string(index=False))
for nm,T in out.items(): print("\n==",nm);print(T.round(1).to_string())
pd.to_pickle((S,out),"t12.pkl")
