exec(open("tl_kiem.py").read().split("rule = \"W-FRI\"")[0]); rule = "W-FRI"
from scipy import stats as st
z = pd.read_csv(f"{OUT4}/lenh_moc.csv", parse_dates=["ngay_mua", "ngay_ban"]); z = z[(z.nam != 2021) & z.hv].copy()
cache, R = {}, []
for r in z.itertuples():
    if r.ma not in cache:
        d = fl.load(f"{DATA}/stocks_long/{r.ma}.csv"); w = d.resample(rule).agg({"high": "max", "low": "min", "close": "last"}).dropna()
        tr, _ = gate_trace(w); w["h52"] = w.high.rolling(52, min_periods=40).max(); cache[r.ma] = (w, tr)
    w, tr = cache[r.ma]; pre = tr[tr.index < r.ngay_mua]
    if not len(pre): continue
    wb = pre.iloc[-1]; st0 = pre.state.values
    # tuan cong mo gan nhat (0 -> 1) truoc khi mua
    op = np.where((st0[1:] == 1) & (st0[:-1] == 0))[0]
    if len(op):
        wo = pre.index[op[-1] + 1]; c_o = w.close.loc[wo]
        # day thap nhat trong 26 tuan truoc khi mua (chan song)
        lowwin = w.low[(w.index < r.ngay_mua) & (w.index >= r.ngay_mua - pd.Timedelta(weeks=26))]
        R.append(dict(ma=r.ma, lai=r.lai, xa_ho_tro=wb.sup / r.gia_mua - 1, tuan_tu_mo_cong=len(pre) - (op[-1] + 1),
                      tang_tu_mo_cong=r.gia_mua / c_o - 1, gan_dinh52_luc_mo_cong=c_o / w.h52.loc[wo], gan_dinh52_luc_mua=w.close.loc[pre.index[-1]] / w.h52.loc[pre.index[-1]],
                      tang_tu_chan_song=r.gia_mua / lowwin.min() - 1, tuan_tu_chan_song=int(((r.ngay_mua - lowwin.idxmin()).days) // 7)))
D = pd.DataFrame(R); D.to_csv(f"{OUT4}/xa_trendline_chan_song.csv", index=False)
q = D.xa_ho_tro.quantile([1/3, 2/3]).values
D["nhom"] = np.where(D.xa_ho_tro <= q[0], "xa nhat", np.where(D.xa_ho_tro <= q[1], "giua", "gan nhat"))
print("nguong:", q.round(3))
for g in ["gan nhat", "giua", "xa nhat"]:
    x = D[D.nhom == g]; print(g, len(x), "lai TB", round(x.lai.mean()*100, 2), "thang lon %", round((x.lai >= .30).mean()*100, 1), "thua lon %", round((x.lai <= -.15).mean()*100, 1), "cach ho tro TV", round(x.xa_ho_tro.median()*100, 1))
print("t xa - gan:", round(st.ttest_ind(D[D.nhom == "xa nhat"].lai, D[D.nhom == "gan nhat"].lai, equal_var=False).statistic, 2))
for g, m in [("thang lon", D.lai >= .30), ("thua lon", D.lai <= -.15), ("tat ca", D.lai > -9)]:
    x = D[m]; print(g, len(x), "cach ho tro TV", round(x.xa_ho_tro.median()*100, 1), "| tang tu chan song TV", round(x.tang_tu_chan_song.median()*100, 1), "tuan tu chan song TV", x.tuan_tu_chan_song.median(),
                  "| tang tu luc mo cong TV", round(x.tang_tu_mo_cong.median()*100, 1), "tuan tu mo cong TV", x.tuan_tu_mo_cong.median(), "| gan dinh52 luc mo cong TV", round(x.gan_dinh52_luc_mo_cong.median()*100, 1), "luc mua", round(x.gan_dinh52_luc_mua.median()*100, 1))
