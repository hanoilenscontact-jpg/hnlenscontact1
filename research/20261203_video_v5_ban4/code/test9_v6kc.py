# V6 + dieu kien Khong cham: tin hieu V6 VA gia thap nhat ngay tin hieu > dong cua hom truoc.
# Moi thu khac giu nguyen V6 (top 3/ngay, cooldown 15 ngay, mua ATO phien sau, giu 15 phien, phi 0,3%). Du 2013-2026.
import sys; sys.path.insert(0,"/home/claude/rr")
import runpy,io,contextlib,numpy as np,pandas as pd
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path("/home/claude/rr/test8_full.py")
from test6_tstat import tm
t1=g["t1"];C=g["C"]
kc=t1.L>C.shift(1)
d=g["lst"](t1.pick(t1.cand&g["em"]&kc),"ATO");d["nen"]=g["nen_ato"].reindex(d.ngay).values
ay,_=g["account"](d);gr=d.groupby("nam");vni=pd.read_pickle("bang_chung_full.pkl")[1]
T=pd.DataFrame({"lenh":gr.size(),"lai_lenh":gr.r.mean()*100,"thang":gr.r.apply(lambda r:(r>0).mean()*100),
                "hon_ro":(gr.r.mean()-gr.nen.mean())*100,"tk_nam":ay*100}).reindex(range(2013,2027))
T["VNI"]=vni;print(T.round(1).to_string())
d["x"]=d.r-d.nen
for lab,z in [("2013-18",d[d.nam<=2018]),("2019-26",d[d.nam>=2019]),("TAT CA",d)]:
    print(lab,"lenh",len(z),"lai %.2f hon_ro %.2f t %.2f thang %.0f"%(z.r.mean()*100,z.x.mean()*100,tm(z.x,z.ngay)[0],(z.r>0).mean()*100))
y=ay.reindex(range(2013,2027));print("lai TK/nam %.1f%%, so nam lo %d"%((((1+y).prod())**(1/13.9)-1)*100,(y<0).sum()))
T.to_pickle("v6kc.pkl")
