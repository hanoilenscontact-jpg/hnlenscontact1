"""Ra soat phan 2: (1b) uoc luong ma tung giao dich o san khac theo bien do; (nhieu) do nhieu do phan bo cho trong tai khoan."""
import sys; sys.argv=["x"]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("audit_ban4.py").read())
# ---- 1b: dung bien do de uoc luong giai doan khong o HOSE ----
st = u.set_index("symbol")["status"]
mask = pd.DataFrame(False, index=cal, columns=C.columns)
info=[]
for s in sus.index:
    b = big[s]; b = b[b]
    if st.get(s) == "chuyen_san":   # roi HOSE sang UPCoM: bo tu phien vuot bien do dau tien
        mask.loc[mask.index >= b.index.min(), s] = True; info.append((s,"roi HOSE tu",b.index.min().date()))
    else:                            # chuyen len HOSE: bo den phien vuot bien do cuoi cung
        mask.loc[mask.index <= b.index.max(), s] = True; info.append((s,"len HOSE sau",b.index.max().date()))
d0["nghi_van_ngoai_HOSE"] = [bool(mask.at[x.ngay, x.ma]) for x in d0.itertuples()]
zz = d0[d0.nghi_van_ngoai_HOSE & ~d0.truoc_HOSE]
print(f"[1b] Lenh Ban 4 roi vao giai doan nghi khong o HOSE (ngoai 47 ma da biet): {len(zz)}; TB {zz.r.mean()*100:.2f}%, trung vi {zz.r.median()*100:.2f}%; theo nam {zz.groupby('nam').size().to_dict()}")
print(zz.groupby("ma").agg(lenh=("r","size"),lai_tb=("r","mean")).assign(lai_tb=lambda q:(q.lai_tb*100).round(1)).sort_values("lenh",ascending=False).head(25).to_string())
B4x = B4m & ~mask
d1b = trades(t1.pick(B4x)); add("1b_bo_ca_nghi_van", d1b)
# gop thuc te + 1b
B4c2 = B4_real & ~mask
for s_, dt in mv.items():
    if s_ in B4c2.columns: B4c2.loc[B4c2.index <= dt, s_] = False
pk = t1.pick(B4c2); pk["gap"] = [gap_next.at[x.ngay, x.ma] for x in pk.itertuples()]
d9b, _ = floor_exit(trades(pk[pk.gap < 0.068][["ngay","ma"]]))
add("9b_gop_thuc_te_ca_nghi_van_phi_0.4%", d9b, cost=0.004, buy_first=True, no_dup=True)
# ---- nhieu do phan bo cho: bo ngau nhien 5% lenh, 200 lan ----
rng = np.random.default_rng(42); sims=[]; cg=[]
for k in range(200):
    keep = rng.random(len(d0)) > 0.05
    y, dd, iv, c_, _ = acct(d0[keep].reset_index(drop=True)); sims.append(y); cg.append(c_)
S = pd.DataFrame(sims)
band = pd.DataFrame({"Ban4": y0, "p10": S.quantile(.1), "trung_vi": S.median(), "p90": S.quantile(.9), "rong_p10_p90": S.quantile(.9)-S.quantile(.1)})
print("\n=== Nhieu: bo ngau nhien 5% lenh, 200 lan (lai tai khoan %/nam) ==="); print(band.round(1).to_string())
print(f"CAGR: p10 {np.percentile(cg,10):.2f}, trung vi {np.median(cg):.2f}, p90 {np.percentile(cg,90):.2f}")
band.to_csv("audit_nhieu.csv")
print("\n=== Lai tai khoan moi nam (%) ==="); print(TAB[["Ban4","1_bo_truoc_HOSE","1b_bo_ca_nghi_van","9b_gop_thuc_te_ca_nghi_van_phi_0.4%"]].round(1).to_string())
N = pd.DataFrame(NOTE).T; print(N.to_string()); N.to_csv("audit2_tom_tat.csv"); TAB.to_csv("audit2_tung_nam.csv")
# ETF vs VNI
etf = pd.read_csv(f"{D}/stocks_long/E1VFVN30.csv", parse_dates=["date"]).set_index("date")["close"]
v = t1.idx["close"]; a0 = max(etf.index[0], pd.Timestamp("2017-01-01"))
e_ = etf[etf.index>=a0]; v_ = v[v.index>=a0]
yrs_ = (e_.index[-1]-e_.index[0]).days/365.25
print(f"\nTu {e_.index[0].date()} den {e_.index[-1].date()}: ETF VN30 {((e_.iloc[-1]/e_.iloc[0])**(1/yrs_)-1)*100:.2f}%/nam, VN-Index {((v_.iloc[-1]/v_.iloc[0])**(1/yrs_)-1)*100:.2f}%/nam; ETF bat dau du lieu {etf.index[0].date()}")
