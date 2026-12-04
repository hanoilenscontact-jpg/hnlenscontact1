# BÁO CÁO: Gần đáy 52 tuần và RSI thấp, có bắt được mã quá bán sắp bật không? (03/12/2026)
Luật chốt trước khi chạy: `LUAT_CHOT_TRUOC_day52_rsi.md`. Code: `prep.py`, `engine.py`, `t1_nhom.py`, `t2_backtest.py`, `t3_kiem.py`.

## 1. Kết luận ngắn
- **Không. Cả 16 biến thể đều trượt.** Mua mã gần đáy 52 tuần hoặc RSI thấp thì **thua mua cả rổ**, ở cả 2013–18 lẫn 2019–26.
- Ở thị trường VN, mã yếu thường **yếu tiếp** trong 5–15 phiên sau, chứ không bật. Đây là mặt trái của hiệu ứng gần đỉnh 52 tuần: mã gần đỉnh tiếp tục mạnh, mã gần đáy tiếp tục yếu.
- Bản đỡ nhất là RSI2 < 10 trên MA200 (quy tắc Connors), giữ 5 phiên: hơn rổ +0,2%/lệnh, hệ số t 2,1, nhưng lãi mỗi lệnh sau phí là −0,1%, tài khoản lỗ 3,8%/năm. Phí 0,3% mỗi vòng ăn hết phần bật ngắn.
- Không có lý do để thay hay bổ sung Bản 4 bằng chiến lược bắt đáy.

## 2. Cách làm
- Mã HOSE gồm cả mã đã hủy niêm yết, thanh khoản TB 20 phiên ≥ 3 tỷ. Dữ liệu đến 27/11/2026.
- Tín hiệu tính lúc đóng cửa ngày t. Mua giá mở cửa t+1. Bán giá mở cửa sau 5 hoặc 15 phiên. Phí 0,3% cả vòng, không cắt lỗ.
- Nếu ngày bán bị sàn cứng (cả phiên đứng giá sàn) thì dời sang phiên sau. Mã tăng trần cứng ngày mua thì bỏ.
- Mỗi ngày tối đa 3 mã, cùng mã cách nhau 15 phiên. Tài khoản: 10% vốn mỗi lệnh, tối đa 10 lệnh cùng lúc.
- **Hơn rổ** = lãi lệnh trừ lãi trung bình mọi mã HOSE đủ thanh khoản mua cùng ngày, cùng cách mua bán.
- **4 tín hiệu:**
  - D1 Gần đáy 52 tuần: giá đóng cửa cách đáy 250 phiên không quá 5%. Ưu tiên mã sát đáy nhất.
  - D2 Gần đáy + bật: trong 5 phiên gần nhất có ngày đạt D1, và hôm nay đóng cửa vượt đỉnh phiên trước.
  - R1 RSI14 < 30 (mức "quá bán" kinh điển). Ưu tiên RSI thấp nhất.
  - R2 RSI2 < 10 và giá trên MA200 (Connors: mã đang trong xu hướng tăng bị nhúng ngắn). Ưu tiên RSI2 thấp nhất.
- Mỗi tín hiệu thử giữ 5 / 15 phiên, có / không lọc VN-Index > MA50.
- **Tiêu chí đạt (chốt trước):** hơn rổ dương với hệ số t ≥ 2,5; dương ở cả 2013–18 và 2019–26; lãi tài khoản cao hơn VN-Index (10,4%/năm từ 2013).

## 3. Nhìn thô: mã quá bán có bật không?
Lấy mọi mã-ngày đủ thanh khoản 2013–2026, chia nhóm, đo lãi 15 phiên sau hơn rổ (số TB theo tháng):

| Nhóm | Số mã-ngày | Hơn rổ 15 phiên | Hệ số t |
|---|---|---|---|
| Cách đáy 52 tuần 0–2% | 15.202 | −2,0% | −5,4 |
| Cách đáy 2–5% | 13.342 | −1,5% | −5,2 |
| Cách đáy 5–10% | 24.474 | −0,8% | −3,7 |
| Cách đáy 10–20% | 49.368 | −0,2% | −1,0 |
| Cách đáy trên 50% | 168.549 | +0,2% | +1,5 |
| RSI14 dưới 30 | 19.510 | −2,1% | −4,8 |
| RSI14 30–40 | 55.271 | −1,5% | −6,7 |
| RSI14 50–60 | 112.198 | +0,2% | +2,4 |
| RSI14 60–70 | 70.225 | +0,6% | +3,1 |
| RSI14 trên 70 | 36.352 | +0,7% | +2,2 |

Đọc bảng: càng sát đáy, càng RSI thấp thì 15 phiên sau càng thua rổ. Mã RSI cao (đang khỏe) lại hơn rổ. Kết quả giống nhau ở cả 2 nửa giai đoạn. Đây là quán tính giá, ngược với ý tưởng bắt đáy.

## 4. Tổng 16 biến thể (2013–2026)
| Biến thể | Lệnh | Lãi TB/lệnh | Hơn rổ (t) | Hơn rổ 2013–18 / 2019–26 | Lãi TK/năm | Sụt vốn lớn nhất |
|---|---|---|---|---|---|---|
| D1 Gần đáy, giữ 5 phiên, không lọc | 2.659 | -1,0% | -0,9% (-5,1) | -1,1% / -0,8% | -16,4% | -92% |
| D1 Gần đáy, giữ 5 phiên, VNI>MA50 | 1.268 | -1,2% | -1,0% (-4,3) | -1,5% / -0,6% | -9,6% | -76% |
| D1 Gần đáy, giữ 15 phiên, không lọc | 2.631 | -1,4% | -2,0% (-7,1) | -2,2% / -1,9% | -15,8% | -91% |
| D1 Gần đáy, giữ 15 phiên, VNI>MA50 | 1.268 | -2,0% | -2,0% (-5,5) | -2,5% / -1,7% | -11,1% | -81% |
| D2 Gần đáy + bật, giữ 5 phiên, không lọc | 1.995 | -1,0% | -1,1% (-5,7) | -1,2% / -1,0% | -12,9% | -85% |
| D2 Gần đáy + bật, giữ 5 phiên, VNI>MA50 | 991 | -1,1% | -1,2% (-4,8) | -1,8% / -0,9% | -7,0% | -64% |
| D2 Gần đáy + bật, giữ 15 phiên, không lọc | 1.975 | -1,2% | -2,1% (-6,5) | -2,4% / -1,8% | -10,9% | -80% |
| D2 Gần đáy + bật, giữ 15 phiên, VNI>MA50 | 991 | -1,8% | -2,5% (-6,1) | -3,4% / -1,9% | -9,5% | -75% |
| R1 RSI14<30, giữ 5 phiên, không lọc | 2.520 | -0,8% | -1,0% (-3,9) | -1,6% / -0,6% | -15,0% | -90% |
| R1 RSI14<30, giữ 5 phiên, VNI>MA50 | 1.060 | -1,1% | -1,5% (-3,1) | -2,2% / -1,0% | -8,7% | -73% |
| R1 RSI14<30, giữ 15 phiên, không lọc | 2.506 | -0,6% | -1,9% (-4,9) | -2,3% / -1,6% | -18,0% | -94% |
| R1 RSI14<30, giữ 15 phiên, VNI>MA50 | 1.060 | -1,8% | -2,9% (-4,8) | -3,7% / -2,4% | -11,6% | -83% |
| R2 RSI2<10 trên MA200, giữ 5 phiên, không lọc | 5.060 | -0,1% | +0,2% (2,1) | +0,3% / +0,2% | -3,8% | -50% |
| R2 RSI2<10 trên MA200, giữ 5 phiên, VNI>MA50 | 3.580 | -0,1% | +0,0% (0,2) | +0,2% / -0,1% | -2,7% | -41% |
| R2 RSI2<10 trên MA200, giữ 15 phiên, không lọc | 5.051 | +0,1% | -0,0% (-0,2) | +0,2% / -0,2% | -1,7% | -57% |
| R2 RSI2<10 trên MA200, giữ 15 phiên, VNI>MA50 | 3.580 | +0,1% | -0,0% (-0,0) | +0,4% / -0,3% | -0,2% | -43% |

VN-Index cùng giai đoạn: +10,4%/năm.
- **Lãi TK âm 10–18%/năm, sụt vốn tới −90%:** do lệnh lỗ TB 1–2% mà vốn quay vòng liên tục, nên lỗ cộng dồn rất nhanh.
- **Lọc VN-Index > MA50 không cứu được:** lỗ ít hơn chỉ vì ít lệnh hơn, hơn rổ vẫn âm như cũ.
- **Hơn rổ của R2 dương nhưng lãi tuyệt đối âm:** rổ cũng lỗ khoảng 0,3% sau phí trong 5 phiên, nên R2 "hơn rổ" mà vẫn lỗ.

## 5. Từng năm (giữ 15 phiên, không lọc; riêng R2 giữ 5 phiên vì là bản tốt nhất)
Lãi TK = lãi tài khoản cả năm. Năm ít lệnh thì vốn nằm không nhiều, nên lãi TK nhỏ.

### D1 Gần đáy 52 tuần
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 19 | -1,6% | 42,1% | -2,5% | -4,4% | +22,0% |
| 2014 | 47 | -0,4% | 53,2% | -0,8% | -5,4% | +8,1% |
| 2015 | 104 | -1,4% | 45,2% | -1,9% | -11,5% | +6,1% |
| 2016 | 124 | -2,8% | 40,3% | -2,7% | -31,9% | +14,8% |
| 2017 | 83 | +0,9% | 53,0% | -1,5% | +7,1% | +48,0% |
| 2018 | 221 | -1,1% | 45,7% | -0,3% | -19,6% | -9,3% |
| 2019 | 252 | -0,6% | 42,1% | -0,6% | -14,4% | +7,7% |
| 2020 | 178 | -3,1% | 44,9% | -3,0% | -34,5% | +14,9% |
| 2021 | 52 | +2,6% | 75,0% | -3,6% | +15,0% | +35,7% |
| 2022 | 352 | -4,1% | 37,2% | -1,2% | -56,8% | -32,8% |
| 2023 | 171 | +0,9% | 52,0% | -1,3% | +16,1% | +12,2% |
| 2024 | 319 | -0,4% | 47,6% | -1,1% | -20,5% | +12,1% |
| 2025 | 264 | -0,1% | 55,7% | -0,8% | -4,4% | +40,9% |
| 2026 | 445 | -2,1% | 35,7% | -0,5% | -20,7% | -7,3% |

### D2 Gần đáy 52 tuần + nến bật
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 11 | -0,9% | 45,5% | -3,3% | -1,0% | +22,0% |
| 2014 | 40 | -0,0% | 55,0% | -0,6% | -1,5% | +8,1% |
| 2015 | 73 | -2,3% | 41,1% | -2,2% | -10,5% | +6,1% |
| 2016 | 91 | -1,6% | 46,2% | -1,9% | -24,0% | +14,8% |
| 2017 | 65 | +1,6% | 50,8% | -0,9% | +9,8% | +48,0% |
| 2018 | 171 | -1,7% | 41,5% | -0,2% | -23,9% | -9,3% |
| 2019 | 195 | -0,7% | 36,9% | -0,8% | -9,1% | +7,7% |
| 2020 | 140 | -2,0% | 42,1% | -1,9% | -24,5% | +14,9% |
| 2021 | 46 | +1,8% | 63,0% | -4,7% | +10,1% | +35,7% |
| 2022 | 261 | -3,3% | 40,6% | -1,5% | -30,3% | -32,8% |
| 2023 | 143 | +0,3% | 48,3% | -1,3% | +5,5% | +12,2% |
| 2024 | 235 | -1,0% | 42,1% | -1,7% | -11,4% | +12,1% |
| 2025 | 202 | +0,5% | 52,5% | -0,3% | -5,1% | +40,9% |
| 2026 | 302 | -2,0% | 33,4% | -0,5% | -22,1% | -7,3% |

### R1 RSI14 < 30
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 47 | +1,4% | 55,3% | -0,5% | +5,1% | +22,0% |
| 2014 | 87 | +0,1% | 57,5% | -0,6% | -6,8% | +8,1% |
| 2015 | 102 | -1,7% | 45,1% | -1,9% | -18,2% | +6,1% |
| 2016 | 132 | -4,7% | 53,0% | -4,6% | -36,8% | +14,8% |
| 2017 | 124 | +0,7% | 55,6% | -2,1% | -15,5% | +48,0% |
| 2018 | 213 | +0,3% | 46,0% | +0,6% | -15,8% | -9,3% |
| 2019 | 208 | -1,2% | 43,3% | -1,1% | -17,5% | +7,7% |
| 2020 | 165 | +1,7% | 56,4% | -0,4% | -21,1% | +14,9% |
| 2021 | 163 | +2,2% | 58,9% | -2,8% | +12,5% | +35,7% |
| 2022 | 357 | -3,2% | 41,2% | +0,3% | -55,8% | -32,8% |
| 2023 | 145 | +1,3% | 53,8% | -0,6% | +0,8% | +12,2% |
| 2024 | 239 | -0,0% | 53,1% | -0,7% | -13,6% | +12,1% |
| 2025 | 233 | +0,6% | 55,8% | +0,3% | -3,7% | +40,9% |
| 2026 | 291 | -1,7% | 42,6% | -0,5% | -35,1% | -7,3% |

### R2 RSI2 < 10 trên MA200, giữ 5 phiên
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 175 | -0,1% | 44,6% | +0,3% | -4,1% | +22,0% |
| 2014 | 271 | -0,7% | 47,2% | +0,0% | -17,1% | +8,1% |
| 2015 | 203 | -0,1% | 49,8% | +0,2% | -0,7% | +6,1% |
| 2016 | 300 | +0,0% | 49,0% | +0,4% | -1,4% | +14,8% |
| 2017 | 370 | +0,7% | 54,6% | +0,5% | +22,1% | +48,0% |
| 2018 | 289 | -0,6% | 48,1% | +0,3% | -13,5% | -9,3% |
| 2019 | 350 | -0,4% | 49,7% | -0,1% | -6,3% | +7,7% |
| 2020 | 324 | +0,8% | 52,2% | +0,3% | +7,3% | +14,9% |
| 2021 | 620 | +0,6% | 50,6% | -0,3% | +29,8% | +35,7% |
| 2022 | 364 | -1,7% | 40,9% | +0,1% | -36,9% | -32,8% |
| 2023 | 415 | +0,1% | 47,2% | -0,0% | +3,0% | +12,2% |
| 2024 | 525 | +0,2% | 52,2% | +0,6% | +13,7% | +12,1% |
| 2025 | 497 | -0,2% | 49,7% | +0,1% | -2,2% | +40,9% |
| 2026 | 357 | -0,7% | 41,5% | -0,1% | -24,8% | -7,3% |


**Các năm D1 lãi** (2017, 2021, 2023) đều là năm cả thị trường tăng mạnh, nhưng ngay cả khi đó D1 vẫn thua rổ. Lệnh bật mạnh nhất rơi vào sau các đợt sập chung, ví dụ DCL mua 17/04/2025 lãi +31%, nhưng số này không bù được các năm 2016, 2020, 2022.

## 6. Vì sao không ăn
1. **Quán tính giá:** George & Hwang (Journal of Finance, 2004) cho thấy mã gần đỉnh 52 tuần tiếp tục tốt hơn, mã xa đỉnh tiếp tục kém. Dữ liệu VN cho đúng như vậy. Đó cũng là lý do 52 tuần G2 và Bản 4 có lợi thế.
2. **Mã sát đáy thường có lý do để rẻ:** tin xấu, KQKD kém, call margin. Thông tin xấu ngấm dần nên giá đi xuống tiếp, chứ không bật ngay.
3. **Phần bật ngắn hạn (nếu có) rất nhỏ:** R2 kiểu Connors chỉ hơn rổ 0,2%/lệnh, nhỏ hơn phí 0,3%.
4. **Phiên trước đã thử ở mức thị trường:** Stochastic của VN-Index "quá bán" cũng không dự báo được VN-Index bật (`research/20261129_stoch_thi_truong`).

## 7. Kiểm tra
- **Engine:** chạy đối chứng "gần ĐỈNH 52 tuần ≥ 88%" trên cùng engine ra +15,6%/năm, hệ số t 3,0. Khớp cỡ Bản 4 (+15,8%), nghĩa là engine không có lỗi làm mọi thứ âm.
- **RSI14** tính tay bằng vòng lặp cho FPT khớp đến 1e-13.
- **Không nhìn trước:** đáy 52 tuần cắt dữ liệu tại 12/03/2020 cho cùng tín hiệu.
- **Đối chiếu 3 lệnh ngẫu nhiên:** đúng 15 phiên, đúng giá mở cửa (DCL 04/2025 +31,5%; SBT 05/2018 −18,9%; KOS 05/2024 +2,7%).
- **Số lần thử phiên này:** 16 biến thể + 1 đối chứng. Kết quả âm rất rõ (t từ −3 đến −7), nên không phải do may.

## 8. Giới hạn
- Thiếu mã hủy niêm yết trước 2022. Nếu có, mã sát đáy rồi bị hủy sẽ làm kết quả D1/R1 còn xấu hơn, không làm đổi kết luận.
- Giả định mua được giá mở cửa. Mã sát đáy hay giảm sàn, khi bán có thể khó khớp hơn mô phỏng.
