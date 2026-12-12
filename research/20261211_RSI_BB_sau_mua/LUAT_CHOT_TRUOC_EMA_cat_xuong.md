# LUẬT CHỐT TRƯỚC: thoát lệnh khi EMA ngắn cắt xuống EMA dài + RSI giảm (11/12/2026, 05:56)
Ý anh (05:53). Viết trước khi chạy. Cùng mẫu, cùng giá với LUAT_CHOT_TRUOC.md (bỏ 2021; nhóm dao động mạnh S0+A DD60 ≥ 3,0, Bản 4 ≥ 2,5; tham khảo toàn bộ lệnh).

## Sự kiện cắt xuống (chỉ tính lần cắt XẢY RA trong lúc giữ)
Tại đóng cửa phiên k lúc giữ: EMA ngắn < EMA dài, phiên trước đó EMA ngắn ≥ EMA dài, VÀ RSI14 phiên k < RSI14 5 phiên trước (RSI đang giảm).
Cặp EMA (thông lệ, không dò): 5/20 và 9/21.

## Hai cách thoát
- Thoát ngay: bán giá mở cửa phiên k+1.
- Thoát nếu không hồi: chờ 3 phiên; nếu đóng cửa phiên k+3 EMA ngắn vẫn < EMA dài → bán giá mở cửa phiên k+4; nếu đã cắt lại lên thì giữ đến ngày bán cũ. (Ngày bán mới phải trước ngày bán cũ, không thì giữ như cũ.)
→ 4 phương án (2 cặp × 2 cách).

## So sánh
Lãi TB mỗi lệnh của CẢ NHÓM: giữ như cũ vs thoát theo luật; tách thua lớn / thắng lớn / lệnh khác (như thoat_rsi.py).
"Có ích" khi: lãi TB cả nhóm cao hơn giữ như cũ ở CẢ 2013–19 và 2020–26, ở CẢ 2 chiến lược, chênh có t ≥ 2 (t ghép cặp trên từng lệnh) ở cả kỳ; và ≥ 3/4 phương án cùng chiều.
Đây vẫn là danh sách lệnh (≠ tài khoản); có ích mới chạy khung tài khoản + placebo.
