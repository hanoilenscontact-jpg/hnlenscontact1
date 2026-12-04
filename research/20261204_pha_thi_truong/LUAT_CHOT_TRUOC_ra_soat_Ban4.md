# LUẬT CHỐT TRƯỚC – Rà soát lỗi Bản 4 (04/12/2026, 21:45)
Đây là phép **kiểm lỗi**, không phải tìm biến thể mới: mỗi phép sửa 1 giả định thiếu thực tế, giữ nguyên mọi thứ khác của Bản 4 (code gốc `test12_v5_52t.py` biến thể 4, chạy lại khớp 1.707 lệnh, +15,75%/năm).

## Các phép kiểm (báo cáo tất cả, mỗi năm một dòng 2013–2026)
1. **Mã chưa lên HOSE:** bỏ các ngày trước ngày chuyển sang HOSE của 47 mã có ngày chuyển trong `universe_history.csv` (lý do dạng "Ngày dd/mm/yyyy, ngày hủy niêm yết/ĐKGD"). Đếm thêm số mã HOSE hiện tại có ≥ 3 phiên biến động vượt ±7,5% (dấu hiệu từng giao dịch ở sàn khác hoặc lỗi giá) – chỉ đếm, không sửa.
2. **Dữ liệu giá bất thường trong lệnh:** đánh dấu lệnh có phiên biến động vượt ±7,5% trong thời gian giữ; báo số lệnh, lãi trung vị, phần đóng góp vào tổng lãi; soi riêng 20 lệnh lãi lớn nhất.
3. **Mua khi giá mở cửa sát trần:** bỏ bộ lọc dùng giá mở cửa ngày mai lúc chọn mã. Chọn top 3 như thật (chưa biết giá mở cửa), mã nào mở cửa ≥ +6,8% thì coi như không khớp và không có mã thay.
4. **Bán khi giá đóng cửa nằm sàn:** nếu phiên bán dự kiến đóng cửa ở giá sàn thì coi như không bán được, bán ở giá mở cửa phiên sau đầu tiên không nằm sàn.
5. **Thứ tự tiền:** tiền bán lúc đóng cửa hôm nay không được dùng để mua lúc mở cửa cùng ngày (đổi thứ tự: mua trước, bán sau).
6. **Một mã hai lệnh cùng lúc:** không mua mã đang giữ.
7. **Phí:** 0,4%, 0,5%, 0,6% khứ hồi (gốc 0,3%; thuế bán 0,1% là bắt buộc).
8. **Mã hủy niêm yết từ 2020:** thêm giá các mã HOSE chỉ có trong `stocks_delisted/` (nếu có).
9. **Gộp các phép 1, 3, 4, 5, 6 và phí 0,4%** = "Bản 4 thực tế hơn".

## Mô tả thêm (không phải phép kiểm)
- Tỷ lệ vốn nằm im mỗi năm.
- VN-Index (không tính cổ tức) so với ETF VN30 (có cổ tức) mỗi năm, để biết mốc so sánh lệch bao nhiêu.

## Ngưỡng "đáng kể"
Một phép kiểm là đáng kể nếu làm lãi tài khoản thay đổi ≥ 2 điểm % ở ít nhất 3 năm, hoặc lãi kép cả giai đoạn thay đổi ≥ 1 điểm %/năm.
