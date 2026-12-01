# KẾT LUẬN 02/12/2026 — FIP và HVRP: cả hai TRƯỢT vòng 1

> **ĐÍNH CHÍNH (02/12/2026, cùng ngày):** HVRP KHÔNG phải họ mới — đã thử ngày 28/11 (họ F, Gervais 2001, `20261128_ssrn/KET_LUAN.md`: −5,0%/năm 2012–2026). Lần này là phép thử lặp lại với walk-forward và lưới khác; kết luận khớp (không có lợi thế). Nguyên nhân: chỉ đối chiếu tên tín hiệu đợt 2, không đọc kết luận đợt 1. Từ nay mọi ý tưởng phải tra `research/DANH_MUC_CHIEN_LUOC.md` trước khi chốt luật. FIP vẫn là họ mới.

Luật chốt trước: `LUAT_CHOT_TRUOC.md` (commit 73aab5a, trước khi chạy). Dữ liệu chỉ đến 31/12/2022, đề thi 2023–nay chưa mở.
Số lần thử: +12 biến thể → **tổng 168** từ đầu dự án (sổ `research/SO_DEM.csv`).

## Kết quả ngắn gọn
| Họ | Lãi/năm 2012–2022 (tổng vốn / vốn thực dùng) | TB ngẫu nhiên cùng vòng quay | z | Thắng ngẫu nhiên | Sụt vốn lớn nhất | Vòng 1 |
|---|---|---|---|---|---|---|
| FIP (đà tăng "êm") | −1,2% / −1,3% | 2,6% | −1,12 | 6/11 năm | −67,7% | **Trượt** |
| HVRP (khối lượng cao bất thường) | 2,6% / 2,6% | 2,7% | −0,06 | 5/11 năm | −59,6% | **Trượt** |
VN-Index 2012–2022: 10,1%/năm. (z = chiến lược hơn TB ngẫu nhiên bao nhiêu lần độ lệch chuẩn của ngẫu nhiên; cần ≥ 2.)

Bảng từng năm đầy đủ: `out/bang.md`. Lãi từng năm của cả 12 biến thể: `out/log.txt`.

## Đọc kết quả
- **FIP**: chọn mã tăng "êm" trong nhóm tăng mạnh không cứu được đà tăng ở VN. Khớp với phát hiện cũ: đà tăng thường ở VN gần như bằng 0. Thua nặng ở 2016, 2020, 2022.
- **HVRP**: mua mã có khối lượng tăng vọt không hơn chọn ngẫu nhiên. Ở VN, khối lượng tăng vọt thường đi cùng đầu cơ ngắn hạn, khác với cơ chế "được chú ý thêm" ở Mỹ.
- Walk-forward đổi biến thể gần như mỗi năm (theo thành tích 3 năm trước) — dấu hiệu không có biến thể nào ổn định.
- Cả hai trượt ở mọi tiêu chí, nên không có gì để đưa vào danh sách chung kết.

## Lưu ý về mốc so sánh
- "Rổ đều" (14,8%/năm) tính lãi ngày chia đều mọi mã, không phí, không chặn trần/sàn, tái cân bằng mỗi ngày → **lạc quan quá mức** so với thứ mua được thật. Mốc công bằng là "ngẫu nhiên cùng vòng quay" (cùng engine, cùng phí). Kết luận trượt không đổi dù dùng mốc nào.
- Giai đoạn đến 2022 thiếu gần như toàn bộ mã hủy niêm yết → nếu có, kết quả thật còn kém hơn.

## Bước tiếp theo
Hết họ dùng được bằng dữ liệu giá mà có cơ chế rõ. Họ có giá trị nhất còn lại cần dữ liệu mới:
1. **Dòng tiền bắt buộc từ ETF** (VN30, VNDiamond, FTSE, MVIS): cần ngày công bố và danh sách thêm/bớt mã 2013–2022. Báo cáo dự báo của các công ty chứng khoán (ACBS, PHS, VNDIRECT) có sẵn trên web — có thể dựng lại lịch sử.
2. **BCTC có ngày công bố** (phản ứng sau báo cáo lợi nhuận, chất lượng).
3. **Dòng tiền khối ngoại.**
