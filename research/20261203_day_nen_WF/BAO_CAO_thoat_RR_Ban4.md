# BÁO CÁO: Cắt lỗ dưới đáy swing / dưới EMA20, chốt lời 1,5R / 2R trên lệnh Bản 4 (04/12/2026)
Luật chốt trước khi chạy: `LUAT_CHOT_TRUOC_thoat_RR_Ban4.md`. Code: `test16_rr_ban4.py`. Lệnh vào: đúng 1.707 lệnh Bản 4. Chỉ thay cách thoát.

## 1. Kết luận ngắn
- **Không đạt.** Cả 4 cách thoát đều cho lãi tài khoản thấp hơn Bản 4 giữ 15 phiên: 9,3–12,0%/năm so với 15,6%/năm.
- **Giai đoạn 2013–19, cắt dưới đáy swing tốt hơn một chút:** chốt 2R được 16,8%/năm, chốt 1,5R được 15,0%/năm, so với giữ 15 phiên 13,8%/năm.
- **Giai đoạn 2020–26 thì kém hẳn:** chỉ 4,6–9,4%/năm, so với 17,5%/năm.
- **Lý do:** năm thị trường tăng mạnh (2020, 2021), mức chốt 1,5–2R cắt ngang các lệnh đang chạy dài. Còn năm đi ngang, cắt lỗ sát làm nhiều lệnh bị quét rồi giá mới chạy.
- **Sụt vốn trong năm cũng sâu hơn:** −21% đến −25%, so với −20% khi giữ 15 phiên. Cắt lỗ không làm giảm rủi ro vì có quá nhiều lệnh bị quét.
- Điều kiện đạt là phải tốt hơn ở cả 2 nửa giai đoạn, nên không bản nào đạt. Giữ nguyên Bản 4: giữ 15 phiên, không cắt lỗ.

## 2. Tổng (2013–2026)
| Cách thoát | Giữ TB (phiên) | Lãi TB/lệnh | % thắng | Hơn rổ (t) | Lãi TK/năm | 2013–19 | 2020–26 | Sụt vốn trong năm tệ nhất |
|---|---|---|---|---|---|---|---|---|
| Bản 4 giữ 15 phiên | 16,0 | +2,1% | 52,8% | +1,3% (3,7) | 15,6% | 13,8% | 17,5% | -19,8% |
| Cắt dưới đáy swing, chốt 1,5R | 29,3 | +1,9% | 49,2% | +0,9% (3,0) | 11,5% | 15,0% | 8,2% | -22,4% |
| Cắt dưới đáy swing, chốt 2R | 34,7 | +2,6% | 44,6% | +1,2% (3,5) | 10,5% | 16,8% | 4,6% | -25,5% |
| Cắt dưới EMA20, chốt 1,5R | 19,6 | +1,3% | 48,2% | +0,7% (3,3) | 11,9% | 14,5% | 9,4% | -22,2% |
| Cắt dưới EMA20, chốt 2R | 24,3 | +1,6% | 42,4% | +0,8% (3,3) | 9,3% | 12,6% | 6,0% | -20,8% |

Cắt lỗ dưới EMA20 (EMA20 × 0,99) sát hơn cắt dưới đáy swing, nên bị quét nhiều hơn: 974/1.707 lệnh với chốt 2R.

## 3. Lãi tài khoản từng năm
| Năm | Bản 4 giữ 15 phiên | Cắt dưới đáy swing, chốt 1,5R | Cắt dưới đáy swing, chốt 2R | Cắt dưới EMA20, chốt 1,5R | Cắt dưới EMA20, chốt 2R | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | +2,9% | +8,7% | +12,1% | +4,9% | +7,8% | +22,0% |
| 2014 | +40,0% | +40,9% | +55,0% | +36,8% | +29,6% | +8,1% |
| 2015 | +1,8% | +5,8% | +10,7% | +7,8% | +13,9% | +6,1% |
| 2016 | +14,2% | +13,0% | +5,1% | +7,1% | +0,1% | +14,8% |
| 2017 | +33,7% | +51,4% | +48,7% | +50,1% | +44,5% | +48,0% |
| 2018 | +4,0% | -3,6% | -6,0% | -3,1% | -2,7% | -9,3% |
| 2019 | +6,0% | -0,6% | +4,6% | +7,2% | +2,5% | +7,7% |
| 2020 | +55,4% | +25,3% | +32,9% | +37,0% | +16,4% | +14,9% |
| 2021 | +81,3% | +67,3% | +53,4% | +63,9% | +52,3% | +35,7% |
| 2022 | -4,1% | -17,0% | -15,3% | -16,3% | -10,4% | -32,8% |
| 2023 | +0,3% | -5,7% | -6,6% | -2,0% | -2,6% | +12,2% |
| 2024 | +2,8% | +3,1% | +5,5% | -6,9% | -1,5% | +12,1% |
| 2025 | +13,4% | +26,8% | -4,3% | +17,5% | +9,5% | +40,9% |
| 2026 | -1,9% | -18,9% | -16,0% | -6,8% | -9,8% | -8,7% |

## 4. Ghi chú
- Phép thử 03/12 trên lệnh V5 cũng ra kết luận giống vậy: giữ 15 phiên được 13,2%/năm, chốt 2R được 10,3%/năm.
- Giữ tối đa 121 phiên nếu chưa chạm cắt lỗ hoặc chốt lời. Bán sớm nhất T+2. Nếu mở cửa đã thấp hơn điểm cắt lỗ thì khớp ở giá mở cửa.
