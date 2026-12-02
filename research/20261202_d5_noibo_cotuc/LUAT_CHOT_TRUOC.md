# LUẬT CHỐT TRƯỚC — 02/12/2026 — B1 (giao dịch nội bộ "cơ hội") và B3 (tháng trả cổ tức)

Viết và commit TRƯỚC khi chạy. Dữ liệu D5 `data/events_doanh_nghiep.csv` (Hermes, VCI IQ). Giá ≤ 31/12/2022 (engine đợt 1–2, cắt ở `lib/khoa_va_so.NGAY_KHOA`). Áp ngoại lệ "không tham số" (anh duyệt 02/12): chép công thức bài gốc → mọi năm là năm thử.
Rổ, khớp lệnh, phí: như engine `20261128_ssrn/code/engine.py` (GTGD TB20 ≥ 1 tỷ, ≥ 250 phiên, tín hiệu cuối tháng, khớp mở cửa phiên sau, chặn trần/sàn, phí 0,15% mỗi chiều). Tối đa 20 mã (vốn 200 triệu, 10 triệu/lệnh): nếu nhiều hơn 20 mã đủ điều kiện → chọn 20 mã thanh khoản cao nhất (ràng buộc thực tế, không phải tham số tối ưu).

## B1 — Giao dịch nội bộ "cơ hội" (Cohen, Malloy & Pomorski 2012, Journal of Finance 67(3), 1009–1043 — đã xác minh)
- Giao dịch nội bộ = dòng `loai = giao_dich_co_dong_lon`, `event_code = DDIND` (cá nhân nội bộ), tiêu đề "<tên> - Đăng kí Mua/Bán …". Người = chuỗi tên trước " - ".
- Phân loại theo bài: tại năm Y, người được XẾP LOẠI nếu có giao dịch (mua hoặc bán) ở cả 3 năm Y−1, Y−2, Y−3. "Định kỳ" = có giao dịch trong CÙNG THÁNG lịch ở cả 3 năm đó; "cơ hội" = được xếp loại nhưng không định kỳ. Người chưa đủ 3 năm → không xếp loại, bỏ.
- Tín hiệu: cuối tháng t, mã có ít nhất một lệnh ĐĂNG KÍ MUA của người "cơ hội" công bố trong tháng t → mua đầu tháng t+1, giữ 1 tháng.
- Chỉnh cho VN (liệt kê): dùng ĐĂNG KÍ (công bố trước khi giao dịch) thay cho giao dịch đã thực hiện như bài; chỉ chiều mua (không bán khống); tối đa 20 mã.
- Năm thử: 2012–2022 (2009–2011 dùng để xếp loại).
- Mô tả kèm (không phải luật): danh mục "mọi đăng kí mua nội bộ" (không phân loại) và "định kỳ".

## B3 — Tháng trả cổ tức (Hartzmark & Solomon 2013, Journal of Financial Economics 109(3), 640–660 — đã xác minh)
- Cổ tức = dòng `loai = co_tuc_tien` có `ngay_GDKHQ` (ngày giao dịch không hưởng quyền).
- Tín hiệu: cuối tháng t, mã được "dự báo trả cổ tức" trong tháng t+1 nếu có ngày GDKHQ rơi vào tháng t+1−3, t+1−6, t+1−9 hoặc t+1−12 → mua đầu tháng t+1, giữ 1 tháng.
- Đối chứng của bài: các mã có trả cổ tức (trong 12 tháng trước) nhưng KHÔNG được dự báo trả trong tháng t+1.
- Giá đã điều chỉnh cổ tức (gap-chart) → lãi đã gồm phần cổ tức.
- Năm thử: 2009–2022.

## Mốc đối chứng (cả hai)
1. Ngẫu nhiên cùng vòng quay (30 lần, `plan_random_matched`).
2. Rổ đều (mô tả, lạc quan — ghi nhãn).
3. VN-Index.
4. B3 thêm: rổ đều các mã trả cổ tức nhưng không được dự báo trong tháng.

## Tiêu chí vòng 1 (giống các họ trước)
Đạt khi CẢ BA: (a) lãi kép/năm sau phí > TB ngẫu nhiên; (b) thắng TB ngẫu nhiên ở > 1/2 số năm thử; (c) z so với ngẫu nhiên ≥ 2.

## Số lần thử
+2 (B1, B3). Phần "mô tả kèm" không tính là luật, không dùng để chọn.
