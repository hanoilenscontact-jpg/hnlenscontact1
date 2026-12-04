from engine import *
out = []
for H in (5, 15):
    bm, R = basket(H)
    X = R.sub(bm, axis=0)                          # hơn rổ từng mã-ngày
    X = X.loc['2013-01-01':]
    for name, var, bins in [('Cach day 52 tuan', DIST, [1, 1.02, 1.05, 1.10, 1.2, 1.5, 99]),
                            ('RSI14', RSI14, [0, 20, 25, 30, 40, 50, 60, 70, 101])]:
        v = var.loc[X.index]
        for a, b in zip(bins[:-1], bins[1:]):
            m = (v >= a) & (v < b) & X.notna()
            x = X.where(m)
            mm = x.stack().dropna()
            mon = x.mean(1).groupby(x.index.to_period('M')).mean().dropna()
            t = mon.mean() / mon.std() * np.sqrt(len(mon))
            e1 = x.loc[:'2018'].stack().mean() * 100; e2 = x.loc['2019':].stack().mean() * 100
            out.append((H, name, f'{a}-{b}', len(mm), mm.mean() * 100, mon.mean()*100, t, e1, e2))
df = pd.DataFrame(out, columns=['H', 'chi_tieu', 'nhom', 'so_ma_ngay', 'hon_ro_%', 'TB_thang_%', 't', '2013-18', '2019-26'])
pd.set_option('display.width', 200)
print(df.round(2).to_string())
df.to_csv('/home/claude/os/out_t1_nhom.csv', index=False)
