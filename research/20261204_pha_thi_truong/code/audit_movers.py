from h_common import *
import re
D="/home/claude/repo/data"
u=pd.read_csv(f"{D}/universe_history.csv"); h=u[u.exchange=="HOSE"].set_index("symbol")
m=h.reason.fillna("").str.extract(r"Ngày\s*(\d{1,2}/\d{1,2}/\d{4}),\s*ngày hủy (niêm yết|ĐKGD)")
known=pd.to_datetime(m[0],dayfirst=True).dropna()
R=C.pct_change(fill_method=None)
hose_cols=[c for c in C.columns if t1.ex.get(c)=="HOSE"]
rows=[]
for s in hose_cols:
    r=R[s]; r=r[r.index>="2013-01-15"]
    big=r[r.abs()>0.075]
    if s in known.index: big=big[big.index>known[s]]
    if len(big)<3: continue
    yrs=big.groupby(big.index.year).size().to_dict()
    # muc bien do lon nhat: >10,5% gan nhu chi co o UPCoM (15%)
    rows.append(dict(ma=s,so_phien=len(big),dau=big.index.min().date(),cuoi=big.index.max().date(),
                     tren_10_5=int((big.abs()>0.105).sum()),theo_nam=yrs))
X=pd.DataFrame(rows).sort_values("cuoi")
pd.set_option("display.width",250); pd.set_option("display.max_colwidth",120)
print(X.to_string(index=False))
