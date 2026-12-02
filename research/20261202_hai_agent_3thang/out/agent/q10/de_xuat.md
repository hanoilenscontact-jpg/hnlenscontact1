# Đề xuất chiến lược (q10)

## Trạng thái thị trường 3 tháng cuối (phiên 250–314)
- Rổ đều giảm liên tục: -1,6%, -9,7%, -9,2% (tổng -19,3%); số mã đủ điều kiện co lại từ 68 xuống 52 → thị trường giá xuống, thanh khoản rút dần.
- Kiểu mã thắng (chênh lệch nhóm 1/3 tốt nhất trừ 1/3 kém nhất theo từng tiêu chí, 3 tháng cuối): đà tăng 1–6 tháng (+2 đến +12 điểm %/tháng), biến động thấp (+4 đến +12), gần đỉnh 1 năm (+2 đến +11). Kiểu thua: bắt đáy ngắn hạn (mua mã vừa giảm 5 phiên: -0,1, -7,1, -8,1).
- Cảnh báo lịch sử trong chính dữ liệu: ở nhịp hồi mạnh (tháng từ phiên 145, rổ +21,6%) đà tăng 6 tháng thua -21,5 điểm %. Kiểu "mã khỏe trong thị trường giảm" sẽ thua nặng nếu thị trường bật lại.

## Chiến lược (luật chốt trước khi chạy sim, 3 biến thể, không chỉnh tham số sau khi xem kết quả)
Lưu ý: số 3 tháng cuối là TRONG MẪU — ý tưởng được chọn từ chính bảng tiêu chí của 3 tháng này, nên chỉ để mô tả, không phải bằng chứng.

### cl_1 — Sức mạnh tương đối phòng thủ
- Ý tưởng: cộng hạng của lãi 3 tháng, độ gần đỉnh 1 năm và biến động thấp 60 phiên; lấy 20 mã điểm cao nhất.
- Vì sao hợp: ba tiêu chí này đều thắng trong 3 tháng giá xuống vừa qua.
- Kết quả sim.py 3 tháng cuối (trong mẫu): -4,60% / -7,80% / -15,19%, tổng -25,41% so với rổ đều -19,26% → THUA rổ đều. Cộng ba tiêu chí không cho kết quả như từng tiêu chí riêng; không sửa vì sẽ là chỉnh theo đề.
- 12 tháng (phiên 64–314): -28,8% so với rổ đều -18,6%; thắng rổ 3/12 tháng.

### cl_2 — Đà tăng 6 tháng, chỉ lấy mã đang trên trung bình 50 phiên
- Ý tưởng: xếp theo lãi 126 phiên, ưu tiên mã giá đang trên đường trung bình 50 phiên của chính nó; 20 mã.
- Vì sao hợp: thị trường giảm kéo dài thì mã còn giữ xu hướng tăng thường là mã được dòng tiền giữ lại.
- Kết quả sim.py 3 tháng cuối (trong mẫu): +1,32% / -5,00% / -6,29%, tổng -9,80% so với rổ đều -19,26% → thắng 3/3 tháng.
- 12 tháng (phiên 64–314): -23,0% so với rổ đều -18,6%; thắng rổ 4/12 tháng, thua rõ ở các tháng hồi mạnh (+14,5 so với +21,6; +14,1 so với +19,3).

### cl_3 — cl_1 + lọc xu hướng thị trường (đứng ngoài)
- Ý tưởng: nếu rổ đều dưới trung bình 100 phiên VÀ thấp hơn 20 phiên trước thì cầm tiền (trả danh sách rỗng); ngược lại dùng cl_1.
- Vì sao hợp: thị trường đang trong xu hướng giảm; tránh giảm quan trọng hơn chọn mã khi phần lớn mã cùng giảm.
- Kết quả sim.py 3 tháng cuối (trong mẫu): +0,00% / -7,77% / -0,15%, tổng -7,91% so với rổ đều -19,26%.
- 12 tháng (phiên 64–314): -5,4% so với rổ đều -18,6%; né được 3 tháng giảm, nhưng lọc trễ (vẫn dính -17,3% ở tháng sập đầu và -13,6% ở tháng từ phiên 207).

## Đánh giá thẳng
- Ứng viên có lý nhất cho 1–3 tháng tới nếu thị trường tiếp tục giảm: cl_3 (đứng ngoài) hoặc cl_2. Nếu thị trường bật hồi, cả hai sẽ thua rổ đều.
- Chỉ 12 tháng thử, rổ chỉ 25–106 mã (chọn 20 mã trong ~50 mã thì gần như mua cả rổ), không có khung train/test → chưa đủ để tin bất kỳ chiến lược nào; cần kiểm trên nhiều năm theo walk-forward trước khi dùng tiền thật.
- Không đọc HUONG_DAN_2.md, mom.py, xu_huong.txt (không nằm trong yêu cầu, tránh bị gợi ý).
