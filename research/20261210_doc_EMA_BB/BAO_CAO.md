# BÁO CÁO — Độ dốc EMA và Bollinger Bands: lệnh thắng vs thua (S0+A, Bản 4) (10/12/2026)
Luật: LUAT_CHOT_TRUOC.md. Code: dac_diem.py. Số: out/thang_thua.csv, out/nhom.csv.
**Kết luận: KHÔNG đặc điểm nào phân biệt được (cần |t| ≥ 3 và cùng chiều 2 giai đoạn). t lớn nhất 2,86.**
Lệnh: S0+A 1.455, Bản 4 1.235 (bỏ 2021). Đo tại ngày tín hiệu.

## Định nghĩa
- Dốc 20/50 = % tăng của EMA20 trong 5 phiên − % tăng của EMA50 trong 5 phiên. Ví dụ EMA20 +2%, EMA50 +0,5% → +1,5.
- BB 20 phiên ±2 độ lệch chuẩn. %B = vị trí giá trong dải (0 = dải dưới, 1 = dải trên, >1 = vượt dải trên). BBW = độ rộng dải / đường giữa. Thắt dải = BBW hôm nay xếp hạng trong 120 phiên trước (0 = hẹp nhất).

## 1. Độ dốc EMA — 5 nhóm (1 = thoải nhất, 5 = dốc nhất): lãi TB/lệnh %
| | Giai đoạn | 1 | 2 | 3 | 4 | 5 | t (5 so với 1) |
|---|---|---|---|---|---|---|---|
| S0+A dốc 20/50 | 2013–19 | 3,97 | 1,70 | 5,84 | 8,05 | 4,77 | 0,35 |
| | 2020–26 | 1,26 | 1,86 | 2,44 | 1,49 | 4,09 | 1,02 |
| S0+A dốc 10/20 | 2013–19 | 4,64 | 3,02 | 4,07 | 5,94 | 6,66 | 0,84 |
| | 2020–26 | −1,44 | 2,17 | 1,69 | 4,99 | 3,28 | 2,09 |
| Bản 4 dốc 20/50 | 2013–19 | 2,11 | 0,92 | 0,98 | 1,88 | 3,53 | 0,89 |
| | 2020–26 | 0,58 | 0,49 | 1,48 | 3,29 | 2,23 | 1,22 |
| Bản 4 dốc 10/20 | 2013–19 | 1,71 | 1,71 | 1,93 | 1,17 | 2,91 | 0,81 |
| | 2020–26 | 0,23 | 2,79 | 0,99 | 1,82 | 2,07 | 1,30 |
- Nhóm dốc nhất lãi hơn nhóm thoải nhất ở cả 8 ô (cùng chiều), nhưng t chỉ 0,35–2,09 → chưa đủ chắc; các nhóm giữa lên xuống không đều.
- Thắng lớn vs thua lớn (S0+A): lệnh THUA lớn lại có độ dốc cao hơn chút (trung vị dốc 20/50: thắng 1,10, thua 1,42; t −1,4). Bản 4: thắng dốc hơn chút (0,91 so với 0,69; t 1,6). → Dốc cao = dao động mạnh cả hai chiều.

## 2. Bollinger Bands — thắng lớn vs thua lớn (trung vị), t
| | Đặc điểm | Thắng lớn | Thua lớn | t cả kỳ | t 2013–19 / 2020–26 |
|---|---|---|---|---|---|
| S0+A | %B | 1,02 | 1,09 | −1,79 | −1,93 / 0,10 |
| | BBW (%) | 17,4 | 27,1 | −2,85 | −2,86 / −0,70 |
| | Thắt dải | 0,76 | 0,88 | −2,19 | −1,00 / −1,68 |
| | Vượt dải trên (% lệnh) | 56,6 | 61,2 | −0,60 | −0,89 / 0,43 |
| Bản 4 | %B | 1,01 | 0,98 | 1,36 | 0,50 / 1,43 |
| | BBW (%) | 17,8 | 17,3 | −0,28 | −0,60 / 0,04 |
| | Thắt dải | 0,76 | 0,73 | 0,36 | 0,34 / 0,14 |
| | Vượt dải trên (% lệnh) | 53,1 | 43,9 | 1,48 | 0,48 / 1,61 |
(Thắng lớn / thua lớn: S0+A ≥ +30% / ≤ −15%; Bản 4 ≥ +15% / ≤ −10%. Vượt dải trên: cột là % lệnh, so trung bình.)

- S0+A: lệnh thua lớn có dải BB rộng hơn (dao động mạnh hơn) — cùng chiều 2 giai đoạn, nhưng 2020–26 yếu (t −0,7). Gần ngưỡng nhất (t −2,86) nhưng không đạt.
- Vượt dải trên: lãi TB nhóm "có" cao hơn "không" ở cả 2 chiến lược × 2 giai đoạn (S0+A 5,88 so với 4,24 và 3,18 so với 1,35; Bản 4 2,08 so với 1,75 và 2,19 so với 1,30), t 0,34–1,16 → không đủ chắc. WR gần như bằng nhau.
- Thắt dải (squeeze) trước khi mua: không khác.

## Đọc kết quả
- Chiều chung (yếu, chưa đạt): mã đang chạy mạnh (dốc hơn, vượt dải trên) lãi TB nhỉnh hơn; mã dao động quá mạnh (dải BB rộng) hay dính lệnh thua lớn ở S0+A. Khớp với phép thử khoảng cách EMA10–EMA200 hôm qua: dao động mạnh → cả lãi lớn lẫn lỗ lớn.
- Không đặc điểm nào đủ mạnh để tách thắng/thua.

## Bổ sung 10/12 21:10 (NGOÀI luật chốt — anh hỏi BB rộng có phải là dao động lớn): kiem_vol.py
Tương quan của BBW: với dao động ngày 20 phiên (độ lệch chuẩn lãi từng ngày) 0,69 (S0+A) / 0,63 (Bản 4); với lãi 20 phiên 0,92 / 0,84.
→ BB rộng chủ yếu là mã VỪA TĂNG MẠNH 20 phiên (giá đi xa nên dải giãn), một phần là dao động ngày lớn.
Trung vị thắng lớn / thua lớn (t):
| | Đặc điểm | Cả kỳ | 2013–19 | 2020–26 |
|---|---|---|---|---|
| S0+A | Dao động ngày 20 phiên (%) | 2,20 / 3,41 (−3,56) | 2,17 / 3,53 (−3,78) | 2,27 / 3,18 (−1,48) |
| | Lãi 20 phiên (%) | 14,7 / 23,6 (−2,98) | 14,5 / 28,6 (−3,40) | 15,5 / 22,6 (−0,37) |
| | Phiên tăng mạnh nhất 20 phiên (%) | 6,62 / 6,92 (−2,33) | 6,05 / 6,92 (−3,29) | 6,88 / 6,92 (−1,01) |
| Bản 4 | Dao động ngày 20 phiên (%) | 2,06 / 2,52 (−4,38) | 2,09 / 2,45 (−1,23) | 2,02 / 2,54 (−4,31) |
| | Lãi 20 phiên (%) | 13,6 / 13,2 (0,06) | 13,2 / 13,2 (−1,23) | 14,2 / 13,6 (0,93) |
| | Phiên tăng mạnh nhất 20 phiên (%) | 5,56 / 6,70 (−2,26) | 5,16 / 5,94 (−1,82) | 6,13 / 6,78 (−1,53) |
Dao động ngày: lệnh thua lớn dao động mạnh hơn lệnh thắng lớn ở cả 2 chiến lược × 2 giai đoạn; |t| ≥ 3 ở cả kỳ của cả hai, nhưng mỗi chiến lược có 1 giai đoạn yếu (S0+A 2020–26, Bản 4 2013–19).
Đây là phát hiện sau khi xem số, chưa chốt luật trước, chưa thử trên tài khoản.
