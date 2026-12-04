import pandas as pd, numpy as np, os
D = '/home/claude/repo/data'
u = pd.read_csv(f'{D}/universe_history.csv')
syms = sorted(set(u[u.exchange == 'HOSE'].symbol))
vni = pd.read_csv(f'{D}/VNINDEX.csv', parse_dates=['date']).set_index('date')
days = vni.index
P = {k: {} for k in ['open', 'high', 'low', 'close', 'volume']}
for s in syms:
    f = f'{D}/stocks_long/{s}.csv'
    if not os.path.exists(f): continue
    d = pd.read_csv(f, parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    for k in P: P[k][s] = d[k]
pan = {k: pd.DataFrame(v).reindex(days) for k, v in P.items()}
pan['vni'] = vni['close']
pd.to_pickle(pan, '/home/claude/os/panel.pkl')
print(len(syms), pan['close'].shape, pan['close'].index[-1], pan['close'].notna().sum(1).iloc[[0, 500, 1500, -5]].tolist())
