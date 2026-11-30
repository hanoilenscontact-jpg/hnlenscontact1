# KẾT LUẬN — Stochastic RSI cắt 50 + cắt lỗ dưới MA (29/11/2026)
Luật chốt trước: `LUAT_CHOT_TRUOC.md` (không sửa sau khi có số). Code: `code/`. Số gốc: `out/ket_qua_phan_a.txt`, `out/ket_qua_phan_b.txt`, các CSV trong `out/`.
Phí **0,3% cả vòng** (0,15%/chiều). Chỉ báo mặc định 14, 14, 3, 3, không dò. Đã kiểm: %K và MA không nhìn trước tương lai (cắt dữ liệu ở 3 ngày → 0 lệch); %K tính lại bằng vòng lặp tay khớp đến 1e-13.

## 0. SSRN có nghiên cứu này không?
**Không.** Em không tìm thấy bài SSRN nào kiểm định đúng quy tắc "Stochastic RSI cắt 50 + cắt lỗ dưới MA". Quy tắc này chủ yếu lưu hành trên TradingView và các trang hướng dẫn. Các nghiên cứu học thuật về RSI/Stochastic nói chung thường cho kết quả không ổn định và khó thắng mua-và-giữ.

## 1. Kết luận ngắn
- **Phần A — chiến lược riêng: KHÔNG ĐẠT.** 8,9%/năm (2012–2026, walk-forward), sụt vốn −53,2%. Có hơn chọn mã ngẫu nhiên (z 3,09), nhưng thua VN-Index (10,9%) và thua xa Gần đỉnh 52 tuần (19,5%/năm cùng engine, đợt 2).
- **Phần B — bộ lọc cho chiến lược chuẩn: KHÔNG THÊM.** Không tổ hợp nào tốt hơn chiến lược chuẩn. Riêng cắt lỗ dưới MA20 làm hỏng rõ (Sharpe giảm 0,41, khoảng tin cậy nằm hẳn dưới 0).

## 2. Phần A — Stochastic RSI như chiến lược riêng (năm thi 2012–2026)
Mua khi %K cắt lên 50 và giá trên MA; bán khi giá đóng cửa dưới MA (có bản bán thêm khi %K cắt xuống 50). Tối đa 20 mã.

| | Lãi/năm tổng vốn | Vốn dùng TB | Lãi/năm vốn thực dùng | Phí 0,5% cả vòng | Sụt max | Sharpe |
|---|---|---|---|---|---|---|
| **Walk-forward** (chọn biến thể theo 3 năm trước) | **8,9%** | 90% | 9,9% | 6,8% | −53,2% | 0,55 |
| Ngẫu nhiên cùng nhịp (mua cùng ngày, giữ cùng số ngày), TB 100 lần | 1,8% | | | | | |
| VN-Index | 10,9% | | | | −45,3% | 0,66 |

- z = 3,09 so với ngẫu nhiên (đạt); hơn trung vị ngẫu nhiên 11/15 năm (đạt); phí 0,5% cả vòng: 6,8% < VN-Index 10,9% (**trượt**) → **không đạt**.
- Walk-forward chọn bản "MA50, chỉ cắt lỗ dưới MA" ở 14/15 năm.

Từng biến thể cố định (2012–2026; chỉ để mô tả, chọn cái tốt nhất ở đây là **trong mẫu**):
| Biến thể | Lãi/năm | Vốn dùng | Lãi trên vốn dùng | Chưa phí | Sụt max | z | Số lệnh | Giữ TB |
|---|---|---|---|---|---|---|---|---|
| MA20, cắt lỗ | 3,4% | 86% | 4,0% | 9,4% | −65,6% | 2,62 | 12.134 | 11 phiên |
| MA20, cắt lỗ hoặc %K < 50 | −3,5% | 80% | −4,3% | 5,5% | −72,6% | −0,06 | 19.047 | 6 phiên |
| MA50, cắt lỗ | 9,1% | 90% | 10,1% | 12,2% | −53,2% | 3,22 | 6.273 | 23 phiên |
| MA50, cắt lỗ hoặc %K < 50 | −1,4% | 78% | −1,8% | 7,2% | −73,9% | 0,35 | 17.993 | 7 phiên |
Ý nghĩa: phần "thắng ngẫu nhiên" đến từ **chỉ cầm mã đang trên MA50** (đi theo xu hướng), không phải từ Stochastic RSI. Bán khi %K cắt xuống 50 làm số lệnh gấp 1,5–3 lần, phí ăn hết lãi.

Từng năm (%, walk-forward / trung vị ngẫu nhiên / VN-Index): 2012 5,2 / 7,8 / 18,2 · 2013 17,9 / 12,7 / 22,0 · 2014 32,2 / 19,4 / 8,1 · 2015 8,7 / −11,3 / 6,1 · 2016 0,8 / −12,1 / 14,8 · 2017 41,7 / 23,6 / 48,0 · 2018 −5,7 / −19,5 / −9,3 · 2019 15,4 / −3,9 / 7,7 · 2020 40,1 / 30,1 / 14,9 · 2021 88,9 / 93,7 / 35,7 · 2022 −42,0 / −47,5 / −32,8 · 2023 11,9 / 21,9 / 12,2 · 2024 7,0 / 2,0 / 12,1 · 2025 10,0 / −1,7 / 40,9 · 2026 −36,9 / −26,9 / −8,7.

## 3. Phần B — bộ lọc cho chiến lược chuẩn (năm thi 2016–2026)
Chiến lược chuẩn S0 = Gần đỉnh 52 tuần, 20 mã, bỏ 2 mã/tuần, trendline tuần, MA40 VN-Index bỏ dần, bán khi giảm sàn. Chạy lại khớp đúng handoff: **17,0%/năm, Sharpe 1,32, sụt −30,1%**.

| Tổ hợp (cố định, 2016–2026) | Lãi/năm tổng vốn | Vốn dùng | Lãi/năm vốn thực dùng | Phí 0,5% | Sụt max | Sharpe | Chênh Sharpe vs S0 (90%) |
|---|---|---|---|---|---|---|---|
| **S0 chuẩn** (không lọc, không cắt lỗ MA) | **17,0%** | 57% | **29,5%** | 15,6% | −30,1% | **1,32** | — |
| Mua khi %K > 50 | 16,3% | 58% | 28,2% | 14,9% | −33,0% | 1,26 | −0,06 (−0,25 … +0,12) |
| Mua khi %K vừa cắt lên 50 | 15,1% | 56% | 27,2% | 13,8% | **−28,4%** | 1,25 | −0,08 (−0,40 … +0,20) |
| Cắt lỗ dưới MA20 | 9,8% | 49% | 20,2% | 7,1% | −31,6% | 0,91 | **−0,41 (−0,58 … −0,27)** |
| Cắt lỗ dưới MA50 | 14,9% | 55% | 27,2% | 13,1% | −32,8% | 1,21 | −0,11 (−0,18 … −0,05) |
| %K > 50 + MA20 | 10,3% | 49% | 21,0% | 7,6% | −30,5% | 0,94 | −0,38 |
| %K > 50 + MA50 | 14,3% | 55% | 26,1% | 12,5% | −34,9% | 1,16 | −0,16 |
| %K cắt 50 + MA20 | 8,9% | 47% | 18,9% | 6,3% | −30,7% | 0,87 | −0,45 |
| %K cắt 50 + MA50 | 13,4% | 53% | 25,6% | 11,7% | −31,7% | 1,16 | −0,16 |

**Walk-forward** (mỗi năm chọn tổ hợp tốt nhất 3 năm trước, gồm cả S0): 15,8%/năm (vốn thực dùng 28,0%), sụt −30,1%, Sharpe 1,27. So với S0: chênh Sharpe −0,05 (90%: −0,23 … +0,12), lãi −1,2 điểm %. Tốt hơn S0 2 năm (2018, 2026), bằng 6 năm (năm chọn đúng S0), kém 3 năm (2016, 2019, 2020).
→ T1 ❌, T2 ✅, T3 ❌, T4 ❌ → **không thêm vào chuẩn**.

## 4. Vì sao không ăn
1. **Cắt lỗ dưới MA bán mất mã đúng lúc nó rung lắc trước khi chạy tiếp.** Lệnh thắng của chiến lược 52 tuần trung bình giữ 35 phiên, lãi +16,9% (handoff). MA20 cắt quá sớm: số lệnh tăng từ 3.372 lên 7.202, lãi giảm 7,2 điểm %/năm. Điều này khớp nhận định trước đây của anh: cắt lỗ cố định / trailing không giúp ích.
2. **Stochastic RSI đo đà rất ngắn (vài ngày), trong khi tín hiệu 52 tuần đo đà nhiều tháng.** Lọc theo %K chủ yếu làm bỏ lỡ hoặc mua trễ mã tốt. Bản "%K vừa cắt lên 50" giảm sụt được 1,7 điểm % nhưng mất 1,9 điểm % lãi/năm; khoảng tin cậy chứa 0, nên không phân biệt được với may rủi.
3. **Chiến lược riêng** chỉ có lợi thế nhờ "giá trên MA50", một dạng đà tăng yếu hơn hẳn Gần đỉnh 52 tuần.

## 5. Giới hạn
- 12 biến thể mới + 2 walk-forward; số lần thử cộng dồn ~129.
- Thiên lệch sống sót trước 2020 vẫn còn. VN-Index chưa cộng cổ tức.
- Phần B dùng đúng engine tuần của chiến lược chuẩn; phần A dùng engine ngày của đợt 2 (cùng luật khớp và phí).

## 6. Đề xuất (Ý KIẾN)
Giữ nguyên chiến lược chuẩn cho paper trade 04/12, không thêm Stochastic RSI hay cắt lỗ theo MA. Nếu muốn có quy tắc bán theo ngày, chỉ nên giữ luật bán khi giảm sàn hiện có.
