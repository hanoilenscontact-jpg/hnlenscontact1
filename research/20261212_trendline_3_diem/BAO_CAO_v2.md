# BÁO CÁO — Đường hỗ trợ theo ĐẶC TẢ v2.1 (đã tự kiểm bằng hình), S0+A — 12/12/2026
Đặc tả: DAC_TA_TRENDLINE_v2.md (lý thuyết / tự chọn, có nguồn; sửa sau khi soi 32 hình ngẫu nhiên). Luật: LUAT_CHOT_TRUOC_v2.md. Code: tl_v2.py, chay_v2.py. Số: out/tong_v2.csv, out/nam_v2.csv. Hình tự kiểm: out/kiem_v2_tuan_1/2.png, out/kiem_v2_ngay_1/2.png.
Thay cho kết quả F32/F33 (đường vẽ sai: luôn chuyển sang đường mới nhất).

**Kết luận theo luật: TRƯỢT cả hai bản.**
| | Bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt | Vốn dùng | Năm hơn | Khung cũ (bỏ 2021) |
|---|---|---|---|---|---|---|---|
| Mốc S0+A (khung chính) | 19,09 | 29,66 | 7,68 | −21,4 | 59,5% | — | 19,16 (sụt −18,2) |
| Bản 2 v2 (chỉ đường tuần) | 20,78 ✓ | 32,27 ✓ | 8,46 ✓ | −25,3 ✗ | 71,3% | 9/13 ✓ | 20,02 ✓ (sụt −28,9) |
| Bản 1 v2 (+ đường ngày) | 20,95 ✓ | 32,77 ✓ | 8,31 ✓ | −23,7 ✗ | 69,4% | 8/13 ✓ | 17,72 ✗ |
Độ nhạy ngưỡng tuần 2% / 5%: Bản 2 20,75 / 20,44; Bản 1 19,39 / 20,82.
- **Bản 1:** placebo (bán ngẫu nhiên mã không có đường tuần, cùng 319 lần) trung vị 20,74, Bản 1 chỉ hơn 26/50 → đường nến ngày KHÔNG tốt hơn bán ngẫu nhiên. Khung cũ kém mốc. Trượt (b), (c), không bền.
- **Bản 2:** hơn mốc ở cả 2 giai đoạn, 9/13 năm, mọi ngưỡng, và CẢ khung cũ — kết quả đầu tiên cùng chiều trên cả 2 khung. Nhưng sụt sâu hơn 3,9 điểm (khung cũ 10,7 điểm) → trượt (b).
  Lý do chính: đường 3 điểm ít gãy và hay "hết hạn" → giữ mã lâu hơn, vốn dùng 59,5% → 71,3%. Lãi thêm phần lớn là do bỏ nhiều vốn vào thị trường hơn (tiền mặt chỉ hưởng 4%). Tính theo lãi/sụt: mốc 19,09/21,4 = 0,89; Bản 2 20,78/25,3 = 0,82 → không tốt hơn khi tính rủi ro.
