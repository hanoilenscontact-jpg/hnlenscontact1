const fs = require("fs"), zlib = require("zlib"); require("../engine.js");
const W = "/home/claude/web/data/";
const fb = async f => { const b = zlib.gunzipSync(fs.readFileSync(W + f.replace(".txt", ".bin.gz"))); return b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength); };
const fj = async f => JSON.parse(fs.readFileSync(W + f));
(async () => {
  const D = await VNBT.loadData(fb, fj); const out = {};
  const so = g => [g.a, g.b, g.c, g.start, g.end, g.het_han, g.touch_idx, g.m];
  for (let j = 0; j < D.stocks.length; j++) {
    const X = VNBT.fullView(D, j), Wv = VNBT.weeklyView(D, X);
    const td = VNBT.tlCompute(X, "ngay", null), tw = VNBT.tlCompute(Wv, "tuan", null);
    out[X.ma] = { ngay: td.segs.map(so), tuan: tw.segs.map(so), nb_ngay: td.idx.length, nb_tuan: tw.idx.length };
  }
  fs.writeFileSync("tl_js.json", JSON.stringify(out));
  console.log("so ma", Object.keys(out).length, "doan ngay", Object.values(out).reduce((a, v) => a + v.ngay.length, 0), "doan tuan", Object.values(out).reduce((a, v) => a + v.tuan.length, 0));
})();
