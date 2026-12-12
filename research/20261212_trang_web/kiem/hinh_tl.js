// Lay dung du lieu ma trang dung de ve (worker: stock + tl) cho cac ma ngau nhien
const H = require("./harness.js"), fs = require("fs");
(async () => {
  const { call, D } = await H(); let seed = 20261212; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
  const out = [];
  for (const khung of ["tuan", "ngay"]) {
    let tries = 0;
    while (out.filter(x => x.khung === khung).length < 6 && tries++ < 200) {
      const j = Math.floor(rnd() * D.stocks.length), ma = D.stocks[j].ma;
      const t = await call({ t: "tl", id: 9, ma, khung, tol: null }); const segs = t.segs.filter(g => g.line[0][0] >= "2014-01-01"); if (!segs.length) continue;
      const g = segs[Math.floor(rnd() * segs.length)], s = await call({ t: "stock", id: 10, ma, khung });
      out.push({ ma, khung, seg: g, all: t.segs, rows: s.rows });
    }
  }
  fs.writeFileSync("hinh_tl.json", JSON.stringify(out)); console.log(out.map(x => x.ma + "/" + x.khung + " " + x.seg.line[0][0] + "→" + (x.seg.ket || "dang hieu luc") + (x.seg.het_han ? " (het han)" : "") + " cham " + x.seg.cham).join("\n"));
})();
