const fs = require("fs"); const nap = require("./nap.js");
(async () => {
  const D = await nap(); const spec = JSON.parse(fs.readFileSync("../b4_spec.json"));
  const pct = x => (x * 100).toFixed(2);
  for (const o of [{ trung: true, thu_tu_abc: true }, {}]) {
    const log = []; const t0 = Date.now(); const R = VNBT.backtest(D, spec, Object.assign({ logSig: log }, o)); const T = R.tom_tat;
    console.log(JSON.stringify(o), "bo2021", pct(T.bo_2021), "lai kep", pct(T.lai_kep), "13-19", pct(T.g1319), "20-26 bo2021", pct(T.g2026_bo2021), "sut", pct(T.sut_lon_nhat), "lenh", T.so_lenh, "tin hieu", log.length, ((Date.now() - t0) / 1000).toFixed(1) + "s");
    if (o.trung) { fs.writeFileSync("js_sig.json", JSON.stringify(log)); fs.writeFileSync("js_exec.json", JSON.stringify(R.trades.map(t => [t.mua, t.ma, t.ban]))); }
  }
})();
