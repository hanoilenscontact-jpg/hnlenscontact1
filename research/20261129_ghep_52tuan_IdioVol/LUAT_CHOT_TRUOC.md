# LUẬT CHỐT TRƯỚC — ghép "Gần đỉnh 52 tuần" (High52) với "Ít biến động riêng" (IdioVolAHT)
Chốt 29/11/2026 ~5h10, TRƯỚC khi chạy. Nguồn ý tưởng: đợt 2 (`20261129_ssrn_dot2/KET_LUAN.md` mục 5): IdioVolAHT mạnh đúng các giai đoạn High52 yếu.

## 1. Câu hỏi
Ghép hai chiến lược có làm kết quả tốt hơn (lãi/dao động cao hơn hoặc sụt vốn nhỏ hơn) so với (a) High52 đơn lẻ và (b) bản đang dùng: High52 + đứng ngoài khi VN-Index dưới MA40 tuần — mà không mất nhiều lãi không?

## 2. Thành phần (dùng y nguyên đợt 2, không đổi gì)
- High52: giá đóng cửa / giá đóng cửa cao nhất 250 phiên, top 20, xét cuối tháng.
- IdioVolAHT: độ lệch chuẩn phần lãi riêng (trừ phần đi theo thị trường) 250 phiên, chọn 20 mã THẤP nhất, xét cuối tháng.
- Luật chung như đợt 2: rổ GTGD TB 20 phiên ≥ 1 tỷ, ≥ 250 phiên, bỏ ETF; khớp mở cửa phiên đầu tháng sau; chặn trần/sàn; phí **0,3% cả vòng** (0,15%/chiều), độ nhạy 0,5% cả vòng; tiền rảnh lãi 0.
- MA40: cuối mỗi tháng, lấy giá đóng cửa tuần của VN-Index (tuần cuối có thể chưa trọn, lấy giá ngày cuối tháng), so với trung bình 40 tuần gần nhất. "Trên" = giá > MA40.

## 3. Hai cách ghép (2 biến thể mới, không có tham số để dò)
- **G1 — Chia đôi cố định**: 50% vốn cho High52 (20 mã), 50% cho IdioVolAHT (20 mã); mỗi ngày giữ tỷ lệ 50/50 (gần đúng: bỏ qua phí cân lại giữa hai nửa; mã trùng ở hai nửa được tỷ trọng gấp đôi).
- **G2 — Đổi theo MA40**: VN-Index trên MA40 → cầm High52; dưới MA40 → cầm IdioVolAHT (thay vì tiền mặt). Chạy bằng 1 engine nên phí đổi mã tính đầy đủ.
Tỷ lệ 50/50 và MA40 không chọn từ dữ liệu phiên này. MA40 đã được chọn từ phiên 28/11 trên cùng dữ liệu, nên G2 và bản đối chứng (b) cùng mang thiên lệch đó.

## 4. Đối chứng
- (a) High52 đơn lẻ. (b) **High52 + MA40 đứng ngoài** (dưới MA40 → bán hết, cầm tiền) — bản tháng đơn giản của chiến lược chuẩn (chiến lược chuẩn thật chạy theo tuần và bỏ dần 2 mã, nên số sẽ khác handoff).
- (c) IdioVolAHT đơn lẻ. (d) VN-Index. (e) Ngẫu nhiên cùng vòng quay 100 lần: G2 có bộ ngẫu nhiên riêng; G1 dùng TB lãi ngày của cặp ngẫu nhiên cùng số thứ tự của hai thành phần.

## 5. Khoảng thời gian
**2013–2026** (26/11): MA40 cần 40 tuần dữ liệu VN-Index (từ 01/2012). Báo thêm từng năm và 3 giai đoạn 2013–2016, 2017–2021, 2022–2026.

## 6. Thống kê và tiêu chí (chốt trước)
- Chỉ số: lãi/năm trên tổng vốn và trên vốn thực dùng; sụt vốn max; Sharpe (= lãi TB / độ dao động, quy ra năm).
- **Bootstrap khối**: lấy lại ngẫu nhiên các khối 21 phiên liền nhau, 2.000 lần, đo khoảng tin cậy 90% của **chênh lệch Sharpe** (G − đối chứng) và **chênh lệch lãi/năm**, ghép cặp cùng ngày.
- **ĐÁNG THÊM VÀO CHIẾN LƯỢC CHUẨN** khi, so với (b), đạt cả 4:
  - T1: Sharpe cao hơn ≥ 0,10, HOẶC sụt max nhỏ hơn ≥ 5 điểm %;
  - T2: lãi/năm trên tổng vốn không thấp hơn quá 2 điểm %;
  - T3: khoảng tin cậy 90% của chênh lệch Sharpe có cận dưới > −0,05 (không có dấu hiệu tệ hơn);
  - T4: với phí 0,5% cả vòng vẫn hơn VN-Index (2013–2026), và z so với ngẫu nhiên ≥ 2.
- Báo cáo cùng mọi tiêu chí so với (a), chỉ để mô tả.

## 7. Đếm số lần thử
Trước: ~113. Phép này: 2 (G1, G2) → ~115.

## Sửa sau
(chưa có)
