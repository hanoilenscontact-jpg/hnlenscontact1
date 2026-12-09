import pandas as pd, numpy as np, pickle
A = pd.read_csv("out17/lenh.csv", parse_dates=["ngay"]); P = pickle.load(open("out17/placebo.pkl","rb")); T = pickle.load(open("out17/tai_khoan.pkl","rb"))
A["nam"] = A.ngay.dt.year; A["nua"] = np.where(A.nam <= 2019, "13-19", "20-26")
def cg(s, a, b):
    z = s[a:b]; y = (z.index[-1]-z.index[0]).days/365.25; return round(((z.iloc[-1]/z.iloc[0])**(1/y)-1)*100, 2)
out = []
for (c, v), d in A.groupby(["cap","bien_the"], sort=False):
    s = dict(cap=c, bien_the=v, so_lenh=len(d), thang=round((d.lai>0).mean()*100,1), lai_tb=round(d.lai.mean()*100,2),
             giu_TB=round(d.so_phien.mean(),1), hon_ro=round(d.hon_ro.mean()*100,2))
    for n,g in d.groupby("nua"): s[f"n_{n}"]=len(g); s[f"hon_ro_{n}"]=round(g.hon_ro.mean()*100,2)
    y = d.groupby("nam").hon_ro.agg(["mean","size"]); y=y[y["size"]>=5]; s["nam_duong"]=f"{(y['mean']>0).sum()}/{len(y)}"
    if v=="F17": s["hon_placebo"]=int((d.hon_ro.mean()>P[c]).sum()); s["placebo_tv"]=round(np.median(P[c])*100,2)
    eq = T[(c,v)]; dd = round(((eq/eq.cummax())-1).min()*100,1)
    s["TK_13_26"]=cg(eq,"2013","2026"); s["TK_13_19"]=cg(eq,"2013","2019"); s["TK_20_26"]=cg(eq,"2020","2026"); s["TK_23_26"]=cg(eq,"2023","2026"); s["TK_sut"]=dd
    out.append(s)
S = pd.DataFrame(out); pd.set_option("display.width",300); print(S.to_string(index=False)); S.to_csv("out17/tong_hop.csv", index=False)
vni = T["VNI"]; print("VNI", cg(vni,"2013","2026"), cg(vni,"2013","2019"), cg(vni,"2020","2026"), cg(vni,"2023","2026"))
F = A[A.bien_the=="F17"]; g = F.groupby(["nam","cap"]).hon_ro.agg(["mean","size"])
t = ((g["mean"]*100).round(2).astype(str)+" ("+g["size"].astype(str)+")").unstack(); 
yt = pd.DataFrame({f"TK {c}": ((T[(c,'F17')].groupby(T[(c,'F17')].index.year).last()/T[(c,'F17')].groupby(T[(c,'F17')].index.year).last().shift(1).fillna(1))-1)*100 for c in ["20/50","10/30"]}).round(1)
yt["TK VNI"] = ((vni.groupby(vni.index.year).last()/vni.groupby(vni.index.year).last().shift(1).fillna(1))-1).mul(100).round(1)
t = t.join(yt); print(t.to_string()); t.to_csv("out17/theo_nam.csv")
