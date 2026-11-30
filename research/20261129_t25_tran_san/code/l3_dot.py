"""Kiem tra phu L3: gom cac ngay ban thao lien tiep thanh 'dot' (ngay dau, khong co ngay L3 trong 10 phien truoc)."""
import numpy as np, pandas as pd, os
exec(open("run_t25.py").read().split("# ===================== PHAN M")[0].replace('open(os.path.join(OUT, "ket_qua.txt"), "w")', 'open(os.devnull, "w")'))
fee=0.0015
share = np.where(elig, floor_, False).sum(1)/np.maximum(elig.sum(1),1)
L3 = share>=0.10
idx = np.where(L3)[0]
first = [i for i in idx if not L3[max(0,i-10):i].any()]
O1=sh(O,1)
rows=[]
for k in (3,5,10):
    g = sh(C,1+k)/O1-1
    net=(1+g)*(1-fee)/(1+fee)-1
    b = pd.Series(np.nanmean(np.where(elig,net,np.nan),1),index=days)
    m = pd.Series(np.nanmean(np.where(elig,g,np.nan),1),index=days)
    ym = m.groupby(days.year).transform("mean")
    d=(b-ym).iloc[first]
    print(f"k={k}: {len(d)} dot, vuot TB nam {d.mean()*100:+.2f}%/dot (t {d.mean()/(d.std()/np.sqrt(len(d))):.1f}), dot duong {(d>0).mean()*100:.0f}%, lai rong tuyet doi TB {b.iloc[first].mean()*100:+.2f}%")
    if k==10:
        for i in first: rows.append(dict(ngay=days[i].date(), ty_le_san=round(share[i]*100,1), lai_rong_10p=round(b.iloc[i]*100,2), vuot=round((b-ym).iloc[i]*100,2)))
pd.DataFrame(rows).to_csv("../out/L3_dot.csv",index=False)
print(pd.DataFrame(rows).to_string())
