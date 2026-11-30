# KẾT LUẬN — ghép "Gần đỉnh 52 tuần" (High52) với "Ít biến động riêng" (IdioVolAHT), 29/11/2026
Luật chốt trước: `LUAT_CHOT_TRUOC.md`. Code: `code/run_ghep.py`. Số gốc: `out/ket_qua.txt`, `out/tong_hop.csv`, `out/theo_nam.csv`.
Mọi số: **2013–2026** (đến 26/11), phí **0,3% cả vòng**, 20 mã mỗi phần, xét cuối tháng, khớp mở cửa phiên sau, chặn trần/sàn, bỏ ETF.

## 1. Kết luận một câu
**Cả hai cách ghép đều KHÔNG đạt luật → không thêm vào chiến lược chuẩn.** Bản đang dùng (High52 + đứng ngoài khi VN-Index dưới MA40) vẫn tốt nhất. Lúc thị trường xấu, cầm tiền mặt tốt hơn cầm mã ít biến động.

## 2. Bảng chính (2013–2026)
"Sharpe" = lãi TB chia độ dao động, quy ra năm; càng cao thì lãi càng "êm". "Vốn dùng" = phần vốn trung bình đang cầm cổ phiếu.

| | Lãi/năm trên tổng vốn | Vốn dùng TB | Lãi/năm trên vốn thực dùng | Phí 0,5% cả vòng | Sụt vốn max | Sharpe | z so với ngẫu nhiên |
|---|---|---|---|---|---|---|---|
| G1 — chia đôi 50/50 | 15,0% | 100% | 15,0% | 13,9% | **−29,6%** | 0,95 | 6,45 |
| G2 — dưới MA40 thì đổi sang IdioVolAHT | 17,4% | 100% | 17,4% | 15,7% | −38,2% | 0,92 | 6,08 |
| **(b) High52 + MA40 đứng ngoài (bản đang dùng, phiên bản tháng)** | 16,5% | **69%** | **24,1%** | 15,1% | −32,1% | 0,97 | 6,84 |
| (a) High52 đơn lẻ | 19,4% | 100% | 19,4% | 17,6% | −42,0% | 0,99 | 7,09 |
| (c) IdioVolAHT đơn lẻ | 10,4% | 100% | 10,4% | 9,9% | −32,1% | 0,75 | 2,64 |
| VN-Index | 10,4% | | | | −45,3% | 0,64 | |

## 3. So với bản đang dùng (b), theo 4 tiêu chí chốt trước
Khoảng trong ngoặc = khoảng tin cậy 90% từ bootstrap 2.000 lần (lấy lại ngẫu nhiên các khối 21 phiên liền nhau). Khoảng chứa số 0 nghĩa là chưa phân biệt được tốt hay xấu.

| | Chênh Sharpe | Chênh lãi/năm | Chênh sụt max | T1 | T2 | T3 | T4 | Kết luận |
|---|---|---|---|---|---|---|---|---|
| G1 | −0,02 (−0,34 … +0,27) | −1,5 điểm % (−7,5 … +4,0) | tốt hơn 2,5 điểm % | ❌ | ✅ | ❌ | ✅ | **Không** |
| G2 | −0,05 (−0,32 … +0,17) | +0,8 điểm % (−4,7 … +5,5) | **tệ hơn 6,2 điểm %** | ❌ | ✅ | ❌ | ✅ | **Không** |
T1 = Sharpe hơn ≥ 0,10 hoặc sụt max nhỏ hơn ≥ 5 điểm %; T2 = lãi không thấp hơn quá 2 điểm %; T3 = cận dưới chênh Sharpe > −0,05; T4 = phí 0,5% vẫn hơn VN-Index và z ≥ 2.

Chỉ để mô tả, so với High52 đơn lẻ: G1 giảm sụt max 12,5 điểm % (−42,0% → −29,6%) nhưng mất 4,3 điểm % lãi/năm, Sharpe gần như không đổi (−0,04).

## 4. Từng năm (%, trên tổng vốn)
| Năm | G1 50/50 | G2 đổi MA40 | (b) đang dùng | Vốn dùng (b) | High52 | IdioVolAHT | VN-Index |
|---|---|---|---|---|---|---|---|
| 2013 | 43,7 | 57,6 | 36,6 | 91% | 53,6 | 34,3 | 22,0 |
| 2014 | 24,5 | 32,4 | 35,5 | 91% | 25,2 | 23,1 | 8,1 |
| 2015 | 18,3 | 8,9 | −5,4 | 36% | 35,5 | 3,0 | 6,1 |
| 2016 | 12,9 | 6,5 | 2,4 | 69% | 24,5 | 2,1 | 14,8 |
| 2017 | 41,8 | 48,1 | 48,1 | 100% | 48,1 | 35,4 | 48,0 |
| 2018 | −2,2 | 0,7 | 1,7 | 40% | 2,3 | −6,9 | −9,3 |
| 2019 | 13,4 | 10,6 | 4,7 | 68% | 16,9 | 9,7 | 7,7 |
| 2020 | 14,2 | 30,6 | 35,3 | 35% | 7,9 | 20,3 | 14,9 |
| 2021 | 63,5 | 93,5 | 93,5 | 100% | 93,5 | 37,0 | 35,7 |
| 2022 | −22,8 | −32,2 | **−18,5** | 32% | −33,2 | −11,4 | −32,8 |
| 2023 | −2,0 | −4,1 | −5,9 | 43% | −7,0 | 2,8 | 12,2 |
| 2024 | 26,8 | 34,5 | 32,9 | 92% | 37,9 | 16,1 | 12,1 |
| 2025 | 21,4 | 28,6 | 24,4 | 92% | 34,0 | 9,6 | 40,9 |
| 2026 | −14,5 | −18,9 | −10,9 | 74% | −15,2 | −14,1 | −8,7 |

Theo giai đoạn (lãi/năm trên tổng vốn / sụt max): 2013–2016: G1 24,5 / −27,9 | G2 24,9 / −32,1 | (b) 15,8 / −32,1 | High52 34,4 / −32,1. 2017–2021: G1 24,0 / −26,4 | G2 33,0 / −33,7 | (b) 32,7 / **−21,9** | High52 29,8 / −32,4. 2022–2026: G1 −0,1 / −29,6 | G2 −1,9 / −38,2 | (b) **2,5** / −26,5 | High52 −0,6 / −42,0.

## 5. Vì sao không ăn
- **G2 tệ hơn đúng lúc cần**: năm 2022 G2 −32,2% so với (b) −18,5%. Lý do: khi VN-Index dưới MA40, bản (b) cầm tiền; G2 lại cầm IdioVolAHT, mà nhóm này cũng giảm theo thị trường, chỉ giảm ít hơn High52. Tiền mặt (lãi 0) thắng mã "ít biến động" trong thị trường giảm.
- **G1 êm hơn High52 đơn lẻ nhưng không êm hơn (b)**: MA40 đã cắt phần lớn cú sụt, nên thêm IdioVolAHT chỉ kéo lãi xuống.
- **Khoảng tin cậy rất rộng** (chênh Sharpe khoảng ±0,3): với 14 năm dữ liệu, ba cách G1, G2, (b) chưa thể tách bạch bằng thống kê. Không cách nào chắc chắn hơn cách nào; luật yêu cầu bằng chứng mới được đổi, nên giữ nguyên.

## 6. Một phát hiện phụ: lãi trên vốn thực dùng của bản đang dùng
Bản (b) chỉ cầm cổ phiếu TB 69% thời gian. Lãi 16,5%/năm trên tổng vốn = **24,1%/năm trên vốn thực dùng** (2013–2026). Nếu phần tiền rảnh được gửi lãi, tổng lãi còn tăng thêm (handoff chiều: gửi 5% → +2,4 điểm %/năm, 2016–2026, engine tuần).

**Sửa lỗi em tự phát hiện:** trước đây em tính "vốn thực dùng" theo từng ngày, nên những tháng cầm toàn tiền mặt không được tính (bản (b) ra 16,7% thay vì 24,1%). Nay em dùng đúng ví dụ của anh: lãi/năm ÷ vốn dùng TB. Engine đã sửa. Các số đã cập nhật: đợt 1 họ E −34% → −45%; đợt 2 MomRev 6,0% → 6,1%, FirmAgeMom 3,2% → 1,1%, và vài ô chênh 0,1–0,5 điểm %. Không kết luận nào đổi.

## 7. Độ tin cậy và giới hạn
- Thành phần y nguyên đợt 2 (đã kiểm nhìn trước, tính lại độc lập). Không có tham số nào dò trên dữ liệu phiên này. Riêng MA40 đã được chọn phiên 28/11 trên cùng dữ liệu, nên (b) và G2 cùng mang thiên lệch đó.
- (b) ở đây là **bản tháng đơn giản** (dưới MA40 bán hết). Chiến lược chuẩn thật chạy theo tuần và bỏ dần 2 mã/tuần (17,0%/năm, sụt −30,1%, 2016–2026, theo handoff chiều), nên không so trực tiếp với số ở đây.
- G1 bỏ qua phí cân lại tỷ lệ 50/50 giữa hai nửa (nhỏ, nhưng làm G1 đẹp hơn thật một chút).
- Số lần thử cộng dồn: ~115.

## 8. Đề xuất (Ý KIẾN)
1. Giữ nguyên chiến lược chuẩn cho paper trade 04/12. Không thêm IdioVolAHT.
2. Nếu muốn tăng hiệu quả phần tiền rảnh (31% thời gian), cách chắc nhất là gửi tiết kiệm / quỹ trái phiếu ngắn hạn, không phải cầm cổ phiếu "an toàn".
