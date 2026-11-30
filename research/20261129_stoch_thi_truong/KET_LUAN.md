# KẾT LUẬN — Stochastic để phân tích THỊ TRƯỜNG chứng khoán VN (29/11/2026)
Luật chốt trước: `LUAT_CHOT_TRUOC.md` (không sửa sau khi có số). Code: `code/`. Số gốc: `out/ket_qua_phan1.txt`, `out/ket_qua_phan2.txt`, `out/ban_do_du_bao.csv`, `out/su_kien_W20.csv`, `out/su_kien_O80.csv`, `out/chi_bao_thi_truong_theo_ngay.csv`. Biểu đồ: `out/do_rong_stochastic_VNI.png`.
Stochastic (14,3,3) mặc định, không dò. Kiểm tra: Stochastic ngày/tuần của VN-Index không nhìn trước tương lai (0 lệch ở 3 điểm cắt); độ rộng thị trường tính từ engine đợt 2 (đã kiểm).

## 1. Kết luận ngắn
1. **Stochastic của chính VN-Index (ngày hay tuần) KHÔNG dự báo được VN-Index** 20 hay 60 phiên tới (2012–2026). Cách đọc kinh điển "dưới 20 là quá bán, nên mua; trên 80 là quá mua, nên bán" không có tác dụng ở VN: không vùng nào trong 16 vùng qua được kiểm định.
2. Áp Stochastic cho **cả rổ cổ phiếu (độ rộng)** thì có thông tin, nhưng yếu:
   - Khi chỉ **20–40% cổ phiếu có Stochastic > 50**, VN-Index 20 phiên sau kém trung bình 0,9 điểm %, và chiến lược chuẩn kém 1,3 điểm % (tính trên vốn thực dùng). Kết quả đúng ở cả hai nửa 2012–2018 và 2019–2026.
   - Khi **60–80%**, chiến lược chuẩn 20 phiên sau tốt hơn 0,9 điểm %; 60 phiên sau tốt hơn 1,7 điểm %.
3. **Không thay hay bổ sung được MA40.** Cả 4 cách dùng Stochastic làm bộ lọc thị trường đều cho Sharpe ngang MA40 (1,28–1,32, 2016–2026); walk-forward kém hơn 0,9 điểm % lãi/năm. MA40, Stochastic tuần và độ rộng thực chất đo cùng một thứ: xu hướng chung.
4. **Phát hiện có giá trị nhất là độ rộng cho thấy thị trường 2025–2026 rất hẹp.** Năm 2025 VN-Index +40,5% nhưng chỉ 41% số ngày có quá nửa cổ phiếu ở nửa trên biên độ Stochastic. Năm 2026 chỉ còn 27% số ngày. Đây là bằng chứng định lượng cho nhận định trước đây của anh: dòng tiền dồn vào vài mã lớn, cổ phiếu đại trà không theo.

## 2. Ba thước đo
- **VNI-ngày / VNI-tuần**: Stochastic (14,3,3) của VN-Index trên nến ngày / nến tuần.
- **Độ rộng B50**: % cổ phiếu thanh khoản (GTGD TB 20 phiên ≥ 1 tỷ) có Stochastic ngày > 50, tức đang ở nửa trên biên độ giá 14 phiên. B50 cao nghĩa là số đông cổ phiếu đang khỏe.
- **"Rửa sạch" W20 ≥ 70%**: ≥ 70% cổ phiếu cùng quá bán (Stochastic < 20). **"Hưng phấn" O80 ≥ 70%**: ≥ 70% cùng quá mua.

## 3. Phần 1 — Bản đồ dự báo (2012–2026)
Một vùng được coi là **có thông tin** khi khoảng tin cậy 90% (bootstrap khối 60 phiên) không chứa 0 **và** cùng dấu ở cả hai nửa 2012–2018 / 2019–2026. Có 52 phép đo, kỳ vọng khoảng 5 vùng "trông có ý nghĩa" do may; thực tế có **8**. Vậy bản đồ có thông tin, nhưng chỉ hơn ngẫu nhiên một chút.

| Thước đo | Vùng | Dự báo | Lãi TB | TB mọi ngày | Chênh (90%) | 2012–18 / 2019–26 | % thời gian |
|---|---|---|---|---|---|---|---|
| B50 | 20–40 | VN-Index 20 phiên | 0,0% | 1,0% | **−0,9** (−1,6 … −0,4) | −0,5 / −1,2 | 24% |
| B50 | 20–40 | Chiến lược chuẩn 20 phiên* | 0,6% | 1,9% | **−1,3** (−2,1 … −0,3) | −1,2 / −1,3 | 24% |
| B50 | 20–40 | Chiến lược chuẩn 60 phiên* | 3,8% | 6,0% | **−2,1** (−3,6 … −0,5) | −2,1 / −2,0 | 23% |
| B50 | 60–80 | Chiến lược chuẩn 20 phiên* | 2,8% | 1,9% | **+0,9** (+0,2 … +1,6) | +0,6 / +1,1 | 24% |
| B50 | 60–80 | Chiến lược chuẩn 60 phiên* | 7,6% | 6,0% | **+1,7** (+0,3 … +3,4) | +1,7 / +1,6 | 25% |
| VNI-tuần | < 20 | Chiến lược chuẩn 20 phiên* | −2,2% | 1,9% | **−4,1** (−6,8 … −0,1) | −4,3 / −3,9 | 3% |
| VNI-tuần | < 20 | Chiến lược chuẩn 60 phiên* | −1,1% | 6,0% | **−7,1** (−17,4 … −2,9) | −3,6 / −11,9 | 4% |
| VNI-ngày | < 20 | Chiến lược chuẩn 60 phiên* | 2,6% | 6,0% | **−3,4** (−6,5 … −1,0) | −4,4 / −2,6 | 12% |
*Tính trên vốn thực dùng của chiến lược chuẩn (bỏ những đoạn nó cầm < 20% vốn).
Lưu ý: vùng "VNI-tuần < 20" chỉ chiếm 3–4% thời gian (khoảng 2–4 đợt độc lập), nên bằng chứng rất mỏng dù khoảng tin cậy không chứa 0.

Không có thông tin: mọi vùng của VNI-ngày và VNI-tuần với **VN-Index** (16/16 vùng). B50 < 20 (rất nhiều mã yếu): VN-Index 20 phiên sau +1,8% so với TB 1,0%, đúng ở cả hai nửa, nhưng khoảng tin cậy chạm 0 (−0,1 … +2,1) → chỉ gợi ý.

**Cách đọc gọn:** độ rộng tụt về 20–40% là vùng xấu nhất ("đang rơi"). Dưới 20% thường đã gần chỗ bật lại. Trên 60% là vùng thuận cho chiến lược 52 tuần.

### Sự kiện "rửa sạch" (≥ 70% cổ phiếu cùng quá bán): 16 lần, 2012–2026
VN-Index 20 phiên sau: TB **+2,3%** (TB mọi ngày 1,0%), dương 10/16 lần, trung vị +1,6%. 60 phiên sau: TB +2,7% (ngang TB 2,9%), dương 9/16.
→ Thường có nhịp bật ngắn khoảng 1 tháng, nhưng không phải đáy chắc chắn. Năm 2022 có 5 lần "rửa sạch" liên tiếp, VN-Index vẫn giảm tiếp từ 1.443 xuống 912. Danh sách đủ: `out/su_kien_W20.csv`. Lần gần nhất: 08/04/2025 (VN-Index 1.133 → +22,4% sau 60 phiên).
"Hưng phấn" (≥ 70% cùng quá mua): 8 lần; VN-Index 60 phiên sau TB +5,9% (TB 2,9%), dương 5/8. Quá mua đồng loạt ở VN thường là **đầu sóng tăng, không phải đỉnh**, nhưng 8 lần là quá ít để kết luận.

## 4. Phần 2 — Thay / bổ sung MA40 trong chiến lược chuẩn (2016–2026)
Chiến lược chuẩn chạy lại khớp handoff (17,0%/năm, Sharpe 1,32, sụt −30,1%).
| Điều kiện "thị trường tốt" | Lãi/năm tổng vốn | Vốn dùng | Lãi/năm vốn thực dùng | Phí 0,5% | Sụt max | Sharpe | Chênh Sharpe (90%) |
|---|---|---|---|---|---|---|---|
| **S0: MA40 (đang dùng)** | **17,0%** | 57% | **29,5%** | 15,6% | −30,1% | **1,32** | — |
| R1: VNI-tuần > 50 thay MA40 | 17,8% | 63% | 28,4% | 16,2% | −35,4% | 1,32 | −0,00 (−0,28 … +0,28) |
| R2: MA40 VÀ VNI-tuần > 50 | 16,8% | 54% | 31,1% | 15,4% | −26,8% | 1,32 | 0,00 (−0,19 … +0,20) |
| R3: độ rộng B50 > 50 thay MA40 | 16,7% | 63% | 26,7% | 15,2% | −26,1% | 1,31 | −0,01 (−0,40 … +0,34) |
| R4: MA40 HOẶC B50 > 60 | 17,7% | 69% | 25,6% | 16,0% | −30,4% | 1,28 | −0,04 (−0,24 … +0,19) |
| **Walk-forward** (mỗi năm chọn theo 3 năm trước) | 16,0% | 58% | 27,7% | 14,6% | −29,8% | 1,27 | −0,06 (−0,27 … +0,16) |
Walk-forward hơn S0 3/11 năm, bằng 4, kém 4 → T1 ❌ T2 ✅ T3 ❌ T4 ❌ → **không thêm**. R2 và R3 (cố định) có sụt vốn nhỏ hơn S0 3–4 điểm %, nhưng đó là số **trong mẫu**; walk-forward không giữ được lợi thế này.

## 5. Độ rộng theo năm (2012–2026)
| Năm | VN-Index | B50 TB | % ngày B50 > 50 |
|---|---|---|---|
| 2017 | +46,5% | 51,7 | 53% |
| 2020 | +14,2% | 58,0 | 62% |
| 2021 | +33,7% | 58,9 | 64% |
| 2022 | −34,0% | 42,3 | 41% |
| 2023 | +8,2% | 52,1 | 53% |
| 2024 | +11,9% | 48,8 | 49% |
| **2025** | **+40,5%** | **48,1** | **41%** |
| **2026** (đến 26/11) | −8,9% | **41,3** | **27%** |
Sóng 2020–2021 là sóng "rộng": số đông cổ phiếu khỏe, và chiến lược 52 tuần thắng lớn (2021 +74,3%). Sóng 2025 là sóng "hẹp": chỉ số tăng 40,5% nhưng phần lớn thời gian chưa tới nửa số cổ phiếu khỏe. Điều này giải thích vì sao 2025 chiến lược chuẩn chỉ +21,0% dù VN-Index +40,5%.

## 6. Thị trường hiện tại (26/11/2026), đọc theo bản đồ
- VNI-tuần = 14 (< 20), VNI-ngày = 22, B50 = 16% (TB 20 phiên 36%), W20 = 50% (chưa tới mốc "rửa sạch" 70%), O80 = 3,5%. VN-Index dưới MA40 tuần (từ 25/09/2026).
- Theo bản đồ 2012–2026: (a) Stochastic VN-Index không cho biết hướng VN-Index; (b) khi VNI-tuần < 20, mua mã gần đỉnh 52 tuần thường kém trong 1–3 tháng sau (bằng chứng mỏng) → **khớp với việc chiến lược chuẩn đang đứng ngoài**; (c) B50 dưới 20 thường có nhịp bật ngắn, nhưng chỉ là gợi ý.
- Đây là mô tả thống kê, không phải khuyến nghị mua bán.

## 7. Giới hạn
- Độ rộng tính trên cổ phiếu GTGD ≥ 1 tỷ trong dữ liệu repo; thiên lệch sống sót trước 2020.
- Các vùng chồng lấn theo thời gian (dự báo 20/60 phiên), nên số đợt độc lập ít hơn số ngày nhiều; đã dùng bootstrap khối để bù.
- Số lần thử: phần 2 thêm 4 + 1 walk-forward → cộng dồn ~140. Phần 1 là 52 phép đo mô tả.

## 8. Đề xuất (Ý KIẾN)
1. Không đổi chiến lược chuẩn. MA40 vẫn là bộ lọc thị trường đơn giản nhất mà không kém gì.
2. Dùng độ rộng B50 làm **chỉ số theo dõi** trong báo cáo hằng ngày/tuần của Hermes, không làm luật mua bán: báo B50, W20, VNI-tuần, trạng thái MA40, kèm câu đọc theo bản đồ ở mục 3. Nó giúp anh thấy thị trường đang "rộng" hay "hẹp", đúng câu hỏi anh đặt ra cho năm 2026.

## Phụ lục (29/11 ~9h) — Kết hợp Stochastic với chỉ báo khác có thêm thông tin không? (đo mô tả, không phải phép thử chiến lược)
Code `code/tuong_quan_chi_bao.py`, số gốc `out/tuong_quan_chi_bao.txt`. Mỗi cuối tháng 2012–2026, rổ GTGD ≥ 1 tỷ.
- Tương quan thứ hạng giữa các chỉ báo: Stochastic 14 với Stochastic 8: 0,88; với Giá/MA20: 0,84; với Bollinger: 0,82; với RSI14: 0,80. RSI14 với Giá/MA20 và với Giá/MA50: 0,88. → Các chỉ báo dao động ngắn hạn gần như đo **cùng một thứ** (giá đang ở đâu so với vài tuần gần đây).
- Khả năng dự báo lãi 20 phiên tới (tương quan thứ hạng giữa điểm và lãi sau đó, gọi là IC): mọi chỉ báo dao động đều **dương nhỏ**, +0,023 đến +0,036 (đúng 58–62% số tháng) → điểm cao (gọi là "quá mua") thì lãi sau đó cao hơn một chút, tức ở VN là **đà tăng, không phải đảo chiều**. Gần đỉnh 52 tuần: **+0,081** (đúng 69% số tháng), gấp 2–3 lần, và chỉ tương quan 0,12–0,58 với các chỉ báo dao động.
- Hệ quả: ghép Stochastic với RSI, Bollinger hay MA20 gần như không thêm thông tin mới, chỉ thêm số lần thử (dễ ăn may trên dữ liệu cũ).
