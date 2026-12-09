# LUẬT CHỐT TRƯỚC — S0+A: chỉ mua khi giá đã vượt (nằm trên) EMA5 / EMA10 (08/12/2026, anh hỏi 07:51)
Chốt TRƯỚC khi chạy, không sửa sau khi xem kết quả.

## Giữ nguyên S0+A
Như LUAT_CHOT_TRUOC_cho_EMA.md: rổ 20 mã, bộ lọc A, cổng MA40, trendline tuần, luật giảm sàn, phí 0,2%/chiều,
lãi tiền nhàn rỗi 4%, LIMHIST=1, dữ liệu gộp. Chỉ đổi CÁCH MUA mã mới; cách bán không đổi.

## Cách mua
- Gốc (S0+A): mua giá mở cửa phiên đầu tuần sau khi mã vào danh sách.
- Vượt EMA: chỉ mua giá mở cửa phiên d nếu giá ĐÓNG CỬA phiên trước (d−1) > EMA k phiên (tính đến d−1).
  Mã đang trên EMA sẵn → mua ngay như S0+A. Mã đang dưới EMA → chờ đến phiên sau ngày đóng cửa vượt lên EMA.
  Lệnh còn hiệu lực chừng nào mã còn trong danh sách mua.
- 4 biến thể: V5-cho / V10-cho (chờ đến khi vượt); V5-5p / V10-5p (chờ tối đa 5 phiên, quá thì mua giá mở cửa).

## ĐẠT nếu một biến thể thỏa CẢ 4 (so với S0+A cùng mã, cùng dữ liệu):
1. Lãi kép 2013–26 cao hơn S0+A, và cao hơn ở CẢ 2013–19 lẫn 2020–26.
2. Hơn S0+A ở ≥ 9/14 năm.
3. Sụt tối đa không tệ hơn S0+A quá 2 điểm %.
4. Placebo (chỉ chạy nếu 1–3 đạt): 50 lần, bỏ ngẫu nhiên đúng tỷ lệ lệnh bị bỏ của biến thể, lệnh còn lại mua giá mở cửa sau số phiên chờ rút ngẫu nhiên từ phân bố chờ thật. Đạt nếu hơn ≥ 45/50.
"Đạt chắc" khi cùng kiểu chờ đạt ở cả EMA5 và EMA10. Số rút từ dữ liệu coi là trần.
