# BÁO CÁO T1 — Trong nhóm gần đỉnh 52 tuần, ưu tiên mã RS cao (09/12/2026)
Luật: LUAT_CHOT_TRUOC_RS_xep_hang.md (viết trước khi chạy). Code: rs_xh.py, rs_xh_phu.py. Số: out/.
**Kết luận: TRƯỢT cả 3 mức (0/5 tiêu chí đạt ở mỗi mức). Xếp theo RS kém hơn hẳn xếp theo độ gần đỉnh 52 tuần.**

## Cách làm
- S0+A giữ 20 mã; mỗi tuần mua mã có giá gần đỉnh 52 tuần nhất (ví dụ giá 98.000, đỉnh 100.000 → điểm 0,98).
- Bản mới: trong các mã có giá ≥ 80% đỉnh 52 tuần, mua mã có RS cao nhất trước.
  RS N phiên = lãi N phiên của mã − lãi N phiên của VN-Index. Ví dụ 60 phiên mã +25%, VN-Index +5% → RS = +20 điểm.
- Mọi thứ khác giữ nguyên (lọc A, trendline, MA40, phí, lãi tiền mặt 4%). Tái lập S0+A đúng 23,87%/năm, bỏ 2021 19,74%.

## Kết quả (lãi kép %/năm)
| Bản | 2013–26 | Bỏ 2021 | 2013–19 | 2020–26 | Sụt lớn nhất | Năm thắng S0+A (bỏ 2021) | Trùng mã với S0+A | Hơn placebo |
|---|---|---|---|---|---|---|---|---|
| S0+A | 23,87 | 19,74 | 28,80 | 19,08 | −18,3% | – | – | – |
| RS 30 | 14,64 | 10,05 | 15,03 | 14,26 | −37,0% | 2/13 | 39,6% | 33/50 |
| RS 45 | 13,65 | 9,31 | 12,79 | 14,54 | −35,0% | 2/13 | 38,4% | 19/50 |
| RS 60 | 14,28 | 9,82 | 13,21 | 15,37 | −30,9% | 2/13 | 38,8% | 33/50 |
Placebo = thay RS bằng thứ tự ngẫu nhiên trong nhóm ≥80%, 50 lần: trung vị ~9,4–9,7%/năm (bỏ 2021).

## Từng năm (%)
| Năm | S0+A | RS30 | RS45 | RS60 | VN-Index |
|---|---|---|---|---|---|
| 2013 | 39,2 | 34,7 | 28,9 | 27,1 | 22,0 |
| 2014 | 32,0 | 16,8 | 7,8 | 1,0 | 8,1 |
| 2015 | 9,5 | −1,0 | 7,5 | 6,2 | 6,1 |
| 2016 | 23,2 | 1,9 | 2,0 | 1,9 | 14,8 |
| 2017 | 72,0 | 52,8 | 43,1 | 54,2 | 48,0 |
| 2018 | 13,3 | −3,9 | −4,8 | −4,6 | −9,3 |
| 2019 | 21,6 | 14,3 | 11,8 | 16,6 | 7,7 |
| 2020 | 43,1 | 35,9 | 38,8 | 34,9 | 14,9 |
| 2021 (năm hi hữu) | 91,8 | 94,2 | 87,8 | 90,9 | 35,7 |
| 2022 | −6,5 | −23,6 | −13,6 | −8,7 | −32,8 |
| 2023 | −1,9 | −8,2 | −13,6 | −12,4 | 12,2 |
| 2024 | 23,8 | 17,8 | 23,9 | 18,9 | 12,1 |
| 2025 | 18,8 | 26,3 | 26,3 | 21,1 | 40,9 |
| 2026 | −9,9 | −9,0 | −16,3 | −9,5 | −8,7 |
Bản RS chỉ hơn S0+A ở 2025 (cả 3 mức) và 2026 (RS30, RS60) hoặc 2024 (RS45, sát).

## Kiểm thêm (ngoài luật chốt)
Luật chốt cho bản mới bỏ 2 mã RS thấp nhất mỗi tuần. Để chắc kết quả kém không do đổi luật bán: thử mua theo RS nhưng bỏ mã theo điểm 52 tuần như S0. Kết quả vẫn kém: 12,9–14,5%/năm (bỏ 2021: 9,2–9,9%). → Phần kém đến từ cách CHỌN mã, không phải cách bán.

## Đọc kết quả
- Hai cách chọn khác nhau nhiều (chỉ trùng ~39% mã), trái với dự đoán trước đó của Claude là trùng nhiều.
- Trong nhóm ≥80% đỉnh, chọn ngẫu nhiên được ~9,5%/năm; chọn theo gần đỉnh nhất (S0+A) được 19,7%; chọn theo RS được 9,3–10,1%. Tức là "gần đỉnh nhất" mang phần lớn lợi thế, RS gần như không hơn chọn ngẫu nhiên.
- Phù hợp với các phép thử trước: mã vừa tăng mạnh 1,5–3 tháng (RS cao) hay là mã tăng nóng; mã đi sát đỉnh mới là loại S0+A ăn tiền.
- Không có giai đoạn sạch: S0 được chọn trên chính dữ liệu này.
