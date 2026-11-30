# LUẬT CHỐT TRƯỚC — Kiểm chứng NHANH chiến lược Gần đỉnh 52 tuần (29/11/2026 ~9h50)
Anh yêu cầu: không chờ 12 tháng. Chốt trước khi chạy.

## A. Thi trên giai đoạn để riêng 2008–2011 (chưa từng dùng để chọn luật)
- Lý do: định nghĩa 52 tuần lấy từ bài gốc; bộ lọc MA40 chọn trên 2016–2026 (phiên 28/11); mọi bảng kết quả trước đây đều báo từ 2012. Dữ liệu 2009–2011 chỉ từng nằm trong cửa sổ "luyện" của walk-forward ở các phép thử chiến lược khác, không dùng để chọn bất cứ thứ gì của chiến lược chuẩn.
- Dựng lại bảng giá từ 01/2007 → mã đủ điều kiện (≥ 250 phiên) từ ~01/2008. Kỳ thi: **01/2008 – 12/2011** (gồm sập 2008, hồi 2009, giảm 2010–2011). Biên độ giả định HOSE 5%, HNX 7% (năm 2008 có lúc chỉ 1–3%: chặn trần/sàn trong mô phỏng sẽ lỏng hơn thật → ghi rõ).
- Chiến lược thi (engine ngày đợt 2, xét cuối tháng, phí 0,3% cả vòng):
  - H: High52 top 20 (không lọc thị trường).
  - H+MA40: thêm bộ lọc thị trường. VN-Index trong repo chỉ có từ 2012, nên dùng **chỉ số tự dựng** = trung bình đều lãi ngày các mã trong rổ. Dưới MA40 tuần thì bán hết, cầm tiền (bản tháng đơn giản như phép ghép ngày 29/11).
- Đối chứng: 100 lần ngẫu nhiên cùng vòng quay; chỉ số tự dựng (giữ cả rổ).
- **ĐẠT** khi: H có z ≥ 2 so với ngẫu nhiên VÀ lãi kép 2008–2011 hơn chỉ số tự dựng; báo thêm từng năm và H+MA40.

## B. Thời gian cần để kết luận từ dữ liệu sống (tính trước, không phải phép thử)
- Đo IC tuần (tương quan thứ hạng giữa điểm 52 tuần cuối tuần và lãi 5 phiên sau, toàn rổ) giai đoạn 2019–2026 → TB và độ lệch chuẩn.
- Từ đó tính số tuần cần để: (1) xác nhận IC > 0 (t ≥ 2); (2) phát hiện "tín hiệu đã chết" (IC thật = 0) bằng kiểm định tuần tự Wald (SPRT), sai lầm 10%/10%, so giả thuyết IC = TB 2019–2026 với IC = 0. Mô phỏng 5.000 lần để biết số tuần trung vị cần.

## Số lần thử
A thêm 2 (H, H+MA40) trên dữ liệu mới → cộng dồn ~142. B không phải phép thử.
