# BÁO CÁO — "Tuổi" lần cắt EMA lúc mua và lãi lệnh S0+A (09/12/2026)
Luật: LUAT_CHOT_TRUOC_tuoi_cat.md. Code: tuoi.py. Số: out/bang_nhom.csv, out/lenh_tuoi.csv.
**Kết luận: KHÔNG. Lệnh "vừa cắt" không lãi hơn lệnh "cắt lâu rồi", ở cả EMA20/50 và EMA9/21. Không cặp nào đạt |t| ≥ 3.**

Dữ liệu: 1.625 lệnh S0+A (bỏ 2021 còn 1.455). Tuổi cắt = số phiên EMA ngắn đã nằm trên EMA dài tính đến phiên trước ngày mua.
Lãi TB = lãi trung bình mỗi lệnh (giữ đến khi S0+A bán). Trung vị âm nghĩa là quá nửa lệnh lỗ; lãi TB dương nhờ số ít lệnh lãi lớn.

## EMA20/50 — lãi TB/lệnh % (số lệnh), bỏ 2021
| Nhóm tuổi | Cả kỳ | 2013–19 | 2020–26 |
|---|---|---|---|
| Đang dưới (chưa cắt) | 6,96 (27) | 9,91 (20) | −1,47 (7) |
| Vừa cắt 0–10 phiên | 2,40 (132) | 3,07 (72) | 1,58 (60) |
| 11–30 | 3,26 (283) | 4,12 (160) | 2,14 (123) |
| 31–60 | 3,70 (304) | 5,29 (170) | 1,68 (134) |
| 61–120 | 3,40 (398) | 4,25 (210) | 2,46 (188) |
| Cắt lâu >120 | 4,74 (311) | 5,99 (183) | 2,97 (128) |
t (vừa cắt so với >120): −1,34 cả kỳ; −1,31 / −0,48 hai giai đoạn. Cùng chiều (vừa cắt hơi kém) nhưng chênh nhỏ so với độ dao động → không đạt.

## EMA9/21 — lãi TB/lệnh % (số lệnh), bỏ 2021
| Nhóm tuổi | Cả kỳ | 2013–19 | 2020–26 |
|---|---|---|---|
| Đang dưới | −0,69 (43) | −0,33 (29) | −1,44 (14) |
| Vừa cắt 0–10 phiên | 3,88 (309) | 7,22 (164) | 0,11 (145) |
| 11–30 | 4,17 (503) | 4,90 (273) | 3,30 (230) |
| 31–60 | 3,75 (360) | 4,57 (212) | 2,57 (148) |
| 61–120 | 3,42 (214) | 3,45 (121) | 3,37 (93) |
| Cắt lâu >120 | 1,33 (26) | 4,22 (16) | −3,29 (10) |
"Vừa cắt" ĐỔI CHIỀU: tốt nhất ở 2013–19 (7,22%) nhưng kém nhất ở 2020–26 (0,11%, chỉ 27,6% lệnh có lãi). t lớn nhất 1,72. Nhóm >120 và "đang dưới" ít lệnh, không kết luận.

% lệnh có lãi từng nhóm: xem out/bang_nhom.csv.
