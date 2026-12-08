import pandas as pd, numpy as np, pickle
A = pd.read_csv("out/lenh.csv", parse_dates=["ngay"]); P = pickle.load(open("out/placebo.pkl","rb"))
A["nam"] = A.ngay.dt.year; A["nua"] = np.where(A.nam <= 2019, "13-19", "20-26")
out=[]
for (v,h),d in A.groupby(["bien_the","thoat"], sort=False):
    s = dict(bien_the=v, thoat=h, so_lenh=len(d), thang=(d.lai>0).mean()*100, lai_tb=d.lai.mean()*100,
             hon_ro=d.hon_ro.mean()*100)
    for n,g in d.groupby("nua"): s[f"n_{n}"]=len(g); s[f"hon_ro_{n}"]=g.hon_ro.mean()*100
    y = d.groupby("nam").hon_ro.agg(["mean","size"]); y=y[y["size"]>=5]
    s["nam_duong"]=f"{(y['mean']>0).sum()}/{len(y)}"
    if (v,h) in P: s["hon_placebo"]=int((d.hon_ro.mean()>P[(v,h)]).sum()); s["placebo_tv"]=np.median(P[(v,h)])*100
    out.append(s)
T=pd.DataFrame(out); pd.set_option("display.width",250); print(T.round(2).to_string(index=False))
T.round(2).to_csv("out/tong_hop.csv",index=False)
Y = A[A.bien_the.isin(["R40","R50"])].pivot_table(index="nam",columns=["bien_the","thoat"],values="hon_ro",aggfunc=["mean","size"])
yy = (Y["mean"]*100).round(2); nn = Y["size"]
print(yy.to_string()); print(nn.to_string())
yy.to_csv("out/theo_nam_hon_ro.csv"); nn.to_csv("out/theo_nam_so_lenh.csv")
