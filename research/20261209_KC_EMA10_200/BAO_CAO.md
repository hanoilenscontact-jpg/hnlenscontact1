# BÁO CÁO — Khoảng cách EMA10–EMA200 lúc vào lệnh (S0+A, Bản 4) (09/12/2026)
Luật: LUAT_CHOT_TRUOC_KC_EMA10_200.md. Code: kc.py. Số: out/bang.csv, out/lenh_*.csv.
**Kết luận theo luật chốt: KHÔNG phân biệt được lãi lệnh (t nhóm xa so với nhóm gần: −1,44 đến +0,33).**
**Ghi nhận ngoài luật: lệnh xa EMA200 nhất có NHIỀU lệnh thua lớn hơn, cùng chiều ở cả 2 chiến lược × 2 giai đoạn — nhưng lãi TB không kém hơn vì vẫn có lệnh thắng lớn bù lại.**

KC = EMA10 / EMA200 − 1. Ví dụ EMA10 = 30.000, EMA200 = 24.000 → KC = +25%. Bỏ 2021.
Ranh giới 5 nhóm (lấy từ 2013–19): S0+A 11,8 / 18,4 / 26,2 / 36,8%; Bản 4 11,6 / 16,8 / 21,8 / 27,8%.

## Lãi TB/lệnh % — nhóm 1 (gần EMA200) → nhóm 5 (xa nhất)
| | Giai đoạn | 1 | 2 | 3 | 4 | 5 | t (5 so với 1) |
|---|---|---|---|---|---|---|---|
| S0+A | 2013–19 | 7,17 | 5,57 | 2,95 | 4,76 | 3,88 | −1,44 |
| | 2020–26 | 0,71 | 2,80 | 4,16 | 1,49 | 1,70 | 0,33 |
| Bản 4 | 2013–19 | 1,21 | 2,88 | 2,42 | 1,30 | 1,60 | 0,26 |
| | 2020–26 | 2,47 | 1,92 | 1,21 | 0,84 | 1,14 | −0,85 |

## % lệnh thua lớn (S0+A ≤ −15%; Bản 4 ≤ −10%) — ngoài luật chốt
| | Giai đoạn | 1 | 2 | 3 | 4 | 5 | Kiểm 5 so với 1 (Fisher) |
|---|---|---|---|---|---|---|---|
| S0+A | 2013–19 | 1,2 | 0,6 | 5,5 | 3,1 | 9,8 | 16/163 vs 2/163, p = 0,001 |
| | 2020–26 | 4,2 | 6,8 | 3,5 | 2,2 | 10,8 | 10/93 vs 7/168, p = 0,06 |
| Bản 4 | 2013–19 | 6,7 | 3,3 | 4,4 | 11,1 | 15,6 | 14/90 vs 6/90, p = 0,10 |
| | 2020–26 | 8,2 | 9,4 | 15,6 | 18,3 | 15,2 | 15/99 vs 19/233, p = 0,07 |
p = xác suất thấy chênh như vậy nếu thật ra không khác (càng nhỏ càng khó do may rủi). Chỉ 1/4 ô dưới 0,05.
% thắng lớn nhóm 5 so với nhóm 1: S0+A 8,0 vs 11,0 và 4,3 vs 4,8; Bản 4 10,0 vs 7,8 và 10,1 vs 10,7 → gần như nhau.

## Đọc kết quả
- Mua khi giá đã kéo xa EMA200 không làm lãi TB thấp đi, nhưng làm tăng số lệnh thua đậm.
- Đây là quan sát SAU khi xem số (không nằm trong luật chốt trước), nên chưa coi là kết quả. Chưa thử ảnh hưởng lên tài khoản.
