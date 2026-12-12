# BÁO CÁO — Trendline 3 điểm + xem xét hằng ngày mã không có đường (S0+A), 12/12/2026
Luật: LUAT_CHOT_TRUOC.md (12:50). Code: tl3_lib.py, chay.py, placebo_ban1.py. Số: out/tong.csv, out/nam.csv, out/placebo_ban1.csv.
Hình đường cũ / đường mới: 20261212_S0A_cho_tang_manh/out/trendline_3_diem.png.
Kiểm vòng mô phỏng mới theo ngày: khi tắt luật mới cho đúng mốc của hàm cũ trên cả 2 khung (19,09 và 19,16).

**Kết luận theo luật: không bản nào ĐẠT đủ 5 điều kiện.**
- **Bản 1** (đường 3 điểm tuần; không có thì dùng đường 3 điểm nến ngày): đạt 4/5, chỉ trượt (b) sụt lớn nhất kém mốc 2,3 điểm (ngưỡng cho phép 2). Gần đạt nhất từ trước đến nay. Nhưng trên khung cũ lại kém mốc rất xa → chưa bền.
- **Bản 2** (không có đường 3 điểm thì không bán theo trendline): đạt (a), (d), (e) nhưng sụt kém mốc 3,2 điểm.
- **Bản 3** (ý anh: không có đường thì xét top 20 hằng ngày, rớt thì thay): kém mốc.

## Khung CHÍNH (đã sửa thanh khoản)
| | Bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt | Vốn dùng | Năm hơn mốc | Placebo / thay |
|---|---|---|---|---|---|---|---|
| Mốc S0+A (trendline 2 điểm) | 19,09 | 29,66 | 7,68 | −21,4 | 59,5% | — | — |
| Bản 2 (ngưỡng 3%) | 20,19 ✓ | 31,41 ✓ | 8,15 ✓ | −24,6 ✗ | 67,2% | 7/13 ✓ | ngưỡng 2%: 20,27, 5%: 20,03 đều hơn ✓ |
| Bản 1 (ngưỡng 3%) | **20,72** ✓ | 31,91 ✓ | 8,69 ✓ | −23,7 ✗ | 64,7% | 9/13 ✓ | placebo 46/50 ✓ (trung vị 18,96) |
| Bản 3 (ngưỡng 3%, top 20) | 18,90 ✗ | 30,94 | 6,07 ✗ | −22,6 | 68,1% | 6/13 | 1.228 lần bán, 1.163 lần thay |
Độ nhạy:
- Bản 2: ngưỡng 2% 20,27 / 5% 20,03 (sụt −25,7 / −22,7).
- Bản 1: ngưỡng 2% 19,91 / 5% 20,65 (sụt −29,1 / −22,3) → 2/2 hơn mốc ✓.
- Bản 3: ngưỡng 2% 18,25 / 5% 19,89; top 30 19,15 / top 40 20,24 — nhưng 2020–26 đều kém mốc (4,1–6,9 so với 7,68).

## Khung cũ (tham khảo, so với các phép thử trước; mốc 19,16 / 28,69 / 8,79 / −18,2)
| | Bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt |
|---|---|---|---|---|
| Bản 2 (3%) | 19,31 | 28,60 | 9,18 | −27,3 |
| Bản 1 (3%) | 16,21 | 25,70 | 5,90 | −25,9 |
| Bản 3 (3%, top 20) | 13,58 | 27,20 | −0,68 | −30,1 |
→ Cùng một luật, đổi khung (chỉ khác bộ lọc thanh khoản) mà Bản 1 từ +1,6 thành −2,9 điểm/năm → kết quả rất nhạy với danh sách mã, chưa thể coi là bền.

## Lãi từng năm, khung chính (%)
| Năm | Mốc | Bản 2 | Bản 1 | Bản 3 |
|---|---|---|---|---|
| 2013 | 61,5 | 73,0 | 66,5 | 69,7 |
| 2014 | 28,2 | 28,9 | 31,7 | 42,3 |
| 2015 | 9,7 | 8,5 | 9,0 | 0,2 |
| 2016 | 24,1 | 23,7 | 16,2 | 17,1 |
| 2017 | 70,0 | 78,5 | 91,4 | 85,9 |
| 2018 | 10,5 | 9,9 | 11,3 | 7,2 |
| 2019 | 16,2 | 15,0 | 17,3 | 16,7 |
| 2020 | 45,6 | 48,9 | 42,2 | 35,2 |
| 2021 | 136,8 | 153,1 | 114,0 | 144,4 |
| 2022 | −12,5 | −12,7 | −16,4 | −8,1 |
| 2023 | −4,9 | −3,4 | −2,5 | −3,5 |
| 2024 | 17,8 | 17,9 | 22,6 | 14,3 |
| 2025 | 21,8 | 20,4 | 26,3 | 19,8 |
| 2026 | −11,0 | −11,0 | −8,9 | −13,8 |

## Nhận xét
- Đường 3 điểm ít gãy hơn đường 2 điểm (mã vừa tăng nóng thường chưa có đường hợp lệ) → giữ mã lâu hơn, vốn dùng tăng 59,5% → 65–68%. Một phần lãi thêm và sụt sâu thêm đến từ việc bỏ nhiều vốn hơn vào thị trường.
- Bản 1 hơn bán ngẫu nhiên cùng tần suất 46/50 lần → tín hiệu thủng đường 3 điểm nến ngày có thông tin hơn ngẫu nhiên (trên khung chính).
- Bản 3 bán–thay 1.228 lần (≈ 88 lần/năm): mã bị bán khi tạm tụt khỏi top 20 thường hồi lại, còn phí và mua đuổi mã mới làm hao lãi, nhất là 2020–26.
- Ba bản cùng lúc trên cùng dữ liệu (~50 phép thử đến nay) → một bản đạt sát nút cũng có thể do may.

## Bổ sung 13:50 — Bản 1 + xem xét hằng ngày (LUAT_CHOT_TRUOC_K.md, k.py, out/tong_K.csv, out/nam_K.csv)
| Khung chính | Bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt | Năm hơn mốc | Lần bán / thay |
|---|---|---|---|---|---|---|
| Mốc S0+A | 19,09 | 29,66 | 7,68 | −21,4 | — | — |
| Bản 1 (thủng đường ngày → bán, lấp suất tuần sau) | 20,72 | 31,91 | 8,69 | −23,7 | 9/13 | 616 / — |
| K1: thủng đường ngày HOẶC rớt top 20 → bán, thay ngay | 18,44 ✗ | 30,12 | 5,96 ✗ | −23,2 | 6/13 | 1.411 / 1.349 |
| K2: thủng đường ngày → bán, thay ngay | 19,17 | 29,76 | 7,76 | −25,3 ✗ | 5/13 ✗ | 595 / 557 |
Độ nhạy K1: ngưỡng 2% 19,67; 5% 19,74; top 30 16,54 — 2020–26 đều kém mốc. Khung cũ: K1 12,32, K2 16,04 (mốc 19,16).
**Kết luận: TRƯỢT cả hai.** K1 kém mốc; K2 chỉ ngang mốc (+0,08) nhưng sụt kém 3,9 điểm và chỉ hơn mốc 5/13 năm. Theo luật phải chạy placebo cho K2 vì (a) đạt sát nút; em không chạy vì K2 đã trượt (b) và (e), placebo không đổi được kết luận.
Điều đáng chú ý: thay NGAY lại kém hơn chờ lập danh mục tuần sau (K2 19,17 so với Bản 1 20,72) → cái lợi "đưa tiền sang mã mới" của Bản 1 không bền; khả năng cao một phần là may theo thời điểm.
