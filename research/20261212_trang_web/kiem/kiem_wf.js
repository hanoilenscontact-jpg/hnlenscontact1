const H = require("./harness.js");
(async () => {
  const { call, D } = await H();
  const tmpl = { san: ["HOSE"], thanh_khoan_ty: 3, so_phien_toi_thieu: 220, so_suat: 10, toi_da_moi_ngay: 3, phi_mua: 0.0015, phi_ban: 0.0015, giu_toi_da_phien: "{g}", khong_mua_lai_ngay: 15, bo_qua_gap_pct: 6.8,
    dinh_nghia: { SC: "IF(ROC(60) >= 15 AND ROC(60) <= 40, 2, IF(ROC(60) >= 10 AND ROC(60) < 15, 1, IF(ROC(60) > 40, -2, IF(ROC(60) < -20, 1, 0)))) + IF(RSI(14) > {r}, 2, IF(RSI(14) > 75, 1, 0))", VR: "V / SMA(V,20)" },
    mua: "VNI > SMA(VNI,50) AND CLV >= 0.65 AND CLV <= 0.85 AND C > REF(C,1) AND SMA(C,5) > SMA(C,20) AND SC >= 2 AND VR >= 1 AND C / HHV(H,250,200) >= 0.88", ban: "", xep_hang: ["SC", "RSI(14)", "VR"] };
  const grid = { g: [10, 15, 20], r: [78, 80, 82] };
  const cfg = { nam_dau: 2016, cua_so: "neo", muc_tieu: "lai", bo2021: true, so_ngau_nhien: 20 };
  let t0 = Date.now(); const W = await call({ t: "wf", id: 1, tmpl, grid, cfg }); console.log("walk-forward 9 bo + 20 ngau nhien:", ((Date.now() - t0) / 1000).toFixed(1) + "s");
  const pct = x => (x * 100).toFixed(2);
  console.log("ngoai mau 2016-2024 bo2021", pct(W.oos.bo_2021), "VNI", pct(W.oos.vni_bo_2021), "sut", pct(W.oos.sut), "nam hon VNI", W.oos.so_nam_hon_vni + "/" + W.oos.so_nam_xet, "biet truoc", pct(W.biet_truoc.bo_2021), JSON.stringify(W.biet_truoc.params));
  console.log("chon tung nam", Object.entries(W.chon).map(([y, c]) => y + ":" + JSON.stringify(c.params)).join(" "), "| cuoi", JSON.stringify(W.cuoi.params));
  console.log("ngau nhien", W.ngau_nhien.map(x => pct(x)).join(" "));
  // KIEM DOC LAP: chay tung bo rieng (backtest), tu chon theo nam truoc, tu ghep, so voi ket qua walk-forward
  const combos = VNBT.expandGrid(tmpl, grid); const runs = combos.map(c => VNBT.backtest(D, Object.assign({}, c.spec, { ket_thuc: "2024-12-31" }), {}));
  let ok = true; const E = { 2015: 1 }; let acc = 1;
  for (let Y = 2016; Y <= 2024; Y++) {
    let best = -1, bv = -Infinity;
    runs.forEach((R, i) => { let g = 1, n = 0; for (let y = 2013; y < Y; y++) { if (y === 2021) continue; g *= 1 + R.nam[y]; n++; } const v = Math.pow(g, 1 / n) - 1; if (v > bv) { bv = v; best = i; } });
    if (best !== W.chon[Y].i) { ok = false; console.log("LECH chon nam", Y, best, W.chon[Y].i); }
    const r = runs[best].nam[Y]; if (Math.abs(r - W.oos.nam[Y]) > 1e-9) { ok = false; console.log("LECH lai nam", Y, r, W.oos.nam[Y]); }
    if (Y !== 2021) acc *= 1 + r;
  }
  const yrs = (Date.parse("2024-12-31") - Date.parse(D.dates[D.dates.findIndex(d => d >= "2016-01-01") - 1])) / 864e5 / 365.25 - 1;
  console.log("lai kep bo2021 tu tinh (xap xi theo nam)", pct(Math.pow(acc, 1 / yrs) - 1), "| khop chon va lai tung nam:", ok);
})();
