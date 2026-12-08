> **ĐÍNH CHÍNH (03/12/2026):** Phần Không chạm trong báo cáo này SAI. Em đã bỏ năm 2016 và 2018, cũng là 2 năm Không chạm thua nặng nhất (2016 lỗ 4,1%/lệnh). Tính đủ các năm thì Không chạm CÓ dấu hiệu overfit: giai đoạn 2013–2018 chỉ hơn rổ 0,7%/lệnh, hệ số t 0,7. Số đúng xem `BAO_CAO_4_CHIEN_LUOC.md`.

# Hệ số t của V5, V6 và chiến lược 52 tuần (03/12/2026)

Hệ số t cho biết kết quả là thật hay do may rủi. Phải khoảng 2 trở lên mới đáng tin. Nếu đã thử nhiều biến thể thì cần cao hơn nữa, khoảng 3.

## Cách đo
- **V5** là V5-A2 dựng lại. Bản này khớp với số cũ: giai đoạn 2019–10/2025 lời 1,97% mỗi lệnh, PF 1,54.
- **V6** = V5 + bộ lọc "êm". Em hiểu "êm" là trong 15 phiên gần nhất, mã không có phiên nào giảm quá 2%. Cách hiểu này **chưa đối chiếu với code của Hermes**.
- Mỗi lệnh giữ 15 phiên, phí 0,3%. Dữ liệu là mã HOSE có thanh khoản từ 3 tỷ/phiên, gồm cả mã đã hủy niêm yết. Bỏ 3 năm khóa.
- **Nền** là mua mọi mã trong rổ cùng ngày. **t theo tháng:** các lệnh trong cùng một tháng được gộp thành một số rồi mới tính t, để các lệnh mua cùng lúc không bị đếm như những lần thử độc lập.
- **Danh mục V5/V6:** 10 vị thế, mỗi lệnh 10% vốn.
- **52 tuần:** dùng chuỗi lời/lỗ hằng ngày đã lưu ở phiên 27–28/11. A là 4 phần vốn; G2 là mỗi tuần thay 2 mã.

## Từng lệnh: hơn nền bao nhiêu
| Hệ | Giai đoạn | Lệnh | Hơn nền/lệnh | Hệ số t |
|---|---|---|---|---|
| V5 | 2013–17 | 276 | +1,75% | **2,8** |
| V5 | 2019–22 | 619 | +1,13% | −0,1 |
| V5 | 2023–26 | 484 | +0,57% | 1,9 |
| V5 | Tất cả | 1.379 | +1,06% | **2,4** |
| V6 | 2013–17 | 114 | +1,71% | 2,1 |
| V6 | 2019–22 | 242 | +2,07% | 1,8 |
| V6 | 2023–26 | 217 | +1,64% | 0,8 |
| V6 | Tất cả | 573 | +1,84% | **2,7** |

V5 ở giai đoạn 2019–22: tính trung bình mỗi lệnh thì hơn nền 1,13%, nhưng tính theo tháng thì gần 0. Lý do là phần hơn dồn vào những tháng có rất nhiều lệnh (2020–2021).

## Danh mục so với VN-Index
| Hệ | Lời/năm | Sharpe | Hơn VN-Index/năm | Hệ số t |
|---|---|---|---|---|
| V5 | 13,2% | 0,97 | +1,8% | 0,4 |
| V6 | 9,6% | 1,06 | −2,0% | −0,4 |
| 52 tuần A (4 phần) | 16,3% | 1,05 | +5,7% | 1,6 |
| 52 tuần G2 | 19,3% | 1,28 | +8,1% | **2,2** |
| 52 tuần G2, bỏ 3 năm khóa | 21,3% | 1,37 | +8,7% | 2,0 |

Theo giai đoạn, phần hơn VN-Index của G2 và hệ số t: 2013–17 là +13,8% (t 2,5), 2019–22 là +16,4% (t 2,0), 2023–26 là −6,2% (t −0,9).

## Nhận định
**ĐÃ ĐO**
- **V5 không phải hoàn toàn overfit.** V5 được thiết kế trên dữ liệu 2019–2025. Ở giai đoạn 2013–17, giai đoạn không dùng để thiết kế, V5 vẫn hơn nền 1,75% mỗi lệnh, hệ số t 2,8.
- Nhưng tính theo danh mục thì **V5 và V6 không thắng VN-Index** (hệ số t 0,4 và −0,4).
- **Bộ lọc "êm" của V6 không thêm gì ở giai đoạn 2013–17** (V6 hơn nền 1,71%, V5 hơn nền 1,75%). Phần V6 trội hơn V5 chỉ xuất hiện ở các năm đã dùng để chọn ra bộ lọc. Đây là dấu hiệu của overfit.
- **52 tuần là hệ duy nhất có phần hơn VN-Index đạt hệ số t khoảng 2.** Kết quả này khớp với phép thử chọn mã ngẫu nhiên trên repo: 200/200 lần chọn ngẫu nhiên đều thua chiến lược.

**Ý KIẾN**
- Em đồng ý với agent kia một phần. "V6 overfit": đồng ý, phần nằm ở bộ lọc "êm". "V5 overfit": em không đồng ý hoàn toàn. V5 có lợi thế chọn mã thật, nhưng lợi thế nhỏ, và chưa biến được thành lời hơn VN-Index.
- 52 tuần đáng chạy thử trên giấy, nhưng hệ số t 2,0–2,2 chưa đủ mạnh, vì 3 lý do:
  - đã thử khoảng 49 biến thể;
  - dữ liệu trước 2022 thiếu mã hủy niêm yết;
  - 3 năm gần đây thua VN-Index.
- Phép thử sạch duy nhất còn lại là kết quả chạy trên giấy từ nay về sau.

Code: `test6_tstat.py`.

## Bổ sung: Không chạm (NT) và bộ lọc êm

**Định nghĩa** (lấy theo note gửi Hermes ngày 26/11). Một mã ra tín hiệu khi:
- giá thấp nhất trong ngày vẫn cao hơn giá đóng cửa hôm trước;
- RSI 14 > 70;
- tăng trong ngày dưới 6,5%;
- giá trị giao dịch trung bình 20 phiên từ 10 tỷ.

Bản có "êm" thêm điều kiện: 15 phiên trước đó không có phiên nào giảm quá 2%. Mỗi ngày lấy tối đa 3 mã có khối lượng đột biến nhất. Mua ATC ngay ngày tín hiệu, giữ 15 phiên, phí 0,3%. Hệ này được thiết kế trên dữ liệu 2019–2026, nên giai đoạn 2013–17 nằm ngoài phần đã dùng để thiết kế.

"Hơn nền" là phần lời hơn so với mua mọi mã đủ thanh khoản trong cùng ngày.

| Rổ | Hệ | 2013–17 hơn nền (t) | 2019–22 (t) | 2023–26 (t) | Tất cả (t) |
|---|---|---|---|---|---|
| HOSE | NT không êm | +1,53% (1,8) | +1,24% (0,6) | +0,50% (0,3) | +1,03% (1,7) |
| HOSE | NT + êm | +2,39% (2,1) | +2,01% (2,2) | +0,71% (0,1) | +1,56% (2,6) |
| 3 sàn | NT không êm | +1,75% (2,0) | +1,61% (0,8) | +0,29% (0,5) | +1,18% (2,0) |
| 3 sàn | NT + êm | +2,57% (2,5) | +1,96% (2,1) | +0,80% (0,7) | +1,61% (3,1) |

**Mâu thuẫn với kết quả của agent kia.** Ở 2013–17, bộ lọc êm **giúp** NT (hơn thêm khoảng 0,8–0,9%/lệnh). Agent kia lại thấy êm **làm hại** NT ở 2015–2018. Cụ thể từng năm:
- 2015: hai bên gần giống nhau.
- 2017: bên em, có êm lời 4,55%/lệnh, không êm 3,73%. Bên agent kia, có êm 2,55%, không êm 3,14%.
- Phần thua của agent kia dồn chủ yếu vào 2018 và 2016. Đây là 2 năm khóa nên em không mở.

Mỗi năm chỉ có 5–49 lệnh, nên chênh lệch dễ do dữ liệu khác nhau (bộ mã, sàn, cách điều chỉnh giá) hoặc do may.

**Sửa nhận định trước của em:** em từng nói phần "êm" của V6 nhiều khả năng là overfit. Nay em sửa lại thành **chưa kết luận được**. Bằng chứng trái chiều:
- Với V5, êm không thêm gì.
- Với NT, êm giúp ở 2013–17 trong dữ liệu của em, nhưng hại ở 2015–2018 trong dữ liệu của agent kia.

Bản NT không êm thì có lợi thế ngoài giai đoạn thiết kế (2013–17), ở mức vừa (t 1,8–2,0). Lợi thế này yếu dần, gần như mất ở 2023–26.

Code: `test7_khongcham.py`.

## Không chạm theo từng năm (HOSE, bỏ 3 năm khóa)
"Hơn nền" là phần lời hơn so với mua mọi mã HOSE có thanh khoản từ 10 tỷ trong cùng ngày, giữ cùng 15 phiên.

| Năm | Lệnh (êm / không êm) | Lời/lệnh có êm | Hơn nền có êm | Hơn nền không êm | VN-Index | Rổ chia đều HOSE |
|---|---|---|---|---|---|---|
| 2013 | 5 / 21 | +1,7% | +2,3% | +0,5% | +22,0% | +3,8% |
| 2014 | 18 / 50 | −1,1% | −1,2% | −1,0% | +8,1% | +11,2% |
| 2015 | 15 / 37 | +1,8% | +3,0% | +3,1% | +6,1% | −2,2% |
| 2017 | 45 / 112 | +4,6% | +3,6% | +2,3% | +48,0% | +25,9% |
| 2019 | 43 / 71 | −0,2% | −0,1% | −1,3% | +7,7% | +1,7% |
| 2020 | 83 / 165 | +5,2% | −0,2% | +1,5% | +14,9% | +29,6% |
| 2021 | 136 / 341 | +5,6% | +3,8% | +2,2% | +35,7% | +80,8% |
| 2022 | 30 / 106 | +0,3% | +3,0% | −0,6% | −32,8% | −48,3% |
| 2023 | 92 / 196 | 0,0% | −1,2% | +0,1% | +12,2% | +32,6% |
| 2025 | 118 / 227 | +5,4% | +2,2% | +0,9% | +40,9% | +12,9% |
| 2026 | 25 / 67 | −0,8% | +0,8% | +0,5% | −8,7% | −19,6% |

**Đọc kết quả (ĐÃ ĐO)**
- Bản có êm hơn nền ở 8/11 năm. Bản không êm hơn nền ở 7/11 năm.
- So trực tiếp hai bản: có êm tốt hơn không êm ở 7/11 năm (2013, 2017, 2019, 2021, 2022, 2025, 2026), kém hơn ở 2020 và 2023, gần bằng ở 2014 và 2015.
- **Năm 2026:** Không chạm lỗ 0,8% mỗi lệnh, nhưng vẫn hơn nền 0,8%. Rổ chia đều HOSE giảm 19,6%, trong khi VN-Index chỉ giảm 8,7%. Chiến lược lỗ vì phần lớn cổ phiếu cùng giảm, **chưa phải vì mất khả năng chọn mã**.
- **Năm 2025:** VN-Index +40,9% nhưng rổ chia đều chỉ +12,9%. Trong năm này Không chạm vẫn lời tốt (+5,4%/lệnh).
- **Năm 2023 là năm yếu nhất của bản có êm** (−1,2% so với nền), trong khi bản không êm gần ngang nền.
- Có năm rất ít lệnh: 2013 chỉ 5 lệnh, 2026 chỉ 25 lệnh. Mỗi năm riêng lẻ chưa đủ để kết luận.

**Ý KIẾN (chưa kiểm):** khoảng chênh giữa VN-Index và rổ chia đều ở 2025–2026 cho thấy chỉ số được vài mã vốn hóa lớn kéo lên, khớp với nhận xét của anh về nhóm Vin. Em chưa đo đóng góp của riêng nhóm Vin vào VN-Index.

Code: `test7b_theonam.py`, số liệu trong `khongcham_theo_nam.csv`.
