# ĐẶC TẢ ĐƯỜNG HỖ TRỢ (TRENDLINE TĂNG) — phiên bản 2 (12/12/2026, 14:10)
Thay cho cách vẽ trong LUAT_CHOT_TRUOC.md (bản 1 sai: luôn chuyển sang đường mới nhất/dốc nhất).
Mỗi quy tắc ghi: [LT] = theo lý thuyết (nguồn), [CH] = Claude chọn (lý do). Áp dụng như nhau cho nến tuần và nến ngày; tham số khác nhau ghi rõ.

1. **Đáy (swing low):** nến t là đáy nếu giá thấp nhất của t ≤ giá thấp nhất của 2 nến trước và 2 nến sau; chỉ được dùng sau 2 nến (không nhìn trước). [CH — thông lệ "fractal" 2 nến mỗi bên, đã dùng trong repo; đủ chặt để bỏ nhiễu, đủ nhạy để có đủ đáy.]
2. **Thang giá log** (khoảng cách tính theo %). [CH — cổ phiếu tăng gấp nhiều lần; đường thẳng trên thang % mới so được cùng mức sai lệch ở giá thấp và giá cao.]
3. **Dựng đường:** nối 2 đáy, đáy sau CAO hơn đáy trước, đường nằm dưới giá. [LT — StockCharts/Murphy: đường tăng nối ít nhất hai đáy cao dần; Bulkowski: vẽ đường tăng bên dưới giá.]
4. **Xác nhận:** đường chỉ CÓ HIỆU LỰC khi có đáy thứ 3 chạm đường: giá thấp nhất của đáy đó cách đường ≤ 3% (tuần) / ≤ 2% (ngày). [LT — "hai điểm để vẽ, điểm thứ ba xác nhận". Ngưỡng: CH — nến tuần biên độ lớn hơn nến ngày.]
5. **Không cắt qua giá:** từ đáy 1 đến đáy 3, không nến nào ĐÓNG CỬA thấp hơn đường quá ngưỡng ở mục 4 (râu nến được phép xuyên). [LT — Bulkowski: đường cắt qua giá thì lần chạm không tính; đường tốt chạm mà không xuyên giá. Dùng giá đóng cửa: CH — râu nến hay bị quét.]
6. **Chọn đường khi có nhiều đường hợp lệ cùng lúc:** chọn đường DÀI nhất (đáy 1 sớm nhất); bằng nhau thì chọn đường nhiều lần chạm hơn. [LT — đường càng dài càng có ý nghĩa; chạm cách xa nhau, độ dốc vừa phải thì bền; đường dốc sớm kết thúc.]
7. **Giữ đường:** đường đã có hiệu lực được GIỮ NGUYÊN đến khi gãy. Đáy mới chạm đường chỉ cộng thêm số lần chạm; đường mới dốc hơn hình thành phía trong KHÔNG thay đường đang giữ. [LT — nguyên tắc rẻ quạt: đường thay thế chỉ vẽ sau khi đường cũ gãy và thoải hơn; không chỉnh đường cho khớp ý.]
8. **Gãy:** nến tuần — 1 giá đóng cửa tuần dưới đường (bản thân giá đóng cửa tuần là bộ lọc thời gian); nến ngày — 2 phiên LIÊN TIẾP đóng cửa dưới đường. [LT — CMT: bộ lọc thời gian 2–3 phiên đóng cửa liên tiếp hoặc giá đóng cửa tuần; Murphy: bộ lọc giảm phá vỡ giả. Chọn bộ lọc thời gian thay vì % để không thêm tham số: CH.]
9. **Sau khi gãy:** đường hết hiệu lực (tín hiệu bán). Đường mới chỉ dựng từ các đáy hình thành SAU điểm gãy, và lại cần đủ 3 lần chạm. [CH — tránh dùng lại đáy cũ đã bị phá; phù hợp "phá đường thì vẽ đường mới".]
10. **Số đáy xét:** mọi đáy từ lần gãy gần nhất, tối đa 12 đáy gần nhất. [CH — giới hạn tính toán; 12 đáy tuần ≈ 1–2 năm.]
11. **Quy định chung:** quy tắc gãy định trước, áp như nhau cho mọi mã, không chỉnh sau khi thấy kết quả. [LT — trade-ideas: định trước luật gãy, áp cùng một luật mọi mã.]
Ngoài phạm vi: phần MUA (cổng mở khi vượt đường kháng cự 2 đỉnh) giữ nguyên như S0+A gốc.

## Tự kiểm trước khi chạy
- Vẽ ≥ 16 trường hợp chọn NGẪU NHIÊN (8 nến tuần, 8 nến ngày; lệnh thắng và lệnh thua), soi từng hình: đường có nối đúng đáy, có điểm chạm thứ 3, có xuyên giá, có bị thay khi chưa gãy, điểm gãy có đúng luật không. Sai ở đâu sửa code rồi vẽ lại đến khi khớp. Ghi lại các lỗi đã sửa.
- Kiểm bằng số: không có lần "đổi đường" nào khi đường đang hiệu lực chưa gãy (đếm tự động).

## Sửa sau khi tự kiểm bằng hình (12/12, 14:30) — phiên bản 2.1
Đã vẽ 2 lượt × 8 mã ngẫu nhiên × (nến tuần + nến ngày) = 32 hình (out/kiem_v2_tuan_1/2.png, out/kiem_v2_ngay_1/2.png). Lượt 1 thấy 3 lỗi, đã sửa:
- (a) Đường vừa xác nhận đã gãy ngay → khi xác nhận phải kiểm giá đóng cửa từ đáy 1 đến NẾN HIỆN TẠI (không chỉ đến đáy 3), và nến hiện tại phải đóng cửa trên đường.
- (b) Đường rất cũ nằm xa giá vẫn "có hiệu lực" (CAP: đường gần 0 khi giá 40.000) → thêm mục 12: đường HẾT HẠN nếu 52 tuần (tuần) / 120 phiên (ngày) không có đáy nào chạm lại [CH — đường lâu không được thị trường kiểm lại thì không còn phản ánh xu hướng hiện tại]. Hết hạn KHÔNG phải tín hiệu bán, chỉ là "không có đường"; đường mới dựng từ các đáy sau lần chạm cuối.
- (c) Nến ngày có nhiều đường rất ngắn → thêm mục 13: khoảng cách đáy 1 → đáy 3 tối thiểu 10 tuần / 20 phiên [LT — Bulkowski: các lần chạm cách xa nhau thì đường có ý nghĩa hơn; con số: CH].
Lượt 2 (mã ngẫu nhiên khác): không thấy lỗi lệch đặc tả.
Kiểm bằng số trên 200 mã ngẫu nhiên: không lần nào đổi đường khi đường đang hiệu lực (do cách viết); đường ngày không còn trường hợp gãy ngay ≤ 1 nến sau xác nhận; đường tuần 307/1.778 gãy ngay tuần sau khi xác nhận (đúng luật: đáy 3 vừa chạm, tuần sau đóng cửa dưới đường). Đường tuần sống trung vị 5 tuần, đường ngày 8 phiên; trung vị 3 (tuần) và 4 (ngày) lần chạm.
