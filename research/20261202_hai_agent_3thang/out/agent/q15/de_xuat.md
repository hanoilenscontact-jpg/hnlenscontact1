# Đề xuất chiến lược (q15)

## Trạng thái thị trường (dữ liệu che, 315 phiên ≈ 15 tháng, 47→95 mã đủ điều kiện)
- Rổ đều đi từ 101,6 lên 143,5 qua 15 phiên cuối tháng; 3 tháng cuối rổ đều lần lượt +2,2% / +11,3% / +1,0% (tổng +14,9%), đang ở đỉnh của chuỗi dữ liệu → **thị trường tăng, dòng tiền mở rộng**. Biến động 60 phiên của rổ ≈ 19%/năm (mức vừa).
- So sánh nhóm 20% điểm cao nhất với 20% điểm thấp nhất, lãi tháng kế tiếp, ở 3 tháng cuối (chênh lệch, %):

| Yếu tố | Tháng −3 | Tháng −2 | Tháng −1 |
|---|---|---|---|
| Thanh khoản tăng đột biến (TK 20 phiên / 100 phiên trước) | +0,6 | **+21,5** | −1,8 |
| Động lượng 3 tháng | +0,1 | +9,0 | −1,7 |
| Ít biến động | −2,0 | **−20,3** | +3,9 |
| Thanh khoản cao (mã lớn) | −4,4 | −6,4 | −6,1 |
| Đảo chiều 1 tháng | −2,6 | −5,6 | +4,7 |

- Kiểu cổ phiếu đang thắng: **mã có dòng tiền đổ vào (thanh khoản tăng mạnh), biến động cao, vốn hóa/thanh khoản nhỏ hơn, động lượng ngắn hạn**. Mã lớn, mã ít biến động thua. Tháng cuối có dấu hiệu nguội (các yếu tố tấn công đảo chiều nhẹ) — đó là rủi ro chính.

## Chiến lược 1 — `cl_1.py`: Dòng tiền đổ vào + trên MA50
- Ý tưởng: chọn 20 mã có tỷ lệ thanh khoản 20 phiên gần nhất / thanh khoản trung bình 100 phiên trước đó cao nhất, chỉ lấy mã giá đang trên trung bình 50 phiên. Xét lại cuối mỗi tháng.
- Vì sao hợp: trong pha tăng lan tỏa, tiền mới chảy vào nhóm mã đang "thức dậy"; điều kiện trên MA50 loại các mã tăng thanh khoản do bị bán tháo.
- Kết quả 3 tháng cuối (sim.py, sau phí): +3,76% / +17,88% / −2,16% → **tổng +19,67%** vs rổ đều +14,93%.

## Chiến lược 2 — `cl_2.py`: Động lượng 3 tháng (bỏ 5 phiên gần nhất)
- Ý tưởng: 20 mã tăng mạnh nhất từ 63 phiên trước đến 5 phiên trước. Bỏ tuần cuối để tránh đảo chiều ngắn hạn.
- Vì sao hợp: thị trường đang có xu hướng tăng, động lượng trung hạn thường kéo dài trong pha này; đơn giản, ít tham số.
- Kết quả 3 tháng cuối: +0,41% / +14,14% / −1,64% → **tổng +12,72%** vs rổ đều +14,93% (thua rổ).

## Chiến lược 3 — `cl_3.py`: Kết hợp động lượng 3 tháng + thanh khoản đột biến
- Ý tưởng: xếp hạng mỗi mã theo động lượng 63 phiên và theo tỷ lệ thanh khoản tăng, lấy trung bình 2 hạng, chọn 20 mã cao nhất.
- Vì sao hợp: đòi hỏi cả giá lẫn dòng tiền cùng xác nhận, ít phụ thuộc một yếu tố đơn lẻ hơn CL1.
- Kết quả 3 tháng cuối: +1,84% / +16,66% / −1,78% → **tổng +16,70%** vs rổ đều +14,93%.

## Cảnh báo bắt buộc đọc
- Cả 3 chiến lược được chọn **sau khi** đã xem các yếu tố thắng trong chính 3 tháng này → kết quả trên là **trong mẫu**, chỉ để mô tả, không phải bằng chứng sẽ tiếp tục thắng. Số biến thể đã thử: 3 (cộng 8 yếu tố đã soi trong bảng trên).
- Mức thắng của CL1 (+4,7 điểm % so với rổ) đến gần như hoàn toàn từ một tháng (tháng −2); tháng cuối cả 3 chiến lược đều thua rổ (−1,6 đến −2,2% so với +1,0%). Nếu pha "dòng tiền đầu cơ" đang nguội thì CL1/CL3 dễ thua tiếp.
- 15 tháng dữ liệu không đủ để chạy walk-forward (train 3 năm → test 1 năm); cần kiểm chứng trên dữ liệu mới trước khi dùng thật.
- Đoán năm (ghi trước khi phân tích, xem doan_nam.txt): 2021, đoán bừa.
