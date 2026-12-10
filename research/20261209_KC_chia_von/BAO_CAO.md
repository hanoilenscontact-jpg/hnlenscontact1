# BÁO CÁO — Chia vốn theo khoảng cách EMA10–EMA200 (09/12/2026)
Luật: LUAT_CHOT_TRUOC_KC_chia_von.md. Code: chia_s0a.py, chia_b4.py. Số: out/.
Cách chia: lệnh XA EMA200 (nhóm 5) = 50% cỡ thường; lệnh GẦN (nhóm 1) = 130%; còn lại 100%. Mỗi nhóm chiếm ~20% số lệnh.
**Kết luận: Bản 4 ĐẠT nhưng sát nút ở mọi tiêu chí. S0+A TRƯỢT (2020–26 kém hơn).**

## Kết quả (lãi kép %/năm)
| Bản | Cả kỳ | Bỏ 2021 | 2013–19 | 2020–26 | Sụt | Thắng bản gốc (bỏ 2021) | Hơn placebo |
|---|---|---|---|---|---|---|---|
| Bản 4 | 12,76 | 8,86 | 10,70 | 14,89 | −25,5 | – | – |
| Bản 4 chia vốn | 12,88 | 9,48 | 10,92 | 14,91 | −26,5 | 6/13 | 45/50 |
| S0+A (*) | 23,75 | 19,65 | 28,69 | 18,95 | −18,2 | – | – |
| S0+A chia vốn | 22,98 | 20,05 | 29,14 | 17,06 | −19,5 | 5/13 | 45/50 |
(*) S0+A chạy lại trong khung có tỷ trọng ra 23,75 (gốc 23,87) do cách giới hạn tổng tỷ trọng; so sánh dùng cùng khung.
Placebo: gán ngẫu nhiên 50%/130% cho đúng ~20%/~21% số lệnh (không theo KC), 50 lần. Trung vị: Bản 4 8,73; S0+A 18,76 (bỏ 2021).

## Bản 4 — vì sao gọi là sát nút
- Bỏ 2021 +0,62 điểm/năm; 2013–19 +0,22; 2020–26 chỉ +0,02.
- Placebo đúng 45/50 (ngưỡng 45); 4 lần ngẫu nhiên cao hơn (9,57–10,44), 1 lần bằng.
- Chỉ thắng 6/13 năm; sụt tệ hơn 1 điểm.

## S0+A
Bỏ 2021 tốt hơn (+0,4), 2013–19 tốt hơn (+0,45), nhưng 2020–26 kém hơn 1,9 điểm → trượt tiêu chí 2.
Năm 2021 mất nhiều nhất (67,9% so với 91,1%): năm tăng nóng, chính mã xa EMA200 kéo lãi.

## Từng năm (%)
| Năm | Bản 4 | Bản 4 chia vốn | S0+A | S0+A chia vốn |
|---|---|---|---|---|
| 2013 | 2,9 | 2,7 | 39,7 | 39,5 |
| 2014 | 43,9 | 41,7 | 31,1 | 39,3 |
| 2015 | 2,8 | 4,2 | 9,4 | 10,1 |
| 2016 | 7,9 | 5,6 | 23,5 | 22,2 |
| 2017 | 27,7 | 29,2 | 71,8 | 69,1 |
| 2018 | −4,8 | −0,5 | 13,1 | 11,8 |
| 2019 | 1,8 | 0,2 | 21,5 | 20,9 |
| 2020 | 57,6 | 60,4 | 41,8 | 46,2 |
| 2021 | 77,5 | 67,5 | 91,1 | 67,9 |
| 2022 | −7,2 | −0,8 | −6,5 | −3,6 |
| 2023 | −3,4 | −5,0 | −1,5 | 0,6 |
| 2024 | −4,2 | −8,4 | 23,8 | 20,6 |
| 2025 | 12,0 | 18,1 | 19,0 | 17,1 |
| 2026 | −3,1 | −4,7 | −9,9 | −11,8 |
Không có giai đoạn sạch: ranh giới nhóm lấy từ 2013–19 của chính dữ liệu này; chạy giấy mới là phép thử thật.
