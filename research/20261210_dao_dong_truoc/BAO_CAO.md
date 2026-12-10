# BÁO CÁO — Dao động trong 30–90 phiên trước khi mua: thắng vs thua (S0+A, Bản 4) (10/12/2026)
Luật: LUAT_CHOT_TRUOC.md. Code: dd.py. Số: out/thang_thua.csv, out/nhom.csv. Bỏ 2021.
Đặc điểm: SL60/SL90 = số phiên lên/xuống ≥ 5% trong 60/90 phiên trước; DD30/DD60 = dao động ngày (độ lệch chuẩn lãi/lỗ từng ngày, %) trong 30/60 phiên.

**Kết luận:**
1. Giả thuyết "mã đã dao động mạnh nhiều lần → dễ thua lớn": ĐÚNG, rất đều. Tỷ lệ lệnh thua lớn của nhóm dao động mạnh nhất cao gấp từ 3 lần trở lên so với nhóm ít dao động nhất (có ô nhóm ít dao động không có lệnh thua lớn nào), ở cả 2 chiến lược × 2 giai đoạn × 3 đặc điểm (12/12 ô, p ≤ 0,02).
2. Giả thuyết "thắng lớn là mã ít dao động": SAI. Nhóm ít dao động KHÔNG có nhiều lệnh thắng lớn hơn; vài ô còn ít hơn. Mã ít dao động chỉ là ít bị lỗ đậm.
3. Theo tiêu chí chốt trước (t của lãi TB / trung vị thắng-thua, cả kỳ ≥ 3 và mỗi giai đoạn ≥ 2): TRƯỢT — mỗi đặc điểm có 1 giai đoạn yếu. Lý do: nhóm dao động mạnh vừa lỗ đậm nhiều vừa vẫn có thắng lớn, nên lãi TB chênh không lớn.

## 1. % lệnh thua lớn và thắng lớn: nhóm dao động MẠNH NHẤT so với ÍT NHẤT (S0+A: thua ≤ −15%, thắng ≥ +30%; Bản 4: thua ≤ −10%, thắng ≥ +15%)
| | Đặc điểm | Giai đoạn | Thua lớn: mạnh / ít | p | Thắng lớn: mạnh / ít | p |
|---|---|---|---|---|---|---|
| S0+A | SL60 | 2013–19 | 14,2% / 0,8% | <0,001 | 8,2% / 11,6% | 0,38 |
| | | 2020–26 | 9,5% / 2,8% | 0,014 | 8,6% / 2,8% | 0,04 |
| | DD30 | 2013–19 | 11,7% / 1,8% | <0,001 | 7,4% / 10,4% | 0,44 |
| | | 2020–26 | 10,1% / 1,6% | 0,001 | 7,0% / 4,3% | 0,32 |
| | DD60 | 2013–19 | 10,4% / 0,6% | <0,001 | 6,7% / 10,4% | 0,32 |
| | | 2020–26 | 10,4% / 2,8% | 0,007 | 8,0% / 3,9% | 0,13 |
| Bản 4 | SL60 | 2013–19 | 14,8% / 0,0% | <0,001 | 13,6% / 3,3% | 0,02 |
| | | 2020–26 | 20,3% / 6,5% | 0,001 | 11,5% / 4,7% | 0,06 |
| | DD30 | 2013–19 | 12,2% / 2,2% | 0,018 | 12,2% / 5,6% | 0,19 |
| | | 2020–26 | 20,4% / 3,7% | <0,001 | 10,0% / 9,8% | 1,00 |
| | DD60 | 2013–19 | 16,7% / 0,0% | <0,001 | 15,6% / 2,2% | 0,003 |
| | | 2020–26 | 21,7% / 3,8% | <0,001 | 10,1% / 7,7% | 0,57 |
p = xác suất thấy chênh như vậy do may (nhỏ = khó do may). Mỗi nhóm ~20% số lệnh (SL theo số phiên nên nhóm không đều).
Ví dụ ngưỡng: S0+A nhóm ít dao động DD30 ≤ 1,6%/ngày, nhóm mạnh ≥ 3,2%/ngày; SL60 nhóm ít = 0–1 phiên, nhóm mạnh ≥ 9 phiên.

## 2. Lãi TB/lệnh % — 5 nhóm DD30 (1 = ít dao động nhất)
| | Giai đoạn | 1 | 2 | 3 | 4 | 5 | WR nhóm 1 / 5 |
|---|---|---|---|---|---|---|---|
| S0+A | 2013–19 | 7,02 | 4,97 | 8,17 | 2,19 | 1,97 | 54,6% / 38,0% |
| | 2020–26 | 1,78 | 3,50 | 1,94 | 2,30 | 1,87 | 35,9% / 31,8% |
| Bản 4 | 2013–19 | 1,94 | 1,82 | 2,39 | 1,26 | 2,01 | 54,4% / 51,1% |
| | 2020–26 | 3,46 | 2,83 | 1,87 | 0,64 | 0,19 | 64,0% / 46,8% |
Đủ 4 đặc điểm × 5 nhóm × 3 giai đoạn: out/nhom.csv.

## 3. Trung vị thắng lớn / thua lớn (t) — tiêu chí chốt trước
| | | Cả kỳ | 2013–19 | 2020–26 |
|---|---|---|---|---|
| S0+A | DD30 | 2,18 / 3,14 (−3,80) | 2,17 / 3,43 (−4,16) | 2,29 / 2,95 (−1,33) |
| | DD60 | 2,10 / 2,83 (−3,83) | 2,19 / 3,28 (−5,07) | 2,08 / 2,54 (−0,96) |
| | SL60 | 3 / 8 (−3,47) | 3 / 9 (−4,33) | 3 / 4,5 (−0,41) |
| Bản 4 | DD30 | 2,02 / 2,44 (−3,88) | 2,11 / 2,41 (−1,25) | 1,99 / 2,46 (−3,73) |
| | DD60 | 2,08 / 2,37 (−3,41) | 2,14 / 2,43 (−1,60) | 2,03 / 2,32 (−3,08) |
| | SL60 | 2 / 4 (−2,45) | 3 / 4 (−0,50) | 2 / 4 (−2,49) |
SL90 yếu hơn SL60 (xem out/thang_thua.csv).

## Đọc kết quả
- Dao động mạnh trước khi mua = đuôi lỗ dày. Ít dao động = ít lỗ đậm, nhưng không nhiều thắng lớn hơn.
- Khớp lý thuyết biến động riêng / "vé số" (mã dao động mạnh hay bị trả giá quá cao) và phép thử khoảng cách EMA10–EMA200 hôm qua.
- Chưa thử trên tài khoản (lọc hay chia vốn theo dao động).
