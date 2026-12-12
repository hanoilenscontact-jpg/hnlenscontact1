# BÁO CÁO — RSI và Bollinger SAU ngày mua, lệnh thắng vs thua (11/12/2026)
Luật: LUAT_CHOT_TRUOC.md. Code: rsi_bb.py. Số: out/A_mo_ta.csv, out/B_phan_con_lai.csv. Bỏ 2021.
Kiểm giá: giá mua/bán trong danh sách lệnh khớp file giá (lệch > 1%: S0+A 1%, Bản 4 0,2%). Giữ trung vị: S0+A 19 phiên, Bản 4 15 phiên.

**Kết luận theo luật (Phần B): trong nhóm dao động mạnh KHÔNG sự kiện nào có ích (mọi |t| ≤ 1,7).**
Sau khi RSI < 40 hoặc chạm dải BB dưới, lãi phần còn lại TB ≈ 0 đến dương → bán lúc đó không tránh được lỗ, chỉ chốt lỗ ở đáy.

## Phần A — mô tả (VÒNG TRÒN, không dùng kết luận): % lệnh có sự kiện ít nhất 1 phiên lúc giữ
Nhóm dao động mạnh, thắng lớn / thua lớn:
| Sự kiện | S0+A (22 / 30 lệnh) | Bản 4 (33 / 55 lệnh) |
|---|---|---|
| RSI < 50 | 23% / 60% | 9% / 100% |
| RSI < 40 | 0% / 20% | 0% / 82% |
| Chạm BB dưới | 0% / 27% | 0% / 58% |
| Chạm BB trên | 100% / 37% | 97% / 29% |
Khác rất xa nhưng là hệ quả đương nhiên: lệnh thua = giá giảm = RSI thấp, chạm dải dưới.

## Phần B — lãi phần còn lại sau sự kiện đầu tiên (nếu bán ngay thì mất/tránh phần này)
| Mẫu | Sự kiện | S0+A: % lệnh, TB, t (13–19 / 20–26) | Bản 4: % lệnh, TB, t (13–19 / 20–26) |
|---|---|---|---|
| Dao động mạnh | RSI < 50 | 33%, +2,29%, 1,69 (1,64 / 0,60) | 52%, +0,31%, 0,30 (0,50 / 0,15) |
| Dao động mạnh | RSI < 40 | 7%, −0,01%, 0,00 (0,65 / n=2) | 18%, +1,52%, 0,67 (−0,97 / 0,77) |
| Dao động mạnh | Chạm BB dưới | 11%, +1,16%, 0,61 | 17%, +2,79%, 1,16 |
| Dao động mạnh | Chạm BB trên | 60%, +3,25%, 1,71 | 49%, +1,78%, 1,45 |
| Tất cả | RSI < 50 | 51%, +1,99%, 4,54 (4,76 / 0,93) | 41%, +1,06%, 2,41 |
| Tất cả | RSI < 40 | 17%, +0,94%, 1,87 | 13%, +1,25%, 1,58 |
| Tất cả | Chạm BB dưới | 20%, +1,00%, 1,81 | 13%, +1,81%, 2,32 |
| Tất cả | Chạm BB trên | 63%, +4,67%, 6,93 (6,06 / 3,65) | 59%, +2,36%, 5,65 (3,72 / 4,38) |

- Không có sự kiện nào cho lãi phần còn lại ÂM rõ → không có luật bán theo RSI/BB.
- Chạm BB trên (toàn bộ lệnh): giữ tiếp vẫn lãi TB dương rõ ở cả 2 chiến lược, 2 giai đoạn → KHÔNG nên chốt lời khi chạm dải trên. Trùng với cách hai chiến lược đang làm (giữ theo thời gian), nên không sinh luật mới. Lưu ý trung vị S0+A âm (−1,1%): một số ít lệnh chạy dài kéo TB lên. Trong nhóm dao động mạnh không đạt (t 1,7 / 1,45).

## Bổ sung 05:50 — Thoát lệnh khi RSI < 50 / < 40 (ý anh), code thoat_rsi.py, số out/thoat_rsi.csv
Bán ở giá mở cửa phiên sau lần đầu RSI rơi xuống dưới ngưỡng. Tính trên danh sách lệnh (≠ tài khoản), mô tả, không phải backtest.
Nhóm dao động mạnh, lãi TB mỗi lệnh (giữ như cũ → thoát theo RSI):
| | S0+A RSI<50 | S0+A RSI<40 | Bản 4 RSI<50 | Bản 4 RSI<40 |
|---|---|---|---|---|
| Thua lớn chạm ngưỡng | 14 lệnh: −21,4 → −15,4 | 5: −26,2 → −19,0 | 54: −16,9 → −11,0 | 43: −17,8 → −17,5 |
| Thắng lớn chạm ngưỡng | 5: +59,1 → +14,5 | 0 | 3: +28,1 → −7,7 | 0 |
| Lệnh khác chạm ngưỡng | 77: −1,0 → −2,0 | 14: −3,0 → −5,6 | 87: −3,6 → −6,0 | 7: −5,4 → −10,1 |
| CẢ NHÓM (mọi lệnh) | +2,51 → +1,75 | +2,51 → +2,50 | +0,52 → +0,52 | +0,52 → +0,44 |
Toàn bộ lệnh: S0+A +3,70 → +2,75 (RSI<50) / +3,55 (RSI<40); Bản 4 +1,77 → +1,45 / +1,66.
→ Không đỡ lỗ: RSI<40 đến quá muộn (thua lớn Bản 4 gần như không đỡ được gì); RSI<50 đỡ ~6% cho lệnh thua lớn nhưng bán hụt lệnh khác (giảm rồi hồi) và cắt mất vài lệnh thắng lớn → tổng bằng hoặc kém hơn.

## Bổ sung 06:00 — Thoát khi EMA ngắn cắt xuống EMA dài + RSI giảm (ý anh). Luật: LUAT_CHOT_TRUOC_EMA_cat_xuong.md, code ema_cat.py, số out/ema_cat_xuong.csv
**Theo luật: TRƯỢT** (không phương án nào có t ≥ 2; S0+A kém đi, Bản 4 nhích lên).
Lãi TB mỗi lệnh, nhóm dao động mạnh, giữ như cũ → thoát theo luật (t ghép cặp); 2013–19 / 2020–26:
| Phương án | S0+A (293 lệnh) | Bản 4 (277 lệnh) |
|---|---|---|
| EMA5/20 thoát ngay | 2,51 → 2,29 (t −0,8); 2,27→1,72 / 2,82→3,05 | 0,52 → 0,71 (t 0,7); 1,66→1,84 / −0,02→0,17 |
| EMA5/20 không hồi 3 phiên | 2,51 → 2,52 (t 0,05); 2,27→2,07 / 2,82→3,11 | 0,52 → 0,70 (t 0,8); 1,66→1,91 / −0,02→0,12 |
| EMA9/21 thoát ngay | 2,51 → 2,14 (t −1,6); 2,27→1,55 / 2,82→2,91 | 0,52 → 0,60 (t 0,3); 1,66→1,82 / −0,02→0,03 |
| EMA9/21 không hồi 3 phiên | 2,51 → 2,50 (t −0,1); 2,27→2,22 / 2,82→2,86 | 0,52 → 0,75 (t 1,9); 1,66→1,80 / −0,02→0,26 |
Toàn bộ lệnh: S0+A kém đi rõ ở cả 4 phương án (3,70 → 3,09–3,43; t −2,6 đến −3,5); Bản 4 kém nhẹ hoặc bằng (1,77 → 1,59–1,77).
Vì sao: lệnh thua lớn đỡ được 2–13 điểm %, nhưng lệnh "khác" bị bán ở chỗ trũng rồi hồi (lỗ thêm 1–3 điểm) và S0+A cắt mất lệnh thắng lớn (vd 2 lệnh +41,8% chỉ còn +9,6%).
Ghi nhận ngoài luật: Bản 4 nhóm dao động mạnh nhích lên ở cả 4 phương án và cả 2 giai đoạn, nhưng chỉ +0,1–0,3%/lệnh, t ≤ 1,9.

## Bổ sung 06:05 — Thoát khi gặp nến đỏ mạnh (ý anh). Luật: LUAT_CHOT_TRUOC_nen_do.md, code nen_do.py, số out/nen_do.csv
N1 = đối xứng nến Bản 4 (đóng < hôm trước, CLV 0,15–0,35, KL ≥ TB 20 phiên); N2 = nến đỏ thân dài full (thân ≥ 70% biên độ, đóng sát đáy, giảm ≥ biến động ngày TB, KL ≥ TB).
**Theo luật: TRƯỢT nặng — kém đi ở cả 2 chiến lược.**
Nhóm dao động mạnh, lãi TB mỗi lệnh (giữ cũ → thoát), % lệnh bị bán sớm:
| | S0+A | Bản 4 |
|---|---|---|
| N1 | 2,51 → 2,21 (t −0,6), 30% | 0,52 → −0,01 (t −1,2), 43% |
| N2 | 2,51 → 1,51 (t −1,4), 31% | 0,52 → 0,02 (t −1,1), 52% |
Toàn bộ lệnh: S0+A 3,70 → 1,86 / 2,20 (t −6,0 / −5,4); Bản 4 1,77 → 1,07 / 0,85 (t −4,2 / −5,0); kém ở cả 2 giai đoạn.
Vì sao: nến đỏ mạnh xuất hiện ở gần một nửa số lệnh, kể cả lệnh thắng lớn (S0+A toàn bộ: 82/113 lệnh thắng lớn có N1, lãi +51% chỉ còn +15%). Thua lớn đỡ được 5–13 điểm nhưng quá ít so với phần mất.

## Bổ sung 06:10 — RS so với VN-Index SAU ngày mua (ý anh). Luật: LUAT_CHOT_TRUOC_RS_sau_mua.md, code rs_sau.py, số out/rs_sau_A.csv, out/rs_sau_B.csv
### A. Cả thời gian giữ — nhóm dao động mạnh: lãi mã / VN-Index cùng kỳ / % lệnh VN-Index giảm
| | S0+A | Bản 4 |
|---|---|---|
| Thắng lớn | +67,8% / +3,3% / 36% (22 lệnh) | +28,4% / +3,2% / 9% (33) |
| Thua lớn | −20,6% / −0,9% / 50% (30) | −16,7% / −3,6% / 75% (55) |
| Khác | −0,6% / +0,2% | +0,7% / +1,0% |
→ Thua lớn chủ yếu do CHÍNH MÃ: VN-Index cùng kỳ chỉ −1 đến −4%, mã −17 đến −21%. Thắng lớn cũng do chính mã (VN-Index chỉ +3%). Bản 4 thua lớn thường trùng lúc thị trường đi xuống (75% lệnh), thắng lớn hầu như không khi thị trường giảm (9%) — có phần do thị trường. Cùng chiều ở 2 giai đoạn.
### B. Thoát khi mã đã kém VN-Index 5% (R5) / 10% (R10) kể từ lúc mua — **TRƯỢT**
Nhóm dao động mạnh, lãi TB mỗi lệnh (giữ cũ → thoát), 2013–19 / 2020–26:
| | S0+A | Bản 4 |
|---|---|---|
| R5 | 2,51 → 2,05 (t −1,0); 2,27→1,36 / 2,82→2,96 | 0,52 → 0,87 (t 0,9); 1,66→1,39 / −0,02→0,62 |
| R10 | 2,51 → 2,16 (t −1,6); 2,27→1,86 / 2,82→2,57 | 0,52 → 0,62 (t 0,4); 1,66→1,75 / −0,02→0,08 |
Toàn bộ lệnh: S0+A kém rõ (3,70 → 2,71 / 3,21; t −4,6 / −4,0); Bản 4 kém nhẹ (1,77 → 1,48 / 1,67).
Cùng kiểu thất bại: R5 bắt 26/30 thua lớn S0+A (−20,2 → −10,9) nhưng bán hụt 80 lệnh khác (−4,8 → −7,4) và 3 lệnh thắng lớn (+49,6 → −5,7).

## Bổ sung 06:20 — MAE / MFE và cắt lỗ theo MAE (ý anh). Luật: LUAT_CHOT_TRUOC_MAE.md, code mae.py, số out/mae_A.csv, mae_B.csv, mae_C.csv
MAE = mức âm sâu nhất lúc giữ (theo giá thấp nhất phiên); MFE = mức dương cao nhất (theo giá cao nhất phiên).
### A. Nhóm dao động mạnh — trung vị MAE / 10% lệnh âm sâu nhất / trung vị MFE
| | S0+A | Bản 4 |
|---|---|---|
| Thắng | −3,1% / −10,0% / +28,0% | −3,4% / −7,7% / +13,5% |
| Thua | −10,2% / −20,0% / +5,7% | −11,6% / −23,4% / +3,9% |
| Thắng lớn | −2,9% / −10,1% / +90,6% | −1,7% / −7,2% / +30,6% |
| Thua lớn | −20,4% / −25,9% / +1,3% | −17,8% / −30,0% / +2,8% |
### B. Lệnh từng chạm −X% (nhóm dao động mạnh): % kết thúc có lãi; lãi phần còn lại TB nếu bán đúng lúc chạm (theo T+2)
| X | S0+A | Bản 4 |
|---|---|---|
| −5% | 60% lệnh chạm; 18% kết thúc lãi; còn lại +2,7% | 61%; 21%; +0,3% |
| −7% | 49%; 13%; +2,5% | 47%; 9%; −0,9% |
| −10% | 34%; 11%; +4,3% | 36%; 5%; +0,3% |
| −15% | 17%; 8%; +4,0% | 17%; 6%; +1,8% |
| −20% | 6%; 0%; +2,8% | 9%; 4%; +3,6% |
→ Chạm −7 đến −10% thì gần như không về lãi được nữa (chỉ 5–13% lệnh) — NHƯNG phần còn lại TB vẫn ≈ 0 đến dương: lệnh không về lãi nhưng hồi bớt lỗ, nên bán tại −X thường bán ở chỗ thấp. Không mức X nào có phần còn lại âm rõ (|t| ≤ 2 trong nhóm dao động mạnh).
### C. Cắt lỗ, ngưỡng chọn từ 2013–19 (MAE mà 90% lệnh thắng 2013–19 không chạm), áp cho 2020–26 — **TRƯỢT**
Ngưỡng: S0+A −10,1%; Bản 4 −7,7% (nhóm dao động mạnh). Giả định lạc quan: luôn bán được (không tính nằm sàn).
| Nhóm dao động mạnh | 2013–19 (trong mẫu) | 2020–26 (ngoài mẫu) |
|---|---|---|
| S0+A | 2,27 → 1,19 | 2,82 → 1,29 (t −0,9) |
| Bản 4 | 1,66 → 1,64 | −0,02 → 0,49 (t 1,0) |
Toàn bộ lệnh 2020–26: S0+A 2,21 → 1,82 (ngưỡng −8,3%); Bản 4 1,71 → 1,19 (ngưỡng −6,3%; t −2,2). Ngưỡng cố định 7/10/15%: không cái nào hơn rõ ở cả 2 chiến lược.
Vì sao: cắt lỗ bắt gần hết lệnh thua lớn (S0+A 26/30: −21,0 → −12,0) nhưng lệnh "khác" bị cắt rồi hồi (63 lệnh: −6,3 → −11,3) và cắt mất lệnh thắng lớn (S0+A 2020–26: 1 lệnh +184,9% → −10,5%).
