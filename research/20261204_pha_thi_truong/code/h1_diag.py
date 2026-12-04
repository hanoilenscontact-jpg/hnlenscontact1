from h_common import *
d0 = trades(t1.pick(B4)); rows=[]
for x in d0.itertuples():
    j,vi,gv=int(x.j),int(x.vi),x.gv
    if vi+5>=x.ri: continue
    ga=Oa[vi+5,j]
    if np.isnan(ga): continue
    c5=Ca[vi+4,j]; cond=(c5>=gv*1.05) and (c5>=np.nanmax(Ca[vi:vi+5,j])-1e-12)
    rows.append(dict(nam=x.nam,cond=cond,r6=x.px/ga-1-COST))
D=pd.DataFrame(rows)
T=D.groupby(['nam','cond']).r6.agg(['size','median','mean']).unstack()
T[('median',True)]*=100;T[('median',False)]*=100;T[('mean',True)]*=100;T[('mean',False)]*=100
print(T.round(2).to_string())
m=T['median']; print('nam trung vi co dk > khong dk:', int((m[True]>m[False]).sum()),'/',len(m))
