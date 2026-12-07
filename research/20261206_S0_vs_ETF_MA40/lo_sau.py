import pandas as pd, numpy as np, os
D = pd.read_csv("s0_lenh.csv", parse_dates=["vao", "ra"]); L = D[D.r <= -0.15].copy()
LIM = {"HOSE": .07, "HNX": .10, "UPCOM": .15}
ls = pd.read_csv("/home/claude/repo2/data/lich_su_san.csv", parse_dates=["tu_ngay", "den_ngay"]).dropna(subset=["symbol"])
def san(m, d):
    q = ls[(ls.symbol == m) & (ls.tu_ngay <= d) & (ls.den_ngay.isna() | (ls.den_ngay >= d))]
    return q.exchange.iloc[0] if len(q) else "?"
ev = pd.read_csv("/home/claude/vn/data/events_doanh_nghiep.csv", usecols=["ma", "loai", "ngay_GDKHQ", "ngay_cong_bo", "tieu_de"], low_memory=False)
ev["gd"] = pd.to_datetime(ev.ngay_GDKHQ, errors="coerce"); ev["cb"] = pd.to_datetime(ev.ngay_cong_bo, errors="coerce")
def px(m):
    f = f"/home/claude/repo2/data/stocks_long/{m}.csv"; d = pd.read_csv(f, parse_dates=["date"]).set_index("date"); return d
rows = []
for x in L.itertuples():
    p = px(x.ma); c = p.close; w = c[(c.index >= x.vao - pd.Timedelta(days=3)) & (c.index <= x.ra)]
    r1 = w.pct_change().dropna(); dmin = r1.min(); dday = r1.idxmin()
    s = san(x.ma, dday); lim = LIM.get(s, .07)
    gdk = ev[(ev.ma == x.ma) & (ev.gd >= x.vao - pd.Timedelta(days=3)) & (ev.gd <= x.ra) & ev.loai.str.contains("co_tuc|phat_hanh|thuong|quyen", na=False)]
    gd_hit = gdk[(gdk.gd - dday).abs() <= pd.Timedelta(days=1)]
    rows.append(dict(ma=x.ma, vao=x.vao.date(), r=round(x.r*100), vuot=round(x.vuot_vni*100), san=s, giam_1phien=round(dmin*100, 1), ngay=dday.date(),
                     vuot_bien=dmin < -(lim+0.015), GDKHQ_trung=len(gd_hit) > 0, su_kien="; ".join(gd_hit.tieu_de.astype(str).str[:50].tolist())[:90]))
R = pd.DataFrame(rows)
R["loai"] = np.where(L.vuot_vni.values > -0.10, "thi_truong", np.where(R.vuot_bien, "nghi_loi_du_lieu", "rieng_ma"))
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 90)
print(R.loai.value_counts().to_string())
print(R[R.loai == "nghi_loi_du_lieu"].to_string(index=False))
R.to_csv("lo_sau_phan_loai.csv", index=False)
