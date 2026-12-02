# Đề xuất chiến lược — q05

## Trạng thái thị trường (đo trên dữ liệu đã che, 15 tháng)
- Thị trường giá xuống sâu: rổ đều đi từ 114,6 (đỉnh, cuối tháng 2) xuống 55,7 ở phiên cuối, tức giảm khoảng 51%.
- 3 tháng cuối (theo sim.py): rổ đều −7,7%, −17,9%, rồi +6,0% → tổng −19,7%. Tháng cuối là nhịp hồi; rổ lên 61,3 giữa tháng rồi tụt lại 55,7. Hiện rổ vẫn nằm dưới trung bình 60 phiên (60,5), tức xu hướng chưa đảo chiều.
- Số mã đủ điều kiện co lại (khoảng 110 mã → 34–46 mã), cho thấy thanh khoản cạn dần.
- Kiểu mã thắng: trong các tháng giảm, mã mạnh tương đối (động lượng 3 tháng, gần đỉnh 6 tháng) và mã ít biến động thắng rổ đều khoảng 2–5%/tháng. Trong tháng hồi (+6%), chính những mã này lại thua rổ (−1,5% đến −3,8%), còn mã giảm sâu thì nhỉnh hơn một chút. Tôi đã thử 10 yếu tố đơn trên 14 tháng (trong mẫu). Không yếu tố nào vượt ngưỡng phạt số lần thử: t lớn nhất là 1,9 (động lượng 63 phiên), trong khi ngưỡng Bonferroni cho 10 lần thử vào khoảng 2,8.
- Kết luận chính: việc chọn mã chỉ thêm được rất ít. Thứ quyết định kết quả là có đứng ngoài thị trường hay không.

## Các chiến lược (mỗi tháng xét lại một lần, chia đều vốn, phí 0,15% mỗi chiều)
Số biến thể đã thử: 10 yếu tố đơn, 3 chiến lược, cùng 2 mốc đối chứng (vi_du thanh khoản và mom.py). Toàn bộ số dưới đây là trong mẫu: luật được đặt sau khi đã xem dữ liệu.

### cl_1 — Phòng thủ: mạnh tương đối + ít biến động + gần đỉnh (10 mã)
- Ý tưởng: xếp hạng mỗi mã theo lãi 63 phiên, độ biến động 60 phiên (thấp xếp cao) và khoảng cách tới đỉnh 126 phiên, cộng ba hạng lại rồi lấy 10 mã đứng đầu.
- Vì sao hợp: thị trường đang giảm, và đây là nhóm ít mất tiền nhất trong các tháng giảm.
- Kết quả 3 tháng cuối theo sim.py: −3,66%, −13,36%, +5,27% → tổng −12,13%, so với rổ đều −19,71%.
- Đối chứng 12 tháng (trong mẫu): −46,3%, rổ đều −48,4%. Ưu thế rất mỏng. Chiến lược này vẫn mất nhiều tiền khi thị trường sập.

### cl_2 — cl_1 + lọc xu hướng (rổ đều dưới trung bình 60 phiên thì giữ tiền mặt)
- Ý tưởng: chỉ mua theo cl_1 khi rổ đều nằm trên trung bình 60 phiên của nó; nếu không thì trả về danh sách rỗng, tức giữ 100% tiền mặt.
- Vì sao hợp: thị trường đang trong xu hướng giảm, và các yếu tố chọn mã gần như không cứu được danh mục. Né thị trường mới là thứ có tác dụng. Khi rổ vượt lại trung bình 60 phiên, chiến lược tự mua lại.
- Kết quả 3 tháng cuối theo sim.py: 0,00%, 0,00%, 0,00% → tổng 0,00%, so với rổ đều −19,71% (cả 3 tháng đều đứng ngoài).
- Đối chứng 12 tháng (trong mẫu): −33,8%, rổ đều −48,4%. Có 2 lần mua lại bị hồi giả (−4,1% và −14,6%).

### cl_3 — Động lượng 3 tháng thuần (10 mã) + cùng bộ lọc xu hướng
- Ý tưởng: khi rổ đều nằm trên trung bình 60 phiên thì mua 10 mã tăng mạnh nhất 63 phiên; nếu không thì giữ tiền mặt.
- Vì sao hợp: nếu đáy hình thành, những mã dẫn sóng hồi thường là mã có sức mạnh tương đối. Bộ lọc giữ chiến lược đứng ngoài cho tới lúc đó.
- Kết quả 3 tháng cuối theo sim.py: 0,00%, 0,00%, 0,00% → tổng 0,00%, so với rổ đều −19,71%.
- Đối chứng 12 tháng (trong mẫu): −21,1%, rổ đều −48,4%. Đây là kết quả tốt nhất, nhưng cũng là biến thể được chọn sau khi đã xem dữ liệu.

## Khuyến nghị cho 1–3 tháng tới và cảnh báo
- Ở phiên cuối, cl_2 và cl_3 đều đang báo GIỮ TIỀN MẶT. Tôi tin vào bộ lọc xu hướng hơn là vào bất kỳ cách chọn mã nào.
- Nếu thị trường tạo đáy và bật mạnh, bộ lọc sẽ vào trễ, và chiến lược có thể thua rổ đều trong 1–2 tháng đầu của sóng hồi. Đây là cái giá phải trả để né sập.
- Cả 3 chiến lược đều kiểm chứng trên một chu kỳ giảm duy nhất dài 12 tháng, không có walk-forward thật. Đây chỉ là ứng viên, chưa phải kết luận.
