# LUẬT CHỐT TRƯỚC — Stochastic để PHÂN TÍCH THỊ TRƯỜNG (không phải chọn mã)
Chốt 29/11/2026 ~8h30, TRƯỚC khi chạy bất kỳ số nào.

## 0. Vì sao đổi hướng
Ba phép thử hôm nay cho thấy dùng Stochastic để CHỌN/LỌC từng mã không giúp được chiến lược Gần đỉnh 52 tuần. Hướng còn lại là dùng Stochastic đo **trạng thái cả thị trường**: (1) Stochastic của chính VN-Index; (2) **độ rộng**: bao nhiêu % cổ phiếu đang có Stochastic trên 50 (giống cách SentimenTrader áp Stochastic cho cả rổ S&P 500); (3) **"rửa sạch" (washout)**: khi ≥ 70% cổ phiếu cùng quá bán. Mục tiêu xa hơn: tìm **điều kiện thị trường mà chiến lược chuẩn thắng / thua**, và xem có thay hoặc bổ sung được bộ lọc MA40 (vốn chậm: năm 2020 chỉ dùng 39% vốn trong khi thị trường +15%).

## 1. Chỉ báo (thông số mặc định, không dò)
- Stochastic (14,3,3) chậm: %K thô 14 phiên (giá cao/thấp/đóng cửa) → trung bình 3 phiên. Mốc 20 / 50 / 80.
- **VNI-ngày**: Stochastic (14,3,3) của VN-Index nến ngày. **VNI-tuần**: nến tuần (W-FRI).
- **Độ rộng B50** (mỗi ngày): % cổ phiếu trong rổ (GTGD TB 20 phiên ≥ 1 tỷ, ≥ 250 phiên, bỏ ETF) có Stochastic (14,3,3) ngày > 50.
- **Quá bán đồng loạt W20**: % cổ phiếu trong rổ có Stochastic < 20. **Quá mua đồng loạt O80**: % có Stochastic > 80.
- Sự kiện **"rửa sạch"**: W20 ≥ 70%; **"hưng phấn"**: O80 ≥ 70%. Đếm sự kiện cách nhau ≥ 20 phiên (lấy ngày đầu tiên).

## 2. Phần 1 — Bản đồ dự báo (chỉ đo, không giao dịch), 2012–2026
- Biến cần dự báo: (a) lãi VN-Index 20 và 60 phiên tới; (b) lãi chiến lược chuẩn S0 (Gần đỉnh 52 tuần + MA40, engine phiên 28/11, chi phí 0,3% cả vòng) 20 và 60 phiên tới, tính trên vốn thực dùng của S0 (lãi ÷ vốn đang dùng TB) để không lẫn với việc S0 đang cầm tiền.
- Chia vùng: VNI-ngày, VNI-tuần: < 20 | 20–50 | 50–80 | > 80. B50: < 20 | 20–40 | 40–60 | 60–80 | > 80.
- Mỗi vùng: lãi TB, số ngày, số đoạn độc lập (≈ số ngày / số phiên dự báo), chênh so với TB mọi ngày; khoảng tin cậy 90% của chênh lệch bằng **bootstrap khối 60 phiên × 2.000 lần**.
- Vùng được coi là **"có thông tin"** khi: khoảng tin cậy 90% không chứa 0 VÀ chênh lệch cùng dấu ở hai nửa 2012–2018 và 2019–2026. Có 2 × 2 × 13 = 52 phép đo → kỳ vọng ~5 vùng "trông có ý nghĩa" do may (mức 10%); chỉ tin những vùng vượt CẢ HAI điều kiện.
- Sự kiện rửa sạch / hưng phấn: liệt kê đủ ngày; lãi VN-Index 20 và 60 phiên sau, tỷ lệ dương, so với TB mọi ngày.

## 3. Phần 2 — Thay / bổ sung MA40 trong chiến lược chuẩn (engine tuần er2, năm thi 2016–2026)
Mọi luật S0 giữ nguyên; chỉ đổi điều kiện "thị trường tốt" (thay `ok40`; khi xấu: không mua mới, bỏ dần 2 mã/tuần như cũ). Giá trị lấy ở ngày giao dịch cuối cùng của tuần.
- R1: VNI-tuần > 50 (thay MA40).
- R2: MA40 VÀ VNI-tuần > 50 (khắt khe hơn).
- R3: B50 > 50 (thay MA40).
- R4: MA40 HOẶC B50 > 60 (vào lại sớm khi số đông cổ phiếu đã hồi, không chờ MA40).
Walk-forward: mỗi năm chọn trong {S0, R1, R2, R3, R4} theo (lãi TB ngày / độ lệch chuẩn) 3 năm trước.
**ĐÁNG THÊM VÀO CHUẨN** khi bản walk-forward so với S0 (2016–2026) đạt cả 4: T1 Sharpe +0,10 hoặc sụt max nhỏ hơn ≥ 5 điểm %; T2 lãi/năm trên tổng vốn không thấp hơn quá 2 điểm % (báo kèm lãi trên vốn thực dùng); T3 cận dưới khoảng tin cậy 90% chênh Sharpe (bootstrap khối 21 phiên × 2.000) > −0,05; T4 hơn S0 ≥ 6/11 năm.

## 4. Chung
- Phí 0,3% cả vòng (0,15%/chiều). Ghi khoảng năm cạnh mọi số. Báo từng năm.
- Kiểm nhìn trước: tính VNI-ngày/tuần, B50, W20 trên dữ liệu cắt ở 3 ngày → phải trùng.
- Số lần thử: trước ~135; phần 2: 4 + 1 walk-forward → ~140. Phần 1 là đo mô tả (52 vùng), xử lý thử nhiều bằng điều kiện hai nửa + khoảng tin cậy.
- Nguồn ý tưởng: SentimenTrader (độ rộng Stochastic, mốc ~73% cổ phiếu < 20); Paik 2024, JRFM (Stochastic + Williams %R tần suất thấp cho chỉ số Mỹ và Hàn); Yu, Webb, Lin 2025, Journal of Investing (độ rộng thị trường và chỉ số so với MA).

## Sửa sau
(chưa có)
