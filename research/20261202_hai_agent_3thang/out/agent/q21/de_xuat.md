# Đề xuất chiến lược (dữ liệu đã che, 315 phiên ≈ 15 tháng)

## Trạng thái thị trường
- Rổ đều: sụt mạnh ở đầu dữ liệu (đỉnh 103,6 ở phiên 1, đáy 67,6 ở phiên 33), hồi lên rồi đi ngang trong vùng 87–97 suốt khoảng 10 tháng, có hai nhịp giảm (−7,6% tháng kết thúc phiên 197, −5,3% tháng kết thúc phiên 253).
- 3 tháng cuối (phiên 253→314): rổ đều −0,33% / +1,38% / +1,65%, cộng lại +2,72%. Đây là pha hồi nhẹ: tỷ lệ mã đủ điều kiện nằm trên trung bình 50 phiên tăng từ 23% lên 74%, độ biến động của rổ giảm về khoảng 14%/năm.
- Kiểu cổ phiếu đang thắng: mã đi theo xu hướng, đặc biệt là mã nằm sát đỉnh 120 phiên và mã tăng mạnh trong 60 phiên. Nhóm 20% mã tốt nhất trừ nhóm 20% kém nhất: "gần đỉnh 120 phiên" +4,8 điểm %/tháng, "giá so với trung bình 50 phiên" +7,1 điểm %/tháng (trung bình 3 tháng cuối). Mã thanh khoản cao lại thua. Riêng tháng cuối, nhóm đà ngắn hạn (5–20 phiên) quay đầu, nghĩa là có rủi ro đảo chiều.
- Trên cả 12 tháng đo được (phiên 67→314), "gần đỉnh 120 phiên" là yếu tố ổn định nhất: chênh lệch dương 9/12 tháng, trung bình +3,9 điểm %/tháng. Tôi đã so 10 yếu tố (không có ngưỡng phạt cho số lần thử), nên đây vẫn là một con số chọn từ nhiều phép so.

## Chiến lược (phí 0,15% mỗi chiều, xét lại danh mục cuối mỗi tháng, tối đa 20 mã chia đều)

| Chiến lược | 3 tháng cuối theo sim.py (từng tháng) | Tổng 3 tháng | 9 tháng trước đó (phiên 67→253, để đối chứng) |
|---|---|---|---|
| cl_1 Gần đỉnh 120 phiên | +2,16% / +7,09% / +4,92% | **+14,79%** | +8,9% (rổ +4,4%), thắng rổ 5/9 tháng |
| cl_2 Đà tăng 60 phiên, bỏ 5 phiên gần nhất | +2,13% / +5,08% / +0,95% | +8,33% | +2,6% (rổ +4,4%), thắng rổ 6/9 tháng |
| cl_3 Gần đỉnh + biến động thấp | +3,69% / +0,53% / +2,83% | +7,19% | −0,8% (rổ +4,4%), thắng rổ 5/9 tháng |
| Rổ đều (mốc) | −0,33% / +1,38% / +1,65% | +2,72% | +4,4% |
| Ví dụ mẫu: 20 mã thanh khoản cao nhất (mốc) | +1,48% / −1,51% / −2,29% | −2,34% | — |

**cl_1: Gần đỉnh 120 phiên.** Chọn 20 mã đủ điều kiện có giá đóng cửa sát nhất với giá cao nhất của 120 phiên gần nhất. Đây là cách bám mã dẫn dắt mà không phụ thuộc vào độ lớn mức tăng. Chiến lược hợp thị trường hiện tại vì pha hồi đang lan rộng (độ phủ tăng lên 74%) và nhóm mã dẫn dắt đã thắng 9/12 tháng. Tiêu chí này không bị đảo chiều tháng cuối như đà ngắn hạn: tháng cuối chỉ hòa 0,0 điểm %.

**cl_2: Đà tăng 60 phiên, bỏ 5 phiên gần nhất.** Chọn 20 mã có mức tăng mạnh nhất từ 60 phiên trước tới 5 phiên trước. Việc bỏ tuần gần nhất là để tránh mua đúng lúc giá vừa vọt lên rồi quay đầu. Đà trung hạn 60 phiên dương 10/12 tháng, và chiến lược này né được phần nào nhịp đảo chiều của đà ngắn hạn ở tháng cuối.

**cl_3: Gần đỉnh và biến động thấp.** Cộng thứ hạng "gần đỉnh 120 phiên" với thứ hạng "biến động 60 phiên thấp" rồi lấy 20 mã điểm cao nhất. Đây là bản phòng thủ của cl_1, dùng khi pha hồi bị gãy: tháng tệ nhất ở 9 tháng trước là −4,7%, so với −7,8% của cl_1. Phù hợp nếu sau tháng cuối, nhóm đà ngắn hạn tiếp tục bị bán ra.

## Cảnh báo (đọc trước khi dùng)
- Kết quả 3 tháng cuối là **trong mẫu**: tôi chọn yếu tố sau khi đã nhìn cả 15 tháng, kể cả 3 tháng này. Con số +14,79% chỉ mô tả, không phải bằng chứng sẽ thắng tiếp.
- Ở 9 tháng trước đó, lợi thế yếu hơn nhiều. Chỉ cl_1 hơn rổ đều (+8,9% so với +4,4%), cl_2 và cl_3 thua rổ. Cả ba đều thắng rổ khoảng 5–6/9 tháng, không khác nhiều so với tung đồng xu.
- 15 tháng dữ liệu không đủ để chạy walk-forward chuẩn (train 3 năm → test 1 năm). Cần kiểm chứng trên dữ liệu mới trước khi dùng tiền thật. Nếu chỉ chọn một chiến lược, chọn cl_1.
