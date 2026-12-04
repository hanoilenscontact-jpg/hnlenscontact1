# BÁO CÁO: Phá nền tích lũy, ở vùng đáy và gần đỉnh (03/12/2026)
Luật chốt trước khi chạy: `LUAT_CHOT_TRUOC_pha_nen.md`. Code: `t4_pha_nen.py`, `t5_nhay.py` (dùng `engine.py` của báo cáo trước).

## 1. Kết luận ngắn
- **Không biến thể nào đạt.** Phá nền không tạo thêm lợi thế so với điều kiện đơn giản "giá gần đỉnh 52 tuần".
- **Nền ở vùng đáy (kiểu tích lũy Wyckoff):** lãi khoảng +0,6%/lệnh, nhưng thua rổ 0,4–0,7%/lệnh. Tài khoản lãi khoảng 0,5–1%/năm. Số lệnh rất ít (dưới 30 lệnh/năm). Mã đáy dù đã đi ngang rồi bứt lên vẫn không tốt hơn mua bừa.
- **Nền gần đỉnh 52 tuần (kiểu Darvas/VCP), có lọc VNI > MA50:** là bản tốt nhất, hơn rổ +0,8%/lệnh, nhưng hệ số t chỉ 1,6. Gần như toàn bộ lợi thế rơi vào 2013–18; giai đoạn 2019–26 chỉ +0,1%. Tài khoản lãi 9,6%/năm, thấp hơn VN-Index 10,4%.
- **Thêm "co hẹp + cạn khối lượng"** (bản đủ, đúng tinh thần VCP): số lệnh giảm 3 lần, hơn rổ không tăng.
- **Câu hỏi phụ:** trong các lệnh đối chứng gần đỉnh, lệnh có kèm phá nền **không tốt hơn** lệnh không có (hơn rổ +0,5% so với +0,8%).
- Phần lợi thế đến từ "gần đỉnh + thị trường tốt", không đến từ hình dạng nền. Bản 4 đã nắm phần đó rồi.

## 2. Cách làm
- **Nền** = 40 phiên trước ngày phá, biên độ (cao nhất / thấp nhất) ≤ 20%.
- **Phá nền** = đóng cửa vượt đỉnh nền, khối lượng ≥ 1,5 lần TB 20 phiên. Một ngày nhiều tín hiệu thì ưu tiên mã có khối lượng đột biến lớn nhất.
- **Bản đủ** thêm 2 điều kiện: biên độ 10 phiên cuối ≤ 60% biên độ cả nền (dao động co hẹp), và khối lượng 10 phiên cuối thấp hơn TB cả nền (cạn cung).
- **Vị trí nền,** so đỉnh nền với đỉnh 52 tuần:
  - Đáy: dưới 75%.
  - Giữa: 75–90%.
  - Gần đỉnh: từ 90% trở lên.
- **Quy ước còn lại giống mọi phép thử trước:** HOSE gồm mã hủy, thanh khoản ≥ 3 tỷ, mua mở cửa phiên sau, giữ 15 phiên, phí 0,3%, 3 mã/ngày, tài khoản 10%/lệnh, tối đa 10 lệnh.
- **Đối chứng** "gần đỉnh 88% + nến vượt đỉnh hôm trước + VNI > MA50": dùng thay cho Bản 4, vì code V5 không có trong repo.
- **Tiêu chí đạt (chốt trước):** hơn rổ dương với t ≥ 2,5; dương ở cả 2 nửa giai đoạn; lãi tài khoản cao hơn VN-Index.

## 3. Tổng 12 biến thể + đối chứng (2013–2026)
| Biến thể | Lệnh | Lãi TB/lệnh | Hơn rổ (t) | Hơn rổ 2013–18 / 2019–26 | Lãi TK/năm | Sụt vốn lớn nhất |
|---|---|---|---|---|---|---|
| Nền đáy, bản cơ bản, không lọc | 363 | +0,6% | -0,7% (-0,9) | -0,7% / -0,7% | +0,5% | -29% |
| Nền đáy, bản cơ bản, VNI>MA50 | 324 | +0,7% | -0,4% (-0,6) | -1,0% / -0,1% | +0,9% | -21% |
| Nền giữa, bản cơ bản, không lọc | 814 | -0,3% | -0,4% (-1,0) | +0,3% / -0,9% | -3,2% | -48% |
| Nền giữa, bản cơ bản, VNI>MA50 | 703 | -0,1% | -0,2% (-0,4) | -0,1% / -0,3% | -2,0% | -39% |
| Nền gần đỉnh, bản cơ bản, không lọc | 1.220 | +1,1% | -0,4% (-0,5) | -0,6% / -0,2% | +7,5% | -25% |
| Nền gần đỉnh, bản cơ bản, VNI>MA50 | 1.066 | +1,4% | +0,8% (1,6) | +1,9% / +0,1% | +9,6% | -19% |
| Nền đáy, bản đủ, không lọc | 85 | +1,7% | +0,0% (0,0) | -1,0% / +0,2% | +1,0% | -5% |
| Nền đáy, bản đủ, VNI>MA50 | 70 | +0,8% | -0,7% (-0,6) | -3,1% / -0,3% | +0,3% | -7% |
| Nền giữa, bản đủ, không lọc | 191 | -0,4% | -0,3% (-0,5) | +0,0% / -0,4% | -0,6% | -18% |
| Nền giữa, bản đủ, VNI>MA50 | 170 | -0,5% | -0,0% (-0,1) | -0,0% / -0,0% | -0,6% | -17% |
| Nền gần đỉnh, bản đủ, không lọc | 381 | +1,0% | -0,2% (-0,3) | -0,1% / -0,3% | +2,4% | -14% |
| Nền gần đỉnh, bản đủ, VNI>MA50 | 345 | +1,2% | +0,2% (0,3) | +0,6% / -0,0% | +2,7% | -11% |
| Đối chứng: gần đỉnh 88%, VNI>MA50 | 4.622 | +1,2% | +0,8% (3,1) | +1,1% / +0,5% | +11,6% | -42% |

VN-Index cùng giai đoạn: +10,4%/năm.
- **Đối chứng ra 11,6%/năm:** hơi thấp hơn bản chạy ở báo cáo trước (15,6%), do lần này đỉnh 52 tuần tính đến hôm trước, không gồm hôm nay. Dù vậy, đối chứng vẫn là bản duy nhất có t ≥ 3.
- **Lãi TK của bản "đủ" thấp** chủ yếu vì quá ít lệnh (5–30 lệnh/năm), vốn nằm không gần hết thời gian.

## 4. Từng năm
### Nền đáy, bản cơ bản, không lọc
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 7 | +1,6% | 42,9% | -0,2% | +1,1% | +22,0% |
| 2014 | 4 | -1,1% | 50,0% | -9,5% | -0,4% | +8,1% |
| 2015 | 9 | +3,9% | 77,8% | +4,5% | +3,5% | +6,1% |
| 2016 | 6 | -6,3% | 16,7% | -4,7% | -3,7% | +14,8% |
| 2017 | 15 | +3,2% | 53,3% | +0,9% | +4,8% | +48,0% |
| 2018 | 21 | -3,4% | 28,6% | -0,6% | -5,3% | -9,3% |
| 2019 | 37 | -0,4% | 37,8% | -0,7% | +0,8% | +7,7% |
| 2020 | 24 | +5,8% | 70,8% | +2,3% | +8,5% | +14,9% |
| 2021 | 8 | -4,1% | 50,0% | -2,5% | +1,8% | +35,7% |
| 2022 | 17 | -12,4% | 0,0% | -3,9% | -19,7% | -32,8% |
| 2023 | 100 | +4,1% | 71,0% | +1,3% | +29,7% | +12,2% |
| 2024 | 39 | -0,5% | 33,3% | +0,0% | -1,1% | +12,1% |
| 2025 | 41 | +0,7% | 63,4% | -2,2% | +0,0% | +40,9% |
| 2026 | 35 | -1,7% | 40,0% | +1,0% | -6,2% | -7,3% |

Năm 0 lệnh thì vốn nằm không, nên lãi TK = 0.

### Nền gần đỉnh, bản cơ bản, VNI > MA50 (bản tốt nhất)
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 14 | +5,4% | 71,4% | +3,4% | +5,2% | +22,0% |
| 2014 | 35 | +5,1% | 57,1% | +2,1% | +22,1% | +8,1% |
| 2015 | 28 | +2,4% | 53,6% | +2,2% | +6,6% | +6,1% |
| 2016 | 46 | +1,8% | 45,7% | +1,8% | +8,4% | +14,8% |
| 2017 | 114 | +2,7% | 56,1% | +1,2% | +29,8% | +48,0% |
| 2018 | 20 | -1,4% | 45,0% | -2,8% | -1,9% | -9,3% |
| 2019 | 62 | -0,1% | 33,9% | +0,6% | -0,3% | +7,7% |
| 2020 | 79 | +4,4% | 68,4% | -1,4% | +19,6% | +14,9% |
| 2021 | 134 | +1,5% | 50,7% | +0,0% | +31,7% | +35,7% |
| 2022 | 31 | -2,7% | 35,5% | +1,3% | -2,8% | -32,8% |
| 2023 | 103 | -0,2% | 47,6% | -0,5% | +1,6% | +12,2% |
| 2024 | 200 | +0,1% | 48,0% | +0,7% | +14,6% | +12,1% |
| 2025 | 160 | +2,1% | 52,5% | +0,9% | +3,8% | +40,9% |
| 2026 | 40 | +0,3% | 42,5% | +2,2% | +3,0% | -7,3% |

### Đối chứng: gần đỉnh 88%, VNI > MA50
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 148 | +0,2% | 45,3% | +0,8% | +8,3% | +22,0% |
| 2014 | 224 | +1,1% | 50,4% | +0,3% | +13,2% | +8,1% |
| 2015 | 156 | +0,5% | 45,5% | +1,1% | +2,2% | +6,1% |
| 2016 | 310 | +1,4% | 51,3% | +1,8% | +13,5% | +14,8% |
| 2017 | 485 | +2,8% | 59,8% | +1,0% | +59,4% | +48,0% |
| 2018 | 213 | +0,5% | 48,4% | +1,9% | +15,1% | -9,3% |
| 2019 | 282 | +0,0% | 41,8% | +1,1% | +0,3% | +7,7% |
| 2020 | 385 | +4,9% | 63,1% | +0,6% | +39,0% | +14,9% |
| 2021 | 638 | +3,4% | 55,8% | +1,3% | +74,7% | +35,7% |
| 2022 | 180 | -4,6% | 38,3% | -0,9% | -24,4% | -32,8% |
| 2023 | 351 | +0,1% | 50,7% | -0,9% | -0,7% | +12,2% |
| 2024 | 499 | -0,1% | 48,3% | +0,7% | +0,2% | +12,1% |
| 2025 | 534 | +0,3% | 47,4% | +0,0% | +17,0% | +40,9% |
| 2026 | 217 | -1,3% | 39,2% | +1,5% | -17,6% | -7,3% |

## 5. Kiểm độ nhạy (chỉ mô tả, VNI > MA50)
Đổi độ dài nền 20/40/60 phiên và biên độ 15%/25%:
- **Nền đáy:** hơn rổ từ −1,2% đến +0,4%/lệnh, không lần nào t > 0,5.
- **Nền gần đỉnh:** hơn rổ từ +0,2% đến +1,2%/lệnh, t cao nhất 2,4. Tài khoản 2–9%/năm, đều dưới VN-Index.

Kết luận giữ nguyên khi đổi thông số.

## 6. Đối chiếu lý thuyết
- **Các cao thủ (Darvas, O'Neil, Minervini) chỉ mua nền khi mã đã đang mạnh.** Dữ liệu VN khớp: nền gần đỉnh có lãi, nền đáy thì không.
- **Phần "hình dạng nền" (co hẹp, cạn khối lượng) không tạo khác biệt đo được trên HOSE.** Có thể do nền VN ngắn và nhiễu, hoặc do lợi thế thật nằm ở cắt lỗ chặt + để lãi chạy, không phải ở tỷ lệ thắng. Các phép thử R:R trước đây trên V5 cũng không cải thiện.
- **Brock, Lakonishok, LeBaron (1992)** thấy luật phá vùng giá có tác dụng trên chỉ số Dow 1897–1986. Trên từng mã HOSE sau phí thì lợi thế đó không còn rõ.

## 7. Giới hạn
- Số lần thử phiên này: 12 biến thể + 12 kiểm độ nhạy + 1 đối chứng.
- Thiếu mã hủy niêm yết trước 2022.
- Chưa thử cách thoát kiểu Minervini (cắt lỗ dưới đáy nền, gồng lệnh thắng). Hôm trước thử kiểu R:R trên V5 thì không tốt hơn giữ 15 phiên.
