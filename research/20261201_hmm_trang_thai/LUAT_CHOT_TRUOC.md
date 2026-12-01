# LUẬT CHỐT TRƯỚC — Trạng thái thị trường bằng mô hình ẩn (HMM), lấy từ Machine Learning for Trading (bản 3)
Chốt 01/12/2026 ~7h40, TRƯỚC khi chạy bất kỳ số nào. Không sửa sau khi có số (sửa gì ghi ở mục "Sửa sau").

## 0. Vì sao
Câu hỏi của anh: chiến lược chuẩn S0 (gần đỉnh 52 tuần + MA40 VN-Index + xả 2 mã yếu/tuần) thắng trong điều kiện thị trường nào. Phép thử Stochastic/độ rộng (29/11) cho thấy MA40, Stochastic tuần và độ rộng thực chất cùng đo "xu hướng". HMM đo thứ khác: **thị trường đang ở chế độ yên hay chế độ căng thẳng** (dựa trên lãi và độ dao động), học từ dữ liệu chứ không theo ngưỡng cố định. Nguồn: ML4T bản 3, chương 9 `11_hmm_regimes.py` (thông số mặc định của sách, không dò) và chương 16 `10_regime_backtest_analysis.py` (cắt kết quả theo trạng thái).

## 1. Mô hình (thông số của sách, không dò)
- Dữ liệu: VN-Index ngày. Hai chuỗi: lãi log ngày; độ lệch chuẩn 21 phiên của lãi log.
- GaussianHMM 2 trạng thái, hiệp phương sai đầy đủ, 200 vòng lặp, 10 điểm khởi đầu ngẫu nhiên, lấy lần khớp tốt nhất.
- Trạng thái "căng thẳng" = trạng thái có độ dao động trung bình cao hơn (theo dữ liệu học).
- **Không nhìn trước:** dùng xác suất LỌC (thuật toán forward — chỉ dùng dữ liệu đến hôm đó), KHÔNG dùng `predict_proba` của hmmlearn (đó là xác suất làm mịn, dùng cả dữ liệu tương lai).
- **Walk-forward:** năm thi Y = 2016…2026: học tham số trên 3 năm Y−3…Y−1, rồi chạy lọc qua năm Y với tham số cố định. 2026 = đến 26/11/2026.
- Giá trị dùng cho tuần: ngày giao dịch cuối của tuần (như MA40).

## 2. Phần A — Thay / bổ sung MA40 trong S0 (engine tuần như phiên 29/11, năm thi 2016–2026)
Mọi luật S0 giữ nguyên, chỉ đổi điều kiện "thị trường tốt" (khi xấu: không mua mới, bỏ dần 2 mã/tuần).
- H1: P(căng thẳng) < 0,5 (thay MA40).
- H2: MA40 VÀ P(căng thẳng) < 0,5 (khắt khe hơn).
- H3: MA40 HOẶC P(căng thẳng) < 0,5 (vào lại sớm hơn khi thị trường đã yên).
- Walk-forward chọn: mỗi năm chọn trong {S0, H1, H2, H3} theo (lãi TB ngày / độ lệch chuẩn) 3 năm trước.
**ĐÁNG THÊM VÀO CHUẨN** khi bản walk-forward so với S0 (2016–2026) đạt cả 4 (giống phiên 29/11):
T1 Sharpe +0,10 hoặc sụt max nhỏ hơn ≥ 5 điểm %; T2 lãi/năm trên tổng vốn không thấp hơn quá 2 điểm % (báo kèm lãi trên vốn thực dùng); T3 cận dưới khoảng tin cậy 90% chênh Sharpe (bootstrap khối 21 phiên × 2.000) > −0,05; T4 hơn S0 ≥ 6/11 năm.

## 3. Phần B — Bản đồ mô tả (không giao dịch, theo ML4T ch.16 §10)
Lãi ngày của S0 (2016–2026) chia theo trạng thái HMM lọc của NGÀY HÔM TRƯỚC (yên / căng thẳng): số ngày, % thời gian, lãi/năm tính trên vốn thực dùng, Sharpe; tách hai nửa 2016–2020 / 2021–2026; báo từng năm. Chỉ mô tả.

## 4. Đối chứng
S0 (MA40, đang dùng); S0 không lọc thị trường (luôn "tốt"); VN-Index mua giữ.

## 5. Chung
- Phí 0,3% cả vòng (0,15%/chiều); kiểm thêm 0,5% cả vòng. Ghi khoảng năm cạnh mọi số. Báo từng năm. Báo lãi trên tổng vốn và trên vốn thực dùng cạnh nhau.
- Kiểm nhìn trước: xác suất lọc tính trên dữ liệu cắt ở 3 ngày phải trùng với chuỗi đầy đủ.
- Kiểm engine: S0 phải khớp phiên 29/11 (17,0%/năm, Sharpe 1,32, sụt −30,1%, 2016–2026).
- Số biến thể cộng dồn: trước ~156; phần A thêm 3 + 1 walk-forward → ~160.

## Sửa sau
(chưa có)
