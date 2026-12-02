# LUẬT CHỐT TRƯỚC — 02/12/2026 — F11: Lãi chưa chốt của đám đông (Capital Gains Overhang, CGO)

Viết và commit TRƯỚC khi chạy. Anh duyệt chạy 02/12/2026 11:02 ("Em chạy nhé", theo thứ tự F11 → A4 → C3 → A3).
Nguồn: Grinblatt & Han (2005), "Prospect theory, mental accounting, and momentum", Journal of Financial Economics 78(2), 311–339 — **em ghi theo hiểu biết, chưa mở bài để xác minh từng chi tiết công thức** (ghi rõ để người đọc biết).
Cơ chế: nhà đầu tư ngại bán lỗ, thích chốt lãi sớm (hiệu ứng phân bổ) → mã mà đa số người đang giữ có lãi bị bán chốt sớm, giá tạm thời thấp hơn giá trị → sau đó tăng bù. Dự báo: CGO cao → lãi về sau cao.

## Dữ liệu
- Giá/khối lượng: `data/stocks_long` qua engine đợt 1–2 (`20261128_ssrn/code/engine.py`, panel cache), cắt ở 31/12/2022 (`lib/khoa_va_so.NGAY_KHOA`). Khối lượng = GTGD panel / (giá đóng cửa × đơn vị), đúng cách `factor_lab.load` dựng GTGD.
- Số cổ phiếu lưu hành (để tính tỷ lệ quay vòng):
  - đến 2017: theo năm, = vốn chủ sở hữu (`financials/bctc_nam_truoc2018.csv`, nghìn đồng) / giá trị sổ sách mỗi cp BV (`financials/chi_so_nam.csv`, nghìn đồng). Số của năm Y chỉ được dùng từ 01/05/Y+1 (sau hạn BCTC năm).
  - từ 2018: `financials/bctc_quy.csv` cột `so_co_phieu`, dùng từ ngày `ngay_tao` (thiếu thì `ngay_cong_bo`) của quý đó.
  - Mã chưa có số cổ phiếu nào công bố trước ngày tính → không có CGO, không xét.
  - Tỷ lệ quay vòng tuần = khối lượng tuần / số cp, cắt trong [0; 0,5] (chặn lỗi dữ liệu số cp).

## Công thức (bài gốc, dữ liệu tuần, cửa sổ 260 tuần)
- Tuần kết thúc thứ Sáu. P_w = giá đóng cửa tuần (đã điều chỉnh), V_w = tỷ lệ quay vòng tuần.
- Giá tham chiếu tại tuần t: RP_t = (1/k) · Σ_{n=1..260} [ V_{t−n} · Π_{τ=1..n−1} (1 − V_{t−n+τ}) ] · P_{t−n}, k = tổng các trọng số (chuẩn hoá về 1). Thiếu dữ liệu tuần nào thì tuần đó trọng số 0.
- CGO_t = (P_{t−1} − RP_t) / P_{t−1} (lùi 1 tuần như bài gốc).
- Điều kiện có CGO: ≥ 104 tuần có tỷ lệ quay vòng (ràng buộc dữ liệu, chốt trước, không dò).

## Danh mục (giống các họ trước)
- Rổ, khớp lệnh, phí: engine đợt 1–2 (GTGD TB20 ≥ 1 tỷ, ≥ 250 phiên, tín hiệu cuối tháng, khớp mở cửa phiên sau, chặn trần/sàn, phí 0,15% mỗi chiều = 0,3% cả vòng).
- Cuối mỗi tháng: lấy CGO của tuần gần nhất ≤ ngày cuối tháng; mua 20 mã CGO cao nhất (ràng buộc thực tế 20 mã như các họ trước, không phải tham số tối ưu); giữ 1 tháng; `nmin = 1`.
- Không tham số phải chọn → áp ngoại lệ anh duyệt 02/12: mọi năm có dữ liệu là năm thử, báo từng năm. Năm thử: 2011–2022 (CGO đủ điều kiện từ khoảng giữa 2010).

## Mốc đối chứng
1. Ngẫu nhiên cùng vòng quay, 30 lần (`plan_random_matched`).
2. VN-Index.
3. Mô tả (không phải luật, không dùng để chọn): 20 mã CGO THẤP nhất; mức trùng mã với 20 mã gần đỉnh 52 tuần (tín hiệu lõi của S0) cùng tháng — để biết F11 có thêm gì ngoài S0 không.

## Tiêu chí vòng 1 (giống các họ trước)
Đạt khi CẢ BA: (a) lãi kép/năm sau phí > TB ngẫu nhiên; (b) thắng TB ngẫu nhiên ở > 1/2 số năm thử; (c) z so với ngẫu nhiên ≥ 2.
Ghi kèm ngưỡng Bonferroni cho tổng số lần thử cộng dồn của dự án.

## Số lần thử
+1 (F11_CGO_top20). Phần mô tả không tính.

## Giới hạn biết trước
- Thiếu mã hủy niêm yết trước 2020 (thiên lệch sống sót, như mọi họ khác).
- Số cp trước 2018 suy từ VCSH/BV, có năm lệch (vd FPT 2015) → đã chặn tỷ lệ quay vòng ≤ 0,5/tuần; khối lượng có thể đã được nguồn điều chỉnh theo chia tách, không có nhãn → tỷ lệ quay vòng những năm đầu có thể lệch.
