# LUẬT CHỐT TRƯỚC — 02/12/2026 — Chạy lại B1 và A3 với mốc "ngẫu nhiên cùng thanh khoản"

Viết và commit TRƯỚC khi chạy. Anh duyệt 02/12/2026 11:18: "duyệt thêm mốc so sánh 'ngẫu nhiên cùng mức thanh khoản' rồi chạy lại B1 và A3".
Lý do: observation 0002 / `20261202_a4_c3_a3/KET_LUAN.md` — chỉ riêng việc lấy 20 mã thanh khoản cao nhất (không tín hiệu) đã có z −3,67 so với ngẫu nhiên toàn rổ (2010–2022), nên mốc cũ thiên lệch với các họ chọn top 20 thanh khoản.

## Tín hiệu — GIỮ NGUYÊN, không sửa gì
- **B1** (nội bộ "cơ hội", Cohen–Malloy–Pomorski 2012): đúng luật `20261202_d5_noibo_cotuc/LUAT_CHOT_TRUOC.md`, năm thử 2012–2022.
- **A3** (hết room ngoại, room còn ≤ 1% room tổng): đúng luật `20261202_a4_c3_a3/LUAT_CHOT_TRUOC.md`, năm thử 2019–2022, kiểm hai chiều.
- Engine, phí 0,3% cả vòng, 20 mã, `nmin = 1`, giá ≤ 31/12/2022: như cũ.

## Mốc mới: ngẫu nhiên cùng thanh khoản (30 lần)
- Mỗi cuối tháng t: chia rổ đủ điều kiện thành 10 nhóm theo GTGD TB20 tại t (thập phân vị).
- Mỗi mã chiến lược nắm giữ có một "mã thế chỗ" ngẫu nhiên:
  - mã chiến lược MỚI mua tại t → bốc ngẫu nhiên một mã đủ điều kiện cùng nhóm thanh khoản tại t, chưa có trong danh mục ngẫu nhiên;
  - mã chiến lược GIỮ TIẾP → giữ mã thế chỗ cũ (nếu mã thế chỗ không còn đủ điều kiện thì bốc lại cùng nhóm của mã chiến lược).
  → cùng số mã, cùng vòng quay, cùng mức thanh khoản; chỉ khác là không có tín hiệu.
- Kiểm tra mốc (mô tả, không tính lần thử): "top 20 thanh khoản không tín hiệu" so với mốc mới phải cho z gần 0.

## Tiêu chí (như cũ, đổi mốc)
- B1 đạt khi CẢ BA: lãi kép > TB mốc mới; thắng TB mốc mới > 1/2 số năm; z ≥ 2.
- A3 hai chiều: z ≥ 2 và thắng > 1/2 năm → ứng viên mua; z ≤ −2 và thua > 1/2 năm → ứng viên né; còn lại không có lợi thế.
- Báo kèm z theo mốc cũ để so; báo lãi/năm trên tổng vốn và vốn thực dùng, VN-Index, sụt vốn.
- Anh đã loại F11, C3 vì lãi thấp hơn gửi tiết kiệm (11:18) → ghi kèm so với lãi tiết kiệm ~6%/năm để anh tự đánh giá (chỉ mô tả, không phải tiêu chí chốt).

## Số lần thử
+2 (B1 chạy lại với mốc mới, A3 chạy lại với mốc mới) → cộng dồn 180.
