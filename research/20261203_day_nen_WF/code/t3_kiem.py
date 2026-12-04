from engine import *
# 1) đối chứng: gần ĐỈNH 52 tuần (giá >= 88% đỉnh 250 phiên), VNI>MA50, giữ 15 -> phải dương nếu engine đúng
HI250 = Hh.ffill(limit=5).rolling(250, min_periods=250).max()
near = (C / HI250 >= 0.88) & (C > Hh.shift(1))
s = near.mul(pd.Series(days >= pd.Timestamp('2013-01-01'), index=days), axis=0).mul(VNI_UP, axis=0).astype(bool)
t = pick(s, -(C / HI250), 15)
eq = account(t); tab, t2 = year_table(t, 15, eq)
print('doi chung gan dinh:', len(t2), round(t2.ret.mean()*100,2), [round(x,2) for x in tstat(t2)], [round(x,1) for x in cagr(eq)])
# 2) RSI tay cho 1 mã
s0 = 'FPT'; c = Cf[s0].dropna().loc['2020':'2020-06']
d = c.diff().values; up = dn = None
a = 1/14; u_=[]; 
ups = np.clip(d,0,None); dns = np.clip(-d,0,None)
U=D_=None
full = Cf[s0].dropna(); dd = full.diff().values
U=np.nan; Dn=np.nan; out=[]
for k,x in enumerate(dd):
    if k==0: out.append(np.nan); continue
    g=max(x,0); l=max(-x,0)
    if k==1: U,Dn=g,l
    else: U=U+(g-U)*a; Dn=Dn+(l-Dn)*a
    out.append(100-100/(1+U/Dn) if k>=14 else np.nan)
man = pd.Series(out, index=full.index)
print('RSI lech max (FPT, sau 2013):', float((man - RSI14[s0].reindex(full.index)).loc['2013':].abs().max()))
# 3) không nhìn trước: tín hiệu D1 ngày 2020-03-12 khi cắt dữ liệu ở ngày đó
d0 = pd.Timestamp('2020-03-12')
cut = Cf.loc[:d0]; low_cut = cut.rolling(250, min_periods=250).min()
print('D1 khop khi cat du lieu:', bool(((C.loc[d0]/low_cut.loc[d0] <= 1.05) == (DIST.loc[d0] <= 1.05)).all()))
# 4) đối chiếu tay 3 lệnh
t = pick((DIST<=1.05).mul(pd.Series(days >= pd.Timestamp('2013-01-01'), index=days), axis=0).astype(bool), DIST, 15)
for r in t.sample(3, random_state=1).itertuples():
    i = days.get_loc(r.sig)
    print(r.sym, r.sig.date(), 'dist', round(DIST.at[r.sig, r.sym],3), 'mua', r.ent.date(), O.at[r.ent, r.sym], 'ban', r.ex.date(), O.at[r.ex, r.sym], 'so phien', days.get_loc(r.ex)-days.get_loc(r.ent), 'lai', round(r.ret*100,2))
