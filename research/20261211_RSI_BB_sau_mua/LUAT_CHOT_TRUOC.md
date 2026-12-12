# LUẬT CHỐT TRƯỚC: RSI và Bollinger SAU ngày mua — lệnh thắng vs thua (11/12/2026, 05:45)
Ý anh (05:37). Viết trước khi chạy.

## Mẫu
- Danh sách lệnh đã gắn đặc điểm (bỏ 2021): 20261210_dao_dong_so_dinh/out/lenh_S0A.csv (1.455), lenh_Ban4.csv (1.235).
- Nhóm dao động mạnh như phiên trước: S0+A DD60 ≥ 3,0; Bản 4 DD60 ≥ 2,5. Tham khảo: toàn bộ lệnh.
- Mua ở giá mở cửa ngày mua, bán ở giá mở cửa ngày bán. Các phiên "trong lúc giữ" = giá đóng cửa từ ngày mua đến phiên trước ngày bán.
- Giá: data/stocks_long, thiếu thì stocks_delisted nhánh hermes/ma-huy-2012-2023.

## Chỉ báo
- RSI 14 phiên kiểu Wilder trên giá đóng cửa.
- Bollinger 20 phiên, ±2 độ lệch chuẩn. "Chạm dải dưới" = đóng cửa ≤ dải dưới; "chạm dải trên" = đóng cửa ≥ dải trên.

## Phần A — mô tả (đúng câu anh hỏi)
% lệnh có RSI đóng cửa < 50 / < 40 ít nhất 1 phiên lúc giữ; % lệnh chạm dải dưới / dải trên. So thắng vs thua, thắng lớn vs thua lớn (S0+A ≥ +30% / ≤ −15%; Bản 4 ≥ +15% / ≤ −10%).
CẢNH BÁO: phần này nhìn kết quả rồi mới nhìn RSI → vòng tròn (lệnh thua đương nhiên RSI thấp). Không dùng để kết luận.

## Phần B — phép thử không nhìn trước (cách dùng được)
Sự kiện xảy ra lần ĐẦU tại đóng cửa phiên k lúc giữ. "Lãi phần còn lại" = giá mở cửa phiên k+1 → giá bán. Nếu bán ngay tại phiên k+1 thì bỏ lỡ (hoặc tránh được) đúng phần này.
Sự kiện: RSI < 50; RSI < 40; chạm dải dưới; chạm dải trên.
"Có ích" khi: lãi phần còn lại TB khác 0 với |t| ≥ 3 cả kỳ, CÙNG CHIỀU ở 2013–19 và 2020–26, ở CẢ 2 chiến lược.
- Âm rõ → ứng viên luật bán khi có sự kiện. Dương rõ → giữ tiếp khi có sự kiện (không cắt).
Kể cả "có ích" cũng chỉ là mô tả danh sách lệnh — danh sách lệnh ≠ tài khoản (S0+A thay mã, Bản 4 tối đa 10 lệnh); phải chạy khung tài khoản + placebo mới thành luật.
