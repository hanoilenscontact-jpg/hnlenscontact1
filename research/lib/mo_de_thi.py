"""Script DUY NHAT duoc mo de thi cuoi (du lieu sau 2022-12-31).

Chay: python3 mo_de_thi.py <duong_dan_LUAT_CHOT_TRUOC.md> --anh-dong-y "<trich loi anh dong y trong chat, kem ngay>"
- Tu choi neu luat (theo ma bam file chot truoc) da tung mo de thi.
- Ghi NHAT_KY_DE_THI.csv truoc khi tra du lieu. Commit len GitHub ngay sau do.
- Tra ve ham doc_gia_de_thi(ma) cho code cham diem dung (import tu script nay).
"""
import csv, os, sys, datetime
from khoa_va_so import GOC, NGAY_KHOA, ma_bam, _thu_muc

NHAT_KY = os.path.join(GOC, "research", "NHAT_KY_DE_THI.csv")


def da_mo(bam):
    if not os.path.exists(NHAT_KY):
        return False
    return any(r["ma_bam_luat"] == bam for r in csv.DictReader(open(NHAT_KY)))


def mo(luat_file, dong_y):
    if not dong_y.strip():
        raise PermissionError("Chua co loi dong y cua anh")
    bam = ma_bam(luat_file)
    if da_mo(bam):
        raise PermissionError(f"Luat {bam} da mo de thi roi: khong duoc mo lan hai")
    moi = not os.path.exists(NHAT_KY)
    with open(NHAT_KY, "a", newline="") as f:
        w = csv.writer(f)
        if moi:
            w.writerow(["gio", "luat_file", "ma_bam_luat", "anh_dong_y"])
        w.writerow([datetime.datetime.now().isoformat(timespec="seconds"), luat_file, bam, dong_y])
    return bam


def doc_gia_de_thi(ma, tu="2019-01-01"):
    """Sau khi mo: tra phien tu `tu` (de co cua so luyen cho walk-forward) den het."""
    return [r for r in csv.DictReader(open(_thu_muc(ma))) if r["date"] >= tu]


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[2] != "--anh-dong-y":
        sys.exit(__doc__)
    print("Da mo de thi cho luat", mo(sys.argv[1], sys.argv[3]))
