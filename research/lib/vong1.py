"""Kiem TU DONG 5 dieu kien vong 1 (anh chot 02/12/2026 11:28; nguyen van o prompt_1_nghien_cuu.txt <tieu_chi_dat>).

Dung:
    from vong1 import kiem_vong1
    kq, dong = kiem_vong1(r, used, RR_toan_ro, RR_cung_thanh_khoan=None, a0=2012, can_moc_thanh_khoan=False)
    # r, used: Series ngay (loi nhuan danh muc sau phi tren TONG VON; ty le von dung) — da cat <= 2022
    # RR_*: list Series ngay cua cac lan ngau nhien (cung khoang)
    # dong: list dong markdown de dua vao bang; kq["DAT"] True/False
Khong ghi so dem (code goi tu ghi_so nhu cu).
"""
import os
from statistics import NormalDist
import numpy as np, pandas as pd
import khoa_va_so as K

TIET_KIEM = 0.07          # %/nam, lai kep — anh chot 02/12/2026
PHI_QUAN_LY = 0.0065      # %/nam tru vao moc truoc khi co ETF (uoc tinh)

yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1 if len(r) else np.nan


def moc_etf():
    """Lai ngay cua moc ETF VN30 <= 2022: E1VFVN30 tu khi co du lieu; truoc do VN-Index tru phi quan ly (ghi nhan 'uoc tinh')."""
    e = pd.read_csv(os.path.join(K.DATA, "stocks_long", "E1VFVN30.csv"), parse_dates=["date"]).set_index("date")["close"]
    v = pd.read_csv(os.path.join(K.DATA, "VNINDEX.csv"), parse_dates=["date"]).set_index("date")["close"]
    e = e[e.index <= K.NGAY_KHOA].pct_change().dropna(); v = v[v.index <= K.NGAY_KHOA].pct_change().dropna()
    v = v[v.index < e.index.min()] - PHI_QUAN_LY / 250
    m = pd.concat([v, e]).sort_index()
    nhan = f"VN-Index − {PHI_QUAN_LY*100:.2f}%/năm (ước tính) {v.index.min().year}–{e.index.min().date()}; E1VFVN30 từ {e.index.min().date()}"
    return m, nhan


def nguong_z():
    n = max(K.tong_so_lan_thu(), 1)
    return NormalDist().inv_cdf(1 - 0.05 / n), n


def kiem_vong1(r, used, RR_toan_ro, RR_cung_thanh_khoan=None, a0=None, can_moc_thanh_khoan=False):
    a0 = a0 or r.index.min().year
    r = r[str(a0):"2022"]; Y = yr(r); C = cg(r)
    etf, nhan = moc_etf(); etf = etf[str(a0):"2022"]; YE = yr(etf)
    nam_co_moc = [y for y in Y.index if y in YE.index and (etf.index.year == y).sum() > 200]
    C_etf = cg(etf[etf.index.year.isin(nam_co_moc)]); C_cung = cg(r[r.index.year.isin(nam_co_moc)])
    zc, n_thu = nguong_z()
    out = {}; dong = []

    def zwin(RR):
        RY = pd.concat([x[str(a0):"2022"] for x in RR], axis=1).apply(yr); cr = [cg(x[str(a0):"2022"]) for x in RR]
        z = (C - np.mean(cr)) / np.std(cr, ddof=1); win = sum(Y[y] > RY.loc[y].mean() for y in Y.index)
        return z, win, np.mean(cr)

    z1, w1, m1 = zwin(RR_toan_ro)
    d1 = C > TIET_KIEM
    d2 = C_cung > C_etf
    w_etf = sum(Y[y] > YE[y] for y in nam_co_moc)
    d3 = w_etf > len(nam_co_moc) / 2 and w1 > len(Y) / 2
    d4 = z1 >= zc
    d5 = True; extra = ""
    if can_moc_thanh_khoan or RR_cung_thanh_khoan:
        if not RR_cung_thanh_khoan: raise ValueError("Ho chon theo thanh khoan: phai co mốc ngẫu nhiên cùng thanh khoản")
        z2, w2, m2 = zwin(RR_cung_thanh_khoan)
        d5 = z2 >= zc and w2 > len(Y) / 2
        extra = f"; mốc cùng thanh khoản {m2*100:.1f}%/năm, z {z2:.2f}, thắng {w2}/{len(Y)} năm"
    ub = used[str(a0):"2022"].mean(); eq = (1 + r).cumprod(); mdd = (eq / eq.cummax() - 1).min()
    ok = lambda b: "✅" if b else "❌"
    dong += [f"**Kiểm vòng 1 ({a0}–2022, sau phí, trên tổng vốn; lãi kép):**",
             f"1. {ok(d1)} Hơn gửi tiết kiệm: {C*100:.1f}%/năm vs {TIET_KIEM*100:.0f}%/năm",
             f"2. {ok(d2)} Hơn ETF VN30 cùng kỳ ({nam_co_moc[0] if nam_co_moc else '-'}–2022): {C_cung*100:.1f}%/năm vs {C_etf*100:.1f}%/năm [{nhan}]",
             f"3. {ok(d3)} Thắng ETF {w_etf}/{len(nam_co_moc)} năm; thắng ngẫu nhiên {w1}/{len(Y)} năm",
             f"4. {ok(d4)} Phạt số lần thử: z {z1:.2f} vs ngưỡng {zc:.2f} ({n_thu} lần thử, Bonferroni 5%); ngẫu nhiên toàn rổ {m1*100:.1f}%/năm",
             f"5. {ok(d5)} Mốc cùng thanh khoản{extra if extra else ': không áp dụng (không chọn theo thanh khoản)'}",
             f"Kèm: {C/ub*100:.1f}%/năm trên vốn thực dùng (TB {ub*100:.0f}%); sụt vốn lớn nhất {mdd*100:.1f}%",
             f"**Vòng 1 (luật 02/12 11:28): {'ĐẠT' if all([d1, d2, d3, d4, d5]) else 'TRƯỢT'}**"]
    out.update(DAT=all([d1, d2, d3, d4, d5]), dieu=[d1, d2, d3, d4, d5], cagr=C, cagr_etf=C_etf, z=z1, nguong=zc)
    return out, dong
