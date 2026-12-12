// Luong rieng: nap du lieu, chay thu, walk-forward, so ngau nhien. Trang khong bi dung hinh khi dang tinh.
importScripts("engine.js?v=2");
const KHOA_TU = "2025-01-01", TRUOC_KHOA = "2024-12-31";   // doan du lieu khoa (giu nguyen, khong doi sau khi da xem ket qua)
let D = null, LAST = null, HUY = false;

async function getGz(url, onBytes) {
  const r = await fetch(url); if (!r.ok) throw new Error("Không tải được " + url + " (" + r.status + ")");
  const rd = r.body.getReader(), parts = [];
  for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); onBytes(value.length); }
  // tep la gzip ma hoa base64 (may chu chi phuc vu tep van ban)
  const b64 = await new Blob(parts).text(), bin = atob(b64.replace(/\s+/g, "")), u8 = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
  return await new Response(new Blob([u8]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
}
async function init() {
  const ix = await (await fetch("data/index.json?v=2", { cache: "no-cache" })).json();
  const total = ix.files.reduce((a, f) => a + (f.bytes || 0), 0); let got = 0; const bufs = {};
  for (const f of ix.files) bufs[f.file] = await getGz("data/" + f.file, n => { got += n; postMessage({ t: "tai", got, total }); });
  postMessage({ t: "giai_ma" });
  D = await VNBT.loadData(async f => bufs[f], async () => ix); for (const k in bufs) delete bufs[k];
  const last = j => { const S = D.stocks[j]; return S.ex[S.n - 1]; };
  const ma = D.stocks.map((s, j) => ({ ma: s.ma, san: VNBT.SAN[last(j)] || "" })).sort((a, b) => a.ma < b.ma ? -1 : 1);
  postMessage({ t: "san_sang", ma, tu: D.dates[0], den: D.dates[D.NC - 1], khoa_tu: KHOA_TU });
}
function stock(m, khung) {
  const j = D.byMa[m]; if (j === undefined) throw new Error("Không có mã " + m);
  const X = VNBT.fullView(D, j), rows = [];
  if (khung === "tuan") { const W = VNBT.weeklyView(D, X);
    for (let w = 0; w < D.NW; w++) if (Number.isFinite(W.C[w])) rows.push([D.dates[W.last[w]], W.O[w], W.H[w], W.L[w], W.C[w], W.V[w], Math.round(W.GT[w] / 1e6)]); }
  else for (let k = 0; k < D.NC; k++) if (Number.isFinite(X.C[k])) rows.push([D.dates[k], X.O[k], X.H[k], X.L[k], X.C[k], X.V[k], Math.round(X.GT[k] / 1e6)]);
  return { ma: m, khung, rows };
}
function tl(m, khung, tol) {
  const j = D.byMa[m]; if (j === undefined) throw new Error("Không có mã " + m);
  const X = VNBT.fullView(D, j), W = khung === "tuan" ? VNBT.weeklyView(D, X) : null, view = W || X;
  const T = VNBT.tlCompute(view, khung, tol), dOf = q => D.dates[W ? W.last[T.idx[q]] : T.idx[q]], lowOf = q => Math.exp(T.Lg[q]);
  const nb = T.idx.length;
  const segs = T.segs.map(g => { const stop = g.end == null ? nb - 1 : g.end, line = [];
    for (let q = g.a; q <= stop; q++) line.push([dOf(q), Math.exp(T.Lg[g.a] + g.m * (q - g.a))]);
    return { line, diem: g.touch_idx.map(q => [dOf(q), lowOf(q)]), xac_nhan: dOf(g.start), ket: g.end == null ? null : dOf(g.end), het_han: g.het_han != null, cham: g.touch_idx.length }; });
  return { ma: m, khung, tol: T.tol, segs };
}
function packRun(R) {
  const d = D.dates, eq = [], vni = [], v0 = D.VNI[R.start - 1];
  for (let k = R.start - 1; k <= R.end; k++) { eq.push([d[k], R.eq[k]]); vni.push([d[k], D.VNI[k] / v0]); }
  return { tom_tat: R.tom_tat, nam: R.nam, vni_nam: R.vni_nam, eq, vni, trades: R.trades, dang_giu: R.dang_giu };
}
const tick = () => new Promise(r => setTimeout(r, 0));
function khoaInfo(R) { // ket qua rieng doan khoa (chi khi da mo)
  const h0 = D.dates.findIndex(x => x >= KHOA_TU); if (h0 < 1 || h0 > R.end) return null;
  return { tu: D.dates[h0], den: D.dates[R.end], lai_kep: VNBT.cagrIdx(D, R.eq, h0 - 1, R.end), vni_lai_kep: VNBT.cagrIdx(D, D.VNI, h0 - 1, R.end), sut: VNBT.maxDD(R.eq, h0 - 1, R.end),
    nam: VNBT.yearly(D, R.eq, h0 - 1, R.end), vni_nam: VNBT.yearly(D, D.VNI, h0 - 1, R.end), so_lenh: R.trades.filter(t => t.mua >= KHOA_TU).length };
}

async function walkForward(m) {
  const { tmpl, grid, cfg } = m; HUY = false;
  const combos = VNBT.expandGrid(tmpl, grid); if (combos.length > 300) throw new Error("Quá nhiều bộ thông số (" + combos.length + "), tối đa 300");
  const specs = combos.map(c => Object.assign({}, c.spec, { ket_thuc: TRUOC_KHOA }));
  for (const s of specs) VNBT.normSpec(s);
  const runs = [], B = 6; const prog = (pha, xong, tong) => postMessage({ t: "wf_buoc", id: m.id, pha, xong, tong });
  for (let i = 0; i < specs.length; i += B) {
    const batch = specs.slice(i, i + B); prog("chay", i, specs.length);
    const items = VNBT.prepare(D, batch, { onStock: (a, n) => prog("chay", i + batch.length * a / n, specs.length) });
    for (const it of items) { const R = VNBT.simulate(D, it, {}); runs.push({ eq: R.eq, start: R.start, end: R.end, tom_tat: R.tom_tat, nam: R.nam, sched: R.buySchedule }); }
    await tick(); if (HUY) throw new Error("Đã dừng");
  }
  if (runs[0].start >= runs[0].end) throw new Error("Khoảng thời gian quá ngắn");
  const sel = VNBT.wfSelect(D, runs, cfg); const oos = VNBT.oosSummary(D, sel.E, sel.t0, sel.end);
  // neu biet truoc bo tot nhat (de thay muc "an may" khi chon)
  let hb = -1, hv = -Infinity; runs.forEach((r, i) => { const v = VNBT.cagrIdx(D, r.eq, sel.t0 - 1, sel.end, 2021); if (v > hv) { hv = v; hb = i; } });
  // so voi mua ngau nhien: chay lai cac bo duoc chon, mua ngau nhien dung so ma moi ngay, cung luat ban, ghep theo nam nhu that
  const U = [...new Set(Object.values(sel.choice))], pl = [];
  if (cfg.so_ngau_nhien > 0) {
    prog("ngau_nhien", 0, cfg.so_ngau_nhien);
    const items = VNBT.prepare(D, U.map(u => specs[u])); const itOf = {}; U.forEach((u, q) => itOf[u] = items[q]);
    for (let s = 1; s <= cfg.so_ngau_nhien; s++) {
      const eqs = {}; for (const u of U) eqs[u] = VNBT.simulate(D, itOf[u], { placebo: runs[u].sched, seed: 7919 * s + 13 }).eq;
      const Ep = VNBT.stitch(D, eqs, sel.choice, sel.t0, sel.end); pl.push(VNBT.cagrIdx(D, Ep, sel.t0 - 1, sel.end, 2021));
      if (s % 5 === 0) { prog("ngau_nhien", s, cfg.so_ngau_nhien); await tick(); if (HUY) throw new Error("Đã dừng"); }
    }
  }
  const curve = []; const v0 = D.VNI[sel.t0 - 1];
  for (let k = sel.t0 - 1; k <= sel.end; k++) curve.push([D.dates[k], sel.E[k], D.VNI[k] / v0]);
  return { so_bo: combos.length, combos: combos.map((c, i) => ({ params: c.params, bo_2021: runs[i].tom_tat.bo_2021, sut: runs[i].tom_tat.sut_lon_nhat, so_lenh: runs[i].tom_tat.so_lenh })),
    chon: Object.fromEntries(Object.entries(sel.choice).map(([y, i]) => [y, { i, params: combos[i].params, nam_chon: sel.detail[y].nam_chon }])),
    cuoi: { i: sel.final, params: combos[sel.final].params }, oos, biet_truoc: { i: hb, params: combos[hb].params, bo_2021: hv }, ngau_nhien: pl, curve };
}

onmessage = async e => {
  const m = e.data;
  if (m.t === "huy") { HUY = true; return; }
  try {
    if (m.t === "init") { try { return await init(); } catch (er) { return postMessage({ t: "loi_tai", msg: String(er && er.message || er) }); } }
    if (m.t === "stock") return postMessage({ t: "ok", id: m.id, data: stock(m.ma, m.khung) });
    if (m.t === "tl") return postMessage({ t: "ok", id: m.id, data: tl(m.ma, m.khung, m.tol) });
    if (m.t === "run") {
      const spec = Object.assign({}, m.spec, { ket_thuc: m.mo_khoa ? null : TRUOC_KHOA });
      const t0 = Date.now(); const R = VNBT.backtest(D, spec, {}); if (!m.khong_ghi) LAST = R;
      const out = packRun(R); out.giay = (Date.now() - t0) / 1000; if (m.mo_khoa) out.khoa = khoaInfo(R);
      return postMessage({ t: "ok", id: m.id, data: out });
    }
    if (m.t === "placebo") {
      const L = LAST; if (!L) throw new Error("Chưa chạy chiến lược"); const out = [];   // giu dung lan chay luc bat dau, du giua chung co lan chay moi
      for (let s = 1; s <= m.n; s++) { out.push(VNBT.simulate(D, L.it, { placebo: L.buySchedule, seed: 7919 * s + 13 }).tom_tat.bo_2021);
        if (s % 5 === 0) { postMessage({ t: "buoc", id: m.id, xong: s, n: m.n }); await tick(); } }
      return postMessage({ t: "ok", id: m.id, data: out });
    }
    if (m.t === "wf") return postMessage({ t: "ok", id: m.id, data: await walkForward(m) });
  } catch (err) { postMessage({ t: "loi", id: m.id, msg: String(err && err.message || err) }); }
};
