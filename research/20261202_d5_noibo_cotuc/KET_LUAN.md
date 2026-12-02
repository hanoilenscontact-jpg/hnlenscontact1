# KẾT LUẬN 02/12/2026 — B1 (giao dịch nội bộ "cơ hội") và B3 (tháng trả cổ tức): cả hai TRƯỢT vòng 1

Luật chốt trước: `LUAT_CHOT_TRUOC.md` (commit 8ad4b21, trước khi chạy). Giá ≤ 31/12/2022, đề thi chưa mở. Số lần thử: +2 → **tổng 174**.

## Sự cố trong lúc chạy (ghi lại cho minh bạch)
Lần chạy đầu, B1 gần như không có lệnh nào trước 2022. Nguyên nhân: hàm chọn mã dùng chung từ các phiên trước có điều kiện ngầm "chỉ mua khi có ≥ 5 mã đủ điều kiện trong tháng" — trái luật đã chốt (có 1 mã là mua). Đã sửa về đúng luật (`nmin=1`) và chạy lại; sổ đếm đã trừ phần chạy trùng. B3 không bị ảnh hưởng (tháng nào cũng có hàng trăm mã).

## B1 — Lãnh đạo "cơ hội" đăng kí mua (Cohen, Malloy & Pomorski 2012), 2012–2022
- 1.115 lượt phân loại "cơ hội", 296 "định kỳ"; 582 mã-tháng có tín hiệu trước lọc thanh khoản.
- Lãi: **1,0%/năm trên tổng vốn = 16,8%/năm trên vốn thực dùng** (vốn dùng TB chỉ 6% vì mỗi tháng chỉ vài mã đủ thanh khoản); TB ngẫu nhiên cùng vòng quay −0,1%/năm; **z = 1,65**; thắng ngẫu nhiên 7/11 năm; sụt vốn lớn nhất −9,9%.
- Tiêu chí: (a) đạt, (b) đạt, (c) z ≥ 2 **trượt** → **TRƯỢT**.
- Đọc: hướng đúng như bài gốc (thắng ngẫu nhiên 7/11 năm, nhóm "định kỳ" gần như 0 — khớp bài gốc), nhưng quá ít lệnh nên chưa đủ chắc chắn. Vốn dùng 6% → dù có thật cũng chỉ là bộ lọc phụ, không thể là chiến lược chính.
- Mô tả kèm: "mọi đăng kí mua nội bộ" (không phân loại) 1,6%/năm, 2022 −58,5% → không có lợi thế khi không tách nhóm "cơ hội".

## B3 — Tháng được dự báo trả cổ tức (Hartzmark & Solomon 2013), 2009–2022
- Lãi −0,4%/năm (vốn dùng TB 86%); TB ngẫu nhiên −2,6%/năm; **z = 1,11**; thắng ngẫu nhiên 8/14 năm; sụt vốn lớn nhất −69,4%.
- Đối chứng của bài (mã trả cổ tức nhưng không được dự báo trong tháng): −0,7%/năm → chênh lệch gần như bằng 0.
- **TRƯỢT**. Ở VN không thấy "phần thưởng tháng cổ tức" như ở Mỹ — có thể vì cổ tức tiền ở VN nhỏ so với giá, và ít quỹ săn cổ tức.

## Lưu ý về "TB ngẫu nhiên"
"Ngẫu nhiên cùng vòng quay" chọn mã ngẫu nhiên trong rổ thanh khoản, cùng số mã, cùng số lần đổi. Nó thấp hơn VN-Index vì phí giao dịch hằng tháng và vì rổ toàn sàn kém các mã lớn trong VN-Index giai đoạn này.

## Bước tiếp theo
- B1 ghi vào danh mục là "hướng đúng, chưa đủ mẫu" — đáng chạy giấy song song (gần như không tốn vốn), và xem lại khi có D4 đầy đủ (gồm cả giao dịch đã thực hiện, không chỉ đăng kí).
- Chờ D6 (khối ngoại) từ Hermes.
