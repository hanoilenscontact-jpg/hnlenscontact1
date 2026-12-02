# LUẬT CHỐT TRƯỚC — 02/12/2026 — C1: Phản ứng chậm sau công bố lợi nhuận (PEAD / SUE)

Viết và commit TRƯỚC khi chạy. Áp NGOẠI LỆ anh duyệt 02/12/2026: chép nguyên công thức bài gốc, không tham số tự chọn → không cần cửa sổ luyện; mọi năm có dữ liệu là năm thử; báo từng năm.

## Nguồn (đã mở trang thư mục bài/tóm tắt ngày 02/12/2026)
- Bernard & Thomas (1989), "Post-Earnings-Announcement Drift: Delayed Price Response or Risk Premium?", Journal of Accounting Research 27 (Supplement), 1–36.
- Foster, Olsen & Shevlin (1984), The Accounting Review — định nghĩa SUE và danh mục 60 phiên (theo trích dẫn trong Bernard & Thomas 1989).
- Cơ chế: nhà đầu tư phản ứng thiếu với tin lợi nhuận, giá tiếp tục trôi theo hướng bất ngờ ~60 phiên.
- VN: chưa có bằng chứng em đã xác minh.

## Định nghĩa (chép theo bài)
- SUE quý q = (EPS_q − EPS_{q−4}) / độ lệch chuẩn của (EPS_k − EPS_{k−4}) trong 8 quý trước q (k = q−8..q−1). Cần đủ 8 giá trị.
- EPS = lợi nhuận sau thuế / số cổ phiếu cùng quý (D1a: `so_co_phieu`). Quý thiếu số cổ phiếu → bỏ sự kiện (không thay bằng LNST).
- Lịch sử EPS trước 2018 (chỉ để tính mẫu số): D1b CafeF (đơn vị ngàn đồng → ×1000). Không có D1b cho mã đó → bỏ sự kiện tới khi đủ 8 quý từ D1a.
- Ngày công bố (ngày sự kiện): `ngay_tao` của D1a; thiếu → `ngay_cong_bo`; nếu ngày < cuối quý + 10 ngày (bất thường, ~0,2%) → bỏ sự kiện.
- Ngưỡng nhóm cao nhất: 10% cao nhất (decile 10) — điểm cắt lấy từ phân phối SUE của QUÝ TRƯỚC (đã biết hết tại thời điểm giao dịch), không dùng quý hiện tại (tránh biết trước).

## Giao dịch (chỉnh cho VN, liệt kê)
- Mua: giá mở cửa phiên đầu tiên sau ngày công bố, nếu SUE ≥ điểm cắt decile 10 và mã đủ điều kiện rổ (GTGD TB20 ≥ 1 tỷ, ≥ 250 phiên) — như S0. [chỉnh VN: bài gốc không có lọc thanh khoản; lọc để mua được thật]
- Bán: giá đóng cửa phiên thứ 60 kể từ phiên mua. [đúng bài]
- Danh mục tối đa 20 mã, mỗi mã 1/20 vốn; đủ 20 thì bỏ sự kiện mới. [chỉnh VN: vốn 200 triệu, 10 triệu/lệnh]
- Chặn mua trần / bán sàn như engine chuẩn. Phí 0,3% cả vòng.
- Chỉ mua (không bán khống) → chỉ nhánh "tin tốt" của bài.

## Mốc đối chứng (chốt trước)
1. Lãi vượt từng sự kiện so với VN-Index cùng 60 phiên.
2. Ngẫu nhiên: cùng ngày mua, cùng số mã, chọn ngẫu nhiên trong các mã công bố cùng tuần (bất kỳ SUE), 100 lần.
3. Nhánh đối xứng (mô tả): decile 1 (tin xấu nhất) — lãi vượt, không giao dịch.

## Giai đoạn
- Năm thử: mọi năm có sự kiện đến 2022 (dự kiến 2018–2022 nếu có D1b; 2021–2022 nếu chỉ D1a). Đề thi 2023–nay: chưa mở.

## Tiêu chí vòng 1
Đạt khi CẢ BA: (a) lãi vượt VN-Index TB mỗi sự kiện sau phí > 0, t ≥ 2 (t tính theo quý công bố, không theo từng lệnh); (b) danh mục hơn TB ngẫu nhiên ở đa số năm thử; (c) z so với ngẫu nhiên ≥ 2 cả giai đoạn.

## Số lần thử
+1.
