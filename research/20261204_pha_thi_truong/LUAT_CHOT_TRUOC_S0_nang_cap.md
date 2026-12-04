# LUẬT CHỐT TRƯỚC – S0 chuẩn sửa lỗi + 4 nâng cấp (04/12/2026, 22:30)
Anh duyệt lúc 22:24. Viết trước khi chạy.

## Bước 0 – S0 chuẩn mới ("S0 sửa")
S0 gốc (20 mã, mỗi tuần thay 2 mã, trendline tuần, bán khi giảm sàn, lọc MA40 bỏ dần 2 mã/tuần, có ETF) với 2 sửa đổi:
1. Phí 0,2%/chiều (= 0,15% mua + 0,25% bán, trong đó có thuế bán 0,1%).
2. Sửa lỗi: tuần VN-Index dưới MA40 thì **không mua bất kỳ mã nào**. Bản cũ có thể mua lại mã vừa bán vì giảm sàn.

Chưa sửa được (ghi rõ trong báo cáo): biên độ giá theo sàn thời điểm, mã hủy niêm yết trước 2022, lô 100 cổ phiếu.

## Nâng cấp (mỗi cái so riêng với S0 sửa)
**N1. Tối đa 1 ETF cùng lúc.** Khi bổ sung mã vào danh sách 20, bỏ qua ETF (mã bắt đầu bằng E1VF, FUE, FUC) nếu danh sách đã có 1 ETF. ETF đang có trong danh sách vẫn được giữ.

**N2. Tiền nhàn rỗi sinh lãi.**
- Phần vốn không nằm trong cổ phiếu được tính lãi 4%/năm, cộng hằng ngày.
- Kiểm độ nhạy (chỉ báo cáo): 3% và 5%.
- Repo không có lãi suất lịch sử, nên đây là **giả định**: 4% là mức thận trọng cho tiết kiệm linh hoạt hoặc quỹ tiền tệ.
- Áp cho cả S0 và Bản 4 thực tế.

**N3. Ghép S0 sửa + Bản 4 thực tế.**
- 50% vốn mỗi bên, hai tài khoản riêng.
- Cân lại về 50/50 vào phiên đầu tiên mỗi năm.
- Chạy cả hai bản: không có lãi tiền nhàn rỗi, và có lãi 4%.

**N4. Giảm tỷ trọng khi biến động mạnh** (theo Barroso & Santa-Clara 2015).
- Cuối mỗi tuần, tính độ biến động σ của lãi ngày của S0 sửa trong 60 phiên gần nhất.
- Mức mục tiêu = trung vị của mọi giá trị σ từ đầu dữ liệu đến tuần đó. Chỉ dùng quá khứ.
- Tuần sau giữ tỷ lệ m = min(1, mục tiêu / σ) của danh mục. Phần còn lại để tiền mặt. Không bao giờ vay thêm.
- Phí điều chỉnh: 0,2% × |m mới − m cũ|.

## Báo cáo
Mỗi năm một dòng, 2013–2026: lãi năm, sụt vốn lớn nhất trong năm, vốn dùng. Thêm lãi kép, sụt vốn lớn nhất, Sharpe cho 2013–2019, 2020–2026 và cả giai đoạn.

## Tiêu chí đạt
- **N1** (đổi cách chọn mã): lãi ≥ S0 sửa ở ít nhất 9/14 năm; mỗi nửa ít nhất 4/7 năm; trung vị chênh lệch theo năm > 0; năm sụt vốn tệ nhất không tệ hơn quá 5 điểm.
- **N3 và N4** (nhằm giảm rủi ro): đạt khi đủ cả 3 điều:
  1. Sụt vốn lớn nhất cả giai đoạn giảm ít nhất 5 điểm %.
  2. Lãi kép giảm không quá 1 điểm/năm.
  3. Sharpe cao hơn S0 sửa ở cả hai nửa giai đoạn.
- **N2** là phép tính kế toán: chắc chắn làm lãi tăng, nên chỉ báo cáo mức tăng, không chấm đạt/trượt.
