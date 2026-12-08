import pandas as pd,numpy as np,pickle
R=pd.read_pickle("t1_rows.pkl")
k=pickle.load(open("panel.pkl","rb"));C=k["P"]["close"];cal=C.index;pos={d:i for i,d in enumerate(cal)};col={s:i for i,s in enumerate(C.columns)}
Ca=C.ffill().values; O=k["P"]["open"].values
pf=lambda r:r[r>0].sum()/-r[r<0].sum()
per=lambda y:"2013-17" if y<=2017 else ("2019-22" if y<=2022 else "2023-26")
R["gd"]=R.nam.map(per)
name={"A":"A giu 15 phien","B":"B cat lo day swing, toi da 15p","C":"C cat lo + chot 2R","D":"D cat lo + chot 3R","E":"E dung video (khang cu, R:R>=2)"}
out=[]
for rule in "ABCDE":
    x=R[R.rule==rule]; sk=x[x.r.isna()]; x=x[x.r.notna()]
    for g,y in list(x.groupby("gd"))+[("TAT CA",x)]:
        out.append(dict(cach=name[rule],gd=g,lenh=len(y),lai_lenh=y.r.mean()*100,PF=pf(y.r),thang=(y.r>0).mean()*100,
            phien_giu=y.days.mean(),lai_moi_phien=(y.r.sum()/y.days.sum())*100))
    print(name[rule],"| bo lenh:",sk.skip.value_counts().to_dict(),"| ly do thoat:",x.why.value_counts().to_dict())
T=pd.DataFrame(out);pd.set_option("display.width",200)
print(T.round(2).to_string(index=False))
# danh muc: 10 o, moi lenh 10% von tai thoi diem mua, tien mat lai 0
def port(rule):
    x=R[(R.rule==rule)&R.r.notna()].sort_values("ngay")
    eq=np.ones(len(cal)); cash=1.0; open_=[]
    ev={}
    for _,t in x.iterrows():
        e=pos[t.ngay]+1; ev.setdefault(e,[]).append(t)
    start=pos[pd.Timestamp("2013-01-02")] if pd.Timestamp("2013-01-02") in pos else 0
    for i in range(start,len(cal)):
        # dong lenh het han
        keep=[]
        for p in open_:
            if i==p["xi"]: cash+=p["amt"]*(1+p["r"])
            else: keep.append(p)
        open_=keep
        for t in ev.get(i,[]):
            if len(open_)>=10: continue
            tot=cash+sum(p["amt"]*Ca[i-1,p["j"]]/p["en"] for p in open_)
            amt=min(tot*0.1,cash)
            if amt<=0: continue
            cash-=amt; open_.append(dict(amt=amt,j=col[t.ma],en=O[i,col[t.ma]],xi=i+int(t.days)-1,r=t.r))
        eq[i]=cash+sum(p["amt"]*Ca[i,p["j"]]/p["en"] for p in open_ if i<p["xi"])
    s=pd.Series(eq[start:],index=cal[start:])
    rets=s.pct_change().fillna(0); yrs=len(s)/250
    dd=(s/s.cummax()-1).min()
    yr=s.resample("YE").last().pct_change(); yr.iloc[0]=s.resample("YE").last().iloc[0]-1
    return dict(cach=name[rule],lai_nam=(s.iloc[-1]**(1/yrs)-1)*100,Sharpe=rets.mean()/rets.std()*np.sqrt(250),sut_max=dd*100), (yr*100).round(1)
rows=[];Y={}
for rule in "ABCDE":
    a,y=port(rule);rows.append(a);Y[rule]=y
print(pd.DataFrame(rows).round(2).to_string(index=False))
Y=pd.DataFrame(Y);Y.index=Y.index.year;print(Y.to_string())
