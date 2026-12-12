# Khung Ban 4 dung chung (tu rs10_b4.py + chia_b4.py), them: ty trong tung lenh, mua 2 lan, doi ngay ban.
import os
HERE = "/home/claude/repo/research/20261211_4_huong_dao_dong/"
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
os.chdir(HERE); OUT = HERE + "out"
r100 = C.ffill().pct_change(fill_method=None)*100; DD60 = r100.rolling(60, min_periods=50).std()
def accx(df):
    """df: e, x, ma, gia_vao, gia_ra, w (ty trong ban dau, 1 = 10% tai khoan), ka (phien mua them, -1 = khong), pa (gia mua them)."""
    df = df.sort_values(["e", "ma"]); ev, addv = {}, {}
    for t in df.itertuples(): ev.setdefault(t.e, []).append(t)
    cash, pos, eq = 1.0, {}, []
    for k in range(start_i, N):
        for key in list(pos):
            j, x, px, val, t = pos[key]
            if x == k:
                ref = Cf[k-1, j]; cash += val * (px / ref) * (1 - COST); pos.pop(key)
        for t in ev.get(k, []):
            if sum(1 for kk in pos if kk[2] == 0) >= 10: continue
            tot = cash + sum(v[3] for v in pos.values()); amt = min(tot / 10 * t.w, cash)
            if amt <= 0: continue
            j = syms.get_loc(t.ma); cash -= amt
            pos[(t.ma, k, 0)] = [j, t.x, t.gia_ra, amt * (1 - COST) * Cf[k, j] / t.gia_vao, t]
            if getattr(t, "ka", -1) > k: addv.setdefault(int(t.ka), []).append(((t.ma, k, 0), amt))
        for key0, amt0 in addv.pop(k, []):
            if key0 not in pos: continue
            j, x, px, val, t = pos[key0]
            if k >= x: continue
            amt = min(amt0, cash)
            if amt <= 0: continue
            cash -= amt; pos[(key0[0], key0[1], 1)] = [j, x, px, amt * (1 - COST) * Cf[k, j] / t.pa, t]
        for key, v in pos.items():
            j = v[0]
            if not (key[1] == k and key[2] == 0) and not (key[2] == 1 and getattr(v[4], "ka", -1) == k):
                v[3] *= Cf[k, j] / Cf[k-1, j] if np.isfinite(Cf[k-1, j]) and np.isfinite(Cf[k, j]) else 1
        eq.append(cash + sum(v[3] for v in pos.values()))
    return pd.Series(eq, index=days[start_i:])
def summ(eq):
    yy = eq.groupby(eq.index.year).last(); y = ((yy/yy.shift(1).fillna(1)) - 1)*100
    return y, dict(cagr=stats(eq)[0], bo2021=stats(eq, skip=2021)[0], h1=stats(eq, "2013", "2019")[0], h2=stats(eq, "2020", "2026")[0],
                   h2_bo2021=stats(eq[eq.index >= "2020-01-01"], skip=2021)[0], sut=stats(eq)[1])
def prep(d):
    d = d.copy(); d["w"] = 1.0; d["ka"] = -1; d["pa"] = np.nan; return d
