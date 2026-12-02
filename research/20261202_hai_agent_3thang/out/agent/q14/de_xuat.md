# Đề xuất chiến lược chọn mã (dữ liệu che, 15 tháng)

Đoán năm (ghi trước khi phân tích, ở doan_nam.txt): 2021, đoán bừa.

## Thị trường 3 tháng cuối đang ở trạng thái nào
- Rổ đều (mua đều mọi mã đủ điều kiện) theo 3 tháng sim.py xét: -4,24%, -2,05%, +7,02%, cộng lại +0,37%. Trước đó là một tháng tăng +17% rồi một tháng giảm -7,8%. Tức là thị trường đi ngang và điều chỉnh sau đợt tăng mạnh, rồi bật lại ở tháng cuối.
- Thanh khoản co lại: số mã đủ điều kiện mua giảm từ 72–73 xuống còn 48–57 mã.
- Nhóm đang thắng là **cổ phiếu dẫn dắt**, tức mã có giá đang gần đỉnh 1 năm và đã tăng tốt trong 3 tháng trước đó. "Độ tương quan thứ hạng" (IC: mã xếp hạng tín hiệu cao thì tháng sau có lãi cao không, +1 là khớp hoàn toàn) trung bình 3 tháng cuối: gần đỉnh 1 năm +0,30; đà tăng 60 phiên bỏ 20 phiên gần nhất +0,26. Tính trên cả 14 tháng thì các con số tương ứng là +0,17 và +0,10.
- Mua mã thanh khoản cao nhất (file ví dụ, dùng làm đối chứng) thì thua: -0,51% trong 3 tháng cuối.
- Có một trường hợp tín hiệu này sai, cần nhớ: tháng hồi phục mạnh hình chữ V sau đợt giảm khoảng 25% (tháng giữ thứ 6, rổ đều +15,3%). Tháng đó mã giảm sâu và mã biến động mạnh bật mạnh nhất. Nhóm đà tăng thua rổ 4–6 điểm %.

## Các chiến lược (mỗi tháng, ở phiên cuối tháng, mua đều 20 mã; phí 0,15% mỗi chiều)
| | Ý tưởng | Vì sao hợp lúc này | 3 tháng cuối theo sim.py (từng tháng; tổng) |
|---|---|---|---|
| cl_1 | Gần đỉnh 1 năm: lấy giá đóng cửa chia cho giá cao nhất 250 phiên, chọn 20 mã sát đỉnh nhất. | Thị trường đi ngang hoặc giảm thì tiền tập trung vào mã khỏe, ít bị bán tháo. Đây là tín hiệu mạnh nhất cả trong 3 tháng cuối lẫn cả 14 tháng. | +1,80 / +0,65 / +8,67%; **+11,34%** (rổ đều +0,37%) |
| cl_2 | Đà tăng trung hạn: lãi từ phiên t-80 đến t-20 (khoảng 3 tháng, bỏ tháng gần nhất để tránh nhịp đảo chiều ngắn), chọn 20 mã cao nhất. | Đà tăng 3 tháng có IC dương ở cả 3 tháng cuối. | +0,54 / +1,77 / +8,85%; **+11,38%** |
| cl_3 | Đà tăng "êm": lấy trung bình thứ hạng của 3 tiêu chí (gần đỉnh 1 năm, đà tăng như cl_2, biến động 20 phiên thấp), chọn 20 mã cao nhất. | Giữ phần dẫn dắt nhưng tránh mã giật mạnh. Biến động thấp thắng ở các tháng giảm, nên giúp giảm lỗ khi thị trường còn điều chỉnh. | +3,99 / -0,46 / +8,84%; **+12,66%** |

Kiểm tra thêm trên cả 14 tháng giữ có dữ liệu (cùng bộ mô phỏng, luật cố định, không chỉnh tham số):
- cl_1 tổng +25,2%, thắng rổ đều 12/14 tháng.
- cl_2 tổng +12,5%, thắng rổ đều 10/14 tháng.
- cl_3 tổng +28,2%, thắng rổ đều 9/14 tháng.
- Đối chứng cùng 14 tháng: rổ đều -0,6%. cl_1 và cl_3 cao hơn cả 200 lần chọn ngẫu nhiên 20 mã. cl_2 cao hơn 98% số lần đó.
- Tháng hồi phục chữ V (tháng giữ thứ 6) cả 3 chiến lược đều thua rổ đều khoảng 4–5 điểm %.
- Code kiểm tra: kiem_toan_ky.py.

## Cảnh báo trung thực
- **Mọi con số trên là "trong mẫu".** Tôi chọn 3 tín hiệu này sau khi xem bảng IC của 10 tín hiệu trên chính dữ liệu này (phan_tich.py). Vì vậy kết quả đẹp một phần do chọn lọc, chưa phải bằng chứng sẽ thắng tiếp.
- Chỉ có 15 tháng của khoảng 50–80 mã, không đủ dài để chạy walk-forward (train 3 năm, test 1 năm).
- Nếu chỉ chọn một chiến lược, tôi chọn **cl_1** vì đơn giản nhất và thắng rổ đều nhiều tháng nhất (12/14).
- Rủi ro chính: một nhịp hồi phục chữ V sau giảm sâu. Khi đó cả 3 chiến lược sẽ thua rổ đều.
