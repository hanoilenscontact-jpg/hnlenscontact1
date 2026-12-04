import pandas as pd, numpy as np
FEE = 0.003
pan = pd.read_pickle('/home/claude/os/panel.pkl')
O, Hh, L, C, V = (pan[k] for k in ['open', 'high', 'low', 'close', 'volume'])
last_valid = C.apply(lambda s: s.last_valid_index())
end_data = C.notna().sum(1)
END = end_data[end_data > 200].index[-1]          # ngày cuối có dữ liệu cổ phiếu (27/11)
O, Hh, L, C, V = (x.loc[:END] for x in (O, Hh, L, C, V))
vni = pan['vni'].loc[:END]
days = C.index
VAL = (C * V).rolling(20, min_periods=15).mean()
LIQ = VAL >= 3e9

def rsi(c, n):
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    return 100 - 100 / (1 + up / dn)

Cf = C.ffill(limit=5)
RSI14 = rsi(Cf, 14).where(C.notna())
RSI2 = rsi(Cf, 2).where(C.notna())
MA200 = Cf.rolling(200, min_periods=200).mean()
LOW250 = Cf.rolling(250, min_periods=250).min()
DIST = C / LOW250                                   # 1,00 = đúng đáy 52 tuần
VNI_UP = vni > vni.rolling(50).mean()

# khóa sàn/trần cứng
prevC = Cf.shift(1)
floor_lock = (Hh == L) & (C < prevC * 0.94)
ceil_lock = (Hh == L) & (C > prevC * 1.06)
O_fill = O.bfill(limit=10)
lastC = Cf.ffill()

ix = {d: i for i, d in enumerate(days)}
nD = len(days)

def basket(H):
    """lãi trung bình rổ (mua mở cửa t+1, bán mở cửa t+1+H) theo ngày tín hiệu t"""
    ent = O.shift(-1)
    ex = O_fill.shift(-1 - H)
    r = ex / ent - 1 - FEE
    r = r.where(LIQ & ent.notna())
    return r.mean(1), r

def trade_exit(s, i_entry, H):
    j = i_entry + H
    col = s
    while j < nD:
        if col in floor_lock.columns and floor_lock.iat[j, floor_lock.columns.get_loc(col)]:
            j += 1; continue
        px = O_fill.iat[j, O_fill.columns.get_loc(col)]
        if np.isnan(px):
            if days[j] > last_valid[col]:
                return j, lastC[col].iloc[-1]   # mã hủy niêm yết: lấy giá đóng cửa cuối
            j += 1; continue
        return j, px
    return None, None

def pick(sig, key, H, asc=True, cool=15, per_day=3):
    """sig, key: DataFrame bool / số. Trả về danh sách lệnh."""
    sig = sig & LIQ
    lastpick = {}
    rows = []
    sv, kv = sig.values, key.values
    cols = np.array(C.columns)
    Ov = O.values
    for i in range(nD - 1):
        m = sv[i]
        if not m.any(): continue
        cand = np.where(m)[0]
        k = kv[i, cand]
        order = cand[np.argsort(k if asc else -k, kind='stable')]
        n = 0
        for c in order:
            s = cols[c]
            if s in lastpick and i - lastpick[s] < cool: continue
            pe = Ov[i + 1, c]
            if np.isnan(pe): continue
            if ceil_lock.iat[i + 1, c]: continue
            j, px = trade_exit(s, i + 1, H)
            if j is None: continue
            rows.append((days[i], s, days[i + 1], pe, days[j], px, i))
            lastpick[s] = i
            n += 1
            if n >= per_day: break
    t = pd.DataFrame(rows, columns=['sig', 'sym', 'ent', 'pe', 'ex', 'px', 'i'])
    t['ret'] = t.px / t.pe - 1 - FEE
    return t

def account(t, slot=0.10, maxpos=10):
    """mỗi lệnh 10% vốn, tối đa 10 lệnh; định giá theo giá đóng cửa hằng ngày"""
    ent_by = {}
    for r in t.itertuples():
        ent_by.setdefault(r.ent, []).append(r)
    cash, pos, eq = 1.0, [], []
    Cv = Cf
    for d in days:
        # bán trước (mở cửa)
        keep = []
        for p in pos:
            if p['ex'] == d:
                cash += p['sh'] * p['px'] * (1 - FEE / 2)
            else: keep.append(p)
        pos = keep
        # equity đầu ngày ước theo giá đóng cửa hôm trước
        e0 = cash + sum(p['sh'] * p['mark'] for p in pos)
        for r in ent_by.get(d, []):
            if len(pos) >= maxpos: break
            amt = min(slot * e0, cash)
            if amt <= 1e-9: break
            cash -= amt
            pos.append(dict(sh=amt * (1 - FEE / 2) / r.pe, px=r.px, ex=r.ex, sym=r.sym, mark=r.pe))
        for p in pos:
            v = Cv.at[d, p['sym']]
            if not np.isnan(v): p['mark'] = v
        eq.append(cash + sum(p['sh'] * p['mark'] for p in pos))
    return pd.Series(eq, index=days)

def year_table(t, H, eq):
    bm, _ = basket(H)
    t = t.copy()
    t['ex_r'] = t.ret - bm.reindex(t.sig).values
    t['yr'] = t.sig.dt.year
    ey = eq.groupby(eq.index.year).last()
    acc = ey / ey.shift(1) - 1
    acc.iloc[0] = ey.iloc[0] - 1
    vy = vni.groupby(vni.index.year).last()
    vr = vy / vy.shift(1) - 1
    g = t.groupby('yr')
    tab = pd.DataFrame({'lenh': g.size(), 'lai_TB': g.ret.mean() * 100, 'thang': g.ret.apply(lambda x: (x > 0).mean() * 100),
                        'hon_ro': g.ex_r.mean() * 100})
    tab = tab.reindex(range(2013, 2027))
    tab['lenh'] = tab['lenh'].fillna(0).astype(int)
    tab['TK'] = acc.reindex(tab.index) * 100
    tab['VNI'] = vr.reindex(tab.index) * 100
    return tab, t

def tstat(t, lo=2013, hi=2026):
    x = t[(t.yr >= lo) & (t.yr <= hi)]
    m = x.groupby(x.sig.dt.to_period('M')).ex_r.mean()
    if len(m) < 3: return np.nan, np.nan
    return m.mean() * 100, m.mean() / m.std() * np.sqrt(len(m))

def cagr(eq, lo='2013-01-01'):
    e = eq[lo:]
    e = e / e.iloc[0]
    yrs = (e.index[-1] - e.index[0]).days / 365.25
    return (e.iloc[-1] ** (1 / yrs) - 1) * 100, (e / e.cummax() - 1).min() * 100
