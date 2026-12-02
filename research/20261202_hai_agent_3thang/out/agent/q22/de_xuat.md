# Đề xuất chiến lược (dữ liệu đã che, 315 phiên ≈ 15 tháng)

## Trạng thái thị trường
- Rổ đều 3 tháng cuối (3 kỳ cuối tháng gần nhất): +2,17%, −8,52%, +1,02% → tổng −5,58%. Tháng giữa là cú giảm mạnh, biến động năm hoá ~32% (gấp hơn 2 lần các tháng êm ~12–14%); tháng cuối hồi nhẹ, biến động thấp lại. Toàn 15 tháng thị trường đi ngang, đỉnh ~117 (giữa kỳ), cuối kỳ ~101.
- Trạng thái: giai đoạn điều chỉnh / đi ngang nhiều nhiễu, sau cú sập đang hồi yếu.
- Kiểu cổ phiếu thắng (top 20 so với rổ đều, 3 tháng cuối, trước phí): beta thấp (+3,0%/tháng), giá sát đỉnh 1 năm (+2,1%), tăng mạnh 1 tháng qua (+1,8%), biến động thấp (+1,0%). Kiểu thua: biến động cao (−1,6%), thanh khoản lớn nhất (−1,8%), mua mã vừa giảm mạnh/đảo chiều 1 tháng (−2,5%).
- Ba nhóm thắng này cũng thắng ở phần lớn 6 tháng trước đó (sát đỉnh 1 năm: 8/9 tháng dương; beta thấp 7/9; đà 1 tháng 7/9, tháng 132–293), nên đây không chỉ là hiện tượng 3 tháng.

## Chiến lược
1. **cl_1 — Sát đỉnh + beta thấp.** Xếp hạng mỗi mã theo (giá/đỉnh 250 phiên) và (beta 60 phiên với rổ đều), cộng hạng, lấy 20 mã tốt nhất. Hợp trạng thái hiện tại vì thị trường còn rủi ro giật mạnh: mã mạnh tương đối nhưng ít nhạy với thị trường giữ được tiền trong tháng sập.
   Kết quả sim.py (3 tháng cuối, sau phí): +4,17%, −3,57%, +0,75% → **+1,22%** (rổ đều −5,58%).
2. **cl_2 — Sát đỉnh 1 năm.** 20 mã có giá gần đỉnh 250 phiên nhất. Tín hiệu đơn giản, ổn định nhất trong các tháng có thể đo (8/9 tháng thắng rổ), dòng tiền đang dồn vào mã khỏe tương đối.
   Kết quả: +4,96%, −4,73%, +0,52% → **+0,50%**.
3. **cl_3 — Đà 1 tháng, loại mã biến động cao.** Trong nửa rổ có biến động 60 phiên thấp hơn trung vị, lấy 20 mã tăng mạnh nhất 21 phiên. Thị trường đang thưởng đà ngắn hạn và phạt mã biến động cao/bắt đáy.
   Kết quả: +4,94%, −5,79%, +1,01% → **−0,14%**.

Mốc đối chứng (cùng 3 tháng): ví dụ 20 mã thanh khoản cao nhất −10,71%; 500 lần chọn ngẫu nhiên 20 mã: trung bình −6,14%, 95% phân vị −1,43% (cl_1/cl_2/cl_3 vượt 99,4% / 99% / 98,4% số lần ngẫu nhiên).

## Cảnh báo (đọc trước khi tin)
- Kết quả trên là **trong mẫu**: chính 3 tháng này đã dùng để chọn kiểu cổ phiếu (12 tín hiệu đã thử, chọn 3). Con số chỉ để mô tả, không phải bằng chứng sẽ tiếp tục thắng.
- Thắng chủ yếu nhờ ít giảm ở tháng sập; ở 2 tháng tăng/hồi, cl_1 và cl_2 không hơn rổ (tháng cuối còn thua nhẹ). Nếu thị trường chuyển sang hồi mạnh, nhóm beta thấp nhiều khả năng tụt lại.
- Lịch sử để kiểm tra chỉ có 9 tháng → không đủ để kiểm định thống kê nghiêm túc; cần chạy trên dữ liệu mới (out-of-sample) trước khi dùng tiền thật.
