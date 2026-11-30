# LUẬT CHỐT TRƯỚC — "3 chỉ báo trên 50, Stoch 8 nhúng xuống rồi quay lại" (video TraderDNA, anh gửi 29/11)
Chốt 29/11/2026 ~5h55, TRƯỚC khi chạy bất kỳ số nào.

## 0. Nguồn
Video TikTok "Trade DNA – The STUPIDLY SIMPLE 'A+' Trading Strategy… 'IMPOSSIBLE TO LOSE'". Chỉ báo: Stochastic (14,3,3), Stochastic (8,3,3), RSI (14), mốc 50. Video minh họa trên khung giờ (ngoại hối, vàng); không có số liệu kiểm định; không nói cách bán. Lời "không thể thua" là quảng cáo, không phải kết quả đo. Ở đây áp cho cổ phiếu VN, khung ngày, chỉ chiều MUA (VN không bán khống).

## 1. Chỉ báo (thông số đúng video, không dò)
- Stochastic (n,3,3): %K thô = (đóng cửa − thấp nhất n phiên) / (cao nhất n phiên − thấp nhất n phiên) × 100 (giá cao/thấp ngày); đường chính = trung bình 3 phiên của %K thô (slowing 3). Gọi S8 (n = 8), S14 (n = 14).
- RSI 14 (Wilder) trên giá đóng cửa.

## 2. Tín hiệu MUA (ngày t, chốt giá đóng cửa)
1. Có một ngày "nhúng": hôm trước đó cả S8, S14, RSI đều > 50; hôm nhúng S8 ≤ 50 trong khi S14 > 50 và RSI > 50.
2. Từ hôm nhúng đến t, ngày nào S14 và RSI cũng > 50 (nếu một trong hai ≤ 50 thì hủy, chờ lần sau).
3. Ngày t: S8 > 50 trở lại (S8 hôm trước ≤ 50) → mua mở cửa phiên sau.

## 3. Phần A — chiến lược riêng (engine ngày đợt 2, năm thi 2012–2026)
- Rổ: GTGD TB 20 phiên ≥ 1 tỷ, ≥ 250 phiên, bỏ ETF. Tối đa 20 mã × 1/20 vốn; nhiều tín hiệu hơn chỗ trống → ưu tiên GTGD lớn. Khớp mở cửa, chặn trần/sàn.
- 2 cách bán (video không nói, em chốt):
  - B1: giữ đúng **15 phiên** (cách anh hay giữ ~15 ngày) rồi bán mở cửa phiên sau.
  - B2: bán khi xu hướng bị phá: **S14 ≤ 50 hoặc RSI ≤ 50** lúc đóng cửa → bán mở cửa phiên sau.
- Walk-forward: mỗi năm chọn B1/B2 có (lãi TB ngày / độ lệch chuẩn) cao nhất 3 năm trước.
- Đối chứng: ngẫu nhiên cùng nhịp (mỗi lệnh thật → 1 mã ngẫu nhiên trong rổ, cùng ngày mua, cùng số ngày giữ), 100 lần; VN-Index.
- **ĐẠT** khi cả 3: z ≥ 2; hơn trung vị ngẫu nhiên ≥ 10/15 năm; phí 0,5% cả vòng vẫn hơn VN-Index.

## 4. Phần B — bộ lọc cho chiến lược chuẩn (đúng code S0 phiên 28/11, năm thi 2016–2026)
Chỉ áp cho mã MỚI thêm vào (bị lọc thì xét mã kế tiếp theo điểm 52 tuần):
- L1: có tín hiệu MUA (mục 2) trong 5 phiên gần nhất tính đến ngày cuối tuần.
- L2 (bản nhẹ): ngày cuối tuần S14 > 50 VÀ RSI > 50.
Walk-forward chọn giữa S0, L1, L2 theo 3 năm trước. Tiêu chí ĐÁNG THÊM VÀO CHUẨN như phép Stochastic RSI: T1 Sharpe +0,10 hoặc sụt max nhỏ hơn ≥ 5 điểm %; T2 lãi không thấp hơn quá 2 điểm %; T3 cận dưới khoảng tin cậy 90% chênh Sharpe (bootstrap khối 21 phiên × 2.000) > −0,05; T4 hơn S0 ≥ 6/11 năm.

## 5. Chung
Phí 0,3% cả vòng (0,15%/chiều), độ nhạy 0,5%. Báo lãi trên tổng vốn và trên vốn thực dùng (lãi/năm ÷ vốn dùng TB), từng năm. Kiểm nhìn trước (cắt dữ liệu 3 ngày) và tính lại tay chỉ báo. Số lần thử: trước ~129; phần A 2 + 1 WF; phần B 2 + 1 WF → ~135.

## Sửa sau
(chưa có)
