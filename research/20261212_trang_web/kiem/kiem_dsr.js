const H = require("./harness.js"), fs = require("fs");
(async () => {
  const { call, D } = await H();
  const spec = JSON.parse(fs.readFileSync("../b4_spec.json")); const tmpl = Object.assign({}, spec, { giu_toi_da_phien: "{g}" });
  const R = await call({ t: "wf", id: 1, tmpl, grid: { g: [10, 15] }, cfg: { nam_dau: 2016, cua_so: "neo", muc_tieu: "lai", bo2021: true, so_ngau_nhien: 0 } });
  const rets = []; for (let i = 1; i < R.curve.length; i++) rets.push(R.curve[i][1] / R.curve[i - 1][1] - 1);
  const out = { rets, js: {} };
  for (const [N, V] of [[1, NaN], [5, NaN], [20, 0.0004], [100, 0.001]]) { const st = VNBT.retStats(rets); out.js[N + "_" + V] = Object.assign({}, VNBT.dsr(st, N, V), { st }); }
  fs.writeFileSync("dsr.json", JSON.stringify(out)); console.log(JSON.stringify(out.js, null, 0));
})();
