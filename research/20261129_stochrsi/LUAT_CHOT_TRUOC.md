# LUẬT CHỐT TRƯỚC — Stochastic RSI cắt mức 50 + cắt lỗ dưới đường trung bình (MA)
Chốt 29/11/2026 ~5h35, TRƯỚC khi chạy bất kỳ số nào.

## 0. Tìm trên SSRN
Không thấy bài nào nghiên cứu đúng quy tắc "Stochastic RSI cắt 50 + cắt lỗ dưới MA". Các bài gần nhất chỉ thử RSI, Stochastic, MACD nói chung (thường kết luận khó thắng mua-và-giữ sau phí). Quy tắc dưới đây là cách dùng phổ biến trên TradingView, nên coi đây là **chiến lược chưa được kiểm chứng học thuật**.

## 1. Chỉ báo (thông số mặc định 14, 14, 3, 3 — không dò)
- RSI 14 phiên (cách làm trơn Wilder) trên giá đóng cửa ngày đã điều chỉnh.
- StochRSI = (RSI − RSI thấp nhất 14 phiên) / (RSI cao nhất 14 phiên − RSI thấp nhất 14 phiên) × 100.
- %K = trung bình 3 phiên của StochRSI. (%D không dùng.)
- "Cắt lên 50" ngày t: %K(t−1) ≤ 50 < %K(t). "Cắt xuống 50": %K(t−1) ≥ 50 > %K(t).
- MA = trung bình đơn giản giá đóng cửa ngày, 20 hoặc 50 phiên.

## 2. Phần A — Stochastic RSI là CHIẾN LƯỢC RIÊNG (engine đợt 2, kiểm tra hằng ngày)
- **Mua**: %K cắt lên 50 VÀ giá đóng cửa > MA; mã trong rổ (GTGD TB 20 phiên ≥ 1 tỷ, ≥ 250 phiên, bỏ ETF). Khớp mở cửa phiên sau, không mua được khi ở trần (thử lại khi tín hiệu còn hiệu lực).
- **Bán (cắt lỗ)**: giá đóng cửa < MA → bán mở cửa phiên sau (không bán được khi ở sàn → thử lại).
- Tối đa 20 mã, mỗi mã 1/20 vốn. Nhiều tín hiệu hơn chỗ trống → ưu tiên GTGD lớn hơn. Tiền rảnh lãi 0.
- **Lưới 4 biến thể**: MA ∈ {20, 50} × cách bán ∈ {chỉ cắt lỗ dưới MA; cắt lỗ dưới MA HOẶC %K cắt xuống 50}.
- **Walk-forward**: mỗi năm thi chọn biến thể có (lãi TB ngày / độ lệch chuẩn) cao nhất trong 3 năm trước. Năm thi 2012–2026 (dữ liệu bắt đầu đủ điều kiện 06/2009).
- **Đối chứng ngẫu nhiên cùng nhịp** (100 lần): mỗi lệnh thật được thay bằng 1 mã ngẫu nhiên trong rổ, mua cùng ngày, giữ cùng số ngày → cùng số lệnh, cùng vốn dùng, cùng phí. Thêm VN-Index.
- **ĐẠT** khi cả 3: z ≥ 2 so với ngẫu nhiên cùng nhịp; hơn trung vị ngẫu nhiên ≥ 2/3 số năm thi; phí 0,5% cả vòng vẫn hơn VN-Index cùng khoảng năm.

## 3. Phần B — dùng làm BỘ LỌC cho chiến lược chuẩn Gần đỉnh 52 tuần
- Chiến lược chuẩn (S0) = đúng code phiên 28/11 (`20261128_loc_MA40_VNI/code/regime_shrink.py`, hàm `tgG_shrink(2)`, engine `er2`, có luật bán khi giảm sàn): 20 mã, xét cuối tuần, bỏ 2 mã yếu nhất/tuần, thủng trendline tuần thì không cầm, VN-Index dưới MA40 tuần thì không mua mới và bỏ dần 2 mã/tuần. Kiểm tra trước: S0 phải ra lại số handoff (17,0%/năm, sụt −30,1%, 2016–2026).
- **Bộ lọc mua** (chỉ áp cho mã MỚI thêm vào; mã đang cầm không bị ảnh hưởng; bị lọc thì xét mã kế tiếp theo điểm 52 tuần):
  - M0: không lọc; M1: %K ngày cuối tuần > 50; M2: %K cắt lên 50 trong 5 phiên gần nhất và đang > 50.
- **Cắt lỗ ngày**: C0: không; C1: giá đóng cửa ngày < MA20 → bán mở cửa phiên sau; C2: < MA50. Mã bị cắt chỉ được mua lại ở kỳ xét tuần sau nếu vẫn đạt điều kiện.
- 3 × 3 = 9 tổ hợp (M0+C0 = S0), tức 8 biến thể mới.
- **Walk-forward**: năm thi 2016–2026 (luyện 3 năm từ 03/2013), mỗi năm chọn tổ hợp có (lãi TB ngày / độ lệch chuẩn) cao nhất trong 3 năm trước, gồm cả S0.
- **ĐÁNG THÊM VÀO CHUẨN** khi bản walk-forward so với S0 (2016–2026) đạt cả 4: (T1) Sharpe cao hơn ≥ 0,10 hoặc sụt max nhỏ hơn ≥ 5 điểm %; (T2) lãi/năm không thấp hơn quá 2 điểm %; (T3) bootstrap khối 21 phiên × 2.000 lần: cận dưới khoảng tin cậy 90% của chênh Sharpe > −0,05; (T4) hơn S0 ở ≥ 6/11 năm.

## 4. Chung
- Phí **0,3% cả vòng** (0,15%/chiều); độ nhạy 0,5% cả vòng. Báo lãi trên tổng vốn VÀ trên vốn thực dùng (= lãi/năm ÷ vốn dùng TB), từng năm, ghi khoảng năm cạnh số.
- Kiểm tra nhìn trước: tính %K, MA trên dữ liệu cắt ở 3 ngày, so với bản toàn bộ.
- Số lần thử: trước ~115; phần A 4 + 1 walk-forward; phần B 8 + 1 walk-forward → ~129.

## Sửa sau
(chưa có)
