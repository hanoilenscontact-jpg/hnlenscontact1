"""A1: don dau ma duoc them vao VN30 (luat: ../LUAT_CHOT_TRUOC.md). Chi du lieu den 2022."""
import os, sys, csv, math, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import khoa_va_so as K

LUAT = os.path.join(HERE, "..", "LUAT_CHOT_TRUOC.md")
COST = 0.003


def series(rows):
    out = []
    for r in rows:
        try:
            o, c = float(r["open"]), float(r["close"])
        except ValueError:
            continue
        if c > 0 and o > 0: out.append((r["date"], o, c))
    return out


vni = [r for r in csv.DictReader(open(os.path.join(K.DATA, "VNINDEX.csv"))) if r["date"] <= K.NGAY_KHOA]
assert vni[-1]["date"] <= K.NGAY_KHOA
VNI = {r["date"]: float(r["close"]) for r in vni}
days = sorted(VNI)


def fourth_monday(y, m):
    d = dt.date(y, m, 1)
    while d.weekday() != 0: d += dt.timedelta(days=1)
    return (d + dt.timedelta(days=21)).isoformat()


def window(ma, ann, eff):
    """Mua mo cua phien dau sau ann; ban dong cua phien cuoi truoc eff."""
    try:
        s = series(K.doc_gia(ma))
    except FileNotFoundError:
        return None
    d = [x for x in s if x[0] > ann and x[0] < eff]
    if len(d) < 1: return None
    buy, sell = d[0], d[-1]
    r = sell[2] / buy[1] - 1
    i0 = max(k for k in days if k < buy[0]); i1 = sell[0]
    rv = VNI[i1] / VNI[i0] - 1 if i1 in VNI else float("nan")
    post = [x for x in s if x[0] >= eff][:11]
    rp = post[-1][2] / sell[2] - 1 if len(post) >= 11 else float("nan")
    vp = [k for k in days if k >= sell[0]][:12]
    rpv = VNI[vp[-1]] / VNI[vp[0]] - 1 if len(vp) >= 12 else float("nan")
    return dict(ma=ma, buy=buy[0], sell=sell[0], n=len(d), r=r, rv=rv, ex=r - rv - COST, ex_gross=r - rv, post_ex=rp - rpv)


out = []
for row in csv.DictReader(open(os.path.join(K.DATA, "vn30_thay_doi_ro.csv"))):
    ann = row["ngay_cong_bo"]
    if not ann or row["do_tin_cay_ngay_cong_bo"].startswith("THIEU"): continue
    if ann > K.NGAY_KHOA: continue
    eff = row["ngay_hieu_luc"] or fourth_monday(int(row["ky"][:4]), 1 if row["ky"].endswith("H1") else 7)
    phase = "placebo" if row["ky"] < "2014H2" else "chinh"
    for side in ("them", "bot"):
        for ma in row[side].split():
            w = window(ma, ann, eff)
            if w: out.append(dict(ky=row["ky"], phase=phase, side=side, eff_uoc_tinh=not row["ngay_hieu_luc"], **w))
            else: out.append(dict(ky=row["ky"], phase=phase, side=side, ma=ma, thieu_gia=True))


def st(xs):
    xs = [x for x in xs if not math.isnan(x)]
    n = len(xs)
    if n < 2: return n, float("nan"), float("nan")
    m = sum(xs) / n; sd = (sum((x - m) ** 2 for x in xs) / (n - 1)) ** 0.5
    return n, m, m / (sd / n ** 0.5) if sd > 0 else float("nan")


L = []
L.append("| Kỳ | Giai đoạn | Thêm/Bớt | Mã | Mua (mở cửa) | Bán (đóng cửa) | Số phiên | Lãi mã | Lãi VN-Index | Lãi vượt sau phí | 10 phiên sau hiệu lực (vượt) |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|")
for o in out:
    if o.get("thieu_gia"):
        L.append(f"| {o['ky']} | {o['phase']} | {o['side']} | {o['ma']} | thiếu giá | | | | | | |"); continue
    L.append(f"| {o['ky']} | {o['phase']} | {o['side']} | {o['ma']} | {o['buy']} | {o['sell']}{' (ước tính)' if o['eff_uoc_tinh'] else ''} | {o['n']} | {o['r']*100:.1f}% | {o['rv']*100:.1f}% | {o['ex']*100:.1f}% | {o['post_ex']*100:.1f}% |")
S = ["", "## Tổng hợp (lãi vượt mỗi lệnh, trung bình)"]
for side in ("them", "bot"):
    for ph in ("placebo", "chinh"):
        xs = [o for o in out if not o.get("thieu_gia") and o["side"] == side and o["phase"] == ph]
        key = "ex" if side == "them" else "ex_gross"
        n, m, t = st([o[key] for o in xs]); n2, m2, t2 = st([o["post_ex"] for o in xs])
        kys = sorted(set(o["ky"] for o in xs))
        pos = sum(1 for k in kys if sum(o[key] for o in xs if o["ky"] == k) > 0)
        S.append(f"- {'THÊM' if side=='them' else 'BỚT'} / {ph}: {n} lệnh, TB {m*100:.2f}%/lệnh ({'sau phí' if side=='them' else 'chưa phí'}), t = {t:.2f}; kỳ dương {pos}/{len(kys)}; 10 phiên sau hiệu lực TB {m2*100:.2f}% (t {t2:.2f})")
txt = "\n".join(L + S)
open(os.path.join(HERE, "..", "out", "bang.md"), "w").write(txt)
print(txt)
K.ghi_so("A1_ETF_VN30", "them_vao_VN30_mua_sau_cong_bo_ban_truoc_hieu_luc", LUAT, {"so_bien_the": 1}, {}, "event study 2012H2-2022H2, chi du lieu <=2022")
