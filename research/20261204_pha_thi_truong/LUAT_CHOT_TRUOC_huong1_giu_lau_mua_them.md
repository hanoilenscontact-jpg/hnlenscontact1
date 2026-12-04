# LUẬT CHỐT TRƯỚC – Hướng 1: giữ lâu hơn / mua thêm vào lệnh Bản 4 đang lãi (04/12/2026)
Viết trước khi chạy, **chưa chạy**, chờ anh duyệt.

## Lý do (đã đo, không liên quan tới kết quả hướng này)
- 1.707 lệnh Bản 4: trung bình +2,14%/lệnh, trung vị +0,71%.
- 5% lệnh tốt nhất tạo ra 83% tổng lãi. 10% lệnh tốt nhất tạo ra hơn 100% tổng lãi.
- Lãi của Bản 4 nằm ở vài cú lớn, nên hướng này **không đụng vào lệnh xấu**, chỉ cho lệnh tốt chạy dài hơn hoặc to hơn.

## Điều đã biết trước
- Bán khi thủng MA20 **áp cho mọi lệnh** (thoát kiểu Minervini) đã làm Bản 4 kém đi.
- Hướng này khác: chỉ áp cho lệnh đã lãi lớn ở ngày bán dự kiến. Chưa ai đo.

## Nền chung
- Bản 4 gốc: code `test12_v5_52t.py`, biến thể 4. Mua ở giá mở cửa phiên t+1, bán ở giá đóng cửa phiên t+16. Phí 0,3% khứ hồi.
- Tài khoản: mỗi lệnh 10% vốn, tối đa 10 lệnh cùng lúc.
- Lệnh giữ lâu vẫn chiếm 1 chỗ trong 10 chỗ, nên có thể bỏ lỡ tín hiệu mới. Đây là chi phí thật, mô phỏng tính đủ.
- Bán ở ngày giá mở cửa và giá đóng cửa đều nằm sàn: coi như không bán được, thử lại phiên sau ở giá mở cửa.

## Ba biến thể (báo cáo cả ba)
**1a. Giữ lâu lệnh đang lãi lớn**
- Đến ngày bán dự kiến (đóng cửa phiên t+16), nếu lãi tính từ giá mua ≥ +10% **và** giá đóng cửa ≥ MA20 thì chưa bán.
- Giữ tiếp, bán ở giá mở cửa phiên sau ngày đầu tiên có giá đóng cửa < MA20.
- Giữ tối đa 120 phiên kể từ ngày mua. Hết 120 phiên thì bán ở giá đóng cửa.
- Lệnh không đạt điều kiện bán ở phiên t+16 như cũ.

**1b. Mua thêm vào lệnh đang đúng**
- Phiên mua là phiên 1. Cuối phiên 5, nếu giá đóng cửa ≥ giá mua × 1,05 **và** là giá đóng cửa cao nhất kể từ khi mua, thì mua thêm ở giá mở cửa phiên 6.
- Số tiền mua thêm = 5% tổng tài sản (bằng nửa lệnh gốc), chỉ khi còn đủ tiền mặt.
- Không mua thêm nếu giá mở cửa phiên 6 ≥ giá đóng cửa phiên 5 × 1,068 (sát trần).
- Phần mua thêm bán cùng lúc với lệnh gốc, chịu phí 0,3%, và không tính vào giới hạn 10 lệnh.

**1c. Kết hợp 1a + 1b**
- Phần mua thêm đi theo lệnh gốc, kể cả khi lệnh gốc được giữ lâu.

## Kiểm độ nhạy (chỉ báo cáo, không dùng để chọn)
- 1a với ngưỡng +5% và +15%.
- 1b với ngưỡng +3% và +8%.

## Báo cáo: mỗi năm một dòng, 2013–2026
- Với Bản 4 và từng biến thể: số lệnh, lãi/lệnh trung bình **và trung vị**, % lệnh thắng, lãi tài khoản năm, sụt vốn lớn nhất trong năm.
- Riêng 1a: mỗi năm có bao nhiêu lệnh được giữ lâu, chúng lãi **thêm** bao nhiêu so với bán ở phiên t+16 (trung bình và trung vị), và giữ thêm trung bình bao nhiêu phiên.
- Riêng 1b: mỗi năm có bao nhiêu lần mua thêm, và phần mua thêm lãi bao nhiêu (trung bình và trung vị).
- Số gộp nhiều năm chỉ để tham khảo, không dùng để kết luận.

## Tiêu chí đạt (một biến thể phải đạt cả 4)
1. Lãi tài khoản ≥ Bản 4 ở ít nhất 9/14 năm.
2. Trong mỗi nửa (2013–2019 và 2020–2026), lãi tài khoản ≥ Bản 4 ở ít nhất 4/7 năm.
3. Trung vị chênh lệch lãi tài khoản theo năm > 0.
4. Năm sụt vốn tệ nhất không tệ hơn năm sụt vốn tệ nhất của Bản 4 quá 5 điểm %.

Có 3 biến thể nên có thể 1 biến thể đạt do may. Nếu chỉ 1 biến thể đạt mà nhờ 1–2 năm, em ghi rõ và đề xuất chạy giấy trước khi dùng.
