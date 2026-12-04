# LUẬT CHỐT TRƯỚC – Đổi tỷ trọng theo lệnh thắng/thua (04/12/2026, 22:35)
Nền: Bản 4 thực tế (bản 9b: sửa dữ liệu sàn, mua trước bán sau, không mua mã đang giữ, phí 0,4%), tối đa 10 lệnh, tỷ trọng gốc 10% vốn/lệnh.
Tỷ trọng cập nhật mỗi khi một lệnh đóng (thắng = lãi sau phí > 0) và áp cho các lệnh mở **sau** đó.

- **A. Thua giảm, thắng về lại:** thua → tỷ trọng × 0,5 (thấp nhất 2,5%); thắng → về lại 10%.
- **B. Thua giảm, thắng tăng:** thua → × 0,5 (thấp nhất 2,5%); thắng → × 1,5 (cao nhất 15%).
- Mọi lệnh vẫn bị giới hạn bởi tiền mặt còn lại.

## Mô tả thêm
Hệ số tương quan giữa kết quả lệnh này và lệnh đóng ngay trước nó. Cách đổi tỷ trọng chỉ có lợi nếu thắng/thua đi thành chuỗi.

## Tiêu chí đạt (so với Bản 4 thực tế)
1. Lãi ≥ ở ít nhất 9/14 năm.
2. Mỗi nửa giai đoạn ít nhất 4/7 năm.
3. Trung vị chênh lệch theo năm > 0.
4. Năm sụt vốn tệ nhất không tệ hơn quá 5 điểm.
5. Kiểm nhiễu: bỏ ngẫu nhiên 5% lệnh, chạy 100 lần. Trung vị lãi kép phải cao hơn trung vị của Bản 4 thực tế qua cùng 100 lần chạy.
