# LUẬT CHỐT TRƯỚC — 02/12/2026 — A4 (né phát hành thêm), C3 (đà tăng theo ngành), A3 (hết room ngoại)

Viết và commit TRƯỚC khi chạy. Anh duyệt 02/12/2026 11:02 (thứ tự F11 → A4 → C3 → A3).
Chung cho cả ba (giống B1/B3, F11): engine đợt 1–2 (`20261128_ssrn/code/engine.py`): rổ GTGD TB20 ≥ 1 tỷ, ≥ 250 phiên; tín hiệu cuối tháng, khớp mở cửa phiên sau, chặn trần/sàn; phí 0,15% mỗi chiều (0,3% cả vòng); tối đa 20 mã, `nmin = 1`; giá ≤ 31/12/2022 (`lib/khoa_va_so`). Không tham số phải chọn trên dữ liệu → mọi năm là năm thử, báo từng năm.
Đối chứng: ngẫu nhiên cùng vòng quay (30 lần), VN-Index (dữ liệu từ 2012).
Nguồn có dấu (*) = em ghi theo hiểu biết, CHƯA mở bài xác minh.

## A4 — Mã vừa phát hành thêm cổ phiếu lấy tiền (Loughran & Ritter 1995, Journal of Finance 50(1)*)
- Cơ chế: công ty phát hành khi giá cao/cần tiền, cung cổ phiếu tăng → giá kém về sau. Vì không bán khống được, đây là **luật NÉ**: nếu đúng, dùng để loại mã khỏi các chiến lược mua.
- Sự kiện (`data/events_doanh_nghiep.csv`): `loai = quyen_mua` (chào bán cho cổ đông hiện hữu); `loai = phat_hanh_rieng_le`; `loai = phat_hanh_co_phieu` có tiêu đề chứa "rộng rãi" hoặc "công chúng" (chào bán ra công chúng). KHÔNG tính phát hành cho nhân viên (ESOP), cổ phiếu thưởng, cổ tức cổ phiếu (không thu tiền). Ngày = `ngay_cong_bo`.
- Danh mục: cuối tháng t, các mã có sự kiện công bố trong 12 tháng gần nhất (t−11..t) → 20 mã thanh khoản cao nhất, giữ 1 tháng. 12 tháng chốt trước, không dò.
- Năm thử 2010–2022.
- **Tiêu chí luật né:** z so với ngẫu nhiên ≤ −2 VÀ thua TB ngẫu nhiên ở > 1/2 số năm. (Đạt thì mới làm bước sau: ghép luật né vào S0, chốt luật riêng.)

## C3 — Đà tăng theo ngành (Moskowitz & Grinblatt 1999, Journal of Finance 54(4)*)
- Ngành = ICB cấp 2 (`data/phan_nganh.csv`, cột `nganh_c2`, 19 ngành). Phân ngành là ẢNH CHỤP HIỆN TẠI (2026) — áp ngược cho quá khứ; mã ít khi đổi ngành nhưng đây là giới hạn ghi rõ.
- Cuối tháng t: lãi 6 tháng của ngành = trung bình đều lãi 6 tháng (126 phiên) của các mã đủ điều kiện trong ngành; ngành < 3 mã đủ điều kiện thì bỏ. Chọn 3 ngành lãi cao nhất (như bài: 3 ngành đầu, quy mô 20 ngành). Mua 20 mã thanh khoản cao nhất trong 3 ngành đó, giữ 1 tháng.
- Lệch so với bài (liệt kê): trung bình đều thay vì theo vốn hoá (không có vốn hoá trước 2018); giữ 1 tháng, xét lại hằng tháng thay vì giữ 6 tháng.
- Năm thử 2010–2022. Tiêu chí: (a) lãi kép > TB ngẫu nhiên; (b) thắng ngẫu nhiên > 1/2 số năm; (c) z ≥ 2.

## A3 — Mã hết room ngoại (chưa có nguồn học thuật — ghi rõ)
- Dữ liệu `data/khoi_ngoai/` (từ 30/08/2018). Hết room = `room_con_lai ≤ 1% × room_tong` tại phiên gần nhất ≤ cuối tháng (1% chốt trước để tính cả mã còn lẻ vài cổ phiếu; không dò).
- Cơ chế có thể theo hai chiều (khối ngoại không mua thêm được → thiếu cầu; hoặc mã hết room là mã tốt, nhà đầu tư nước ngoài mua trả giá cao ngoài sàn) → **kiểm hai chiều, chốt trước**: z ≥ 2 và thắng > 1/2 số năm → ứng viên MUA; z ≤ −2 và thua > 1/2 số năm → ứng viên NÉ; còn lại → không có lợi thế.
- Danh mục: cuối tháng t, các mã hết room → 20 mã thanh khoản cao nhất, giữ 1 tháng. Năm thử 2019–2022 (2018 chỉ 4 tháng — báo kèm, không tính năm). Chỉ 4 năm → độ tin cậy thấp dù đạt.

## Đã giải quyết không cần chạy: B3 z 1,11 vs 1,68
`SO_DEM.csv` dòng 09:14:42 ghi rõ: lần chạy cho 1,11 dùng `nmin = 5` (trái luật), lần chạy lại đúng luật `nmin = 1` cho 1,68. **Số đúng: z 1,68 → vẫn trượt (< 2).** Không chạy lại.

## Số lần thử
+3 (A4, C3, A3). Cộng với F11 phiên này: +4.
