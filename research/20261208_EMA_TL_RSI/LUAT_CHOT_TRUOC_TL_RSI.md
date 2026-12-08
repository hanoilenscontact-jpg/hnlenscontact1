# LUẬT CHỐT TRƯỚC — F15: Kéo về EMA50 + phá trendline + RSI cắt lên 40/50
Chốt 08/12/2026, TRƯỚC khi chạy. Không sửa sau khi xem kết quả.

## Rổ mã
Mỗi ngày: mã đang niêm yết HOSE (theo lich_su_san.csv) và giá trị giao dịch TB 20 phiên ≥ 3 tỷ. Giai đoạn 2013-01-01 → 2026-11-26.
Giá: stocks_long + mã hủy niêm yết (nhánh hermes/ma-huy-2012-2023).

## Tín hiệu (ngày i, dùng dữ liệu đến hết ngày i)
1. Xu hướng lên: Close > EMA200 và EMA50 > EMA200.
2. Kéo về: trong 10 phiên gần nhất (gồm i) có ít nhất 1 phiên Low ≤ EMA50 của phiên đó.
3. Nẩy lên: Close_i > EMA50_i và Close_i > Open_i (nến tăng).
4. Phá trendline: đường xu hướng giảm nối 2 đỉnh (swing high) gần nhất đã xác nhận trong 40 phiên qua.
   Đỉnh = High cao nhất trong cửa sổ 3 phiên trước và 3 phiên sau; chỉ biết chắc sau 3 phiên.
   Đỉnh sau phải THẤP hơn đỉnh trước (đường dốc xuống), vẽ trên thang log.
   Phá = Close vượt lên trên đường trong 3 phiên gần nhất (phiên trước đó Close còn ≤ đường).
5. RSI14 (Wilder) cắt lên mức L trong 3 phiên gần nhất (phiên trước < L, phiên sau ≥ L) và hiện RSI ≥ L.
   Hai biến thể: L = 40 (R40) và L = 50 (R50).
Tín hiệu là phiên đầu tiên cả 5 điều kiện cùng đúng. Cùng một mã: sau tín hiệu nghỉ 15 phiên.

Để xem từng điều kiện thêm vào giúp gì, chạy thêm (chỉ để tham khảo, không xét đạt/trượt):
B0 = điều kiện 1–3; B0+TL = 1–4; B0+RSI40 = 1–3 + 5(L=40).

## Vào lệnh / thoát
Mua giá mở cửa phiên i+1 (ATO). Không khớp nếu giá mở ≥ trần − 0,3%. Phí 0,15% mỗi chiều.
- X15: bán giá mở cửa sau 15 phiên.  - X30: sau 30 phiên.
- XSL: cắt lỗ = Low thấp nhất 10 phiên (đáy nhịp kéo về), chốt lời = giá vào + 3 × (giá vào − cắt lỗ).
  Chạm cả hai cùng phiên → tính cắt lỗ. Mở cửa nhảy qua mức → tính giá mở. Tối đa 60 phiên rồi bán.

## So sánh
- "Hơn rổ" = lãi lệnh − lãi trung bình mọi mã trong rổ cùng ngày vào/ra.
- Placebo: 50 lần, mỗi tín hiệu thay bằng 1 mã ngẫu nhiên CÙNG NGÀY trong rổ VÀ đang xu hướng lên (điều kiện 1). Thoát cùng cách.

## ĐẠT nếu một tổ hợp (R40/R50 × X15/X30/XSL) thỏa CẢ 4:
1. Hơn rổ trung bình > 0 ở CẢ 2013–19 và 2020–26 (sau phí).
2. Hơn placebo ≥ 45/50 lần.
3. Mỗi nửa giai đoạn ≥ 30 lệnh (thiếu → "không đủ mẫu").
4. Hơn rổ dương ở ≥ 60% số năm có ≥ 5 lệnh.
Có 6 tổ hợp nên dễ ăn may: chỉ coi là "đạt chắc" khi cùng cách thoát đạt ở cả R40 và R50.
Số rút từ dữ liệu coi là trần (thực tế sẽ kém hơn).
Nếu đạt: bước sau mới ghép vào S0+A. Nếu trượt: dừng.
