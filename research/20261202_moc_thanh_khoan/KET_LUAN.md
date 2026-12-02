# KẾT LUẬN — Chạy lại B1, A3 với mốc "ngẫu nhiên cùng thanh khoản" — 02/12/2026
Luật: `LUAT_CHOT_TRUOC.md` (commit dc1a202, trước khi chạy). Code `code/run.py`. Số gốc `out/bang.md`. Giá ≤ 31/12/2022.
Số lần thử: +2 → cộng dồn **180**.

## Kết luận ngắn
- **B1 (nội bộ mua "cơ hội"), 2012–2022: vẫn TRƯỢT.** z = 1,70 với mốc mới (mốc cũ 1,65), thắng 7/11 năm. Lãi 1,0%/năm trên tổng vốn = 16,8%/năm trên vốn thực dùng, nhưng chỉ dùng TB 6% vốn (ít tín hiệu); sụt vốn −9,9%.
- **A3 (hết room ngoại), 2019–2022: vẫn không có lợi thế.** z = 1,77 (mốc cũ 1,47), thắng 3/4 năm. 12,7%/năm tổng vốn = 17,7%/năm vốn thực dùng (dùng TB 72%); VN-Index 3,1%/năm cùng kỳ; sụt −40,4%. Chỉ 4 năm.
- **Giả thuyết "B1, A3 bị đánh giá thấp" của em chỉ đúng một phần nhỏ:** đổi mốc chỉ nâng z thêm 0,05 (B1) và 0,30 (A3), không đổi kết luận.

## Kiểm tra chính mốc mới (mô tả)
"20 mã thanh khoản cao nhất, không tín hiệu" so với mốc mới: z = −1,75 (2012–2022), so với mốc cũ: z = −3,50.
→ Mốc mới giảm khoảng một nửa thiên lệch nhưng **chưa trung hoà hẳn**: chia 10 nhóm thanh khoản còn thô ở đầu bảng (top 20 nằm sát đỉnh nhóm cao nhất, mã thế chỗ rải khắp nhóm). Nếu muốn mốc sạch hơn phải ghép theo hạng thanh khoản sát hơn (ví dụ ±10 hạng) — chưa làm, sẽ là lần thử mới. Với B1 và A3, ngay cả khi phần thiên lệch còn lại (~1,75 điểm z ở danh mục toàn thanh khoản cao) được gỡ hết, B1 chỉ dùng mã lẻ tẻ (6% vốn) nên khó qua ngưỡng Bonferroni (≈ 3,45).

## Từng năm
B1: 2012 +1,3 · 2013 −0,9 · 2014 −0,6 · 2015 +1,9 · 2016 +0,1 · 2017 +3,1 · 2018 +2,7 · 2019 +1,1 · 2020 +2,9 · 2021 +7,0 · 2022 −7,0 (% tổng vốn).
A3: 2019 +5,9 · 2020 +36,7 · 2021 +56,8 · 2022 −28,9 (mốc mới: −1,5 / +31,3 / +61,2 / −37,8).
So với gửi tiết kiệm ~6%/năm (mô tả, anh dùng để loại F11/C3): B1 trên tổng vốn thấp hơn hẳn; A3 cao hơn nhưng chỉ 4 năm và sụt −40%.

## Đề xuất
- B1, A3: dừng ở đây, ghi "trượt". A3 có thể cho Hermes ghi log hằng tháng (mã hết room) để theo dõi giấy, không tốn công.
- Quy tắc mốc so sánh cho các họ sau: dùng cả hai mốc (toàn rổ và cùng thanh khoản), báo cả hai — observation 0002, chờ review.
