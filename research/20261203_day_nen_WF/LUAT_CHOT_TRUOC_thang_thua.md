# LUẬT CHỐT TRƯỚC — Phân biệt lệnh thắng / thua, có chia train/test (03/12/2026)

## Lệnh dùng
- C: gần đỉnh 88% + nến vượt đỉnh hôm trước, VNI>MA50, giữ 15 phiên (4.567 lệnh, nhiều nhất).
- A: nền gần đỉnh, VNI>MA50, giữ 15 phiên (1.052 lệnh).
- D1: gần đáy 52 tuần, giữ 15 phiên, không lọc (2.631 lệnh).
Biến cần dự báo: hơn rổ của lệnh (lãi lệnh − lãi rổ cùng ngày). Thắng = hơn rổ > 0.

## Chỉ tiêu (tính đến đóng cửa ngày tín hiệu, không nhìn trước)
Nến ngày tín hiệu: thân nến/biên độ, bóng trên/biên độ, vị trí đóng cửa trong biên độ, gap mở cửa, % tăng trong ngày.
Đà giá: lãi 5, 20, 60, 120 phiên; RSI14; RSI2; cách MA20, MA50, MA200; giá/đỉnh 52 tuần; giá/đáy 52 tuần.
Biến động & khối lượng: độ lệch chuẩn lãi 20 phiên; biên độ TB 14 phiên (ATR%); KL hôm nay/TB 20; KL 5 phiên/TB 60; giá trị giao dịch (log).
Thị trường: VN-Index lãi 20 phiên; VN-Index cách MA50; % mã HOSE trên MA50 (độ rộng).
Tổng 25 chỉ tiêu.

## Cách kiểm
1. **Chia đôi:** train = lệnh 2013–2019, test = lệnh 2020–2026. Trên train: chia mỗi chỉ tiêu thành 5 nhóm, đo hơn rổ nhóm cao nhất − nhóm thấp nhất, hệ số t theo tháng. Chỉ tiêu "được chọn" khi |t| ≥ 2 trên train. Sau đó chỉ xem chỉ tiêu được chọn trên test: đạt khi cùng dấu và t ≥ 2 trên test.
2. **Walk-forward theo năm:** mỗi năm Y từ 2017 đến 2026, chỉ dùng lệnh trước năm Y để (a) chọn chỉ tiêu và hướng, (b) chấm điểm lệnh năm Y = tổng hạng các chỉ tiêu được chọn. Lệnh năm Y chia đôi theo điểm; so hơn rổ nửa trên với nửa dưới, và với toàn bộ.
3. **Đối chứng ngẫu nhiên:** xáo trộn hơn rổ giữa các lệnh trong cùng tháng 200 lần, chạy lại bước 2, để biết chênh lệch bao nhiêu là do may.
Đạt khi chênh nửa trên − nửa dưới trong walk-forward dương, vượt 95% lần xáo trộn, và dương ở đa số năm.
