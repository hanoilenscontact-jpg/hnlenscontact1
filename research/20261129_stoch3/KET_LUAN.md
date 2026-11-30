# KẾT LUẬN — "3 chỉ báo trên 50, Stochastic 8 nhúng xuống rồi quay lại" (video TraderDNA), 29/11/2026
Luật chốt trước: `LUAT_CHOT_TRUOC.md` (không sửa sau khi có số). Code: `code/`. Số gốc: `out/ket_qua_phan_a.txt`, `out/ket_qua_phan_b.txt`, `out/thong_ke_lenh.txt`.
Phí **0,3% cả vòng** (0,15%/chiều). Chỉ báo đúng thông số video: Stochastic (8,3,3), (14,3,3), RSI 14; khung ngày; chỉ chiều mua.
Đã kiểm: không nhìn trước tương lai (cắt dữ liệu ở 3 ngày → 0 lệch); Stochastic 8 tính tay khớp tuyệt đối; tín hiệu FPT ngày 17/09/2026 đúng mẫu hình (S8 rơi 42,9 → 21,4 rồi lên 59,8, trong khi S14 và RSI giữ trên 55).

## 1. Kết luận ngắn
- **Không đạt, cả khi dùng làm chiến lược riêng lẫn làm bộ lọc.**
- Dùng riêng: tín hiệu có thật, hơn hẳn chọn mã ngẫu nhiên. Nhưng lãi chỉ **6,8%/năm trên tổng vốn** (2012–2026) vì để tiền rảnh nhiều; tính trên vốn thực dùng là 12,7%. Với phí 0,5% cả vòng thì thua VN-Index.
- "Không thể thua" là sai: tỷ lệ lệnh thắng chỉ **32–48%**.
- Làm bộ lọc cho Gần đỉnh 52 tuần: giảm sụt vốn được 4 điểm % nhưng mất 1,1 điểm % lãi/năm; không qua ngưỡng chốt trước.

## 2. Phần A — chiến lược riêng (năm thi 2012–2026)
Mua mở cửa phiên sau tín hiệu; tối đa 20 mã. Cách bán (video không nói, em chốt trước): B1 giữ 15 phiên; B2 bán khi S14 hoặc RSI xuống ≤ 50.

| | Lãi/năm tổng vốn | Vốn dùng TB | Lãi/năm vốn thực dùng | Phí 0,5% | Sụt max | Sharpe |
|---|---|---|---|---|---|---|
| **Walk-forward** (chọn B1/B2 theo 3 năm trước; chọn B2 ở 12/15 năm) | **6,8%** | 54% | **12,7%** | 4,6% (≈ 8,5% trên vốn dùng) | −42,5% | 0,54 |
| Ngẫu nhiên cùng nhịp (TB 100 lần) | 0,3% | | | | | |
| VN-Index | 10,9% | 100% | 10,9% | | −45,3% | 0,66 |

- z = 3,67 (đạt); hơn trung vị ngẫu nhiên 12/15 năm (đạt); phí 0,5% cả vòng: 4,6% < 10,9% (**trượt**). Kể cả tính trên vốn thực dùng (≈ 8,5%) vẫn thua VN-Index → **không đạt**.
- Lợi thế so với ngẫu nhiên là thật, nhưng nhỏ: vào lúc mã đang khỏe bị nhúng ngắn thì tốt hơn vào bừa, chưa đủ để bù phí và tiền nằm chờ.

Từng cách bán (cố định 2012–2026; chỉ mô tả, chọn cái tốt nhất ở đây là **trong mẫu**):
| | Lãi/năm | Vốn dùng | Trên vốn dùng | Chưa phí | Sụt max | z | Số lệnh | Giữ TB | Tỷ lệ thắng | Lãi TB lệnh thắng / lỗ TB lệnh thua |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 giữ 15 phiên | 5,5% | 63% | 8,8% | 8,8% | −55,4% | 3,61 | 2.980 | 15 phiên | **47,6%** | +9,8% / −7,3% |
| B2 bán khi S14/RSI ≤ 50 | 7,7% | 50% | 15,3% | 11,1% | −42,5% | 4,15 | 3.141 | 11 phiên | **32,3%** | +13,0% / −4,6% |
(Số lệnh và tỷ lệ thắng tính cho lệnh mở 2012–2026, đã trừ phí 0,3%.)

Từng năm (%, walk-forward / trung vị ngẫu nhiên / VN-Index): 2012 6,4 / 6,0 / 18,2 · 2013 1,9 / 1,2 / 22,0 · 2014 5,6 / 6,2 / 8,1 · 2015 3,0 / −6,3 / 6,1 · 2016 8,9 / −4,3 / 14,8 · 2017 12,2 / 5,4 / 48,0 · 2018 −4,6 / −14,5 / −9,3 · 2019 7,4 / −4,9 / 7,7 · 2020 47,6 / 30,9 / 14,9 · 2021 88,6 / 52,3 / 35,7 · 2022 −29,2 / −29,0 / −32,8 · 2023 −8,0 / 8,1 / 12,2 · 2024 −1,4 / −3,9 / 12,1 · 2025 14,7 / 2,4 / 40,9 · 2026 −12,1 / −21,4 / −8,7.

## 3. Phần B — bộ lọc cho chiến lược chuẩn (năm thi 2016–2026)
S0 chạy lại khớp handoff: 17,0%/năm, Sharpe 1,32, sụt −30,1%. Bộ lọc chỉ áp cho mã MỚI.

| (2016–2026) | Lãi/năm tổng vốn | Vốn dùng | Trên vốn dùng | Phí 0,5% | Sụt max | Sharpe | Chênh Sharpe vs S0 (90%) |
|---|---|---|---|---|---|---|---|
| **S0 chuẩn** | **17,0%** | 57% | **29,5%** | 15,6% | −30,1% | **1,32** | — |
| L1: chỉ mua mã có tín hiệu 3 chỉ báo trong 5 phiên | 15,1% | 52% | 29,2% | 13,8% | −27,0% | 1,26 | −0,06 (−0,43 … +0,27) |
| L2: chỉ mua mã có S14 > 50 và RSI > 50 | 16,7% | 58% | 28,9% | 15,3% | −30,2% | 1,29 | −0,03 (−0,10 … +0,03) |
| **Walk-forward** | 15,9% | 56% | 28,1% | 14,5% | **−26,0%** | 1,26 | −0,07 (−0,28 … +0,15) |

Walk-forward so với S0: lãi −1,1 điểm %/năm; sụt max nhỏ hơn 4,1 điểm % (ngưỡng 5); không năm nào hơn, 7 năm bằng, 4 năm kém. T1 ❌ (4,1 < 5), T2 ✅, T3 ❌, T4 ❌ → **không thêm vào chuẩn**.
Từng năm (%, WF / S0): 2016 13,9 / 16,0 · 2017 59,5 / 59,5 · 2018 −0,5 / −0,5 · 2019 17,2 / 21,6 · 2020 35,2 / 37,7 · 2021 69,2 / 74,3 · 2022 −17,6 / −17,6 · 2023 −6,2 / −6,2 · 2024 22,7 / 22,7 · 2025 21,0 / 21,0 · 2026 −10,7 / −10,7.

## 4. Nhận xét
- Video minh họa trên khung giờ của ngoại hối/vàng, nơi giá dao động liên tục và phí rất thấp. Cổ phiếu VN khung ngày có phí 0,3% cả vòng, biên độ trần/sàn và T+2,5, nên cùng tín hiệu thì kém hấp dẫn hơn nhiều.
- Cả ba bài thử chỉ báo dao động hôm nay (Stochastic RSI, MA, bộ 3 Stochastic/RSI) đều cho cùng một kết quả: lọc ngắn hạn không cải thiện được tín hiệu "gần đỉnh 52 tuần", vốn là tín hiệu nhiều tháng. Cái giúp giảm sụt vốn hiệu quả nhất vẫn là bộ lọc thị trường MA40.

## 5. Giới hạn
- Video không nói cách bán; B1/B2 là cách em chốt trước. Cách bán khác có thể cho kết quả khác.
- Thiên lệch sống sót trước 2020; VN-Index chưa cộng cổ tức.
- Số lần thử cộng dồn ~135.

## 6. Đề xuất (Ý KIẾN)
Giữ nguyên chiến lược chuẩn cho paper trade 04/12. Với video quảng cáo kiểu "không thể thua" sau này, em có thể thử nhanh bằng đúng khung này (chốt luật → walk-forward → ngẫu nhiên cùng nhịp → tỷ lệ thắng thật).
