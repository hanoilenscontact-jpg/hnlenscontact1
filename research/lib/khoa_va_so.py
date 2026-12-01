"""Khoa de thi cuoi + so dem lan thu tu dong.

Dung trong moi code nghien cuu:
    from khoa_va_so import doc_gia, ghi_so
    df = doc_gia("VCB")                # chi tra du lieu <= 2022-12-31
    ghi_so(ho="dieu_kien_thi_truong", luat="ten_luat", luat_file="LUAT_CHOT_TRUOC.md",
           tham_so={"n": 20}, ket_qua={"cagr_test": 0.05})

Quy tac:
- Code nghien cuu KHONG duoc doc file gia truc tiep; chi qua doc_gia(), ham nay
  cat o NGAY_KHOA va bao loi neu dong nao vuot qua.
- Moi lan chay backtest goi ghi_so(): them mot dong vao SO_DEM.csv (chi them, khong sua).
- Chi mo_de_thi.py duoc doc du lieu sau NGAY_KHOA.
"""
import csv, hashlib, json, os, datetime

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(GOC, "data")
NGAY_KHOA = "2022-12-31"
SO_DEM = os.path.join(GOC, "research", "SO_DEM.csv")
COT_SO = ["gio", "ho", "luat", "ma_bam_luat", "tham_so", "ket_qua", "ghi_chu"]


def _thu_muc(ma):
    for sub in ("stocks_long", "stocks_delisted"):
        p = os.path.join(DATA, sub, f"{ma}.csv")
        if os.path.exists(p):
            return p
    raise FileNotFoundError(ma)


def doc_gia(ma, den=NGAY_KHOA):
    """Tra list dict cac phien <= den. Khong cho phep den > NGAY_KHOA."""
    if den > NGAY_KHOA:
        raise PermissionError(f"Du lieu sau {NGAY_KHOA} la de thi cuoi: chi mo qua mo_de_thi.py")
    out = [r for r in csv.DictReader(open(_thu_muc(ma))) if r["date"] <= den]
    assert all(r["date"] <= NGAY_KHOA for r in out), "LOT DE THI"
    return out


def ma_bam(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def ghi_so(ho, luat, luat_file, tham_so, ket_qua, ghi_chu=""):
    moi = not os.path.exists(SO_DEM)
    with open(SO_DEM, "a", newline="") as f:
        w = csv.writer(f)
        if moi:
            w.writerow(COT_SO)
        w.writerow([datetime.datetime.now().isoformat(timespec="seconds"), ho, luat,
                    ma_bam(luat_file), json.dumps(tham_so, ensure_ascii=False),
                    json.dumps(ket_qua, ensure_ascii=False), ghi_chu])


def tong_so_lan_thu(ho=None):
    if not os.path.exists(SO_DEM):
        return 0
    n = 0
    for r in csv.DictReader(open(SO_DEM)):
        if ho is None or r["ho"] == ho:
            try:
                n += int(json.loads(r["tham_so"]).get("so_bien_the", 1))
            except Exception:
                n += 1
    return n
