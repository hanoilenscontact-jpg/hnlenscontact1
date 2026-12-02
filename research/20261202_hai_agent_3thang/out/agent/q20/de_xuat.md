# Đề xuất chiến lược (dữ liệu q20, đã che ngày)

## Trạng thái thị trường
- Rổ đều (mua đều các mã đủ điều kiện): tăng mạnh ~4 tháng đầu (100 → 139,6), điều chỉnh sâu (→ 113), hồi về ~139 ở tháng 12, rồi yếu dần. 3 tháng cuối: +1,0% / +0,6% / −5,3%, cộng −3,7% — thị trường đi ngang rồi giảm, tâm lý xấu dần.
- Kiểu cổ phiếu thắng ở 3 tháng cuối (chênh lệch nhóm 20% tốt nhất trừ 20% kém nhất theo từng yếu tố, đo trong mẫu): mã có đà tăng trung hạn 6 tháng bỏ tháng gần nhất (+4,8 / +2,0 / +10,0 điểm %), mã sát đỉnh 120 phiên (+7,1 / +3,9 / +5,0), mã biến động thấp (+0,6 / +4,3 / +2,9). Mã thanh khoản cao nhất thua ở cả 3 tháng (−4,8 / −0,1 / −2,0).
- Diễn giải: thị trường điều chỉnh, tiền rút khỏi nhóm "nóng" thanh khoản lớn, trú ở các mã khỏe tương đối và ít dao động.

## Cách làm và giới hạn (đọc trước khi tin số)
- Đã thử đúng 3 biến thể, tham số chốt theo chuẩn thông dụng (120/20/60 phiên), không dò lưới.
- Kết quả sim.py 3 tháng cuối là **trong mẫu**: tôi chọn yếu tố sau khi đã nhìn chính 3 tháng đó, nên con số này chỉ để mô tả, không phải bằng chứng sẽ tiếp tục thắng.
- Đối chứng rộng hơn: 8 tháng có đủ 120 phiên lịch sử (tháng thứ 8–15 của dữ liệu), so với rổ đều và trung bình 200 lần chọn ngẫu nhiên 20 mã.
- 8 tháng là quá ít để kết luận thống kê. Không có ngày tháng nên không đối chiếu được với bối cảnh thật.

## cl_1.py — Sức mạnh tương đối 6-1 tháng
- Ý tưởng: xếp hạng mã theo lãi từ 120 phiên trước đến 20 phiên trước (bỏ tháng gần nhất để tránh hiệu ứng đảo chiều ngắn hạn), mua đều 20 mã cao nhất, xét lại cuối tháng.
- Vì sao hợp: trong thị trường điều chỉnh, mã giữ được đà trung hạn là mã có dòng tiền bền; yếu tố này dương ở cả 3 tháng cuối và mạnh nhất ở tháng thị trường giảm sâu nhất.
- sim.py, 3 tháng cuối (trong mẫu), sau phí: +4,08% / −0,35% / −0,85% → **+2,83%** (rổ đều −3,71%).
- 8 tháng (tháng 8–15): cộng +11,5% vs rổ đều +3,8%; thắng rổ đều 5/8 tháng.

## cl_2.py — Sát đỉnh 120 phiên
- Ý tưởng: tỉ số giá đóng cửa / giá cao nhất 120 phiên; mua 20 mã sát đỉnh nhất.
- Vì sao hợp: mã vẫn ở gần đỉnh khi thị trường điều chỉnh là mã có lực đỡ; yếu tố dương ở cả 3 tháng cuối.
- sim.py, 3 tháng cuối (trong mẫu), sau phí: +6,09% / +1,88% / −5,78% → **+1,83%** (rổ đều −3,71%).
- 8 tháng: cộng +9,4% vs rổ đều +3,8%; thắng 4/8 tháng. Rủi ro: tháng giảm mạnh nhất lại thua rổ đều (−5,8% vs −5,3%) — dễ gãy khi bán tháo lan rộng.

## cl_3.py — Đà phòng thủ (đà 6-1 tháng + biến động thấp)
- Ý tưởng: trung bình thứ hạng của đà 6-1 tháng và độ biến động 60 phiên thấp; mua 20 mã điểm cao nhất.
- Vì sao hợp: nếu thị trường tiếp tục yếu, phần biến động thấp giảm mức lỗ; phần đà giữ lại mã khỏe.
- sim.py, 3 tháng cuối (trong mẫu), sau phí: +3,50% / +2,48% / −3,13% → **+2,75%** (rổ đều −3,71%).
- 8 tháng: cộng +2,5% vs rổ đều +3,8% (thua); thắng 4/8 tháng, toàn là 4 tháng gần nhất — chỉ hợp pha thị trường yếu, kém khi thị trường tăng.

## Kết luận
- Ưu tiên cl_1 (ổn định nhất trên 8 tháng, thua ít trong tháng xấu). cl_3 là lựa chọn nếu tin thị trường tiếp tục giảm; cl_2 rủi ro nhất khi bán tháo.
- Không có bằng chứng ngoài mẫu đủ mạnh: phải chạy tiếp trên dữ liệu mới trước khi dùng thật.
