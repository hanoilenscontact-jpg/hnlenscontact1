# KẾT LUẬN — A4 (né phát hành thêm), C3 (đà tăng ngành), A3 (hết room ngoại) — 02/12/2026
Luật: `LUAT_CHOT_TRUOC.md` (commit 4a0f1d4, trước khi chạy). Code `code/run.py`; kiểm tra thêm `code/kiem_tra_thanh_khoan.py` (mô tả, không phải luật mới). Số gốc `out/`. Giá ≤ 31/12/2022.
Số lần thử: +3 → cộng dồn dự án **178** (gồm F11); Bonferroni z ≈ 3,45.

## Kết luận ngắn
| | Theo tiêu chí chốt trước | Sau kiểm tra thanh khoản | Kết luận |
|---|---|---|---|
| A4 né phát hành thêm (2010–2022) | ĐẠT luật né: z −3,89, thua ngẫu nhiên 10/13 năm | Chỉ riêng việc lấy 20 mã thanh khoản cao nhất (không cần tín hiệu gì) đã cho z −3,67, −12,7%/năm — ngang A4 (−12,0%/năm) | **Không xác nhận được**: kết quả bị lẫn với hiệu ứng "mã thanh khoản cao nhất" |
| C3 đà tăng ngành (2010–2022) | ĐẠT: z 2,57, thắng 9/13 năm | Mốc thanh khoản −12,7%/năm, C3 +2,9%/năm → còn tốt hơn so với mốc này | **Đạt vòng 1** nhưng dưới ngưỡng Bonferroni; lãi 2,9%/năm, sụt vốn −62,7%; 2021 (+167,8%) chiếm phần lớn |
| A3 hết room ngoại (2019–2022) | Không có lợi thế: z 1,47 | Mốc thanh khoản 2019–2022: z −2,85 → A3 tốt hơn rõ so với mốc này | **Không đạt** theo luật; chỉ 4 năm. Đáng theo dõi bằng chạy giấy |

## Phát hiện quan trọng về phương pháp (ảnh hưởng các họ trước)
A4, C3, A3 — và B1, B3 phiên sáng nay — đều chọn "20 mã thanh khoản cao nhất trong tập tín hiệu", rồi so với ngẫu nhiên trong TOÀN rổ. Nhưng chính việc chọn mã thanh khoản cao nhất đã kém ngẫu nhiên rất nhiều (z −3,67, 2010–2022). Hệ quả:
- Tín hiệu "né" (A4) có thể chỉ là hiệu ứng thanh khoản → bị thổi phồng.
- Tín hiệu "mua" (C3, A3, **B1 z 1,65**, B3 z 1,68) bị **đánh giá thấp**: so với mốc công bằng (top 20 thanh khoản không tín hiệu), chúng có thể đã qua.
- Đề xuất (chờ anh duyệt, phải chốt luật riêng, tính thêm lần thử): từ nay họ nào chọn top-N theo thanh khoản thì so thêm với "ngẫu nhiên cùng thanh khoản" (bốc ngẫu nhiên trong nhóm thanh khoản tương đương); chạy lại B1, A3 theo mốc này.
- Riêng F11 xếp theo điểm CGO, không theo thanh khoản → không bị ảnh hưởng.

## Từng năm (% trên tổng vốn, phí 0,3% cả vòng)
| Năm | A4 | C3 | Ngẫu nhiên (C3) | Top 20 thanh khoản (mô tả) | VN-Index |
|---|---|---|---|---|---|
| 2010 | −31,2 | −31,6 | −23,6 | −29 | — |
| 2011 | −31,4 | −22,9 | −39,7 | −56 | — |
| 2012 | −4,3 | +4,7 | +5,4 | +8 | +18,2 |
| 2013 | +13,5 | +22,5 | +6,2 | +19 | +22,0 |
| 2014 | +22,2 | +24,1 | +23,2 | +17 | +8,1 |
| 2015 | −20,3 | +6,4 | −5,1 | −20 | +6,1 |
| 2016 | −44,3 | −21,1 | −12,6 | −34 | +14,8 |
| 2017 | +34,1 | +27,0 | +20,1 | +22 | +48,0 |
| 2018 | −27,9 | −20,9 | −18,5 | −15 | −9,3 |
| 2019 | −4,8 | +6,3 | −3,3 | −2 | +7,7 |
| 2020 | +24,6 | +46,4 | +36,2 | +17 | +14,9 |
| 2021 | +57,9 | +167,8 | +105,2 | +42 | +35,7 |
| 2022 | −62,3 | −50,7 | −51,3 | −59 | −32,8 |
A3 (2019–2022): +5,9 / +36,7 / +56,8 / −28,9; 12,7%/năm tổng vốn = 17,7%/năm vốn thực dùng (dùng TB 72%); ngẫu nhiên 4,8%/năm; VN-Index 3,1%/năm.

## B3: chênh z 1,11 vs 1,68 — đã giải quyết
Sổ đếm dòng 09:14:42: 1,11 là lần chạy sai luật (`nmin = 5`); số đúng 1,68 → trượt. Không chạy lại.

## Giới hạn
Phân ngành C3 là ảnh chụp 2026 áp ngược; thiếu mã hủy niêm yết trước 2020; nguồn A4/C3 ghi theo hiểu biết, chưa mở bài; ngẫu nhiên và mốc thanh khoản là mô tả bổ sung.
