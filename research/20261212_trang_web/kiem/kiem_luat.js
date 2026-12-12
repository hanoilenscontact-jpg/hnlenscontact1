// Kiem: (1) chuan bi nhieu bo mot luot = chay tung bo; (2) luat tung lenh; (3) khong nhin truoc (cat du lieu tai ngay T)
const nap = require("./nap.js");
const SPECS = [
  { ten: "vuot dinh ngay", san: ["HOSE", "HNX"], thanh_khoan_ty: 3, so_phien_toi_thieu: 120, so_suat: 10, toi_da_moi_ngay: 2, cat_lo_pct: 7, mua: "VNI > SMA(VNI,50) AND C > REF(HHV(H,20),1) AND V > 1.5 * SMA(V,20)", ban: "C < SMA(C,20)", xep_hang: ["ROC(20)"] },
  { ten: "tuan trendline", khung: "tuan", san: ["HOSE"], thanh_khoan_ty: 2, so_suat: 10, toi_da_moi_ngay: 3, mua: "TL_CO() AND C > SMA(C,10) AND VNI > SMA(VNI,40)", ban: "TL_GAY()", xep_hang: ["C / HHV(H,52)"], chot_loi_pct: 60 },
  { ten: "ngay + TUAN", san: ["HOSE"], thanh_khoan_ty: 3, so_suat: 8, toi_da_moi_ngay: 2, khong_mua_lai_ngay: 10, mua: "C > REF(HHV(H,20),1) AND TUAN(TL_CO())", ban: "TUAN(TL_GAY()) OR C < SMA(C,50)", xep_hang: ["RSI(14)", "-ROC(5)"], giu_toi_da_phien: 60 },
  { ten: "TL ngay", san: ["HOSE", "HNX", "UPCOM"], thanh_khoan_ty: 1, so_suat: 12, toi_da_moi_ngay: 3, mua: "TL_CO() AND CROSS_UP(C, SMA(C,20))", ban: "TL_GAY()", cat_lo_pct: 10, xep_hang: ["V / SMA(V,20)"], dinh_nghia: { X: "SMA(C,5)" } },
];
(async () => {
  const D = await nap(); const A = VNBT._acc; const pct = x => (x * 100).toFixed(2);
  let t0 = Date.now(); const items = VNBT.prepare(D, SPECS); const tP = (Date.now() - t0) / 1000;
  let bad = 0;
  for (let i = 0; i < SPECS.length; i++) {
    const R1 = VNBT.simulate(D, items[i], {}); t0 = Date.now(); const R2 = VNBT.backtest(D, SPECS[i], {}); const t1 = (Date.now() - t0) / 1000;
    const same = JSON.stringify(R1.trades) === JSON.stringify(R2.trades) && JSON.stringify(R1.tom_tat) === JSON.stringify(R2.tom_tat);
    if (!same) bad++;
    const T = R2.tom_tat; console.log(SPECS[i].ten, "| chay rieng", t1 + "s | giong khi chay chung:", same, "| bo2021", pct(T.bo_2021), "sut", pct(T.sut_lon_nhat), "lenh", T.so_lenh, "het du lieu", T.so_lenh_het_du_lieu, "| con giu cuoi ky", R2.dang_giu.length);
    // luat tung lenh
    const it = items[i], P = it.P, errs = [];
    const buyS = VNBT.compile(P.mua, P.dinh_nghia), sellS = P.ban ? VNBT.compile(P.ban, P.dinh_nghia) : null;
    const byMa = {}; for (const t of R2.trades) (byMa[t.ma] = byMa[t.ma] || []).push(t);
    for (const [m, ts] of Object.entries(byMa)) {
      const j = D.byMa[m], S = D.stocks[j], X = VNBT.fullView(D, j), Wv = VNBT.weeklyView(D, X);
      const ctxD = { N: D.NC, VNI: D.VNI, khung: "ngay", view: X, cache: new Map(), D }; let ctxW = null; ctxD.getW = () => ctxW || (ctxW = { N: D.NW, VNI: D.VNIw, khung: "tuan", view: Wv, cache: new Map(), D });
      const ctx = it.tuan ? ctxD.getW() : ctxD; const B = VNBT.evalNode(buyS, ctx), SL = sellS ? VNBT.evalNode(sellS, ctx) : null;
      const at = (arr, k) => it.tuan ? (D.weekEnd[D.wk[k]] === k ? arr[D.wk[k]] : 0) : arr[k];
      for (const t of ts) {
        const b = D.dates.indexOf(t.mua), s = D.dates.indexOf(t.ban);
        if (t.ly_do === "het du lieu") { if (s !== S.i0 + S.n - 1 || Math.abs(A.cfAt(S, s) - t.gia_ban) > 1e-9) errs.push(["het du lieu", t]); continue; }
        if (Math.abs(A.oAt(S, b) - t.gia_mua) > 1e-9) errs.push(["gia mua", t]);
        if (Math.abs(A.oAt(S, s) - t.gia_ban) > 1e-9) errs.push(["gia ban", t]);
        if (s - b < 3) errs.push(["T+2", t]);
        const lim = VNBT.LIM[A.exAt(S, s)] ?? 0.07; if (A.oAt(S, s) <= A.cfAt(S, s - 1) * (1 - lim) * 1.003) errs.push(["ban gia san", t]);
        const limb = VNBT.LIM[A.exAt(S, b)] ?? 0.07; if (A.oAt(S, b) >= A.cfAt(S, b - 1) * (1 + limb) * 0.997) errs.push(["mua gia tran", t]);
        if (P.bo_qua_gap_pct != null && A.oAt(S, b) >= A.cfAt(S, b - 1) * (1 + P.bo_qua_gap_pct / 100)) errs.push(["mua qua nguong gap", t]);
        if (!at(B, b - 1) || !it.elig[j][b - 1]) errs.push(["mua khong co tin hieu", t]);
        if (t.ly_do === "cat lo") { let ok = false; for (let k = b; k < s; k++) if (A.cAt(S, k) <= t.gia_mua * (1 - P.cat_lo_pct / 100)) ok = true; if (!ok) errs.push(["cat lo", t]); }
        if (t.ly_do === "chot loi") { let ok = false; for (let k = b; k < s; k++) if (A.cAt(S, k) >= t.gia_mua * (1 + P.chot_loi_pct / 100)) ok = true; if (!ok) errs.push(["chot loi", t]); }
        if (t.ly_do === "dieu kien ban") { let ok = false; for (let k = b; k < s; k++) if (at(SL, k)) ok = true; if (!ok) errs.push(["dieu kien ban", t]); }
        if (t.ly_do === "het so phien giu" && s - b < P.giu_toi_da_phien) errs.push(["giu toi da", t]);
      }
    }
    console.log("   loi luat tung lenh:", errs.length, errs.slice(0, 2).map(e => e[0] + " " + e[1].ma + " " + e[1].mua));
    bad += errs.length;
  }
  console.log("chuan bi 4 bo mot luot:", tP + "s");
  // khong nhin truoc: cat du lieu tai 3 ngay thu Sau, tinh lai chuoi, so voi du lieu day du tai moi ngay <= T
  const EXPR = ["TUAN(TL_GAY())", "TUAN(TL_CO())", "TL(3)", "TL_GAY()", "TUAN(SMA(C,10))", "RSI(14)", "C / HHV(H,250,200)", "TUAN(CLV)"];
  let look = 0, checked = 0;
  for (const T of ["2016-07-01", "2020-03-27", "2024-11-29"]) {
    const kT = D.dates.indexOf(T); if (kT < 0 || D.weekEnd[D.wk[kT]] !== kT) { console.log("ngay T khong phai cuoi tuan", T); continue; }
    const D2 = { dates: D.dates.slice(0, kT + 1), VNI: D.VNI.slice(0, kT + 1), stocks: [], byMa: {} };
    for (const S of D.stocks) { const n = Math.max(0, Math.min(S.n, kT + 1 - S.i0)); if (n <= 0) continue;
      const cut = a => a.slice(0, n); D2.stocks.push({ ma: S.ma, i0: S.i0, n, ci: cut(S.ci), od: cut(S.od), hd: cut(S.hd), ld: cut(S.ld), v: cut(S.v), F: cut(S.F), has: cut(S.has), ex: cut(S.ex) }); }
    VNBT.addCalendar(D2);
    for (let q = 0; q < D2.stocks.length; q += 7) {
      const m = D2.stocks[q].ma, X1 = VNBT.fullView(D, D.byMa[m]), X2 = VNBT.fullView(D2, q);
      const mk = (DD, X) => { const c = { N: DD.NC, VNI: DD.VNI, khung: "ngay", view: X, cache: new Map(), D: DD }; let w = null; c.getW = () => w || (w = { N: DD.NW, VNI: DD.VNIw, khung: "tuan", view: VNBT.weeklyView(DD, X), cache: new Map(), D: DD }); return c; };
      const c1 = mk(D, X1), c2 = mk(D2, X2);
      for (const e of EXPR) { const n = VNBT.compile(e), a = VNBT.evalNode(n, c1), b = VNBT.evalNode(VNBT.compile(e), c2);
        for (let k = 0; k <= kT; k++) { checked++; const x = a[k], y = b[k]; if (!(x === y || (Number.isNaN(x) && Number.isNaN(y)))) { look++; if (look <= 3) console.log("NHIN TRUOC?", m, e, D.dates[k], x, y); break; } } }
    }
  }
  console.log("kiem nhin truoc: so gia tri so", checked, "| khac:", look);
  console.log(bad === 0 && look === 0 ? "KET QUA: DAT" : "KET QUA: CO LOI");
})();
