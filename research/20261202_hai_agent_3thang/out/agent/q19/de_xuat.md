# Đề xuất chiến lược (q19)

Năm đoán (ghi trước khi phân tích): xem doan_nam.txt.

## Trạng thái thị trường (dữ liệu 15 tháng, đã che)
- Rổ đều tăng mạnh nửa đầu (≈102 → 163 ở cuối tháng thứ 7), rồi điều chỉnh về ≈132, hồi lại lên ≈162 rồi đi ngang, và tháng cuối giảm −7,6%. Tức là: sau một nhịp tăng dài, thị trường đang ở vùng đỉnh cũ, đi ngang rồi gãy xuống trong tháng gần nhất.
- Kiểu cổ phiếu thắng (chênh lệch nhóm 20% cao nhất trừ nhóm 20% thấp nhất theo từng yếu tố, đo từng tháng):
  - "Gần đỉnh 1 năm" (giá hiện tại / giá cao nhất 250 phiên) dương ở cả 3 tháng cuối (+5,5 / +1,8 / +6,3 điểm %) và 9/12 tháng đo được — tín hiệu ổn định nhất.
  - Biến động thấp và biên độ ngày hẹp thắng rõ trong tháng giảm cuối (+7,9 và +11,5 điểm %), nhưng thua ở tháng trước đó → tính phòng thủ, chỉ có tác dụng khi thị trường giảm.
  - Đà tăng 6 tháng/12 tháng yếu và đổi dấu; mã thanh khoản cao thua ở 2/3 tháng cuối.
- Lưu ý: 3 tháng là mẫu rất nhỏ, các chênh lệch nhóm đổi dấu liên tục; mọi kết luận dưới đây là giả thuyết, không phải bằng chứng.

## Cách thử
3 chiến lược, tham số chốt một lần trước khi chạy sim.py, KHÔNG chỉnh lại sau khi xem kết quả (tổng số biến thể đã chạy: 3). Mốc đối chứng: rổ đều (sim.py) và 300 danh mục 20 mã chọn ngẫu nhiên trong các mã đủ điều kiện, cùng cách xét lại hàng tháng và cùng phí (3 tháng cuối: trung vị −7,80%, khoảng 10%–90%: −11,27% đến −2,81%).

## cl_1.py — Gần đỉnh 1 năm
- Ý tưởng: mua 20 mã đủ điều kiện có giá sát mức cao nhất 250 phiên nhất (cần ≥ 60 phiên lịch sử). Mã gần đỉnh là mã đang có cầu mạnh, ít người kẹt hàng phía trên.
- Vì sao hợp: đây là yếu tố duy nhất thắng đều ở cả 3 tháng cuối.
- Kết quả 3 tháng cuối (sim.py, sau phí): −0,94% / −0,95% / −6,71%, tổng **−8,46%** so với rổ đều −5,93%; ngẫu nhiên: xếp ở mức 40% (thua trung vị ngẫu nhiên). Nhóm 20% gần đỉnh thắng, nhưng 20 mã sát đỉnh nhất thì không — tín hiệu không đủ mạnh khi chỉ lấy phần ngọn.

## cl_2.py — Xu hướng êm (gần đỉnh + biến động thấp)
- Ý tưởng: xếp hạng cộng hai yếu tố: gần đỉnh 250 phiên và độ lệch chuẩn lãi ngày 60 phiên thấp; lấy 20 mã tổng hạng cao nhất. Giữ mã đang trong xu hướng nhưng loại mã đi lên kiểu giật mạnh.
- Vì sao hợp: thị trường vừa gãy sau giai đoạn đi ngang ở vùng đỉnh — kết hợp yếu tố ổn định nhất (gần đỉnh) với yếu tố phòng thủ thắng trong tháng giảm.
- Kết quả 3 tháng cuối (sim.py, sau phí): +0,61% / −2,38% / −3,89%, tổng **−5,60%** so với rổ đều −5,93%; ngẫu nhiên: xếp ở mức 74%. Tốt nhất trong 3, chủ yếu nhờ giảm ít hơn trong tháng cuối; thua rổ đều ở 2/3 tháng.

## cl_3.py — Biên độ hẹp trong xu hướng lên
- Ý tưởng: trong các mã có giá trên trung bình 60 phiên, lấy 20 mã có biên độ ngày (cao − thấp)/giá đóng cửa trung bình 20 phiên nhỏ nhất (nếu không đủ 20 mã trên trung bình thì lấy cả rổ).
- Vì sao hợp: biên độ hẹp là yếu tố thắng mạnh nhất trong tháng giảm vừa rồi; lọc "trên trung bình 60 phiên" để tránh mua mã đang rơi.
- Kết quả 3 tháng cuối (sim.py, sau phí): −0,01% / −3,05% / −4,58%, tổng **−7,50%** so với rổ đều −5,93%; ngẫu nhiên: xếp ở mức 54% (≈ trung vị).

## Nhận định thẳng
- Không chiến lược nào thắng rổ đều một cách thuyết phục ở 3 tháng cuối; chỉ cl_2 nhỉnh hơn (+0,33 điểm %), nằm trong vùng nhiễu của mốc ngẫu nhiên.
- Nếu phải chọn một để chạy tiếp 1–3 tháng tới: **cl_2**, vì nó có cả xu hướng lẫn phòng thủ — hợp với thị trường vừa gãy khỏi vùng đỉnh. Nhưng cần ghi rõ: đây là chọn sau khi đã thấy kết quả 3 tháng (3 biến thể), nên là kết quả trong mẫu, không phải bằng chứng; phải chờ dữ liệu mới để kiểm chứng.
