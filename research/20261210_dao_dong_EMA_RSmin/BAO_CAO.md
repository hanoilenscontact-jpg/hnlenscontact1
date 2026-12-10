# BÁO CÁO — Trong nhóm dao động mạnh: EMA và "phiên yếu nhất so với VN-Index", thắng vs thua (10/12/2026)
Luật: LUAT_CHOT_TRUOC.md. Code: ft.py. Số: out/bang.csv. Bỏ 2021. Mẫu: S0+A 293 lệnh (111 thắng / 182 thua), Bản 4 277 (128 / 149).
**Kết luận: KHÔNG phân biệt được. Không đặc điểm nào đạt |t| ≥ 3 cả kỳ (lớn nhất 1,82); vài đặc điểm có chênh ở một giai đoạn rồi mất hoặc đổi chiều ở giai đoạn kia.**

## Trung vị thắng / thua, cả kỳ (t)
| Đặc điểm | S0+A thắng / thua | Bản 4 thắng / thua |
|---|---|---|
| Dốc EMA20 so với EMA50 (5 phiên) | 1,20 / 1,25 (−0,6) | 0,87 / 0,69 (1,2) |
| Khoảng cách EMA20/EMA50 (%) | 8,6 / 9,2 (−1,8) | 5,0 / 5,2 (0,0) |
| Khoảng cách EMA10/EMA200 (%) | 35 / 40 (−1,5) | 22 / 23 (0,0) |
| EMA10 > EMA20 > EMA50 > EMA200 (% lệnh) | 94% / 96% (−0,9) | 93% / 93% (0,1) |
| Phiên yếu nhất so với VN-Index, 30 phiên (điểm %) | −5,4 / −5,6 (1,0) | −4,3 / −4,5 (0,7) |
| Số phiên yếu hơn VN-Index ≥ 3 điểm, 30 phiên | 3 / 3 (0,5) | 2 / 2 (−0,6) |
| RS30 trung bình (điểm %) | 30 / 33 (−1,6) | 15 / 13 (0,8) |
Phiên yếu nhất: ví dụ mã −6%, VN-Index −1% trong cùng phiên → −5 điểm. Lấy phiên tệ nhất trong 30 phiên.

## Chỗ có chênh nhưng không bền
- S0+A, khoảng cách EMA20/50 và EMA10/200: 2013–19 lệnh thua cách xa hơn (t −2,8 đến −3,0; EMA10/200 trung vị thắng lớn 31% vs thua lớn 55%), nhưng 2020–26 không khác (t +0,5 đến +0,9).
- Bản 4, phiên yếu nhất: ĐỔI CHIỀU — 2013–19 lệnh THẮNG có phiên tụt sâu hơn (−4,9 vs −4,1; t −2,3); 2020–26 lệnh THUA tụt sâu hơn (−4,7 vs −3,8; t +2,5).
- Thắng lớn vs thua lớn: mẫu rất nhỏ (S0+A 22 / 30; Bản 4 33 / 55), không ô nào đạt.

## Đọc kết quả
Trong nhóm đã dao động mạnh, lệnh thắng và thua trông giống nhau về EMA lẫn RS (trung bình hay phiên yếu nhất). Phiên yếu nhất gắn chặt với mức dao động, nên sau khi đã chọn nhóm dao động mạnh thì nó gần như không còn thông tin mới.
