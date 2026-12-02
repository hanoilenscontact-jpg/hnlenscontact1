# Đề xuất chiến lược — q06

## Trạng thái thị trường (dữ liệu 15 tháng, 315 phiên, 582 mã, chỉ 28–97 mã đủ điều kiện mỗi tháng)
- Thị trường giá xuống kéo dài: rổ đều tụt từ 98,6 xuống 52,4 (khoảng −47% trong 15 tháng); 11/15 tháng âm, có 4 tháng mất 11–18%.
- 3 tháng cuối (tháng được chấm): −6,6% / +12,5% / −2,1% (rổ đều). Đây là vùng đi ngang tạo đáy, biến động mạnh (độ lệch chuẩn lãi ngày của rổ 1,3–2,0%), chưa xác nhận xu hướng tăng: ở cả 9 mốc xét gần nhất rổ đều vẫn dưới đường trung bình 100 phiên hoặc trung bình 20 phiên < 50 phiên.
- Kiểu mã thắng (top 20% theo từng yếu tố trừ trung bình rổ, đo ở 12 mốc cuối tháng có đủ lịch sử, đây là số TRONG MẪU, chỉ để mô tả):
  - Cả giai đoạn: mã ít biến động (+3,1%/tháng, đúng 8/12 tháng), beta thấp (+3,0%, 8/12), sức mạnh 6 tháng bỏ tháng gần nhất (+3,1%, 7/12), gần đỉnh 1 năm (+1,5%). Mã có thanh khoản bùng đột ngột thua (−1,5%, chỉ 2/12 tháng thắng); mã vừa giảm mạnh 5 phiên tiếp tục thua (−2,3%).
  - 3 tháng cuối: lẫn lộn. Tháng hồi +12,5% thì mã beta cao, giảm sâu thắng; hai tháng còn lại mã ít biến động/beta thấp thắng. Ít biến động là yếu tố duy nhất vẫn dương trung bình (+2,3%/tháng).

## Chiến lược (luật chốt trước khi chạy sim.py; mỗi chiến lược 10 mã, xét lại cuối tháng, chia đều)

### cl_1.py — Phòng thủ: ít biến động + mạnh tương đối 6 tháng
- Ý tưởng: xếp hạng mỗi mã theo (a) độ biến động lãi ngày 63 phiên (thấp = tốt) và (b) lãi từ 126 đến 21 phiên trước; cộng hai hạng, lấy 10 mã cao nhất.
- Vì sao hợp: trong thị trường giá xuống/tạo đáy, mã ít biến động và giữ giá tốt là hai yếu tố bền nhất suốt giai đoạn; bỏ tháng gần nhất để tránh nhiễu đảo chiều ngắn hạn.
- Kết quả sim.py (3 tháng cuối, sau phí): −3,87% / +9,35% / +0,89% → **+6,06%** so với rổ đều +2,94%.

### cl_2.py — Gần đỉnh 1 năm, loại mã bùng thanh khoản
- Ý tưởng: 10 mã có giá gần đỉnh 252 phiên nhất, sau khi loại 1/3 mã có thanh khoản 10 phiên tăng vọt nhiều nhất so với 60 phiên và loại mã giảm >30% trong 63 phiên.
- Vì sao hợp: mã chịu được cả đợt giảm mà vẫn gần đỉnh là mã có lực đỡ; mã bùng thanh khoản trong giai đoạn này thường là bị bán tháo/xả hàng (yếu tố thua 10/12 tháng).
- Kết quả sim.py: −2,86% / +9,92% / −2,04% → **+4,59%** so với rổ đều +2,94%.

### cl_3.py — Chuyển trạng thái (beta thấp khi thị trường xấu, beta cao khi hồi phục)
- Ý tưởng: nếu rổ đều trên trung bình 100 phiên VÀ trung bình 20 phiên > 50 phiên thì chọn mã beta cao + giảm sâu nhất (đón hồi phục); ngược lại chọn mã beta thấp + gần đỉnh.
- Vì sao hợp: thị trường đang ở vùng có thể đảo chiều; chiến lược tự chuyển sang tấn công khi xu hướng tăng được xác nhận, thay vì đoán đáy.
- Kết quả sim.py: −7,13% / +6,50% / −1,36% → **−2,44%** so với rổ đều +2,94%. Lưu ý: bộ chuyển chưa bật lần nào trong dữ liệu (luôn ở trạng thái "xấu"), nên đây thực chất là phiên bản beta thấp; nó thua ở tháng hồi +12,5%.

## Đối chứng và cảnh báo
- Mốc so sánh 3 tháng cuối: rổ đều +2,94% (không phí); 10 mã ngẫu nhiên (500 lần) trung vị +0,8%, 90% các lần ≤ +6,5%; mom.py (20 mã tăng mạnh 3 tháng) −0,71%; vi_du (20 mã thanh khoản cao) +0,51%.
- cl_1 +6,06% chỉ ngang mức tốt nhất 10% của chọn ngẫu nhiên → **chưa có ý nghĩa thống kê** với 3 tháng.
- Kiểm tra dài hơn, 9 tháng (mốc phiên 131 → cuối dữ liệu, TRONG MẪU vì tôi đã xem bảng yếu tố trên cùng giai đoạn): cl_1 −7,3%, cl_3 −11,0%, cl_2 −17,2%, mom.py −28,0%, rổ đều −31,3%, ngẫu nhiên 10 mã trung vị −35,5%. Cả ba đều giảm lỗ rõ so với rổ trong thị trường xuống, nhưng vẫn lỗ tuyệt đối.
- Số lần thử: 3 chiến lược + 2 mốc có sẵn, không chỉnh tham số sau khi xem kết quả. Rổ nhỏ (28–68 mã đủ điều kiện), chỉ 15 tháng: mọi kết luận đều yếu.
- Ưu tiên nếu chỉ chọn một: cl_1. Rủi ro chính: nếu thị trường bật tăng mạnh (như tháng +12,5%), cả ba chiến lược phòng thủ sẽ thua rổ.
