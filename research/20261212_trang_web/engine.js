// Bo chay kiem tra chien luoc co phieu VN — phien ban 2 (12/12/2026).
// Chay tren trinh duyet va Node. Du lieu: index.json + gia_k (gzip). Gia da dieu chinh co tuc; GT tinh bang gia THAT.
// Moi thay doi so voi ban 1: luu gia chinh xac (so nguyen x100), khung tuan, ham TUAN(), trendline v2.1,
// chuan bi tin hieu cho nhieu bo thong so mot luot, walk-forward, Deflated Sharpe.
(function (root) {
  "use strict";
  const LIM = [0.07, 0.10, 0.15, 0.07];         // bien do HOSE, HNX, UPCOM, khong ro san
  const SAN = ["HOSE", "HNX", "UPCOM", "KHONG_RO"];
  const MISS = -2147483648;

  // ================= NAP DU LIEU =================
  // Moi ma: i0 (chi so phien dau trong lich chung), n phien; ci = gia dong cua x100 (da dien tiep), od/hd/ld = chenh lech x100 so voi ci
  function decodePart(buf, ma) {
    const out = [];
    for (const [s, i0, n, off] of ma) {
      let p = off; const cut = (bytes) => { const b = buf.slice(p, p + bytes); p += bytes; return b; };
      const dc = new Int32Array(cut(4 * n)), od = new Int32Array(cut(4 * n)), hd = new Int32Array(cut(4 * n)), ld = new Int32Array(cut(4 * n));
      const v = new Uint32Array(cut(4 * n)), F = new Float32Array(cut(4 * n)), has = new Uint8Array(cut(n)), ex = new Uint8Array(cut(n));
      const ci = new Int32Array(n); let acc = 0; for (let t = 0; t < n; t++) { acc += dc[t]; ci[t] = acc; }
      out.push({ ma: s, i0, n, ci, od, hd, ld, v, F, has, ex });
    }
    return out;
  }
  function fridayKey(d) { const t = Date.UTC(+d.slice(0, 4), +d.slice(5, 7) - 1, +d.slice(8, 10)); const dow = new Date(t).getUTCDay(); return new Date(t + ((5 - dow + 7) % 7) * 864e5).toISOString().slice(0, 10); }
  function addCalendar(D) {
    const NC = D.dates.length; D.NC = NC; D.dayNum = new Float64Array(NC);
    const wk = new Int32Array(NC), weekEnd = [], weekKey = []; let prev = null;
    for (let k = 0; k < NC; k++) { D.dayNum[k] = Date.parse(D.dates[k]) / 864e5; const key = fridayKey(D.dates[k]);
      if (key !== prev) { weekEnd.push(k); weekKey.push(key); prev = key; } wk[k] = weekEnd.length - 1; weekEnd[weekEnd.length - 1] = k; }
    D.wk = wk; D.weekEnd = Int32Array.from(weekEnd); D.weekKey = weekKey; D.NW = weekEnd.length;
    D.VNIw = new Float64Array(D.NW); for (let w = 0; w < D.NW; w++) D.VNIw[w] = D.VNI[D.weekEnd[w]];
    D.yearOf = new Int32Array(NC); for (let k = 0; k < NC; k++) D.yearOf[k] = +D.dates[k].slice(0, 4);
    return D;
  }
  async function loadData(fetchBuf, fetchJson) {
    const idx = await fetchJson("index.json"); const stocks = [];
    for (const f of idx.files) { const buf = await fetchBuf(f.file); for (const s of decodePart(buf, f.ma)) stocks.push(s); }
    // lich dung o phien cuoi cung con du lieu co phieu (VN-Index co the dai hon vai phien)
    let kLast = 0; for (const s of stocks) kLast = Math.max(kLast, s.i0 + s.n - 1);
    const D = { dates: idx.lich.slice(0, kLast + 1), stocks, VNI: new Float64Array(idx.vnindex_x100.slice(0, kLast + 1).map(x => x / 100)), byMa: Object.fromEntries(stocks.map((s, j) => [s.ma, j])) };
    return addCalendar(D);
  }
  // truy cap nhanh khi mo phong
  const tOf = (S, k) => { const t = k - S.i0; return t >= 0 && t < S.n ? t : -1; };
  const cfAt = (S, k) => { const t = tOf(S, k); return t < 0 ? NaN : S.ci[t] / 100; };
  const cAt = (S, k) => { const t = tOf(S, k); return t < 0 || !S.has[t] ? NaN : S.ci[t] / 100; };
  const oAt = (S, k) => { const t = tOf(S, k); return t < 0 || !S.has[t] || S.od[t] === MISS ? NaN : (S.ci[t] + S.od[t]) / 100; };
  const exAt = (S, k) => { const t = tOf(S, k); return t < 0 ? 255 : S.ex[t]; };

  // ban day du theo lich chung (tao tam cho tung ma khi tinh chi bao)
  function fullView(D, j) {
    const S = D.stocks[j], NC = D.NC;
    const C = new Float64Array(NC).fill(NaN), O = new Float64Array(NC).fill(NaN), H = new Float64Array(NC).fill(NaN), L = new Float64Array(NC).fill(NaN),
      V = new Float64Array(NC).fill(NaN), GT = new Float64Array(NC).fill(NaN), CF = new Float64Array(NC).fill(NaN), EX = new Uint8Array(NC).fill(255), NOBS = new Int32Array(NC);
    let cnt = 0;
    for (let t = 0; t < S.n; t++) {
      const k = S.i0 + t, c = S.ci[t] / 100; CF[k] = c; EX[k] = S.ex[t];
      if (S.has[t]) { cnt++; C[k] = c;
        if (S.od[t] !== MISS) O[k] = (S.ci[t] + S.od[t]) / 100; if (S.hd[t] !== MISS) H[k] = (S.ci[t] + S.hd[t]) / 100; if (S.ld[t] !== MISS) L[k] = (S.ci[t] + S.ld[t]) / 100;
        V[k] = S.v[t]; GT[k] = c * S.F[t] * S.v[t]; }
      NOBS[k] = cnt; }
    for (let k = S.i0 + S.n; k < NC; k++) NOBS[k] = cnt;
    return { ma: S.ma, C, O, H, L, V, GT, CF, EX, NOBS };
  }
  // nen tuan (tuan ket thuc thu Sau, nhu pandas W-FRI): mo = gia mo dau tien, cao = max, thap = min, dong = gia dong cuoi, KL va GT = tong
  function weeklyView(D, X) {
    const NW = D.NW, f = () => new Float64Array(NW).fill(NaN);
    const C = f(), O = f(), H = f(), L = f(), V = f(), GT = f(), last = new Int32Array(NW).fill(-1);
    for (let k = 0; k < D.NC; k++) { if (!Number.isFinite(X.C[k])) continue; const w = D.wk[k];
      if (Number.isFinite(X.O[k]) && !Number.isFinite(O[w])) O[w] = X.O[k];
      if (Number.isFinite(X.H[k])) H[w] = Number.isFinite(H[w]) ? Math.max(H[w], X.H[k]) : X.H[k];
      if (Number.isFinite(X.L[k])) L[w] = Number.isFinite(L[w]) ? Math.min(L[w], X.L[k]) : X.L[k];
      C[w] = X.C[k]; V[w] = (Number.isFinite(V[w]) ? V[w] : 0) + X.V[k]; GT[w] = (Number.isFinite(GT[w]) ? GT[w] : 0) + X.GT[k]; last[w] = k; }
    return { ma: X.ma, C, O, H, L, V, GT, last };
  }

  // ================= HAM CHUOI (giu nguyen ban 1, da doi chieu Python) =================
  function sma(x, n) { const N = x.length, r = new Float64Array(N).fill(NaN); let s = 0, c = 0; const q = [];
    for (let i = 0; i < N; i++) { const v = x[i]; q.push(v); if (Number.isFinite(v)) { s += v; c++; }
      if (q.length > n) { const u = q.shift(); if (Number.isFinite(u)) { s -= u; c--; } }
      if (q.length === n && c === n) r[i] = s / n; } return r; }
  function ema(x, n) { const N = x.length, r = new Float64Array(N).fill(NaN), a = 2 / (n + 1); let e = NaN;
    for (let i = 0; i < N; i++) { const v = x[i]; if (!Number.isFinite(v)) { r[i] = e; continue; } e = Number.isFinite(e) ? a * v + (1 - a) * e : v; r[i] = e; } return r; }
  function rsi(x, n) { const N = x.length, r = new Float64Array(N).fill(NaN); let ag = NaN, al = NaN, prev = NaN, cnt = 0, sg = 0, sl = 0;
    for (let i = 0; i < N; i++) { const v = x[i]; if (!Number.isFinite(v)) { r[i] = NaN; continue; }
      if (Number.isFinite(prev)) { const d = v - prev, g = Math.max(d, 0), l = Math.max(-d, 0); cnt++;
        if (cnt <= n) { sg += g; sl += l; if (cnt === n) { ag = sg / n; al = sl / n; } }
        else { ag = (ag * (n - 1) + g) / n; al = (al * (n - 1) + l) / n; }
        if (cnt >= n) r[i] = al === 0 ? 100 : 100 - 100 / (1 + ag / al); }
      prev = v; } return r; }
  function ref(x, k) { const N = x.length, r = new Float64Array(N).fill(NaN); for (let i = k; i < N; i++) r[i] = x[i - k]; return r; }
  function roll(x, n, f) { const N = x.length, r = new Float64Array(N).fill(NaN);
    for (let i = n - 1; i < N; i++) { let ok = true; const w = []; for (let j = i - n + 1; j <= i; j++) { if (!Number.isFinite(x[j])) { ok = false; break; } w.push(x[j]); } if (ok) r[i] = f(w); } return r; }
  function hhv(x, n, minp) { const N = x.length, r = new Float64Array(N).fill(NaN); const dq = [];
    for (let i = 0; i < N; i++) { while (dq.length && dq[0] <= i - n) dq.shift(); const v = x[i];
      if (Number.isFinite(v)) { while (dq.length && x[dq[dq.length - 1]] <= v) dq.pop(); dq.push(i); }
      let c = 0; for (let j = Math.max(0, i - n + 1); j <= i; j++) if (Number.isFinite(x[j])) c++;
      if (dq.length && c >= (minp || n)) r[i] = x[dq[0]]; } return r; }
  function llv(x, n, minp) { const neg = x.map(v => -v); return hhv(neg, n, minp).map(v => -v); }
  function std(x, n) { return roll(x, n, w => { const m = w.reduce((a, b) => a + b, 0) / w.length; return Math.sqrt(w.reduce((a, b) => a + (b - m) ** 2, 0) / (w.length - 1)); }); }
  function ffill(x) { const r = Float64Array.from(x); for (let i = 1; i < r.length; i++) if (!Number.isFinite(r[i])) r[i] = r[i - 1]; return r; }
  function pct(x) { const f = ffill(x), r = new Float64Array(x.length).fill(NaN); for (let i = 1; i < x.length; i++) if (Number.isFinite(x[i]) && Number.isFinite(f[i - 1])) r[i] = (x[i] / f[i - 1] - 1) * 100; return r; }
  const map2 = (a, b, f) => { const N = a.length, r = new Float64Array(N); for (let i = 0; i < N; i++) r[i] = f(a[i], b[i]); return r; };

  // ================= TRENDLINE v2.1 (chep dung tl_v2.py: support_v2) =================
  // Lg, Cg: log gia thap nhat / dong cua tren chuoi nen cua chinh ma do (khong co nen trong).
  function supportV2(Lg, Cg, tol, nbreak, k, maxpiv, minSpan, stale) {
    const n = Cg.length; let lows = [], act = null, below = 0, lastBrk = -1, lastTouch = -1;
    const val = new Float64Array(n).fill(NaN), has = new Uint8Array(n), brk = new Uint8Array(n), segs = [];
    for (let i = 0; i < n; i++) {
      const t = i - k;
      let isPiv = false;
      if (t - k >= 0 && t > lastBrk) { let mn = Infinity, bad = false; for (let q = t - k; q <= t + k; q++) { const x = Lg[q]; if (!(x === x)) { bad = true; break; } if (x < mn) mn = x; } isPiv = !bad && Lg[t] <= mn; }
      if (isPiv) {
        lows.push(t); const P = lows.slice(-maxpiv);
        if (act === null && P.length >= 3) {
          const c = P[P.length - 1]; let best = null;
          for (let ia = 0; ia < P.length - 2; ia++) { const a = P[ia];
            for (let ib = ia + 1; ib < P.length - 1; ib++) { const b = P[ib];
              if (Lg[b] <= Lg[a] || c - a < minSpan) continue;
              const m = (Lg[b] - Lg[a]) / (b - a);
              if (Math.abs(Lg[c] - (Lg[a] + m * (c - a))) > tol) continue;
              let cut = false; for (let x = a; x <= i; x++) if (Cg[x] < Lg[a] + m * (x - a) - tol) { cut = true; break; }
              if (cut) continue;
              if (Cg[i] < Lg[a] + m * (i - a)) continue;
              let touch = 0; for (const p of P) if (a <= p && p <= c && Math.abs(Lg[p] - (Lg[a] + m * (p - a))) <= tol) touch++;
              if (best === null || a < best[0] || (a === best[0] && touch > best[4])) best = [a, b, c, m, touch]; } }
          if (best) { act = best.slice(); segs.push({ a: best[0], b: best[1], c: best[2], m: best[3], start: i, end: null, het_han: null, touch_idx: [best[0], best[1], best[2]] }); lastTouch = best[2]; }
        } else if (act !== null) {
          if (Math.abs(Lg[t] - (Lg[act[0]] + act[3] * (t - act[0]))) <= tol) { act[4] += 1; segs[segs.length - 1].touch_idx.push(t); lastTouch = t; }
        }
      }
      if (act !== null && i - lastTouch > stale) {
        const sg = segs[segs.length - 1]; sg.het_han = i; sg.end = i; act = null; below = 0; lows = lows.filter(p => p > lastTouch); lastBrk = Math.max(lastBrk, lastTouch); }
      if (act !== null) {
        const v = Lg[act[0]] + act[3] * (i - act[0]); val[i] = Math.exp(v);
        below = Cg[i] < v ? below + 1 : 0;
        if (below >= nbreak) { brk[i] = 1; segs[segs.length - 1].end = i; act = null; below = 0; lows = []; lastBrk = i; }
      }
      has[i] = act !== null ? 1 : 0;
    }
    return { val, has, brk, segs };
  }
  const TLP = { ngay: { tol: 0.02, nbreak: 2, minSpan: 20, stale: 120 }, tuan: { tol: 0.03, nbreak: 1, minSpan: 10, stale: 52 } };
  // tinh trendline cho mot "view" (ngay hoac tuan), tra ve chuoi dai bang view + segs theo chi so trong view
  function tlCompute(view, khung, tolPct) {
    const p = TLP[khung], tol = tolPct != null ? tolPct / 100 : p.tol, N = view.C.length, idx = [];
    for (let i = 0; i < N; i++) if (Number.isFinite(view.C[i]) && (khung === "ngay" || (Number.isFinite(view.H[i]) && Number.isFinite(view.L[i])))) idx.push(i);
    const Lg = new Float64Array(idx.length), Cg = new Float64Array(idx.length);
    for (let q = 0; q < idx.length; q++) { Lg[q] = Math.log(view.L[idx[q]]); Cg[q] = Math.log(view.C[idx[q]]); }
    const r = supportV2(Lg, Cg, tol, p.nbreak, 2, 12, p.minSpan, p.stale);
    const val = new Float64Array(N).fill(NaN), has = new Float64Array(N), brk = new Float64Array(N);
    for (let q = 0; q < idx.length; q++) { val[idx[q]] = r.val[q]; has[idx[q]] = r.has[q]; brk[idx[q]] = r.brk[q]; }
    return { val, has, brk, segs: r.segs, idx, Lg, tol };
  }

  // ================= NGON NGU BIEU THUC =================
  function tokenize(s) { const t = []; const re = /\s*([A-Za-z_][A-Za-z0-9_]*|\d+\.?\d*(?:e-?\d+)?|>=|<=|==|!=|[-+*/(),<>])/y; let m; re.lastIndex = 0;
    while (re.lastIndex < s.length) { if (/^\s*$/.test(s.slice(re.lastIndex))) break; m = re.exec(s); if (!m) throw new Error("Không hiểu biểu thức gần: " + s.slice(re.lastIndex, re.lastIndex + 15)); t.push(m[1]); } return t; }
  function parse(src) { src = String(src); const t = tokenize(src); let p = 0; const peek = () => t[p], eat = x => { if (x && t[p] !== x) throw new Error("Thiếu '" + x + "' trong: " + src); return t[p++]; };
    function expr() { return or(); }
    function or() { let a = and(); while (peek() && peek().toUpperCase() === "OR") { eat(); a = { op: "OR", a, b: and() }; } return a; }
    function and() { let a = not(); while (peek() && peek().toUpperCase() === "AND") { eat(); a = { op: "AND", a, b: not() }; } return a; }
    function not() { if (peek() && peek().toUpperCase() === "NOT") { eat(); return { op: "NOT", a: not() }; } return cmp(); }
    function cmp() { let a = add(); const o = peek(); if ([">", "<", ">=", "<=", "==", "!="].includes(o)) { eat(); a = { op: o, a, b: add() }; } return a; }
    function add() { let a = mul(); while (peek() === "+" || peek() === "-") { const o = eat(); a = { op: o, a, b: mul() }; } return a; }
    function mul() { let a = un(); while (peek() === "*" || peek() === "/") { const o = eat(); a = { op: o, a, b: un() }; } return a; }
    function un() { if (peek() === "-") { eat(); return { op: "NEG", a: un() }; } return atom(); }
    function atom() { const x = eat(); if (x === undefined) throw new Error("Biểu thức bị cụt: " + src);
      if (x === "(") { const e = expr(); eat(")"); return e; }
      if (/^\d/.test(x)) return { num: parseFloat(x) };
      const name = x.toUpperCase();
      if (peek() === "(") { eat("("); const args = []; if (peek() !== ")") { args.push(expr()); while (peek() === ",") { eat(); args.push(expr()); } } eat(")"); return { fn: name, args }; }
      return { v: name }; }
    const e = expr(); if (p < t.length) throw new Error("Thừa phần cuối: " + t.slice(p).join(" ")); return e; }
  const FNS = new Set(["SMA", "MA", "EMA", "RSI", "REF", "ROC", "HHV", "LLV", "STD", "DD", "MACD", "MACD_SIGNAL", "BBU", "BBL", "ATR", "CROSS_UP", "CROSS_DOWN", "IF", "ABS", "MAX", "MIN", "COUNT", "TUAN", "TL", "TL_CO", "TL_GAY"]);
  const VARS = new Set(["C", "CLOSE", "O", "OPEN", "H", "HIGH", "L", "LOW", "V", "VOL", "VOLUME", "GT", "VNI", "CLV", "TRUE", "FALSE"]);
  // thay bien tu dat vao cay bieu thuc va gan khoa cache cho tung nut
  function compile(src, defs) {
    const D = {}; for (const [k, v] of Object.entries(defs || {})) D[k.toUpperCase()] = v;
    const memo = {};
    function res(node, stack) {
      if (node.num !== undefined) { node.k = "n" + node.num; return node; }
      if (node.v) { if (D[node.v] !== undefined) { if (stack.includes(node.v)) throw new Error("Biến tự đặt gọi vòng: " + stack.concat(node.v).join(" → "));
          if (!memo[node.v]) memo[node.v] = res(parse(D[node.v]), stack.concat(node.v)); return memo[node.v]; }
        if (!VARS.has(node.v)) throw new Error("Không biết biến: " + node.v); node.k = "v" + node.v; return node; }
      if (node.op) { node.a = res(node.a, stack); if (node.b) node.b = res(node.b, stack); node.k = node.op + "(" + node.a.k + (node.b ? "," + node.b.k : "") + ")"; return node; }
      if (!FNS.has(node.fn)) throw new Error("Không biết hàm: " + node.fn);
      node.args = node.args.map(a => res(a, stack)); node.k = node.fn + "(" + node.args.map(a => a.k).join(",") + ")"; return node;
    }
    return res(parse(src), []);
  }
  // ctx: { N, VNI, khung: "ngay"|"tuan", view, cache, getW (chi co o khung ngay) }
  function evalNode(node, ctx) {
    const cache = ctx.cache, k = node.k; if (cache.has(k)) return cache.get(k);
    const N = ctx.N, S = ctx.view; let r;
    const E = x => evalNode(x, ctx), num = x => { if (x.num === undefined) throw new Error("Tham số độ dài phải là số cố định"); return x.num; };
    if (node.num !== undefined) r = new Float64Array(N).fill(node.num);
    else if (node.v) {
      const v = node.v;
      if (v === "C" || v === "CLOSE") r = S.C; else if (v === "O" || v === "OPEN") r = S.O; else if (v === "H" || v === "HIGH") r = S.H;
      else if (v === "L" || v === "LOW") r = S.L; else if (v === "V" || v === "VOL" || v === "VOLUME") r = S.V; else if (v === "GT") r = S.GT;
      else if (v === "VNI") r = ctx.VNI; else if (v === "CLV") r = map2(map2(S.C, S.L, (a, b) => a - b), map2(S.H, S.L, (a, b) => a - b), (a, b) => b > 0 ? a / b : NaN);
      else if (v === "TRUE") r = new Float64Array(N).fill(1); else if (v === "FALSE") r = new Float64Array(N).fill(0);
      else throw new Error("Không biết biến: " + v);
    } else if (node.op) {
      const o = node.op;
      if (o === "NOT") r = E(node.a).map(x => (x ? 0 : 1));
      else if (o === "NEG") r = E(node.a).map(x => -x);
      else { const a = E(node.a), b = E(node.b);
        const f = { "+": (x, y) => x + y, "-": (x, y) => x - y, "*": (x, y) => x * y, "/": (x, y) => y !== 0 ? x / y : NaN,
          ">": (x, y) => (x > y ? 1 : 0), "<": (x, y) => (x < y ? 1 : 0), ">=": (x, y) => (x >= y ? 1 : 0), "<=": (x, y) => (x <= y ? 1 : 0),
          "==": (x, y) => (x === y ? 1 : 0), "!=": (x, y) => (x !== y ? 1 : 0), AND: (x, y) => (x && y ? 1 : 0), OR: (x, y) => (x || y ? 1 : 0) }[o];
        r = map2(a, b, f); }
    } else if (node.fn) {
      const f = node.fn, A = node.args, nArg = i => num(A[i]);
      switch (f) {
        case "SMA": case "MA": r = sma(E(A[0]), nArg(1)); break;
        case "EMA": r = ema(E(A[0]), nArg(1)); break;
        case "RSI": r = A.length === 1 ? rsi(S.C, nArg(0)) : rsi(E(A[0]), nArg(1)); break;
        case "REF": r = ref(E(A[0]), nArg(1)); break;
        case "ROC": r = A.length === 1 ? map2(S.C, ref(S.C, nArg(0)), (a, b) => (a / b - 1) * 100) : map2(E(A[0]), ref(E(A[0]), nArg(1)), (a, b) => (a / b - 1) * 100); break;
        case "HHV": r = hhv(E(A[0]), nArg(1), A[2] ? num(A[2]) : undefined); break;
        case "LLV": r = llv(E(A[0]), nArg(1), A[2] ? num(A[2]) : undefined); break;
        case "STD": r = std(E(A[0]), nArg(1)); break;
        case "DD": r = std(pct(S.C), nArg(0)); break;
        case "MACD": { const a = A.length ? nArg(0) : 12, b = A.length ? nArg(1) : 26; r = map2(ema(S.C, a), ema(S.C, b), (x, y) => x - y); break; }
        case "MACD_SIGNAL": { const a = A.length ? nArg(0) : 12, b = A.length ? nArg(1) : 26, c = A.length ? nArg(2) : 9; r = ema(map2(ema(S.C, a), ema(S.C, b), (x, y) => x - y), c); break; }
        case "BBU": case "BBL": { const n = nArg(0), kk = A.length > 1 ? nArg(1) : 2, m = sma(S.C, n), s = std(S.C, n); r = map2(m, s, f === "BBU" ? (x, y) => x + kk * y : (x, y) => x - kk * y); break; }
        case "ATR": { const n = nArg(0), pc = ref(ffill(S.C), 1), tr = new Float64Array(N).fill(NaN);
          for (let i = 0; i < N; i++) if (Number.isFinite(S.H[i])) tr[i] = Math.max(S.H[i] - S.L[i], Math.abs(S.H[i] - pc[i]) || 0, Math.abs(S.L[i] - pc[i]) || 0); r = sma(tr, n); break; }
        case "CROSS_UP": { const a = E(A[0]), b = E(A[1]); r = new Float64Array(N); for (let i = 1; i < N; i++) r[i] = a[i] > b[i] && a[i - 1] <= b[i - 1] ? 1 : 0; break; }
        case "CROSS_DOWN": { const a = E(A[0]), b = E(A[1]); r = new Float64Array(N); for (let i = 1; i < N; i++) r[i] = a[i] < b[i] && a[i - 1] >= b[i - 1] ? 1 : 0; break; }
        case "IF": { const c = E(A[0]), a = E(A[1]), b = E(A[2]); r = new Float64Array(N); for (let i = 0; i < N; i++) r[i] = c[i] ? a[i] : b[i]; break; }
        case "ABS": r = E(A[0]).map(Math.abs); break;
        case "MAX": r = map2(E(A[0]), E(A[1]), Math.max); break;
        case "MIN": r = map2(E(A[0]), E(A[1]), Math.min); break;
        case "COUNT": { const c = E(A[0]), n = nArg(1); r = new Float64Array(N).fill(NaN); let s = 0; for (let i = 0; i < N; i++) { s += c[i] ? 1 : 0; if (i >= n) s -= c[i - n] ? 1 : 0; if (i >= n - 1) r[i] = s; } break; }
        case "TL": case "TL_CO": case "TL_GAY": {
          const tolPct = A.length ? nArg(0) : null, key = "__tl|" + tolPct; let T = cache.get(key);
          if (!T) { T = tlCompute(S, ctx.khung, tolPct); cache.set(key, T); }
          r = f === "TL" ? T.val : f === "TL_CO" ? T.has : T.brk; break; }
        case "TUAN": {   // gia tri cua tuan GAN NHAT DA KET THUC (khong nhin truoc)
          if (ctx.khung === "tuan") { r = E(A[0]); break; }
          const W = ctx.getW(), wv = evalNode(A[0], W), D = ctx.D; r = new Float64Array(N).fill(NaN);
          for (let i = 0; i < N; i++) { let w = D.wk[i]; if (D.weekEnd[w] !== i) w--; if (w >= 0) r[i] = wv[w]; }
          break; }
        default: throw new Error("Không biết hàm: " + f);
      }
    } else throw new Error("Biểu thức lỗi");
    cache.set(k, r); return r;
  }

  // ================= CHUAN BI TIN HIEU (nhieu bo thong so mot luot, dung chung chi bao) =================
  function normSpec(spec) {
    const P = Object.assign({ so_suat: 10, toi_da_moi_ngay: 3, phi_mua: 0.0015, phi_ban: 0.0025, thanh_khoan_ty: 1, san: ["HOSE", "HNX", "UPCOM"],
      so_phien_toi_thieu: 220, giu_toi_da_phien: null, cat_lo_pct: null, chot_loi_pct: null, khong_mua_lai_ngay: 0, bat_dau: "2013-01-01", ket_thuc: null,
      bo_qua_gap_pct: null, ban_som_nhat_phien: 3, khung: "ngay" }, spec);
    for (const k of ["so_suat", "toi_da_moi_ngay", "thanh_khoan_ty", "so_phien_toi_thieu", "khong_mua_lai_ngay", "phi_mua", "phi_ban", "ban_som_nhat_phien"]) if (P[k] == null || !Number.isFinite(+P[k])) throw new Error("Thiếu hoặc sai giá trị: " + k); else P[k] = +P[k];
    for (const k of ["giu_toi_da_phien", "cat_lo_pct", "chot_loi_pct", "bo_qua_gap_pct"]) if (P[k] != null) { if (!Number.isFinite(+P[k])) throw new Error("Giá trị không phải số: " + k); P[k] = +P[k]; }
    if (P.khung !== "ngay" && P.khung !== "tuan") throw new Error("Khung phải là ngay hoặc tuan");
    const NAME = { so_suat: "Số mã giữ tối đa", toi_da_moi_ngay: "Mua tối đa mỗi lần xét", so_phien_toi_thieu: "Số phiên niêm yết tối thiểu", khong_mua_lai_ngay: "Không mua lại trong (ngày)", ban_som_nhat_phien: "Bán sớm nhất sau (phiên)", giu_toi_da_phien: "Giữ tối đa (phiên)" };
    for (const k of ["so_suat", "toi_da_moi_ngay", "so_phien_toi_thieu", "khong_mua_lai_ngay", "ban_som_nhat_phien"]) if (!Number.isInteger(P[k]) || P[k] < 0) throw new Error(NAME[k] + " phải là số nguyên không âm");
    if (P.so_suat < 1 || P.toi_da_moi_ngay < 1) throw new Error("Số mã giữ tối đa và số mua mỗi lần phải từ 1");
    if (P.ban_som_nhat_phien < 3) throw new Error("Bán sớm nhất phải từ 3 phiên sau ngày mua (luật T+2)");
    if (P.giu_toi_da_phien != null && (!Number.isInteger(P.giu_toi_da_phien) || P.giu_toi_da_phien < P.ban_som_nhat_phien)) throw new Error("Giữ tối đa phải là số nguyên từ " + P.ban_som_nhat_phien + " phiên trở lên (luật T+2)");
    for (const k of ["cat_lo_pct", "chot_loi_pct", "bo_qua_gap_pct"]) if (P[k] != null && !(P[k] > 0)) throw new Error("Ô " + k + " phải lớn hơn 0 hoặc để trống");
    if (!(P.phi_mua >= 0 && P.phi_mua <= 0.05 && P.phi_ban >= 0 && P.phi_ban <= 0.05)) throw new Error("Phí phải trong khoảng 0–5%");
    if (P.thanh_khoan_ty < 0) throw new Error("Thanh khoản tối thiểu không được âm");
    if (!P.mua) throw new Error("Chưa có điều kiện mua");
    return P;
  }
  // so sanh xep hang: cao truoc; NaN coi nhu thap nhat; bang nhau thi xet khoa sau (on dinh: giu thu tu ma)
  function cmpRank(x, y) { for (let r = 0; r < x.r.length; r++) { const a = Number.isFinite(x.r[r]) ? x.r[r] : -Infinity, b = Number.isFinite(y.r[r]) ? y.r[r] : -Infinity; if (a !== b) return b - a; } return 0; }
  function prepare(D, specs, opt) {
    opt = opt || {}; const NC = D.NC, nS = D.stocks.length, NW = D.NW;
    const items = specs.map(spec => {
      const P = normSpec(spec);
      const buy = compile(P.mua, P.dinh_nghia), sell = P.ban ? compile(P.ban, P.dinh_nghia) : null, ranks = (P.xep_hang && P.xep_hang.length ? P.xep_hang : ["0"]).map(x => compile(x, P.dinh_nghia));
      const start = D.dates.findIndex(d => d >= P.bat_dau); if (start < 1) throw new Error("Ngày bắt đầu ngoài dữ liệu");
      let end = NC - 1; if (P.ket_thuc) while (end > start && D.dates[end] > P.ket_thuc) end--;
      const K = P.toi_da_moi_ngay * (P.khong_mua_lai_ngay + 2) + P.so_suat + 4;
      const san = P.san.map(x => SAN.indexOf(String(x).toUpperCase())).filter(x => x >= 0);
      const eKey = [P.thanh_khoan_ty, P.so_phien_toi_thieu, san.sort().join("|")].join(";");
      return { P, buy, sell, ranks, start, end, tuan: P.khung === "tuan", K, eKey, san, cand: new Array(NC).fill(null), sellBits: sell ? new Array(nS) : null, elig: null };
    });
    const em = new Map(); for (const it of items) { if (!em.has(it.eKey)) em.set(it.eKey, { thr: it.P.thanh_khoan_ty * 1e9, mo: it.P.so_phien_toi_thieu, san: new Set(it.san), arr: new Array(nS) }); it.elig = em.get(it.eKey).arr; }
    for (let j = 0; j < nS; j++) {
      const X = fullView(D, j);
      const lq = new Float64Array(NC).fill(NaN); { let s = 0, c = 0; const q = [];
        for (let i = 0; i < NC; i++) { const v = X.GT[i]; q.push(v); if (Number.isFinite(v)) { s += v; c++; } if (q.length > 20) { const u = q.shift(); if (Number.isFinite(u)) { s -= u; c--; } } if (c >= 15) lq[i] = s / c; } }
      for (const e of em.values()) { const el = new Uint8Array(NC); for (let i = 0; i < NC; i++) el[i] = Number.isFinite(X.C[i]) && lq[i] >= e.thr && X.NOBS[i] >= e.mo && e.san.has(X.EX[i]) ? 1 : 0; e.arr[j] = el; }
      const ctxD = { N: NC, VNI: D.VNI, khung: "ngay", view: X, cache: new Map(), D }; let ctxW = null;
      ctxD.getW = () => ctxW || (ctxW = { N: NW, VNI: D.VNIw, khung: "tuan", view: weeklyView(D, X), cache: new Map(), D });
      for (const it of items) {
        const ctx = it.tuan ? ctxD.getW() : ctxD, el = it.elig[j];
        const B = evalNode(it.buy, ctx), R = it.ranks.map(a => evalNode(a, ctx)), Sx = it.sell ? evalNode(it.sell, ctx) : null;
        const add = (k, x) => { let Lk = it.cand[k]; if (!Lk) Lk = it.cand[k] = []; Lk.push({ j, r: R.map(a => a[x]) }); if (Lk.length > it.K + 32) { Lk.sort(cmpRank); Lk.length = it.K; } };
        if (it.tuan) {
          if (Sx) { const sb = new Uint8Array(NC); for (let w = 0; w < NW; w++) if (Sx[w]) sb[D.weekEnd[w]] = 1; it.sellBits[j] = sb; }
          for (let w = 0; w < NW; w++) { const k = D.weekEnd[w]; if (k < it.start || k >= it.end) continue; if (el[k] && B[w]) add(k, w); }
        } else {
          if (Sx) { const sb = new Uint8Array(NC); for (let i = 0; i < NC; i++) sb[i] = Sx[i] ? 1 : 0; it.sellBits[j] = sb; }
          for (let k = it.start; k < it.end; k++) if (el[k] && B[k]) add(k, k);
        }
      }
      if (opt.onStock && (j % 50 === 0 || j === nS - 1)) opt.onStock(j + 1, nS);
    }
    for (const it of items) for (let k = 0; k < NC; k++) { const Lk = it.cand[k]; if (Lk) { Lk.sort(cmpRank); if (Lk.length > it.K) Lk.length = it.K; } }
    return items;
  }

  // ================= MO PHONG TAI KHOAN =================
  function simulate(D, it, opt) {
    opt = opt || {}; const P = it.P, dates = D.dates, nS = D.stocks.length, start = it.start, end = it.end;
    const rng = mulberry(opt.seed || 1);
    let cash = 1, pid = 0; const pos = new Map(); const held = j => { for (const p of pos.values()) if (p.j === j) return true; return false; };
    const eq = new Float64Array(end + 1).fill(NaN), expo = new Float64Array(end + 1).fill(0); const trades = []; const lastSig = new Map();
    let pendingBuy = []; const buySchedule = [];
    for (let k = start; k <= end; k++) {
      // 1) ban o gia mo cua
      for (const [id, p] of [...pos]) {
        const S = D.stocks[p.j], lastK = S.i0 + S.n - 1;
        if (k > lastK) { // ma het du lieu (huy niem yet / ngung cap nhat): dong vi the o gia dong cua cuoi cung, ghi ro ly do
          const px = S.ci[S.n - 1] / 100; cash += p.val * (1 - P.phi_ban); pos.delete(id);
          trades.push({ ma: S.ma, mua: dates[p.b], gia_mua: p.px, ban: dates[lastK], gia_ban: px, lai: (px * (1 - P.phi_ban)) / (p.px * (1 + P.phi_mua)) - 1, ly_do: "het du lieu", phien: lastK - p.b }); continue; }
        const dueHold = P.giu_toi_da_phien && k - p.b >= P.giu_toi_da_phien;
        if (!(p.sell || dueHold)) continue;
        if (k - p.b < P.ban_som_nhat_phien) continue;
        const px = oAt(S, k), ref0 = cfAt(S, k - 1), lim = LIM[exAt(S, k)] ?? 0.07;
        if (!Number.isFinite(px) || px <= ref0 * (1 - lim) * 1.003) continue;
        cash += p.val * (px / ref0) * (1 - P.phi_ban); pos.delete(id);
        trades.push({ ma: S.ma, mua: dates[p.b], gia_mua: p.px, ban: dates[k], gia_ban: px, lai: (px * (1 - P.phi_ban)) / (p.px * (1 + P.phi_mua)) - 1, ly_do: dueHold ? "het so phien giu" : p.why, phien: k - p.b });
      }
      // 2) mua o gia mo cua
      let nb = 0;
      if (opt.thu_tu_abc) pendingBuy.sort((a, b) => D.stocks[a].ma < D.stocks[b].ma ? -1 : 1);
      let tot0 = cash; for (const p of pos.values()) tot0 += p.val; const per = tot0 / P.so_suat;   // gia tri tai khoan luc mo cua, chua tinh lenh mua sang nay
      for (const j of pendingBuy) {
        if (pos.size >= P.so_suat) break;
        const S = D.stocks[j]; const px = oAt(S, k), ref0 = cfAt(S, k - 1), lim = LIM[exAt(S, k)] ?? 0.07;
        if (!Number.isFinite(px) || !Number.isFinite(ref0)) continue;
        if (px >= ref0 * (1 + lim) * 0.997) continue;                                        // mo cua gia tran: khong mua duoc
        if (P.bo_qua_gap_pct != null && px >= ref0 * (1 + P.bo_qua_gap_pct / 100)) continue;   // mo cua tang qua nguong: bo
        const amt = Math.min(per, cash);
        if (amt <= 0) continue;
        cash -= amt; pos.set(pid++, { j, b: k, px, val: amt * (1 - P.phi_mua) * cfAt(S, k) / px, sell: false, why: "" }); nb++;
      }
      if (!opt.placebo) buySchedule.push(nb);
      pendingBuy = [];
      // 3) danh gia cuoi ngay
      let pv = 0;
      for (const p of pos.values()) { const S = D.stocks[p.j]; if (p.b !== k) { const a = cfAt(S, k), b0 = cfAt(S, k - 1); if (Number.isFinite(a) && Number.isFinite(b0)) p.val *= a / b0; } pv += p.val; }
      eq[k] = cash + pv; expo[k] = eq[k] > 0 ? pv / eq[k] : 0;
      // 4) tin hieu cuoi ngay
      for (const p of pos.values()) { const j = p.j, S = D.stocks[j]; if (p.sell) continue;
        const c = cAt(S, k);
        if (it.sellBits && it.sellBits[j] && it.sellBits[j][k]) { p.sell = true; p.why = "dieu kien ban"; }
        else if (P.cat_lo_pct != null && c <= p.px * (1 - P.cat_lo_pct / 100)) { p.sell = true; p.why = "cat lo"; }
        else if (P.chot_loi_pct != null && c >= p.px * (1 + P.chot_loi_pct / 100)) { p.sell = true; p.why = "chot loi"; } }
      if (k + 1 > end) continue;
      let cand = [];
      if (opt.placebo) {
        const want = opt.placebo[k + 1 - start] || 0;
        if (want > 0) { const pool = []; for (let j = 0; j < nS; j++) if (it.elig[j][k] && !held(j)) pool.push(j);
          for (let t = 0; t < want && pool.length; t++) { const r = Math.floor(rng() * pool.length); cand.push(pool[r]); pool.splice(r, 1); } }
        pendingBuy = cand; continue;
      }
      const Lk = it.cand[k];
      if (Lk) for (const c of Lk) { const j = c.j;
        if (!opt.trung && held(j)) continue;
        const ls = lastSig.get(j); if (P.khong_mua_lai_ngay && ls !== undefined && D.dayNum[k] - D.dayNum[ls] <= P.khong_mua_lai_ngay) continue;
        cand.push(j); if (cand.length >= P.toi_da_moi_ngay) break; }
      for (const j of cand) lastSig.set(j, k);
      if (opt.logSig) for (const j of cand) opt.logSig.push([dates[k], D.stocks[j].ma]);
      pendingBuy = cand;
    }
    const R = summarize(D, eq, expo, trades, start, end); R.buySchedule = buySchedule; R.dang_giu = [...pos.values()].map(p => ({ ma: D.stocks[p.j].ma, mua: dates[p.b], gia_mua: p.px })); return R;
  }
  function backtest(D, spec, opt) { const it = prepare(D, [spec], opt)[0]; const R = simulate(D, it, opt); R.it = it; return R; }
  function mulberry(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

  // ================= TONG KET =================
  // lai kep giua chi so a va b tren chuoi tai khoan E (chi so theo lich chung); skip = nam bo qua
  function cagrIdx(D, E, a, b, skip) { let e = 1, yrs = (D.dayNum[b] - D.dayNum[a]) / 365.25, skd = 0;
    for (let k = a + 1; k <= b; k++) { if (skip && D.yearOf[k] === skip) { skd += D.dayNum[k] - D.dayNum[k - 1]; continue; } e *= E[k] / E[k - 1]; }
    yrs -= skd / 365.25; return yrs > 0 ? Math.pow(e, 1 / yrs) - 1 : NaN; }
  function maxDDskip(D, E, a, b, skip) { let v = 1, pk = 1, m = 0; for (let k = a + 1; k <= b; k++) { if (skip && D.yearOf[k] === skip) continue; v *= E[k] / E[k - 1]; if (v > pk) pk = v; m = Math.min(m, v / pk - 1); } return m; }
  function maxDD(E, a, b) { let pk = -Infinity, m = 0; for (let k = a; k <= b; k++) { if (!Number.isFinite(E[k])) continue; pk = Math.max(pk, E[k]); m = Math.min(m, E[k] / pk - 1); } return m; }
  function yearly(D, E, a, b) { const out = {}; let py = null, pe = E[a]; // lai tung nam tu chuoi E, moc dau la E[a]
    for (let k = a + 1; k <= b; k++) { const y = D.yearOf[k]; if (y !== py) { if (py !== null) { out[py] = E[k - 1] / pe - 1; pe = E[k - 1]; } py = y; } }
    if (py !== null) out[py] = E[b] / pe - 1; return out; }
  function summarize(D, eq, expo, trades, start, end) {
    const dates = D.dates; const E = new Float64Array(end + 1).fill(NaN); E[start - 1] = 1; for (let k = start; k <= end; k++) E[k] = eq[k];
    const iOf = d => { const i = dates.findIndex(x => x >= d); return i < 0 || i > end ? end : i; };
    const s1319 = start, e19 = Math.min(iOf("2020-01-01") - 1, end), s20 = iOf("2020-01-01");
    const VN = D.VNI; let ex = 0, nx = 0; for (let k = start; k <= end; k++) { ex += expo[k]; nx++; }
    const win = trades.filter(t => t.lai > 0).length;
    const nam = yearly(D, E, start - 1, end), vni_nam = yearly(D, VN, start - 1, end);
    return { eq: E, start, end, nam, vni_nam, trades,
      tom_tat: { lai_kep: cagrIdx(D, E, start - 1, end), bo_2021: cagrIdx(D, E, start - 1, end, 2021),
        g1319: e19 > s1319 ? cagrIdx(D, E, s1319 - 1, e19) : NaN, g2026_bo2021: s20 < end && dates[s20] >= "2020-01-01" ? cagrIdx(D, E, s20 - 1, end, 2021) : NaN,
        sut_lon_nhat: maxDD(E, start - 1, end), von_dung_tb: ex / nx, so_lenh: trades.length, so_lenh_het_du_lieu: trades.filter(t => t.ly_do === "het du lieu").length, ty_le_thang: trades.length ? win / trades.length : NaN,
        lai_tb_lenh: trades.length ? trades.reduce((a, t) => a + t.lai, 0) / trades.length : NaN,
        vni_lai_kep: cagrIdx(D, VN, start - 1, end), vni_bo_2021: cagrIdx(D, VN, start - 1, end, 2021), tu: dates[start], den: dates[end] } };
  }

  // ================= THONG KE: Deflated Sharpe (Bailey & Lopez de Prado 2014) =================
  function normCdf(x) { // erfc xap xi Chebyshev (Numerical Recipes), sai so < 1.2e-7
    const z = Math.abs(x) / Math.SQRT2, t = 1 / (1 + 0.5 * z);
    const r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 + t * (-0.18628806 + t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277)))))))));
    return x >= 0 ? 1 - r / 2 : r / 2; }
  function normInv(p) { // Acklam
    const a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02, 1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00],
      b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02, 6.680131188771972e+01, -1.328068155288572e+01],
      c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00, -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00],
      d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00, 3.754408661907416e+00];
    if (p <= 0) return -Infinity; if (p >= 1) return Infinity; const pl = 0.02425; let q, r;
    if (p < pl) { q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
    if (p > 1 - pl) { q = Math.sqrt(-2 * Math.log(1 - p)); return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
    q = p - 0.5; r = q * q; return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1); }
  function retStats(rets) { const T = rets.length; let m = 0; for (const x of rets) m += x; m /= T;
    let m2 = 0, m3 = 0, m4 = 0; for (const x of rets) { const d = x - m; m2 += d * d; m3 += d * d * d; m4 += d * d * d * d; }
    const sd1 = Math.sqrt(m2 / (T - 1)), sp = Math.sqrt(m2 / T);
    return { T, sr: m / sd1, skew: (m3 / T) / sp ** 3, kurt: (m4 / T) / sp ** 4 }; }
  // sr0: Sharpe lon nhat ky vong khi thu N chien luoc khong co kha nang; V: phuong sai Sharpe giua cac lan thu
  function dsr(st, N, Vtrials) {
    const g = 0.5772156649015329, Va = (1 + st.sr * st.sr / 2) / (st.T - 1), V = Math.max(Number.isFinite(Vtrials) ? Vtrials : 0, Va);
    const sr0 = N > 1 ? Math.sqrt(V) * ((1 - g) * normInv(1 - 1 / N) + g * normInv(1 - 1 / (N * Math.E))) : 0;
    const den = Math.sqrt(1 - st.skew * st.sr + (st.kurt - 1) / 4 * st.sr * st.sr);
    return { dsr: normCdf((st.sr - sr0) * Math.sqrt(st.T - 1) / den), sr0, V }; }

  // ================= WALK-FORWARD =================
  // tmpl: dac ta co {ten} trong chuoi; grid: {ten: [gia tri]} -> danh sach bo thong so
  function expandGrid(tmpl, grid) {
    const names = Object.keys(grid || {}); let combos = [{}];
    for (const n of names) { const vs = grid[n]; if (!Array.isArray(vs) || !vs.length) throw new Error("Thông số " + n + " chưa có giá trị"); const nx = []; for (const c of combos) for (const v of vs) nx.push(Object.assign({}, c, { [n]: v })); combos = nx; }
    const used = new Set(); JSON.stringify(tmpl).replace(/\{([A-Za-z_]\w*)\}/g, (_, n) => used.add(n));
    for (const n of used) if (!names.includes(n)) throw new Error("Chưa khai báo giá trị cho {" + n + "}");
    for (const n of names) if (!used.has(n)) throw new Error("Thông số " + n + " không được dùng ở đâu");
    return combos.map(params => ({ params, spec: fillTmpl(tmpl, params) }));
  }
  function fillTmpl(x, params) {
    if (typeof x === "string") { const m = x.match(/^\s*\{([A-Za-z_]\w*)\}\s*$/); if (m && params[m[1]] !== undefined && typeof params[m[1]] === "number") return params[m[1]];
      return x.replace(/\{([A-Za-z_]\w*)\}/g, (_, n) => params[n] !== undefined ? String(params[n]) : "{" + n + "}"); }
    if (Array.isArray(x)) return x.map(v => fillTmpl(v, params));
    if (x && typeof x === "object") { const o = {}; for (const [k, v] of Object.entries(x)) o[k] = fillTmpl(v, params); return o; }
    return x; }
  // runs: [{eq (E theo lich chung), start, end}] cung khoang; cfg: {nam_dau, cua_so ("neo" | so nam), muc_tieu ("lai"|"lai_sut"), bo2021}
  function wfSelect(D, runs, cfg) {
    const r0 = runs[0], a = r0.start - 1, b = r0.end, Y0 = D.yearOf[r0.start], Y1 = D.yearOf[b];
    const yrs = runs.map(r => yearly(D, r.eq, a, b));
    const yearIdx = {}; for (let k = r0.start; k <= b; k++) { const y = D.yearOf[k]; if (!yearIdx[y]) yearIdx[y] = [k, k]; yearIdx[y][1] = k; }
    if (!(cfg.nam_dau > Y0 && cfg.nam_dau <= Y1)) throw new Error("Năm thử đầu phải trong khoảng " + (Y0 + 1) + "–" + Y1);
    const choose = Y => {
      let ty = []; for (let y = Y0; y < Y; y++) ty.push(y); if (cfg.cua_so !== "neo") ty = ty.slice(-(+cfg.cua_so));
      const tyObj = cfg.bo2021 ? ty.filter(y => y !== 2021) : ty; if (!tyObj.length) throw new Error("Năm thử đầu quá sớm: chưa có năm để chọn");
      const ta = yearIdx[ty[0]][0] - 1, tb = yearIdx[ty[ty.length - 1]][1];
      let best = -1, bv = -Infinity; const sc = [];
      runs.forEach((r, i) => { let g = 1; for (const y of tyObj) g *= 1 + yrs[i][y]; const cg = Math.pow(g, 1 / tyObj.length) - 1;
        const v = cfg.muc_tieu === "lai_sut" ? cg / Math.max(Math.abs(maxDDskip(D, r.eq, ta, tb, cfg.bo2021 ? 2021 : null)), 0.01) : cg; sc.push(v); if (v > bv) { bv = v; best = i; } });
      const c = best < 0 ? 0 : best; return { c, nam_chon: ty, diem: sc[c] }; };
    const choice = {}, detail = {};
    for (let Y = cfg.nam_dau; Y <= Y1; Y++) { const r = choose(Y); choice[Y] = r.c; detail[Y] = r; }
    const final = choose(Y1 + 1).c;   // bo dung cho doan khoa: chon bang tat ca cac nam truoc doan khoa
    // ghep chuoi ngoai mau
    const t0 = yearIdx[cfg.nam_dau][0], E = new Float64Array(b + 1).fill(NaN); E[t0 - 1] = 1;
    for (let k = t0; k <= b; k++) { const r = runs[choice[D.yearOf[k]]]; E[k] = E[k - 1] * r.eq[k] / r.eq[k - 1]; }
    return { choice, detail, final, E, t0, end: b, yrs };
  }
  function stitch(D, eqByCombo, choice, t0, b) { const E = new Float64Array(b + 1).fill(NaN); E[t0 - 1] = 1;
    for (let k = t0; k <= b; k++) { const e = eqByCombo[choice[D.yearOf[k]]]; E[k] = E[k - 1] * e[k] / e[k - 1]; } return E; }
  function oosSummary(D, E, t0, b) {
    const nam = yearly(D, E, t0 - 1, b), vni = yearly(D, D.VNI, t0 - 1, b); const ys = Object.keys(nam).map(Number);
    const rets = []; for (let k = t0; k <= b; k++) if (D.yearOf[k] !== 2021) rets.push(E[k] / E[k - 1] - 1);   // Sharpe ngay, bo 2021 nhu cac so khac
    const cmpY = ys.filter(y => y !== 2021); const hon = cmpY.filter(y => nam[y] > vni[y]).length;
    return { nam, vni_nam: vni, lai_kep: cagrIdx(D, E, t0 - 1, b), bo_2021: cagrIdx(D, E, t0 - 1, b, 2021), sut: maxDD(E, t0 - 1, b),
      vni_lai_kep: cagrIdx(D, D.VNI, t0 - 1, b), vni_bo_2021: cagrIdx(D, D.VNI, t0 - 1, b, 2021), so_nam_hon_vni: hon, so_nam_xet: cmpY.length, stats: retStats(rets), tu: D.dates[t0], den: D.dates[b] }; }

  root.VNBT = { maxDDskip, fridayKey, loadData, addCalendar, decodePart, fullView, weeklyView, prepare, simulate, backtest, summarize, parse, compile, evalNode, normSpec,
    tlCompute, supportV2, expandGrid, fillTmpl, wfSelect, stitch, oosSummary, cagrIdx, maxDD, yearly, retStats, dsr, normCdf, normInv, LIM, SAN, TLP,
    _acc: { cfAt, cAt, oAt, exAt } };
})(typeof window !== "undefined" ? window : globalThis);
