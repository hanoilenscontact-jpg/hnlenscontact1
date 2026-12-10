# BÁO CÁO — EMA5 > EMA20 và RS30 > 0: lệnh thỏa có lãi tốt hơn không (S0+A, Bản 4) (09/12/2026)
Luật: LUAT_CHOT_TRUOC_EMA5_RS30.md. Code: p1_s0a.py, p_b4.py. Số: out/.
**Kết luận: KHÔNG. ~88–89% lệnh của cả hai chiến lược đã thỏa sẵn điều kiện; nhóm thỏa và không thỏa lãi gần như nhau, chiều chênh đổi giữa 2 giai đoạn.**

ĐK = EMA5 nằm trên EMA20 VÀ lãi 30 phiên của mã > lãi 30 phiên VN-Index, đo tại ngày tín hiệu. Bỏ 2021.

## Phần 1 — từng lệnh: lãi TB/lệnh % (số lệnh) | % lệnh có lãi
| | Giai đoạn | Thỏa ĐK | Không thỏa | t |
|---|---|---|---|---|
| S0+A (88,9% thỏa) | Cả kỳ | 3,63 (1.296) / 43,6% | 4,24 (159) / 40,9% | −0,43 |
| | 2013–19 | 4,60 (719) / 48,1% | 6,86 (96) / 49,0% | −1,14 |
| | 2020–26 | 2,43 (577) / 38,0% | 0,24 (63) / 28,6% | 1,22 |
| Bản 4 (87,7% thỏa) | Cả kỳ | 1,82 (1.088) / 53,7% | 1,42 (147) / 49,7% | 0,44 |
| | 2013–19 | 2,06 (392) / 55,1% | 0,68 (58) / 44,8% | 1,02 |
| | 2020–26 | 1,68 (696) / 52,9% | 1,90 (89) / 52,8% | −0,18 |
Không cặp nào có t ≥ 3; chiều chênh đổi giữa 2013–19 và 2020–26 ở cả hai chiến lược.

## Phần 2 — dùng làm bộ lọc mua (tài khoản)
| Bản | Lãi kép/năm | Bỏ 2021 | 2013–19 | 2020–26 | Sụt | Thắng bản gốc (bỏ 2021) |
|---|---|---|---|---|---|---|
| S0+A | 23,87 | 19,74 | 28,80 | 19,08 | −18,3 | – |
| S0+A + ĐK | 23,91 | 19,37 | 28,42 | 19,52 | −18,9 | 7/13 |
| Bản 4 | 12,76 | 8,86 | 10,70 | 14,89 | −25,5 | – |
| Bản 4 + ĐK | 12,31 | 8,84 | 10,50 | 14,20 | −23,6 | 8/13 |
Chênh trong khoảng ±0,5 điểm/năm; không hơn ở cả 2 giai đoạn → không chạy placebo (theo luật). Từng năm: out/p2_*_nam.csv.

## Đọc kết quả
Mã S0+A (gần đỉnh 52 tuần) và Bản 4 (≥88% đỉnh, MA5 > MA20, điểm đà tăng) gần như luôn đã có EMA5 > EMA20 và mạnh hơn VN-Index 30 phiên, nên điều kiện này chỉ loại ~11–12% lệnh và không thêm thông tin.
