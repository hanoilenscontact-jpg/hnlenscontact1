"""Ban 4: tin hieu bi bo lo (het suat/het tien) vs da vao; va 'vao moi tin hieu'. 04/12/2026 toi."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("audit2.py").read().split("# ---- nhieu do phan bo cho")[0])
nen = g["nen_ato"]

def run_track(d, cost=COST, buy_first=False, no_dup=False, size=0.1, cap=10):
    d = d.reset_index(drop=True).copy()
    ev = {}
    for k, x in enumerate(d.itertuples()): ev.setdefault(int(x.vi), []).append((k, x))
    status = np.array(["chua_xet"]*len(d), dtype=object); frac = np.zeros(len(d))
    eq = np.ones(n); cash = 1.0; op = []; inv = np.zeros(n)
    for i in range(n):
        def do_close():
            nonlocal cash, op
            keep = []
            for p in op:
                if i == p["ri"]: cash += p["amt"]*(p["px"]/p["gv"]-cost)
                else: keep.append(p)
            op = keep
        def do_open():
            nonlocal cash
            for k, x in ev.get(i, []):
                if len(op) >= cap: status[k] = "het_suat"; continue
                if no_dup and any(p["j"] == int(x.j) for p in op): status[k] = "dang_giu_ma"; continue
                tot = cash+sum(p["amt"]*Ca[i-1, p["j"]]/p["gv"] for p in op); amt = min(size*tot, cash)
                if amt <= 1e-9: status[k] = "het_tien"; continue
                op.append(dict(amt=amt, j=int(x.j), gv=x.gv, ri=int(x.ri), px=x.px)); cash -= amt
                status[k] = "da_vao" if amt >= size*tot*0.999 else "vao_thieu_tien"; frac[k] = amt/(size*tot)
        if buy_first: do_open(); do_close()
        else: do_close(); do_open()
        mv = sum(p["amt"]*Ca[i, p["j"]]/p["gv"] for p in op if i < p["ri"])
        eq[i] = cash+mv; inv[i] = mv/eq[i]
    s = pd.Series(eq, index=cal)
    y = s.resample("YE").last().pct_change(); y.index = y.index.year
    iv = pd.Series(inv, index=cal).groupby(cal.year).mean()
    cagr = (s.iloc[-1]/s[s.index >= "2013-01-02"].iloc[0])**(1/((s.index[-1]-pd.Timestamp("2013-01-02")).days/365.25))-1
    d["trang_thai"] = status; d["ty_le_tien"] = frac
    return d, y.reindex(YRS)*100, iv.reindex(YRS)*100, cagr*100, s

def compare(d, cost):
    d = d.copy()
    d["r_c"] = d.px/d.gv-1-cost
    d["hon_ro"] = (d.px/d.gv-1) - (d.nen+0.003)
    d["vao"] = d.trang_thai.isin(["da_vao", "vao_thieu_tien"])
    rows = []
    for y in YRS:
        z = d[d.nam == y]; a, b = z[z.vao], z[~z.vao]
        f = lambda q, c: q[c].median()*100 if len(q) else np.nan
        m = lambda q, c: q[c].mean()*100 if len(q) else np.nan
        rows.append(dict(nam=y, tin_hieu=len(z), da_vao=len(a), bo_lo=len(b),
                         lai_tb_vao=m(a, "r_c"), lai_tb_bo_lo=m(b, "r_c"), lai_tv_vao=f(a, "r_c"), lai_tv_bo_lo=f(b, "r_c"),
                         hon_ro_vao=m(a, "hon_ro"), hon_ro_bo_lo=m(b, "hon_ro"),
                         cu_lon_vao=(a.r_c >= 0.15).mean()*100 if len(a) else np.nan, cu_lon_bo_lo=(b.r_c >= 0.15).mean()*100 if len(b) else np.nan,
                         tong_diem_vao=a.r_c.sum()*100, tong_diem_bo_lo=b.r_c.sum()*100))
    T = pd.DataFrame(rows).set_index("nam")
    a, b = d[d.vao], d[~d.vao]
    tot = dict(tin_hieu=len(d), da_vao=len(a), bo_lo=len(b), lai_tb_vao=a.r_c.mean()*100, lai_tb_bo_lo=b.r_c.mean()*100,
               lai_tv_vao=a.r_c.median()*100, lai_tv_bo_lo=b.r_c.median()*100, hon_ro_vao=a.hon_ro.mean()*100, hon_ro_bo_lo=b.hon_ro.mean()*100,
               cu_lon_vao=(a.r_c >= .15).mean()*100, cu_lon_bo_lo=(b.r_c >= .15).mean()*100,
               tong_diem_vao=a.r_c.sum()*100, tong_diem_bo_lo=b.r_c.sum()*100)
    big = d[d.r_c >= 0.15]
    return T, tot, d, big.vao.mean()*100, len(big)

def max_conc(d):
    c = np.zeros(n+2)
    for x in d.itertuples(): c[int(x.vi)] += 1; c[int(x.ri)+1] -= 1   # giu tu vi den ri (ban cuoi phien ri)
    return int(np.cumsum(c).max())

pd.set_option("display.width", 260); pd.set_option("display.max_columns", 30)
OUT = {}
for nm, d, cost, bf, nd in [("Ban4_goc", d0, COST, False, False), ("Ban4_thuc_te", d9b, 0.004, True, True)]:
    d = d.copy(); d["nen"] = nen.reindex(d.ngay).values
    tr, y10, iv10, cg10, s10 = run_track(d, cost, bf, nd)
    T, tot, dd_, pct_big_vao, n_big = compare(tr, cost)
    K = max_conc(d) + 1
    trA, yA, ivA, cgA, sA = run_track(d, cost, bf, nd, size=1.0/K, cap=10**6)
    TA, totA, _, _, _ = compare(trA, cost)
    print(f"\n######## {nm}: {len(d)} tin hieu; tai khoan 10 lenh vao {tot['da_vao']} ({tot['da_vao']/len(d)*100:.0f}%); "
          f"cu lon (>=15%): {n_big}, tai khoan vao duoc {pct_big_vao:.0f}% so cu lon")
    print("Trang thai:", tr.trang_thai.value_counts().to_dict())
    print("Toan giai doan:", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in tot.items()})
    print(T.round(2).to_string())
    print(f"\nVao moi tin hieu: so lenh mo cung luc toi da {K-1} -> moi lenh 1/{K} von. Tin hieu khong vao duoc: {int((~trA.trang_thai.isin(['da_vao','vao_thieu_tien'])).sum())}")
    print(f"CAGR 2013-2026: 10 lenh x 10% = {cg10:.2f}% | vao moi tin hieu = {cgA:.2f}%")
    Y = pd.DataFrame({"10_lenh_tk": y10, "10_lenh_von_dung_%": iv10, "moi_tin_hieu_tk": yA, "moi_tin_hieu_von_dung_%": ivA,
                      "moi_tin_hieu_lai_tren_von_dung": yA/ivA*100})
    print(Y.round(1).to_string())
    OUT[nm] = dict(T=T, tot=tot, Y=Y, K=K, cg10=cg10, cgA=cgA, n_big=n_big, pct_big_vao=pct_big_vao, tr=tr, trA=trA, s10=s10, sA=sA)
pd.to_pickle(OUT, "b4_missed.pkl")
