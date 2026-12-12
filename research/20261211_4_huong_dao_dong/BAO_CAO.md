# BÁO CÁO — 4 hướng mới cho lệnh dao động mạnh (11/12/2026)
Luật: LUAT_CHOT_TRUOC.md (06:30, viết trước khi chạy). Code: base_s0a.py, base_b4.py, ev.py, s0a_run.py, b4_run.py, h3.py; kiểm thêm: h1_them_*.py, kiem_*.py. Số: out/.
**Kết luận theo luật: KHÔNG hướng nào ĐẠT, ở cả S0+A lẫn Bản 4.**

## Mốc (chạy lại trên cùng dữ liệu hôm nay)
| | Lãi kép bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt lớn nhất |
|---|---|---|---|---|
| S0+A (khung có tỷ trọng) | 19,16 | 28,69 | 8,79 | −18,2 |
| Bản 4 | 8,86 | 10,70 | 6,73 | −25,5 |
- Bản 4 khớp handoff 10/12 (12,76 / 8,86).
- S0+A hôm nay ra 23,33 / 19,16; handoff ghi 23,75 / 19,65 (khung gốc 23,42 / 19,25 so với 23,87 / 19,74). Em đã chạy lại đúng hàm gốc chia_s0a.py → cùng 23,33, nên lệch không do code mới. Phần 2013–19 khớp; lệch nằm ở 2020–26 → dữ liệu/mã trên repo đã đổi sau 10/12 (repo gộp lại thành 1 commit nên không truy được).

## Tổng hợp (bản chính; ✓/✗ theo 5 điều kiện ĐẠT)
| Hướng | Chiến lược | Bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt | Placebo | Độ nhạy | Năm hơn | Kết luận |
|---|---|---|---|---|---|---|---|---|---|
| 1. Mua 2 lần (+5%) | S0+A | 18,87 ✗ | 28,10 ✗ | 8,80 | −16,7 ✓ | 16/50 ✗ | 0/3 ✗ | 6/13 ✗ | TRƯỢT |
| 1. Mua 2 lần (+5%) | Bản 4 | 8,89 | 9,93 ✗ | 7,67 | −21,6 ✓ | 46/50 ✓ | 1/3 ✗ | 7/13 ✓ | TRƯỢT |
| 2. Chặn khi nội bộ bán (30 ngày) | S0+A | 18,52 ✗ | 28,33 ✗ | 7,87 ✗ | −19,9 ✓ | 15/50 ✗ | 1/2, 50% vốn kém ✗ | 7/13 ✓ | TRƯỢT |
| 2. Chặn khi nội bộ bán (30 ngày) | Bản 4 | 8,95 | 10,96 | 6,62 ✗ | −25,1 ✓ | 39/50 ✗ | 1/2, 50% vốn hơn ✓ | 9/13 ✓ | TRƯỢT |
| 3. Dao động giảm/tăng | cả 2 | — | — | — | — | — | — | — | Không phân biệt được → dừng |
| 4. Bán khi VN-Index < MA50 | Bản 4 | 9,05 | 11,67 | 6,02 ✗ | −25,8 ✓ | 37/50 ✗ | 2/2 ✓ | 8/13 ✓ | TRƯỢT |

## Hướng 1 — Mua 2 lần (lệnh dao động mạnh: 50% lúc vào, 50% khi đóng cửa ≥ +5%)
- Bản 4: 457 lệnh dao động mạnh (cả 2021), 249 lệnh mua thêm (~54%). S0+A: 366 lần mua 50%, 205 lần mua thêm.
- Độ nhạy X = 3 / 7 / 10%: S0+A 18,80 / 18,89 / 18,98 (đều < 19,16); Bản 4 8,96 / 8,80 / 8,79 (1/3 > 8,86).
- Áp cho mọi lệnh (tham khảo): S0+A 16,58; Bản 4 6,64 → kém xa.
- Danh sách lệnh Bản 4 (bỏ 2021), tính theo 1 suất: 0,52 → 0,55%/lệnh, vốn bỏ ra TB 0,75 suất; 2013–19 1,66 → 1,06; 2020–26 −0,02 → 0,31.
- **Ngoài luật — sụt ít hơn là do ít vốn hơn:**
| | S0+A bỏ 2021 / sụt | Bản 4 bỏ 2021 / sụt |
|---|---|---|
| Mốc | 19,16 / −18,2 | 8,86 / −25,5 |
| 50% cố định, không mua thêm | 18,73 / −15,8 | 8,41 / −21,4 |
| Mua thêm khi +5% (bản chính) | 18,87 / −16,7 | 8,89 / −21,6 |
| Mua thêm vào phiên ngẫu nhiên (trung vị 50 lần) | 18,95 / — | 8,30 / −21,6 |
→ Giảm sụt đến từ việc bỏ nửa vốn vào lệnh dao động mạnh, không phải từ thời điểm mua thêm. Ở Bản 4, mua thêm khi +5% lấy lại phần lãi mất do nửa vốn (8,89 so với 8,30–8,41), hơn mua ngẫu nhiên 46/50 lần. Nhưng 2013–19 kém mốc (9,93 so với 10,70), và 2/3 mức X kém mốc → không đủ tin. Ở S0+A, mua thêm ngẫu nhiên còn tốt hơn chút (18,95) → thời điểm mua thêm không có tác dụng.

## Hướng 2 — Thông báo bán của nội bộ / cổ đông lớn (30 ngày trước ngày tín hiệu)
- **Bước 1, danh sách lệnh dao động mạnh bỏ 2021 (bài học 22:08):**
| | Có thông báo bán | Không có | t |
|---|---|---|---|
| S0+A | 88 lệnh, +2,90%/lệnh (thua lớn 12,5%) | 205 lệnh, +2,34% (thua lớn 9,3%) | 0,17 |
| Bản 4 | 52 lệnh, +0,65% | 225 lệnh, +0,49% | 0,08 |
→ Nhóm có thông báo bán vẫn lãi ròng dương và không kém nhóm còn lại → chặn khó có lợi. Lại cùng kiểu "đuôi dày hai phía": S0+A có thông báo bán thì nhiều lệnh thua lớn hơn, nhưng lãi TB vẫn cao hơn.
- Tài khoản: xem bảng tổng hợp. Độ nhạy: S0+A 15 ngày 20,05 (hơn), 60 ngày 18,74 (kém), 50% vốn 19,01 (kém); Bản 4 15 ngày 8,68 (kém), 60 ngày 9,94 (hơn), 50% vốn 9,00 (hơn) → lên xuống theo tham số = nhiễu.
- Áp cho mọi lệnh (tham khảo): S0+A 16,24; Bản 4 7,54 → kém xa.

## Hướng 3 — Dao động phía giảm / phía tăng (TS = TB phiên giảm / TB phiên tăng, 60 phiên)
Lệnh dao động mạnh bỏ 2021, lãi TB nhóm 1/3 TS thấp → 1/3 TS cao (t cao − thấp):
| | Cả kỳ | 2013–19 | 2020–26 |
|---|---|---|---|
| S0+A | +1,42 → +3,72 (t 0,63) | +3,81 → +4,48 (0,15) | −0,69 → +2,11 (0,42) |
| Bản 4 | +3,18 → −0,48 (t −1,72) | +6,33 → −2,21 (−2,40) | +1,17 → +0,17 (−0,39) |
→ Hai chiến lược NGƯỢC chiều nhau, không ô nào |t| ≥ 3 → không phân biệt được; theo luật dừng, không chạy tài khoản. Bản 4 có chiều yếu theo giả thuyết của anh (phiên giảm mạnh hơn → kém hơn), S0+A ngược lại. TS gần như không liên quan đến độ dao động (tương quan với DD60: −0,04 / 0,14), nên là thông tin mới, nhưng không tách được lệnh.

## Hướng 4 — Chỉ Bản 4: bán khi VN-Index đóng cửa < MA50 lúc đang giữ
- 160 lệnh dao động mạnh bị bán sớm (cả 2021). Danh sách lệnh bỏ 2021: 0,52 → 0,97%/lệnh (t 1,03); 2013–19 1,66 → 2,29; 2020–26 −0,02 → 0,34. Thua lớn 40/55 lệnh: −17,6 → −8,6; thắng lớn 8/33 lệnh: +31,1 → +4,5.
- Tài khoản: 2020–26 bỏ 2021 kém mốc (6,02 so với 6,73); placebo bán sớm ngẫu nhiên đạt 8,80, chỉ hơn 37/50 lần. MA20 8,88, MA100 9,10.
- Danh sách lệnh nhích lên ở cả 2 giai đoạn nhưng tài khoản 2020–26 lại kém → lại là chuyện danh sách lệnh ≠ tài khoản (tiền thu về sớm vào lệnh mới, có khi đúng lúc thị trường xấu).

## Lãi từng năm (%): mốc và bản chính
| Năm | S0+A mốc | S0+A mua 2 lần | S0+A chặn nội bộ bán | Bản 4 mốc | Bản 4 mua 2 lần | Bản 4 chặn nội bộ bán | Bản 4 bán khi VNI < MA50 |
|---|---|---|---|---|---|---|---|
| 2013 | 39,7 | 37,6 | 37,2 | 2,9 | 3,3 | 1,8 | 0,4 |
| 2014 | 31,1 | 30,1 | 31,3 | 43,9 | 39,3 | 44,1 | 45,5 |
| 2015 | 9,4 | 10,0 | 9,7 | 2,8 | 3,5 | 4,5 | 6,4 |
| 2016 | 23,5 | 24,5 | 23,2 | 7,9 | 8,6 | 9,1 | 7,9 |
| 2017 | 71,8 | 66,3 | 68,0 | 27,7 | 26,4 | 22,7 | 27,7 |
| 2018 | 13,1 | 14,1 | 13,8 | −4,8 | −6,3 | −0,0 | −0,8 |
| 2019 | 21,5 | 21,4 | 22,9 | 1,8 | 1,2 | 0,8 | 1,8 |
| 2020 | 39,1 | 41,4 | 41,3 | 57,6 | 52,1 | 58,1 | 54,4 |
| 2021 | 92,1 | 77,5 | 87,4 | 77,5 | 64,9 | 61,5 | 66,5 |
| 2022 | −7,0 | −6,0 | −8,4 | −7,2 | −1,5 | −6,2 | −10,9 |
| 2023 | −4,3 | −3,9 | −4,1 | −3,4 | −3,1 | −3,2 | −5,4 |
| 2024 | 23,8 | 23,0 | 13,1 | −4,2 | −2,2 | −3,0 | −1,3 |
| 2025 | 19,0 | 16,7 | 19,0 | 12,0 | 11,8 | 6,9 | 12,0 |
| 2026 | −9,9 | −10,3 | −6,3 | −3,1 | −2,6 | −2,0 | −1,8 |

## Kiểm tra
- Hàm tài khoản S0+A gốc (chia_s0a.py) trên dữ liệu hôm nay = 23,33 / 19,16, trùng bản đã sửa (kiem_simw_goc.py). Bản 4 accx = account gốc (12,76 / 8,86).
- Soát tay 3 lệnh mua thêm của Bản 4 (kiem_b4_mua_them.py): mua thêm đúng phiên sau phiên đóng cửa đầu tiên ≥ +5%, ở giá mở cửa.
- Số lệnh dao động mạnh Bản 4 bỏ 2021 trong khung = 277, đúng bằng danh sách lệnh 10–11/12 (cùng định nghĩa).
- Đến nay ~43 phép thử trên cùng dữ liệu 2013–2026.
