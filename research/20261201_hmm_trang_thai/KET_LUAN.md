# KẾT LUẬN — Trạng thái thị trường bằng HMM (mô hình ẩn) cho chiến lược chuẩn S0 (01/12/2026)
Luật chốt trước: `LUAT_CHOT_TRUOC.md`. Code: `code/hmm_regime.py`, `code/chay_hmm.py`, `code/phan_tich.py`. Số gốc: `out/ket_qua.txt`, `out/A_*.csv`, `out/B_*.csv`, `out/hmm_loc_theo_ngay.csv`.
Nguồn phương pháp: repo *Machine Learning for Trading* bản 3 (Stefan Jansen), ch.9 `11_hmm_regimes` và ch.16 `10_regime_backtest_analysis`.

Thuật ngữ: **HMM** = mô hình tự chia thị trường thành 2 "chế độ" (yên / căng thẳng) theo lãi và độ dao động. **Sharpe** = lãi chia độ lắc của lãi (cao = lãi đều). **Sụt max** = mức giảm vốn lớn nhất từ đỉnh. **Vốn thực dùng** = phần tiền đang nằm trong cổ phiếu.

## 1. Kết luận ngắn
1. **HMM không thay hay bổ sung được MA40.** Bản walk-forward (mỗi năm chọn theo 3 năm trước) kém S0 trên cả 4 tiêu chí: lãi 13,9%/năm vs 17,0%/năm, Sharpe 1,09 vs 1,32, sụt max −33,5% vs −30,1% (2016–2026, phí 0,3% cả vòng); chỉ hơn S0 3/11 năm. → **Không thêm vào chuẩn.**
2. **"Thị trường yên thì S0 thắng" KHÔNG phải điều kiện bền.** 2016–2020: ngày yên S0 lãi 46,2%/năm trên vốn thực dùng, ngày căng thẳng 20,1%. Nhưng 2021–2026 đảo ngược: ngày yên chỉ 13,5%, ngày căng thẳng 26,5%. Điều kiện đổi dấu giữa hai nửa → không dùng làm luật được.
3. Kiểm tra kỹ thuật đạt: S0 chạy lại khớp đúng (17,0% / 1,32 / −30,1%, 2016–2026); xác suất HMM cắt dữ liệu ở 3 ngày lệch 0 → không nhìn trước tương lai.

## 2. Phần A — Thay / bổ sung MA40 (2016–2026, phí 0,3% cả vòng)
| Điều kiện "thị trường tốt" | Lãi/năm tổng vốn | Vốn dùng TB | Lãi/năm vốn thực dùng | Phí 0,5% | Sụt max | Sharpe | Chênh Sharpe (90%) |
|---|---|---|---|---|---|---|---|
| **S0: MA40 (đang dùng)** | **17,0%** | 57% | **29,5%** | 15,6% | −30,1% | **1,32** | — |
| H1: HMM yên thay MA40 | 13,2% | 57% | 23,2% | 11,8% | −37,5% | 1,06 | −0,26 (−0,64 … +0,07) |
| H2: MA40 VÀ HMM yên | 14,7% | 48% | 30,9% | 13,5% | −32,1% | 1,22 | −0,11 (−0,46 … +0,20) |
| H3: MA40 HOẶC HMM yên | 16,2% | 67% | 24,4% | 14,6% | −35,8% | 1,23 | −0,09 (−0,27 … +0,06) |
| **Walk-forward** | 13,9% | 58% | 23,8% | 12,5% | −33,5% | 1,09 | −0,23 (−0,51 … +0,04) |
| Đối chứng: không lọc thị trường | 16,8% | 75% | 22,5% | 15,0% | −38,7% | 1,19 | −0,13 (−0,39 … +0,16) |
| Đối chứng: VN-Index mua giữ | 10,1% | 100% | 10,1% | — | −45,3% | 0,61 | — |
T1 ❌ T2 ❌ T3 ❌ T4 ❌ (hơn S0 3/11 năm, bằng 4, kém 4). Số từng tổ hợp cố định là **trong mẫu**, chỉ mô tả.

### Theo năm (%, phí 0,3% cả vòng)
| Năm | Walk-forward | S0 | H1 | H2 | H3 | Không lọc | VN-Index | Vốn dùng S0 |
|---|---|---|---|---|---|---|---|---|
| 2016 | 18,9 | 16,0 | 18,9 | 16,0 | 20,4 | 21,2 | 14,8 | 60 |
| 2017 | 63,7 | 59,5 | 63,7 | 63,7 | 59,5 | 59,5 | 48,0 | 85 |
| 2018 | −8,8 | −0,5 | −8,8 | −5,6 | −3,9 | −4,8 | −9,3 | 36 |
| 2019 | 17,9 | 21,6 | 21,3 | 17,9 | 27,0 | 24,2 | 7,7 | 64 |
| 2020 | 41,4 | 37,7 | 42,4 | 41,4 | 38,6 | 45,0 | 14,9 | 39 |
| 2021 | 46,0 | 74,3 | 46,0 | 46,0 | 74,3 | 73,1 | 35,7 | 83 |
| 2022 | −23,4 | −17,6 | −27,1 | −21,6 | −23,4 | −27,5 | −32,8 | 22 |
| 2023 | −6,2 | −6,2 | −7,0 | −6,8 | −6,9 | −4,4 | 12,2 | 39 |
| 2024 | 22,7 | 22,7 | 15,7 | 17,7 | 19,9 | 23,1 | 12,1 | 73 |
| 2025 | 21,0 | 21,0 | 18,1 | 18,4 | 23,0 | 27,1 | 40,9 | 73 |
| 2026* | −10,7 | −10,7 | −7,3 | −0,3 | −13,8 | −12,5 | −7,4 | 56 |
*2026 đến 26/11/2026. H2 năm 2026 chỉ −0,3% nhưng là một năm, trong mẫu; walk-forward không chọn được nó trước → không tính là bằng chứng.

## 3. Phần B — S0 chia theo chế độ HMM hôm trước (mô tả, lãi/năm = lãi TB ngày × 250)
| Giai đoạn | Chế độ | % thời gian | Lãi/năm tổng vốn | Vốn dùng | Lãi/năm vốn thực dùng | Sharpe |
|---|---|---|---|---|---|---|
| 2016–2026 | yên | 59% | 20,4% | 67% | 30,6% | 1,56 |
| 2016–2026 | căng thẳng | 41% | 10,8% | 44% | 24,5% | 0,94 |
| 2016–2020 | yên | 30% | 31,8% | 69% | 46,2% | 2,75 |
| 2016–2020 | căng thẳng | 16% | 7,0% | 35% | 20,1% | 0,68 |
| 2021–2026 | yên | 29% | 8,7% | 65% | 13,5% | 0,60 |
| 2021–2026 | căng thẳng | 25% | 13,3% | 50% | 26,5% | 1,10 |
Cách đọc: gộp 2016–2026 trông như "yên thì tốt", nhưng đó là do 2016–2020 kéo. Từ 2021 quan hệ đảo ngược. Đây đúng là kiểu con số gộp anh đã cấm dùng làm kết luận.

## 4. Ý nghĩa cho anh
- MA40 tiếp tục là bộ lọc thị trường của S0. Sau Stochastic, độ rộng (29/11) và nay HMM, đã có 3 họ bộ lọc thị trường không thắng được MA40 ngoài mẫu.
- Năm 2026 HMM xếp 82% số ngày là "căng thẳng" dù độ dao động không quá cao — mô hình thấy năm nay khác hẳn 3 năm trước nó học. Chỉ là mô tả.
- Số biến thể cộng dồn: ~156 + 3 + 1 walk-forward = **~160**.

## Sửa sau
- Kỹ thuật (không đổi mô hình): chuẩn hóa 2 chuỗi bằng trung bình/độ lệch của chính cửa sổ học, và bỏ qua điểm khởi đầu bị hỏng số học (hiệp phương sai suy biến). Lý do: lần chạy đầu báo lỗi số học do lãi ngày quá nhỏ.
