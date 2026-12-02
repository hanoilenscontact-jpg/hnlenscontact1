# Đề xuất chiến lược — dữ liệu q13 (đã che)

Đoán năm (ghi trước khi phân tích, đoán bừa): 2023 — xem doan_nam.txt.

## Trạng thái thị trường
- Rổ đều: đỉnh ~109 (cuối tháng 2 của dữ liệu) → đáy ~69 (tháng 9, sụt ~37%) → hồi lên ~89–95 → 3 tháng cuối đi ngang, giật mạnh: −4,6% / +17,1% / −7,8% (rổ đều, 3 tháng cuối).
- Kiểu mã thắng (chênh lệch nhóm 20% tốt nhất trừ 20% kém nhất, 5 tháng cuối): mã ít biến động và mã gần đỉnh 1 năm thắng rõ trong tháng giảm (+6 đến +15 điểm %), thua trong tháng tăng mạnh; động lượng 6 tháng thắng 3/5 tháng; mã thanh khoản cao thua 4/5 tháng; đảo chiều 1 tháng gần như không có tác dụng.
- Kết luận: thị trường hồi phục nhưng nhiễu, chưa có xu hướng — nghiêng về mã phòng thủ/khỏe tương đối, tránh đuổi mã thanh khoản lớn.

## Chiến lược (luật chốt trước khi chạy, không chỉnh tham số sau khi xem kết quả)
Mốc đối chứng: rổ đều; và ví dụ (20 mã thanh khoản cao nhất).

### cl_1 — Biến động thấp
20 mã có độ lệch chuẩn lợi suất ngày 60 phiên thấp nhất. Trong thị trường đi ngang giật mạnh, nhóm này giảm ít hơn ở tháng xấu, chấp nhận tụt lại ở tháng bùng nổ.
- sim.py, 3 tháng cuối: −2,26% / +10,20% / −5,17% → tổng **+2,14%** (rổ đều +3,07%).

### cl_2 — Giữ đỉnh + biến động thấp
Xếp hạng tổng của (giá / đỉnh 250 phiên) và (biến động 60 phiên thấp), lấy 20 mã tốt nhất. Mã vừa giữ được gần đỉnh vừa êm là mã có dòng tiền đỡ — hợp giai đoạn hồi phục chưa xác nhận.
- sim.py, 3 tháng cuối: −2,76% / +14,61% / −7,57% → tổng **+3,01%** (rổ đều +3,07%).

### cl_3 — Động lượng 6-1 trong nhóm êm
Lãi từ 126 đến 21 phiên trước (bỏ tháng gần nhất), chỉ xét mã có biến động dưới trung vị, lấy 20 mã mạnh nhất. Bắt nhóm dẫn dắt của nhịp hồi nhưng lọc bớt mã quá giật.
- sim.py, 3 tháng cuối: −1,76% / +17,29% / −8,17% → tổng **+5,81%** (rổ đều +3,07%).

Ví dụ thanh khoản cao (đối chứng), 3 tháng cuối: tổng −1,80%.

## Kiểm tra thêm (cùng luật, 9 tháng cuối có đủ lịch sử, tính lãi kép)
| | Tổng 9 tháng cuối | Số tháng thắng rổ đều |
|---|---|---|
| Rổ đều | +20,7% | — |
| cl_1 | +28,2% | 6/9 |
| cl_2 | +30,7% | 6/9 |
| cl_3 | +29,2% | 6/9 |
| Ví dụ thanh khoản cao | +22,0% | 4/9 |

## Cảnh báo thẳng
- 3 tháng (thậm chí 9 tháng) là quá ít để kết luận; chênh lệch 3 tháng cuối so với rổ đều chỉ −0,9 đến +2,7 điểm %, nằm trong mức nhiễu. 3 chiến lược thực chất cùng một nhân tố (biến động thấp) nên không phải 3 phép thử độc lập.
- Cả ba ăn chủ yếu nhờ giảm ít hơn ở tháng xấu; nếu thị trường chuyển sang tăng mạnh một chiều, chúng sẽ tụt lại so với rổ đều (như tháng +17% vừa rồi với cl_1, cl_2).
- Phải chạy walk-forward trên nhiều năm dữ liệu trước khi dùng tiền thật. Ưu tiên nếu buộc chọn một: cl_3 (thắng ở cả tháng tăng lẫn giảm trong 3 tháng cuối), nhưng mức tin chưa cao.
