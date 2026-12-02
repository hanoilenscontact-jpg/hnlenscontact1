# HANDOFF — 02/12/2026 (trưa) — F11, A4, C3, A3 + luật dừng S0 + lọc êm ngoài mẫu
Đọc trước: `HANDOFF_02122026_doi_nghien_cuu.md` (sáng), `DANH_MUC_CHIEN_LUOC.md`, `DANH_SACH_CHUNG_KET.md`. Nhánh `claude/doi-nghien-cuu-20261202`.
Phiên này mở từ chat (không gắn repo) → cách đọc/ghi repo đã ghi vào CLAUDE.md.

## 1. Kết quả
| Họ | Kết quả (dữ liệu ≤ 2022) | Ghi chú |
|---|---|---|
| F11 CGO (Grinblatt–Han) | **ĐẠT vòng 1**, z 3,69 (qua Bonferroni 3,45 ở 178 lần thử), thắng 9/12 năm, 2011–2022 | 5,5%/năm < VN-Index 10,1% (2012–2022); sụt −52,2%. Trùng 38% mã với lõi S0 |
| C3 đà tăng ngành | ĐẠT vòng 1, z 2,57, 9/13 năm (2010–2022) | dưới Bonferroni; 2,9%/năm; sụt −62,7%; ngành = ảnh chụp 2026 |
| A4 né phát hành thêm | z −3,89 (đạt luật né theo luật) → **không xác nhận** | top 20 thanh khoản không tín hiệu cũng z −3,67 |
| A3 hết room ngoại | z 1,47 (2019–2022) → không có lợi thế | hơn rõ mốc thanh khoản; chỉ 4 năm |
| B3 1,11 vs 1,68 | đã giải quyết: 1,11 là lần chạy sai nmin=5; số đúng 1,68 | không chạy lại |
Cộng dồn số lần thử: **178**. Đề thi chưa mở thêm (C1b vẫn là lần duy nhất).

## 2. Phát hiện phương pháp (observation 0002)
Các họ chọn "top 20 thanh khoản trong tập tín hiệu" đang so với ngẫu nhiên toàn rổ; riêng việc chọn top 20 thanh khoản đã z −3,67. → A4 bị thổi phồng; B1, B3, A3, C3 có thể bị đánh giá thấp. Đề xuất (chờ anh): mốc "ngẫu nhiên cùng thanh khoản", chạy lại B1 và A3 (chốt luật riêng, cộng lần thử).

## 3. Việc khác phiên này
- `research/hermes/LUAT_DUNG_CHAY_GIAY_S0.md`: luật dừng chạy giấy S0 (anh duyệt 10:47): giữ khi còn hơn ngẫu nhiên; dừng khi IC 12 tháng ≤ 0 hai lần đo liên tiếp hoặc sụt vốn > −35%.
- Ngoài repo (thư mục vnbacktest trên máy anh, `nghien_cuu\20261202_em_ngoai_mau_2015_2018\`): lọc êm A15/−2 thử trên 2015–2018 (dữ liệu chưa dùng) → **bác bỏ** (NT êm +0,37%/lệnh vs không lọc +1,80%). vnbacktest có số đếm riêng (~995).
- Dữ liệu Hermes D6 (khối ngoại), D7a (phân ngành) đã gộp vào nhánh này. Đề xuất cho Hermes: dừng lấy 4 mảnh thiếu, giữ cron ghi nến phút.

## 4. Việc tiếp theo
1. Anh quyết có mở đề thi 2023–nay cho F11 (và C3) không — một lần duy nhất, `lib/mo_de_thi.py` cần câu đồng ý của anh.
2. Anh duyệt mốc "ngẫu nhiên cùng thanh khoản" → chạy lại B1, A3.
3. Chạy giấy S0 từ 04/12 với luật dừng.
4. Còn chưa thử: C2 mùa báo cáo, VNDiamond/FTSE/MVIS (A1), PEAD bản EPS (ưu tiên thấp, gần trùng C1b đã trượt).
