# Đề xuất chiến lược – bộ dữ liệu q07 (đã che)

Đoán năm (ghi trước khi phân tích, xem doan_nam.txt): 2023 – đoán bừa. Sau khi xem dữ liệu thì thấy đoán này nhiều khả năng SAI: rổ đều giảm liên tục từ 100 xuống 43 trong 15 tháng, giống một năm thị trường sập (kiểu 2008 hoặc 2022) hơn là năm hồi phục.

## 1. Trạng thái thị trường
- Khoảng áp dụng: toàn bộ 15 tháng dữ liệu (315 phiên). Rổ đều (chia tiền đều cho mọi mã đủ điều kiện) đi từ 100 xuống 43,3, tức giảm 57%.
- 3 tháng cuối (tháng 13–15 của dữ liệu): rổ đều −2,3%, −17,5%, −13,9%, cộng dồn −30,6%. Thị trường giảm mạnh và đang tăng tốc giảm.
- Số mã đủ điều kiện mua chỉ còn khoảng 30–44 mã (đầu kỳ 73 mã), nên thanh khoản đang cạn dần.
- Kiểu cổ phiếu thắng: trong các tháng giảm, nhóm ÍT BIẾN ĐỘNG (giá ít dao động hằng ngày), ít nhạy với thị trường (beta thấp, tức thị trường giảm 1% thì mã này giảm ít hơn 1%), giá còn gần đỉnh 1 năm và có đà tăng 1 tháng thắng rất xa. Ví dụ tháng 15: nhóm 20% ít biến động nhất hơn nhóm 20% biến động nhất 35 điểm %. Tháng 14: hơn 14 điểm %.
- Ngoại lệ phải nhớ: trong các đợt hồi giữa thị trường giảm (tháng 9 +6,0% và tháng 11 +12,5%) thì ngược lại, mã biến động mạnh và beta cao thắng. Thị trường vừa giảm 30% trong 3 tháng nên rủi ro bị một nhịp hồi mạnh như vậy là có thật.

## 2. Các chiến lược (mỗi chiến lược giữ tối đa 10 mã, chia đều tiền, xét lại cuối mỗi tháng)

### cl_1.py – Phòng thủ ít biến động
- Ý tưởng: chọn 10 mã đủ điều kiện có độ biến động lãi ngày thấp nhất trong 63 phiên gần nhất (khoảng 3 tháng).
- Vì sao hợp lúc này: trong thị trường giảm mạnh, mã ít biến động mất ít hơn hẳn, và kiểu này đã thắng rổ ở cả 3 tháng cuối.
- Kết quả sim.py, 3 tháng cuối (tháng 13–15): −2,19%, −7,24%, −3,77%. Tổng −12,70%, rổ đều −30,59%.

### cl_2.py – Sức bền (gần đỉnh + đà tăng + ít biến động)
- Ý tưởng: xếp hạng mỗi mã theo 3 tiêu chí: giá gần đỉnh 250 phiên, lãi 21 phiên cao, biến động 63 phiên thấp. Cộng 3 hạng lại và lấy 10 mã điểm cao nhất.
- Vì sao hợp lúc này: các mã giữ được giá khi cả thị trường sập thường là mã có người mua đỡ. Cả 3 tiêu chí đều thắng ở 2 tháng cuối.
- Kết quả sim.py, 3 tháng cuối (tháng 13–15): −4,52%, −6,40%, −6,18%. Tổng −16,15%, rổ đều −30,59%.

### cl_3.py – Lọc xu hướng + phòng thủ (có thể đứng ngoài)
- Ý tưởng: nếu rổ đều đang dưới trung bình 50 phiên VÀ rổ giảm trong 21 phiên qua thì không mua gì, giữ tiền mặt (hàm trả về danh sách rỗng, sim tính lãi bằng 0). Ngược lại thì mua như cl_1.
- Vì sao hợp lúc này: xu hướng đang giảm rõ ràng, nên đứng ngoài tránh được phần lớn mức giảm.
- Kết quả sim.py, 3 tháng cuối (tháng 13–15): −2,19%, −0,15% (phí bán ra), 0,00%. Tổng −2,34%, rổ đều −30,59%.
- Lưu ý: cl_3 thắng chủ yếu nhờ ĐỨNG NGOÀI chứ không nhờ chọn mã giỏi. Nó bỏ lỡ cả hai nhịp hồi (tháng 9 được 0% so với rổ +6,0%, tháng 11 được −0,1% so với rổ +12,5%).

## 3. Kiểm tra thêm: từng tháng, tháng 3–15 của dữ liệu (13 tháng, sau phí 0,15% mỗi chiều)
Mã chạy kiểm tra: kiemtra_tung_thang.py.

| Tháng | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | Tổng 13 tháng | Số tháng thắng rổ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rổ đều | +7.5 | −2.8 | −11.0 | −3.9 | −7.7 | −17.9 | +6.0 | −6.6 | +12.5 | −2.1 | −2.3 | −17.5 | −13.9 | −48.7 | – |
| cl_1 | +8.6 | +1.4 | −6.8 | −2.5 | −8.1 | −12.9 | −0.4 | −1.2 | +8.8 | −1.0 | −2.1 | −7.2 | −3.8 | −25.9 | 10/13 |
| cl_2 | +8.7 | +1.2 | −8.4 | −1.5 | −2.6 | −12.3 | +0.4 | −5.9 | +6.4 | −2.3 | −4.5 | −6.4 | −6.2 | −30.2 | 9/13 |
| cl_3 | 0.0 | +1.3 | −6.8 | −0.1 | 0.0 | 0.0 | 0.0 | −1.3 | −0.1 | −1.0 | −2.1 | −0.1 | 0.0 | −10.1 | 10/13 |
| Mốc: đà tăng 63 phiên (mom.py) | 0.0 | −0.4 | −10.6 | −2.9 | −7.1 | −13.6 | +4.5 | −6.2 | +10.0 | −3.8 | −3.6 | −20.4 | −17.0 | −54.2 | 6/13 |
| Mốc: thanh khoản cao (ví dụ) | +12.6 | −4.8 | −13.1 | −4.1 | −6.9 | −19.2 | +5.8 | −5.7 | +10.1 | −3.1 | +0.5 | −20.2 | −16.8 | −52.4 | 4/13 |

## 4. Cảnh báo trung thực
- Số lần thử: 3 chiến lược, viết một lần và không chỉnh tham số (63/21/250 phiên, 10 mã, MA50). Tuy vậy, tôi chọn hướng phòng thủ SAU KHI đã xem bảng yếu tố của cả 15 tháng, kể cả 3 tháng cuối. Vì vậy mọi con số ở trên là TRONG MẪU: chỉ dùng để mô tả, không phải bằng chứng là chiến lược sẽ tiếp tục thắng.
- Không có chiến lược nào có lãi tuyệt đối. Chúng chỉ lỗ ít hơn rổ. So với gửi tiết kiệm thì cả 3 đều thua.
- Lựa chọn của tôi nếu phải chọn một: cl_1, vì nó luôn cầm cổ phiếu, có thắng rổ ở tháng hồi 11 (+8,8%) và không phụ thuộc vào việc đoán đúng thời điểm đứng ngoài. cl_3 an toàn nhất trong xu hướng giảm, nhưng sẽ trễ nhịp nếu thị trường bật mạnh, mà sau khi rổ đã giảm 30% trong 3 tháng thì một nhịp bật mạnh là kịch bản khá có thể xảy ra.
- Rổ mã đủ điều kiện chỉ có khoảng 30 mã, nên 10 mã đã là một phần ba rổ, khả năng tách biệt khỏi rổ bị hạn chế.
