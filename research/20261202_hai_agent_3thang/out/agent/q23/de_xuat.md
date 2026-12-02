# Đề xuất chiến lược — dữ liệu q23 (15 tháng, đã che)

## Trạng thái thị trường
- Khoảng dữ liệu: 15 tháng (315 phiên). Rổ đều cả kỳ: 100 → 90,5 (khoảng −10%); thị trường đi ngang-yếu, có 3 cú sập tháng (−7,6%, −5,3%, −8,5%).
- 3 tháng cuối (3 tháng giữ danh mục mà sim.py chấm): rổ đều +6,3%, −3,5%, +0,5% (tổng +3,0%). Biến động ngày thấp (~0,8%/ngày, thấp nhất cả kỳ), phân tán giữa các mã cao (độ lệch lãi tháng giữa các mã 10–14%) → thị trường "chọn mã", không phải sóng chung.
- Kiểu cổ phiếu đang thắng (tương quan thứ hạng tín hiệu ↔ lãi tháng sau, 3 tháng cuối): giá gần đỉnh 60 phiên (+0,08 / +0,20 / +0,20 — dương 13/14 tháng của cả kỳ), đà tăng 120 phiên (−0,01 / +0,49 ở tháng cuối), mã thanh khoản thấp hơn nhỉnh hơn mã thanh khoản cao. Mã thanh khoản cao nhất (file ví dụ) thua rổ: +0,3% so với +3,0%. Mã biến động thấp thắng ở đầu kỳ nhưng đã mất tác dụng tháng cuối.

## Chiến lược (luật chốt trước khi chạy sim.py, không chỉnh sau khi xem kết quả)
| | Ý tưởng | Vì sao hợp hiện tại | 3 tháng cuối theo sim.py (sau phí 0,15%/chiều) |
|---|---|---|---|
| **cl_1** Gần đỉnh 60 phiên | 20 mã đủ điều kiện có giá đóng cửa gần đỉnh cao nhất 60 phiên nhất; xét lại cuối mỗi tháng. Tức mua mã đang mạnh hơn thị trường, tránh mã đang bị bán. | Tín hiệu bền nhất cả kỳ (dương 13/14 tháng); thị trường ngang-yếu nên tiền dồn vào ít mã khỏe, mã khỏe giữ được đà. | **+10,95% / −0,38% / +4,72% → tổng +15,75%** (rổ đều +3,02%) |
| **cl_2** Xu hướng êm | Cộng điểm thứ hạng 3 yếu tố: gần đỉnh 60 phiên + lãi 120 phiên (bỏ 20 phiên gần nhất) + biến động thấp 60 phiên; lấy 20 mã điểm cao nhất. Mua mã tăng đều, ít giật. | Giữ đà tăng nhưng giảm rủi ro lúc thị trường sập (tháng xấu thua ít hơn cl_1); biến động thấp đỡ đòn ở tháng −3,5%. | **+10,97% / +2,16% / +3,87% → tổng +17,76%** (rổ đều +3,02%) |
| **cl_3** Gần đỉnh, mã nhỏ | Chỉ xét nửa có thanh khoản 20 phiên dưới trung vị, rồi lấy 20 mã gần đỉnh 60 phiên nhất. | Mã thanh khoản thấp đang nhỉnh hơn mã lớn; kết hợp với tín hiệu gần đỉnh. | **+10,50% / −1,81% / +3,56% → tổng +12,36%** (rổ đều +3,02%) |

Mốc đối chứng (3 tháng cuối): rổ đều +3,02%; chọn ngẫu nhiên 20 mã (TB 300 lần) +2,1%; file ví dụ (thanh khoản cao nhất) +0,31%.

## Kiểm tra thêm trên 9 tháng trước đó (tháng 4–12 của dữ liệu, cùng bộ máy sim.py)
| | Tích lũy 9 tháng | Số tháng thắng rổ | Số tháng thắng ngẫu nhiên (cả 12 tháng) |
|---|---|---|---|
| cl_1 | +18,3% | 7/9 | 10/12 |
| cl_2 | +12,9% | 8/9 | 11/12 |
| cl_3 | +4,1% | 8/9 | 11/12 |
| rổ đều | −6,6% | — | — |
| ngẫu nhiên | −7,6% | — | — |

## Cảnh báo trung thực (phải đọc)
- **Tất cả số trên là "trong mẫu"**: tôi chọn yếu tố sau khi xem bảng tương quan của cả 14 tháng (đã nhìn cả 3 tháng cuối). Số lần thử: 12 yếu tố được sàng, 3 chiến lược được viết và chạy, không chỉnh thêm. Không có khoảng nào thật sự ngoài mẫu.
- Dữ liệu chỉ 15 tháng → không làm được walk-forward train 3 năm → test 1 năm như luật. 3 tháng, thậm chí 12 tháng, quá ngắn để kết luận; thắng 7–8/9 tháng là dấu hiệu, chưa phải bằng chứng.
- Đà tăng/gần đỉnh hay gãy đột ngột khi thị trường đảo chiều mạnh (bắt đáy tăng mạnh thì mã yếu bật nhanh hơn). cl_2 là lựa chọn ưu tiên vì vừa tốt nhất 3 tháng cuối vừa ít lệ thuộc một yếu tố.
- Chưa tính trượt giá/khả năng khớp lệnh ở mã thanh khoản thấp (ảnh hưởng nhất tới cl_3).
