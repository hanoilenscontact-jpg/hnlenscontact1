# Đề xuất chiến lược — q24

## Trạng thái thị trường (dữ liệu 315 phiên ≈ 15 tháng, rổ đều)
- Rổ đều đi ngang–giảm cả kỳ: 99,9 → 96,6 (mốc cuối tháng đầu → cuối dữ liệu), dao động mạnh (một tháng −8,7%, một tháng +6,5%).
- 3 tháng cuối theo sim.py: rổ đều −5,22% / +4,22% / +1,80% (tổng +0,56%): một nhịp bán tháo, một nhịp hồi lan rộng, rồi tăng nhẹ.
- Kiểu cổ phiếu thắng (phần chênh của top 20 so với trung bình mã đủ điều kiện, 12 tháng có đủ dữ liệu tính tín hiệu): giá sát đỉnh 1 năm +4,4%/tháng (thắng 10/12 tháng), đà tăng 6 tháng +3,5%/tháng (11/12), biến động thấp +1,1%/tháng; THUA: mã thanh khoản cao nhất −1,8%/tháng, mã vừa tăng mạnh 1 tháng (đảo chiều ngắn hạn) −1,4%/tháng. Trong 3 tháng cuối: gần đỉnh và đà 6 tháng vẫn thắng (trừ tháng hồi lan rộng, khi mã yếu bật mạnh hơn).
- Kết luận trạng thái: thị trường đi ngang có phân hoá — tiền dồn vào nhóm mã khoẻ giữ được đà (gần đỉnh), mã thanh khoản lớn bị bán.

## Lưu ý trung thực
Số dưới đây là TRONG MẪU: tôi đã thử 7 kiểu tín hiệu trên chính 15 tháng này (bao gồm 3 tháng cuối) rồi mới chọn 3 biến thể, nên kết quả sim.py chỉ để mô tả, không phải bằng chứng là chiến lược sẽ tiếp tục thắng. Mốc đối chứng: rổ đều +0,56%; ví dụ thanh khoản cao nhất −11,30% (cùng 3 tháng). Phí 0,15% mỗi chiều đã tính.

## cl_1.py — Gần đỉnh 1 năm
- Ý tưởng: mua 20 mã có giá đóng cửa gần đỉnh cao nhất 252 phiên nhất (giá / đỉnh 1 năm), xét lại mỗi cuối tháng.
- Vì sao hợp: tín hiệu ổn định nhất trong 12 tháng đo được; trong thị trường đi ngang có phân hoá, mã đã sát đỉnh ít lực bán chốt lời/kẹp hàng phía trên và thường giữ đà.
- 3 tháng cuối (sim.py, trong mẫu): +1,04% / +2,38% / +7,55% → tổng +11,25% (rổ đều +0,56%).

## cl_2.py — Đà 6 tháng + gần đỉnh (khuyên dùng chính)
- Ý tưởng: xếp hạng mỗi mã theo lãi 6 tháng (126 phiên) và theo tỷ lệ giá/đỉnh 1 năm, cộng hai thứ hạng, lấy 20 mã cao nhất.
- Vì sao hợp: kết hợp hai tín hiệu thắng đều nhất (đà trung hạn + sức khoẻ giá hiện tại), ít phụ thuộc vào một tín hiệu đơn lẻ.
- 3 tháng cuối (sim.py, trong mẫu): +1,99% / +3,04% / +8,95% → tổng +14,50% (rổ đều +0,56%).

## cl_3.py — Gần đỉnh + biến động thấp (phòng thủ)
- Ý tưởng: cộng thứ hạng "gần đỉnh 1 năm" với thứ hạng "biến động 60 phiên thấp", lấy 20 mã; cần ≥20 phiên dữ liệu (đầu dữ liệu trả danh sách rỗng = giữ tiền).
- Vì sao hợp: nếu thị trường quay lại nhịp bán tháo như tháng −5%/−8,7%, nhóm này giảm ít hơn; đổi lại tụt hậu khi hồi lan rộng.
- 3 tháng cuối (sim.py, trong mẫu): −0,90% / +0,84% / +4,41% → tổng +4,34% (rổ đều +0,56%).

## Rủi ro chính
Đà/gần đỉnh dễ thua nặng khi thị trường đảo chiều hồi mạnh từ đáy (mã yếu bật mạnh hơn — như tháng rổ đều +4% ở trên, nơi đà 6 tháng chỉ hơn +0,3%). Cần kiểm chứng ngoài mẫu trước khi dùng tiền thật.
