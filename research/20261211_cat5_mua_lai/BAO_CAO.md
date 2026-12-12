# BÁO CÁO — Cắt lỗ −5%, mua lại khi hồi +2% so với giá mua (11/12/2026)
Luật: LUAT_CHOT_TRUOC.md (07:10). Code: mo_ta.py, b4_cat.py, b4_placebo.py, s0a_cat.py. Số: out/.
**Kết luận theo luật: TRƯỢT cả hai. S0+A kém mốc; Bản 4 hơn mốc nhưng cắt/mua lại ngẫu nhiên cũng hơn gần như vậy (placebo 38/50, cần ≥ 45).**
Ghi chú T+2: luật ghi "xét từ đóng cửa phiên thứ 2 sau ngày mua" (bán sớm nhất phiên b+3, đúng T+2). Code Bản 4 làm đúng như vậy; code S0+A lúc đầu cho bán từ b+2, đã sửa cho giống rồi chạy lại. Số dưới đây là bản đã sửa.

## A. Lệnh thắng sau khi giảm −5% có hồi rồi giảm tiếp không? (danh sách lệnh dao động mạnh, giá đóng cửa)
| | Số lệnh | % từng đóng cửa ≤ −5% | Trong đó hồi lên ≥ +2% | Hồi rồi lại xuống ≤ −5% |
|---|---|---|---|---|
| S0+A thắng | 111 | 17% (19 lệnh) | 90% | 6% |
| S0+A thua | 182 | 80% | 8% | 46% |
| S0+A thắng lớn / thua lớn | 22 / 30 | 9% / 100% | 100% / 3% | 0% / 100% |
| Bản 4 thắng | 128 | 14% (18 lệnh) | 72% | 8% |
| Bản 4 thua | 149 | 83% | 7% | 56% |
| Bản 4 thắng lớn / thua lớn | 33 / 55 | 12% / 100% | 100% / 6% | 0% / 100% |
→ Lệnh thắng hiếm khi đóng cửa dưới −5%. Nếu có, đa số hồi lên +2% và đi luôn, ít khi giảm lại. Lệnh thua thì gần như đều chạm −5% và rất ít hồi được +2%.

## B. Tài khoản
| | S0+A bỏ 2021 / 2013–19 / 2020–26 bỏ 2021 / sụt | Bản 4 bỏ 2021 / 2013–19 / 2020–26 bỏ 2021 / sụt |
|---|---|---|
| Mốc | 19,16 / 28,69 / 8,79 / −18,2 | 8,86 / 10,70 / 6,73 / −25,5 |
| Cắt −5%, mua lại +2% (bản chính) | 18,30 / 26,93 / 8,83 / −17,1 | **9,31 / 11,29 / 7,02 / −26,5** |
| Cắt −7%, mua lại +2% | 18,63 / 27,77 / 8,64 / −17,3 | 8,72 / 10,85 / 6,25 / −27,5 |
| Cắt −10%, mua lại +2% | 18,68 / 27,86 / 8,67 / −17,0 | 9,37 / 11,21 / 7,23 / −24,3 |
| Cắt −5%, mua lại +5% | 18,41 / 27,04 / 8,96 / −17,1 | 9,34 / 11,12 / 7,27 / −24,7 |
- S0+A: 149 lần cắt, chỉ 30 lần mua lại. Năm hơn mốc 3/13 → trượt (a), (d), (e).
- Bản 4: 221 lệnh bị cắt, chỉ 41 lệnh được mua lại. Đạt (a) hơn mốc cả 2 giai đoạn, (b) sụt kém 1 điểm, (d) 2/3 bộ hơn mốc, (e) 9/13 năm. **Trượt (c)**: placebo dùng đúng 221 kiểu cắt/mua lại (cùng số phiên giữ trước khi cắt, cùng số phiên ở ngoài) nhưng gán cho lệnh ngẫu nhiên trong nhóm. Trung vị placebo 9,02 (cũng hơn mốc 8,86); bản chính chỉ hơn 38/50 lần. Tức phần lớn cái lợi đến từ việc ra khỏi thị trường sớm ở nhóm này, không phải từ tín hiệu −5%/+2%.
- Danh sách lệnh Bản 4 (bỏ 2021): 0,52 → 0,85%/lệnh; 2013–19 1,66 → 1,78; 2020–26 −0,02 → 0,41.
- Vì sao A đẹp mà B không đạt: lệnh thắng chạm −5% ít (17–19 lệnh), nhưng mỗi lần cắt nhầm lệnh thắng thì mất phần hồi từ −5% lên +2% (mua lại đắt hơn ~7%), mất phí 2 chiều, và một số lệnh không kịp mua lại trước ngày bán cũ.
Phép thử thứ ~45.

## Bổ sung 07:20 — Được/mất theo từng nhóm lệnh (danh sách lệnh dao động mạnh bỏ 2021; code tach.py, số out/tach_nhom.csv)
"Thay đổi tổng" = cộng % lãi của từng lệnh trong nhóm, sau trừ trước (vd 10 lệnh, mỗi lệnh kém 5% → −50).
| Nhóm | S0+A: bị cắt / mua lại; lãi TB lệnh bị cắt cũ → mới; thay đổi tổng | Bản 4: tương tự |
|---|---|---|
| Thắng lớn | 2/22, mua lại 2; +38,0 → +22,1; −32 | 4/33, mua lại 4; +30,5 → +11,1; −77 |
| Thắng khác | 13/89, mua lại 10; +8,8 → −6,6; −199 | 11/95, mua lại 4; +3,7 → −8,2; −131 |
| Thua khác | 68/152, mua lại 8; −7,6 → −9,6; −138 | 64/94, mua lại 4; −5,6 → −7,6; −131 |
| Thua lớn | 25/30, mua lại 1; −20,4 → −12,6; +194 | 55/55, mua lại 3; −16,7 → −9,5; +399 |
| Tổng | 108/293 bị cắt; −175 | 134/277 bị cắt; +61 |
→ Lệnh thắng lớn bị cắt rất ít và đều mua lại được, nhưng mỗi lần cắt rồi mua lại mất cả đoạn từ dưới −5% (bán ở giá mở cửa hôm sau, thường thấp hơn) lên +2%, cộng phí. Phần mất chính nằm ở lệnh thắng nhỏ và lệnh thua nhẹ, vì nhóm này đông hơn hẳn lệnh thua lớn.
