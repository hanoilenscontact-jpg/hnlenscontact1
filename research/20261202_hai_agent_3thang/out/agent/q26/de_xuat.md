# Đề xuất chiến lược — q26

## Trạng thái thị trường (3 tháng cuối = 3 tháng kết thúc ở phiên 270, 293, 314)
- Sau ~10 tháng tăng đều (rổ đều tăng 7/9 tháng từ phiên 62 đến 249), 3 tháng cuối đi ngang, nhích giảm: rổ đều -0,93%, -1,04%, -0,40% (tổng -2,35%); chỉ số cách đỉnh -7,8% ở phiên cuối.
- Độ rộng thị trường (tỷ lệ mã đủ điều kiện nằm trên đường trung bình 50 phiên) giảm từ 67% còn 50% rồi hồi lên 63%; độ phân tán lợi nhuận giữa các mã cao (độ lệch chuẩn lãi 21 phiên 13–15%) → thị trường phân hoá, không tăng đồng loạt.
- Kiểu mã đang thắng (tương quan thứ hạng giữa tín hiệu và lãi tháng sau, 3 tháng cuối): mã gần đỉnh 1 năm (+0,19 / +0,34 / +0,41), đà tăng trung hạn 3–6 tháng (+0,24 / +0,37 ở 2 tháng cuối), biến động thấp (+0,33 / +0,11 / +0,11). Kiểu thua: mã thanh khoản cao nhất (ví dụ trong file mẫu lỗ -10,97% cả 3 tháng) và mã vừa tăng đột biến thanh khoản.
- Tóm lại: giai đoạn tích luỹ/điều chỉnh nhẹ sau sóng tăng, tiền dồn vào nhóm cổ phiếu dẫn dắt khoẻ và ổn định, bỏ nhóm thanh khoản đầu cơ.

## Chiến lược (giữ đều tối đa 20 mã, xét lại cuối tháng, phí 0,15% mỗi chiều)

| | Ý tưởng | Vì sao hợp trạng thái hiện tại | sim.py (3 tháng cuối, sau phí) |
|---|---|---|---|
| cl_1 | 20 mã có giá đóng cửa gần mức cao nhất 250 phiên nhất. Mã gần đỉnh trong lúc thị trường điều chỉnh là mã có lực cầu thật. | Khi chỉ số đi ngang/giảm, mã giữ được đỉnh là nhóm dẫn dắt của sóng sau. | -1,15% / -1,77% / +6,46% → tổng **+3,38%** (rổ đều -2,35%) |
| cl_2 | Lấy 40 mã có lãi mạnh nhất từ 126 đến 21 phiên trước (bỏ tháng gần nhất để tránh đảo chiều ngắn hạn), trong đó giữ 20 mã ít biến động nhất 60 phiên. | Kết hợp hai kiểu đang thắng: đà trung hạn + ổn định; tránh mã nóng dễ gãy khi thị trường lình xình. | +2,16% / +4,87% / +5,05% → tổng **+12,55%** (rổ đều -2,35%) |
| cl_3 | Điểm tổng hợp = trung bình thứ hạng của (gần đỉnh 1 năm) + (đà 6 tháng bỏ tháng cuối) + (biến động thấp); chọn 20 mã điểm cao nhất. | Đa dạng hoá tín hiệu, bớt phụ thuộc một yếu tố. | +2,14% / -1,74% / +4,93% → tổng **+5,30%** (rổ đều -2,35%) |

Ưu tiên: cl_2, sau đó cl_3.

## Cảnh báo về độ tin cậy (đọc trước khi dùng số trên)
- Số 3 tháng cuối là **trong mẫu**: tôi chọn kiểu tín hiệu sau khi xem chính 3 tháng này (đã dò ~10 tín hiệu, viết 3 biến thể). Chỉ dùng để mô tả, không phải bằng chứng.
- Kiểm tra thêm trên 8 tháng có đủ dữ liệu (tháng kết thúc ở phiên 164 → 314, cùng luật cố định): số tháng thắng rổ đều cl_1 5/8, cl_2 7/8, cl_3 4/8; mốc ngẫu nhiên (200 lần chọn 20 mã đủ điều kiện) gần bằng rổ đều. 5 tháng đầu trong 8 tháng này cũng đã được nhìn khi dò tín hiệu → vẫn chưa có kiểm tra ngoài mẫu thật.
- Dữ liệu chỉ 15 tháng, một chu kỳ thị trường → không đủ để làm walk-forward (train 3 năm → test 1 năm). Kết quả tháng tới có thể khác hẳn nếu thị trường đổi trạng thái (ví dụ bật tăng mạnh đồng loạt thì nhóm biến động thấp sẽ thua).
