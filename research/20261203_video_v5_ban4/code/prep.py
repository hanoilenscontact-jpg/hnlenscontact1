# Dung panel ngay tu repo (stocks_long, gom ca ma da huy). Dung lai ham load() cua factor_lab.
import sys,os,glob,pickle,numpy as np,pandas as pd,warnings;warnings.filterwarnings("ignore")
sys.path.insert(0,"/home/claude/z"); import factor_lab as fl
D="/home/claude/repo/data"
uh=pd.read_csv(f"{D}/universe_history.csv").drop_duplicates("symbol",keep="last").set_index("symbol")
P={k:{} for k in ("open","high","low","close","value")}
for f in glob.glob(f"{D}/stocks_long/*.csv"):
    s=os.path.basename(f)[:-4]; d=fl.load(f)
    if len(d)<60: continue
    for k in P: P[k][s]=d[k]
idx=pd.read_csv(f"{D}/VNINDEX.csv",parse_dates=["date"]).set_index("date").sort_index()[:fl.END]
cal=idx.index[idx.index>="2012-01-01"]
P={k:pd.DataFrame(v).reindex(cal) for k,v in P.items()}
ex=uh["exchange"].reindex(P["close"].columns).fillna("?")
pickle.dump(dict(P=P,idx=idx.reindex(cal),ex=ex),open("panel.pkl","wb"))
print(P["close"].shape, ex.value_counts().to_dict())
print("so ma co gia moi nam:",P["close"].notna().any().sum(), P["close"].groupby(cal.year).count().gt(0).sum().to_dict())
