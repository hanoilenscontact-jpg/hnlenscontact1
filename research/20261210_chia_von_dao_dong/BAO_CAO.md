# BÁO CÁO — Chiến lược mới: giảm vốn cho lệnh dao động mạnh (S0+A, Bản 4) + kiểm overfit (10/12/2026)
Luật: LUAT_CHOT_TRUOC.md (chốt trước khi chạy). Code: s0a.py, b4.py, b4_pl_rui_ro.py. Số: out/.
Luật: lệnh có dao động 60 phiên thuộc 20% cao nhất thị trường CÙNG NGÀY → chỉ đặt 50% vốn; còn lại 100%. Không loại lệnh nào.

**Kết luận: TRƯỢT ở cả hai chiến lược. Lãi KHÔNG tăng — giảm nhẹ. Cả 27/27 bộ tham số đều lãi thấp hơn mốc. Phần giảm rủi ro (sụt nhẹ hơn chút) cũng không hơn việc giảm vốn ngẫu nhiên cho đúng số lệnh đó.**
→ Phát hiện "dao động mạnh → nhiều lệnh thua lớn" là đúng khi mô tả, nhưng KHÔNG biến thành lợi nhuận: các lệnh này cũng mang lại thắng lớn, giảm vốn thì mất cả hai phía.

## Kết quả (lãi kép %/năm)
| | Cả kỳ | Bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt | Sharpe (bỏ 2021) | % lệnh bị giảm vốn | Hơn placebo |
|---|---|---|---|---|---|---|---|---|
| S0+A (mốc) | 23,75 | 19,65 | 28,69 | 9,77 | −18,2 | 1,49 | – | – |
| S0+A chia vốn | 22,01 | 18,53 | 27,64 | 8,59 | −17,2 | 1,49 | 15,1% | 30/50 |
| Bản 4 (mốc) | 12,76 | 8,86 | 10,70 | 6,73 | −25,5 | 0,74 | – | – |
| Bản 4 chia vốn | 12,58 | 8,69 | 10,47 | 6,63 | −23,8 | 0,77 | 10,2% | 37/50 |
Sharpe = lãi trung bình / độ dao động của lãi (năm hóa); cao hơn = lãi đều hơn trên mỗi đơn vị rủi ro.
Placebo = giảm 50% vốn cho đúng 15,1% / 10,2% số lệnh nhưng chọn ngẫu nhiên, 50 lần. Trung vị: S0+A 18,28; Bản 4 8,45 (bỏ 2021).

## Đối chiếu tiêu chí
| | S0+A | Bản 4 |
|---|---|---|
| (a) Lãi bỏ 2021 > mốc, hơn cả 2 giai đoạn | trượt (18,53 < 19,65; cả 2 giai đoạn kém) | trượt (8,69 < 8,86; cả 2 giai đoạn kém) |
| (b) Sụt không tệ hơn | đạt (−17,2 so với −18,2) | đạt (−23,8 so với −25,5) |
| (c) Placebo ≥ 45/50 | trượt (30/50) | trượt (37/50) |
| (d) Độ nhạy ≥ 20/27 bộ hơn mốc | trượt (0/27) | trượt (0/27) |
Số năm hơn mốc (bỏ 2021): S0+A 5/13, Bản 4 5/13 (hơn chủ yếu ở năm xấu 2023, 2026 — Bản 4 thêm 2022; kém ở các năm tăng mạnh).

## Kiểm overfit — đọc thế nào
1. Độ nhạy (27 bộ: chọn 10/20/30% × vốn 30/50/70% × cửa sổ 30/60/90 phiên): KHÔNG bộ nào lãi hơn mốc ở cả hai chiến lược. Nếu em chỉ báo bộ đẹp nhất thì đó mới là overfit — ví dụ Bản 4 bộ "30 phiên, 20%, vốn 30%" có sụt chỉ −16,4% và Sharpe 0,82, nhưng đó là 1/27 bộ, lãi vẫn không hơn.
2. Placebo: giảm vốn ngẫu nhiên cho cùng số lệnh cho kết quả gần như nhau → phần sụt nhẹ đi chủ yếu do bỏ ít vốn vào thị trường hơn, không phải do chọn đúng lệnh xấu.
   Kiểm thêm (Bản 4): sụt tốt hơn ngẫu nhiên 33/50, Sharpe cao hơn ngẫu nhiên 42/50 (chưa tới 45).
3. Xu hướng trong lưới: giảm vốn càng mạnh (30%) và áp cho càng nhiều lệnh (30%) thì lãi càng thấp, sụt càng nhẹ — đúng kiểu "bớt vốn = bớt lãi, bớt rủi ro", không có điểm ngọt.
4. Số lần thử: đây là phép thử thứ ~32 của dự án trên cùng dữ liệu 2013–2026; không còn dữ liệu chưa xem.

## Từng năm (%)
| Năm | S0+A | S0+A chia vốn | Bản 4 | Bản 4 chia vốn |
|---|---|---|---|---|
| 2013 | 39,7 | 35,3 | 2,9 | 2,9 |
| 2014 | 31,1 | 30,6 | 43,9 | 41,7 |
| 2015 | 9,4 | 10,6 | 2,8 | 4,2 |
| 2016 | 23,5 | 25,9 | 7,9 | 7,3 |
| 2017 | 71,8 | 63,9 | 27,7 | 26,7 |
| 2018 | 13,1 | 12,2 | −4,8 | −5,0 |
| 2019 | 21,5 | 21,8 | 1,8 | 2,1 |
| 2020 | 41,8 | 39,1 | 57,6 | 53,8 |
| 2021 | 91,1 | 77,1 | 77,5 | 77,0 |
| 2022 | −6,5 | −6,7 | −7,2 | −5,5 |
| 2023 | −1,5 | −1,0 | −3,4 | −2,3 |
| 2024 | 23,8 | 18,9 | −4,2 | −4,8 |
| 2025 | 19,0 | 17,1 | 12,0 | 9,9 |
| 2026 | −9,9 | −9,2 | −3,1 | −1,7 |
Mốc S0+A chạy trong khung có tỷ trọng ra 23,75 (gốc 23,87), như phép thử 09/12.
