"""
Hệ số t cho V5, V6 và chiến lược 52 tuần (03/12/2026).
V5 = V5-A2 dựng lại (test1_rr). V6 = V5 + "êm": em hiểu "minret15 > -2%" là trong 15 phiên gần nhất
mã không có phiên nào giảm quá 2% (chưa xác nhận với code Hermes).
Lệnh: giữ 15 phiên, phí 0,3%. Nền = mọi mã trong rổ (HOSE, >=3 tỷ) mua cùng ngày.
t theo tháng: gộp lệnh cùng tháng thành 1 số rồi mới tính t, để các lệnh cùng thời điểm không bị đếm như độc lập.
Danh mục V5/V6: 10 ô, 10%/lệnh (giống rep1b). 52 tuần: chuỗi lãi ngày đã lưu (exit_rules_returns.csv, g_days_W-FRI.csv).
Năm khoá 2016/2018/2024 không có lệnh V5/V6 (bỏ khỏi bộ lệnh); 52 tuần thì báo cả hai cách.
"""
import sys; sys.path.insert(0, "/home/claude/rr")
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
import test1_rr as t1
C, O, U, gapok, n, COST = t1.C, t1.O, t1.U, t1.gapok, t1.n, t1.COST
R1 = C.pct_change(fill_method=None)
em = (R1.rolling(15).min() > -0.02)
r15 = (C.ffill().shift(-16)/O.shift(-1)-1-COST)
bm = r15.where(U & gapok).mean(axis=1)
per = lambda y: "2013-17" if y <= 2017 else ("2019-22" if y <= 2022 else "2023-26")
HELD = (2016, 2018, 2024)

def tm(x, d):
    m = pd.Series(np.asarray(x), index=pd.DatetimeIndex(d)).groupby(lambda q: q.to_period("M")).mean()
    return m.mean()/m.std()*np.sqrt(len(m)), len(m)

def trade_table(name, cand):
    tr = t1.pick(cand); tr["nam"] = tr.ngay.dt.year
    tr = tr[~tr.nam.isin(HELD) & (tr.ngay >= "2013-01-01")]
    kk = pd.MultiIndex.from_arrays([tr.ngay, tr.ma])
    tr["r"] = r15.stack().reindex(kk).values; tr["bm"] = bm.reindex(tr.ngay).values
    tr = tr.dropna(subset=["r"]); tr["x"] = tr.r-tr.bm; tr["gd"] = tr.nam.map(per)
    rows = []
    for g, y in list(tr.groupby("gd"))+[("TAT CA", tr)]:
        ta, nm_ = tm(y.r, y.ngay); tx, _ = tm(y.x, y.ngay)
        rows.append(dict(he=name, gd=g, lenh=len(y), thang_co_lenh=nm_, lai_lenh=y.r.mean()*100, t_lai=ta,
                         hon_nen=y.x.mean()*100, t_hon_nen=tx))
    return tr, rows

def port(tr):
    Ca = C.ffill().values; Oa = t1.Oa; pos = t1.pos; col = t1.col; cal = t1.cal
    ev = {}
    for _, t in tr.sort_values("ngay").iterrows(): ev.setdefault(pos[t.ngay]+1, []).append(t)
    start = pos[pd.Timestamp("2013-01-02")]; eq = np.ones(n); cash = 1.0; op = []
    for i in range(start, n):
        keep = []
        for p in op:
            if i == p["xi"]: cash += p["amt"]*(1+p["r"])
            else: keep.append(p)
        op = keep
        for t in ev.get(i, []):
            if len(op) >= 10: continue
            tot = cash+sum(p["amt"]*Ca[i-1, p["j"]]/p["en"] for p in op); amt = min(tot*0.1, cash)
            j = col[t.ma]; op.append(dict(amt=amt, j=j, en=Oa[i, j], xi=min(i+15, n-1), r=t.r)); cash -= amt
        eq[i] = cash+sum(p["amt"]*Ca[i, p["j"]]/p["en"] for p in op if i < p["xi"])
    return pd.Series(eq[start:], index=cal[start:]).pct_change().fillna(0)

def port_stats(name, r, vni, drop_held=False):
    df = pd.DataFrame({"r": r, "v": vni}).dropna()
    if drop_held: df = df[~df.index.year.isin(HELD)]
    out = []
    for g, y in [("2013-17", df[df.index.year <= 2017]), ("2019-22", df[(df.index.year >= 2019) & (df.index.year <= 2022)]),
                 ("2023-26", df[df.index.year >= 2023]), ("TAT CA", df)]:
        yrs = len(y)/250; s = y.r.mean()/y.r.std()*np.sqrt(250); ex = y.r-y.v
        out.append(dict(he=name, gd=g, lai_nam=((1+y.r).prod()**(1/yrs)-1)*100, Sharpe=s, t_lai=s*np.sqrt(yrs),
                        hon_VNI_nam=ex.mean()*250*100, t_hon_VNI=ex.mean()/ex.std()*np.sqrt(len(ex))))
    return out

if __name__ == "__main__":
    pd.set_option("display.width", 220)
    v5, a = trade_table("V5", t1.cand); v6, b = trade_table("V6 (V5+em)", t1.cand & em)
    print("== TUNG LENH (giu 15 phien)\n" + pd.DataFrame(a+b).round(2).to_string(index=False))
    vni = t1.idx["close"].pct_change()
    rows = port_stats("V5 danh muc", port(v5), vni) + port_stats("V6 danh muc", port(v6), vni)
    E = pd.read_csv("/home/claude/z/exit_rules_returns.csv", parse_dates=["date"]).set_index("date")
    G = pd.read_csv("/home/claude/z/g_days_W-FRI.csv", parse_dates=["date"]).set_index("date")
    G = G[G.index >= "2013-03-01"]
    rows += port_stats("52 tuan A (4 phan)", E.iloc[:, 0], E["VN-Index"])
    rows += port_stats("52 tuan G2 (thay 2 ma/tuan)", G["G2"], vni.reindex(G.index))
    rows += port_stats("52 tuan G2, bo 3 nam khoa", G["G2"], vni.reindex(G.index), drop_held=True)
    print("\n== DANH MUC (t_lai = Sharpe x can(so nam); t_hon_VNI = lai ngay hon VN-Index)\n"
          + pd.DataFrame(rows).round(2).to_string(index=False))
