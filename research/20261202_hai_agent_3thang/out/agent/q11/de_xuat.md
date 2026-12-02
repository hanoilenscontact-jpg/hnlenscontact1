# Đề xuất chiến lược (dữ liệu che, 315 phiên ≈ 15 tháng)

Ghi chú quan trọng
- Tất cả số dưới đây là **trong mẫu**: 3 chiến lược được viết SAU khi nhìn 15 tháng dữ liệu, gồm cả 3 tháng dùng để chấm. Chỉ để mô tả, không phải bằng chứng.
- Số biến thể đã thử: 3 (mỗi chiến lược một bản, không chỉnh tham số sau khi chạy). Mốc đối chứng: rổ đều do sim.py in ra.
- Rổ đủ điều kiện rất nhỏ: 32–63 mã ở 4 cuối tháng gần nhất, nên 20 mã gần như là một nửa rổ; chênh lệch nhỏ phần lớn là nhiễu.

## Trạng thái thị trường (3 tháng cuối, dùng cả 15 tháng làm nền)
- Rổ đều đạt đỉnh ~125 (cuối tháng thứ 7), rồi giảm liên tục 7 tháng xuống ~79 (sụt khoảng 37–41% so với đỉnh 1 năm).
- 3 tháng cuối: −1,45%, −4,15%, rồi **+15,34%**: bật hồi mạnh từ đáy. Số mã đủ điều kiện tăng từ 32 lên 63 → thanh khoản lan rộng, tiền quay lại.
- Kiểu mã thắng: suốt pha giảm (tháng 8–12) mã gần đỉnh 1 năm, đà tăng mạnh, ít biến động thắng rổ. Ở tháng bật hồi cuối thì đảo hẳn: top-20 gần đỉnh thua rổ ~7,8 điểm %, đà 6 tháng thua ~7,4 điểm; mã giảm sâu / nhạy theo thị trường và mã có thanh khoản tăng thắng. Đây là kiểu "đà tăng sụp" (momentum crash) điển hình khi thị trường bật lên từ đáy sau một đợt giảm dài.

## Chiến lược 1 — cl_1.py: Chuyển trạng thái (beta cao khi hồi phục, đà tăng khi bình thường)
- Ý tưởng: nếu rổ đều đang sụt ≥15% so với đỉnh 1 năm VÀ đã bật ≥8% từ đáy 3 tháng thì mua 20 mã có beta 120 phiên cao nhất (beta = độ nhạy theo thị trường: thị trường tăng 1% thì mã tăng bao nhiêu %). Ngược lại thì mua 20 mã gần đỉnh 1 năm nhất.
- Vì sao hợp: cuối dữ liệu điều kiện vừa bật (sụt −32%, bật +17%), nên danh mục cho 1–3 tháng tới là nhóm beta cao, đúng nhóm hưởng lợi nếu nhịp hồi tiếp diễn. Ở 3 lần xét trong kỳ chấm, điều kiện chưa bật nên nó vẫn cầm nhóm gần đỉnh → thua tháng bật hồi.
- Kết quả sim.py (3 tháng cuối): −0,71%, −1,21%, +9,80% → **tổng +7,69%** so với rổ đều +8,94%.

## Chiến lược 2 — cl_2.py: Dòng tiền quay lại
- Ý tưởng: trong các mã đang tăng 10 phiên và giá trên trung bình 20 phiên, mua 20 mã có thanh khoản 10 phiên tăng mạnh nhất so với trung bình 60 phiên.
- Vì sao hợp: pha hồi phục sau đáy được dẫn dắt bởi tiền mới vào; mã hút tiền mạnh nhất thường là nhóm dẫn sóng. Nó không phụ thuộc vào việc đoán đúng thời điểm chuyển trạng thái.
- Kết quả sim.py: −0,12%, −5,03%, +18,97% → **tổng +12,84%** so với rổ đều +8,94%. Trong mẫu, so với rổ đều, nó thắng ở 7/12 tháng (dao động từ −1,6 đến +3,6 điểm %).

## Chiến lược 3 — cl_3.py: Bị đánh sập nhưng đang bật lên
- Ý tưởng: chọn 20 mã cách đỉnh 1 năm xa nhất, nhưng chỉ trong số mã đã bật >10% từ đáy 20 phiên và giá trên trung bình 20 phiên.
- Vì sao hợp: sau một đợt giảm ~40%, mã bị bán quá đà có nhiều dư địa hồi nhất; bộ lọc bật lên giúp tránh mã vẫn đang rơi.
- Kết quả sim.py: +1,82%, −6,16%, +12,64% → **tổng +7,63%** so với rổ đều +8,94%.

## Đánh giá
Chỉ cl_2 thắng rổ trong 3 tháng chấm. Ở cl_1 và cl_3, mới có 1 tháng bật hồi nên chưa đủ để phân biệt giữa chiến lược kém và chuyện rơi đúng lúc. Rủi ro chung: nếu nhịp hồi chỉ là hồi kỹ thuật trong xu hướng giảm thì cả ba chiến lược (nhất là cl_1 và cl_3) sẽ giảm mạnh hơn rổ đều. Nên coi đây là giả thuyết cần kiểm tra ngoài mẫu.
