import os, numpy as np, pandas as pd
from scipy import stats as st
D = "/home/claude/repo/research/20261211_RSI_BB_sau_mua/"; OUT = D + "out/"; os.makedirs(OUT, exist_ok=True)
SRC = "/home/claude/repo/research/20261210_dao_dong_so_dinh/out/"
P1, P2 = "/home/claude/repo/data/stocks_long/", "/home/claude/hm/data/stocks_delisted/"
cache = {}
def px(m):
    if m not in cache:
        f = P1 + m + ".csv" if os.path.exists(P1 + m + ".csv") else P2 + m + ".csv"
        d = pd.read_csv(f, parse_dates=["date"]).drop_duplicates("date").set_index("date").sort_index()
        c = d.close; dl = c.diff(); up = dl.clip(lower=0); dn = -dl.clip(upper=0)
        au = up.ewm(alpha=1/14, adjust=False, min_periods=14).mean(); ad = dn.ewm(alpha=1/14, adjust=False, min_periods=14).mean()
        d["rsi"] = 100 - 100/(1 + au/ad)
        ma = c.rolling(20).mean(); sd = c.rolling(20).std()
        d["bbl"], d["bbu"] = ma - 2*sd, ma + 2*sd
        cache[m] = d
    return cache[m]
EV = {"RSI<50": lambda r: r.rsi < 50, "RSI<40": lambda r: r.rsi < 40,
      "cham BB duoi": lambda r: r.close <= r.bbl, "cham BB tren": lambda r: r.close >= r.bbu}
def feat(T, cm, cb, cs, cx, close_mode=False):
    rows = []
    for _, t in T.iterrows():
        d = px(t.ma); b, s = pd.Timestamp(t[cm]), pd.Timestamp(t[cb])
        h = d.loc[((d.index > b) if close_mode else (d.index >= b)) & (d.index < s)]; col = "close" if close_mode else "open"
        o = {"lai": t.lai, "nam": t.nam, "DD60": t.DD60, "n_phien": len(h),
            "lech_gia": abs(d[col].get(b, np.nan)/t[cs] - 1) if b in d.index else np.nan,
            "lech_ban": abs(d[col].get(s, np.nan)/t[cx] - 1) if s in d.index else np.nan}
        nxt = d.loc[d.index > b]
        for k, f in EV.items():
            hit = f(h); o["co_" + k] = bool(hit.any()); o["con_" + k] = np.nan
            if hit.any():
                i = hit.values.argmax(); dk = h.index[i]
                if close_mode: o["con_" + k] = t[cx] / h.close.iloc[i] - 1
                else:
                    after = d.loc[d.index > dk]
                    if len(after) and after.index[0] < s: o["con_" + k] = t[cx] / after.open.iloc[0] - 1
        rows.append(o)
    return pd.DataFrame(rows)
A, B = [], []
for nm, f, cm, cb, cs, cx, hi, W, L in [("S0+A", "lenh_S0A.csv", "ngay_mua", "ngay_ban", "gia_mua", "gia_ban", 3.0, .30, -.15),
                                       ("Ban 4", "lenh_Ban4.csv", "ngay", "x", "gia_vao", "gia_ra", 2.5, .15, -.10)]:
    T = pd.read_csv(SRC + f)
    if nm == "Ban 4":  # e, x = vi tri phien tren lich khung f17 (VN-Index tu 2012-01-01); mua mo cua e, ban mo cua x
        V = pd.read_csv("/home/claude/repo/data/VNINDEX.csv", parse_dates=["date"]).set_index("date").sort_index()["2012-01-01":"2026-11-26"].index
        T["ngay_mua_d"] = [V[e].strftime("%Y-%m-%d") for e in T.e]; T["ngay_ban_d"] = [V[x].strftime("%Y-%m-%d") for x in T.x]
        F = feat(T, "ngay_mua_d", "ngay_ban_d", "gia_vao", "gia_ra")
    else:
        F = feat(T, cm, cb, cs, cx)
    F["cl"] = nm; F.to_csv(OUT + f"lenh_{f}", index=False)
    print(nm, "lech gia mua/ban >1%:", round((F.lech_gia > .01).mean()*100, 1), round((F.lech_ban > .01).mean()*100, 1), "% ; so phien giu TV", F.n_phien.median(), flush=True)
    for mau, Z0 in [("dao dong manh", F[F.DD60 >= hi]), ("tat ca", F)]:
        for k in EV:
            for ss, a, b in [("thang/thua", Z0.lai > 0, Z0.lai <= 0), ("thang lon/thua lon", Z0.lai >= W, Z0.lai <= L)]:
                A.append(dict(cl=nm, mau=mau, su_kien=k, ss=ss, n_a=int(a.sum()), n_b=int(b.sum()),
                              pct_a=round(Z0.loc[a, "co_" + k].mean()*100, 1), pct_b=round(Z0.loc[b, "co_" + k].mean()*100, 1)))
            for g, Z in [("ca ky", Z0), ("2013-19", Z0[Z0.nam <= 2019]), ("2020-26", Z0[Z0.nam >= 2020])]:
                x = Z["con_" + k].dropna()
                B.append(dict(cl=nm, mau=mau, su_kien=k, gd=g, n=len(x), pct_lenh=round(len(x)/len(Z)*100, 1),
                              con_TB=round(x.mean()*100, 2), con_TV=round(x.median()*100, 2), pct_am=round((x < 0).mean()*100, 1),
                              t=round(st.ttest_1samp(x, 0).statistic, 2) if len(x) > 2 else np.nan))
pd.set_option("display.width", 250)
A = pd.DataFrame(A); B = pd.DataFrame(B); A.to_csv(OUT + "A_mo_ta.csv", index=False); B.to_csv(OUT + "B_phan_con_lai.csv", index=False)
print(A.to_string()); print(B.to_string())
