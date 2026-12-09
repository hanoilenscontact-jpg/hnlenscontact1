# BÁO CÁO: S0+A chỉ mua khi giá đóng cửa trên EMA5 / EMA10 — TRƯỢT (08/12/2026)
Luật chốt trước: LUAT_CHOT_TRUOC_vuot_EMA.md. Mã: vuot_ema.py (cùng khung cho_ema.py, `DATA=<data gộp> LIMHIST=1`).

## Kết luận
Gần như KHÔNG khác S0+A, hơi kém một chút. Cả 4 biến thể trượt tiêu chí 1 (lãi kép 13–26 và 2013–19 thấp hơn) và tiêu chí 2 (chỉ hơn 5–6/14 năm). Giữ nguyên cách mua S0+A.

## Kết quả (lãi kép %/năm)
| Cách mua | 2013–26 | Sụt | 2013–19 | 2020–26 | 2023–26 | Mua ngay phiên đầu | Lệnh bỏ lỡ | Năm hơn S0+A |
|---|---|---|---|---|---|---|---|---|
| S0+A | 23,87 | −18,3 | 28,80 | 19,08 | 6,98 | 97,7% | 0% | – |
| Trên EMA5, chờ đến khi vượt | 23,77 | −18,3 | 28,14 | 19,50 | 7,27 | 88,7% | 1,7% | 5/14 |
| Trên EMA10, chờ đến khi vượt | 23,60 | −18,1 | 28,06 | 19,25 | 7,28 | 91,9% | 1,4% | 5/14 |
| Trên EMA5, chờ tối đa 5 phiên | 23,77 | −18,3 | 28,10 | 19,54 | 7,32 | 88,5% | 1,5% | 6/14 |
| Trên EMA10, chờ tối đa 5 phiên | 23,72 | −18,1 | 28,21 | 19,34 | 7,42 | 91,6% | 1,1% | 6/14 |
(S0+A "mua ngay" 97,7%: số còn lại là lệnh vướng giá trần phải mua phiên sau.)

## Từng năm (%)
| Năm | S0+A | V5 chờ | V10 chờ | V5 ≤5p | V10 ≤5p |
|---|---|---|---|---|---|
| 2013 | 39,2 | 40,1 | 38,4 | 39,5 | 39,2 |
| 2014 | 32,0 | 31,4 | 30,8 | 31,4 | 31,1 |
| 2015 | 9,5 | 7,6 | 8,3 | 7,6 | 8,3 |
| 2016 | 23,2 | 23,0 | 23,2 | 23,2 | 23,2 |
| 2017 | 72,0 | 72,0 | 71,9 | 72,0 | 72,5 |
| 2018 | 13,3 | 12,9 | 13,0 | 12,9 | 13,0 |
| 2019 | 21,6 | 19,6 | 20,0 | 19,6 | 19,7 |
| 2020 | 43,1 | 42,8 | 43,1 | 42,9 | 43,1 |
| 2021 | 91,8 | 95,3 | 92,4 | 95,3 | 92,4 |
| 2022 | −6,5 | −6,8 | −6,9 | −6,8 | −6,9 |
| 2023 | −1,9 | −0,6 | −0,4 | −0,6 | −0,1 |
| 2024 | 23,8 | 24,1 | 23,9 | 24,3 | 24,2 |
| 2025 | 18,8 | 18,4 | 18,7 | 18,4 | 18,7 |
| 2026 | −9,9 | −10,0 | −10,3 | −9,9 | −10,3 |

## Vì sao gần như không đổi
Mã S0+A chọn là mã sát đỉnh 52 tuần, nên ~90% lúc mua đã nằm sẵn trên EMA5/EMA10 → điều kiện này gần như không lọc gì.
Chỉ ~10% lệnh bị hoãn, trung bình 0,2 phiên. 2023 nhích lên ~1,3–1,8 điểm, 2015 và 2019 tụt ~1–2 điểm; cộng lại hòa hoặc hơi thua.
Sụt tối đa không đổi → điều kiện này cũng không giúp giảm rủi ro.
