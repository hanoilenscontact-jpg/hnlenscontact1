# BÁO CÁO — Có tin / không có tin trước khi mua, lệnh dao động mạnh (11/12/2026)
Luật: LUAT_CHOT_TRUOC.md (09:50). Code: tin.py. Số: out/nhom.csv, out/so_sanh.csv. Bỏ 2021.
**Kết luận theo luật: KHÔNG phân biệt được → dừng, không chạy tài khoản.** Không so sánh nào đạt |t| ≥ 3 cùng chiều 2 giai đoạn ở cả 2 chiến lược; ở cửa sổ chính 30 ngày mọi |t| ≤ 1,4.

## Lãi TB mỗi lệnh theo nhóm tin (cửa sổ 30 ngày trước ngày tín hiệu)
| Nhóm | S0+A cách A (sự kiện, 2013–26) | S0+A cách B (có BCTC, 2018–26) | Bản 4 cách A | Bản 4 cách B |
|---|---|---|---|---|
| Không có tin | 125 lệnh, +3,50% | 41, −1,61% | 144, +0,59% | 72, −0,84% |
| Chỉ tin tốt | 42, +1,26% | 42, +5,76% | 37, +0,11% | 55, +1,32% |
| Chỉ tin xấu / cung cổ phiếu | 66, +2,57% | 36, +0,73% | 45, +2,16% | 43, −0,55% |
| Cả tốt lẫn xấu | 34, +4,03% | 24, +7,33% | 27, −0,59% | 31, +1,82% |
| Chỉ tin trung tính | 26, −2,41% | 11, +1,00% | 24, −1,07% | 13, −2,63% |
Tin tốt = cổ tức, nội bộ mua, LNST quý tăng so cùng kỳ; tin xấu = phát hành thêm/quyền mua/niêm yết bổ sung, nội bộ bán, LNST giảm hoặc lỗ. Cách A không dùng BCTC (BCTC chỉ có từ 2018).

## So với nhóm "không có tin" (chênh lãi TB, t)
| | S0+A cả kỳ | S0+A 2 giai đoạn | Bản 4 cả kỳ | Bản 4 2 giai đoạn |
|---|---|---|---|---|
| A: chỉ tốt − không tin | −2,23 (t −0,64) | 13–19 −3,99 / 20–26 −0,03 | −0,48 (−0,18) | −3,26 / +0,70 |
| A: chỉ xấu − không tin | −0,93 (−0,26) | −1,06 / −0,65 | +1,57 (0,63) | +4,93 / −0,43 |
| B: chỉ tốt − không tin | +7,38 (1,36) | 18–19 +7,06 / 20–26 +7,25 | +2,16 (0,79) | −5,82 / +2,83 |
| B: chỉ xấu − không tin | +2,34 (0,48) | −3,63 / +3,42 | +0,29 (0,11) | +4,61 / −0,62 |
- Không có chiều nào đứng vững. Cách A (sự kiện) hơi nghiêng theo giả thuyết của anh: không tin tốt hơn có tin tốt (S0+A −2,2). Cách B (có kết quả kinh doanh) lại nghiêng ngược: LNST quý tăng tốt hơn không tin (S0+A +7,4; Bản 4 +2,2), giống kết quả ở Mỹ (có tin → giá đi tiếp). Cả hai đều yếu (t ≤ 1,4).
- Độ nhạy cửa sổ 60 ngày (chỉ báo cáo): Bản 4 cách B "chỉ tốt − không tin" +8,81 (t 2,75), riêng 2020–26 +11,50 (t 3,26), nhưng 2018–19 ngược chiều (−3,61, chỉ 4/7 lệnh) và nhóm "không tin" chỉ còn 28 lệnh (60 ngày gần như lệnh nào cũng có BCTC) → không đạt.
- Giới hạn: không có tin báo chí/tin đồn; BCTC chỉ từ 2018 nên 2018–19 rất ít lệnh; ngày BCTC (ngay_tao) đôi khi lệch ngày công bố thật vài ngày.
Phép thử thứ ~46.
