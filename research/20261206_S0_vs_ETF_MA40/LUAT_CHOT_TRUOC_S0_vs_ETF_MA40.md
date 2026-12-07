# LUẬT CHỐT TRƯỚC: S0 chọn mã có hơn "ETF VN30 + luật MA40" không? (06/12/2026, 09:05)
Anh duyệt 09:00. Viết trước khi chạy.

## Câu hỏi
Lợi thế của S0 đến từ chọn mã, hay chỉ từ luật đứng ngoài khi VN-Index dưới MA40 tuần?

## Ba bên so sánh (cùng một bộ mô phỏng `simulate` của s0_upgrade.py, mua/bán giá mở cửa phiên đầu tuần sau)
1. **S0 sửa + lãi tiền mặt 4%/năm** (= N2 ngày 04/12, phí 0,2%/chiều).
2. **Mốc B: ETF VN30 + MA40**: tuần nào VN-Index đóng cửa tuần ≥ MA40 tuần (đúng biến `ok40` của S0) thì giữ 100% E1VFVN30; dưới thì bán hết, tiền mặt lãi 4%/năm. Phí 0,2%/chiều. Không trendline, không gì khác.
3. **Mốc A: mua giữ E1VFVN30**, không lãi tiền mặt, phí mua 1 lần.

## Giai đoạn
Giá E1VFVN30 có từ 07/01/2016 → báo từng năm 2016–2026.
- **Chấm đạt/trượt: 2016–2022** (7 năm; giai đoạn ETF không được ưu ái).
- 2023–2026: chỉ báo để xem, không chấm.

## Tiêu chí S0 "chọn mã có giá trị"
Trên 2016–2022: S0 thắng mốc B ở **≥ 5/7 năm** VÀ lãi kép cao hơn mốc B.
Nếu không: kết luận lợi thế chủ yếu đến từ luật MA40.
Báo kèm: sụt vốn lớn nhất, trung vị chênh lệch năm.

## Giới hạn đã biết
S0 vẫn thiên vị cho S0 (biên độ theo sàn thời điểm, mã hủy niêm yết trước 2022, lô 100 cổ phiếu chưa sửa).
