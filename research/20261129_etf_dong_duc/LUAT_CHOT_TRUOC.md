# Luật chốt trước — Dòng tiền ETF cơ cấu và độ đông đúc của tín hiệu 52 tuần (29/11/2026)

Hai giả thuyết còn lại từ danh sách 29/11 chưa chạy. Dữ liệu, rổ, phí, cách tính t, đối chứng: giống 20261129_t25_tran_san/LUAT_CHOT_TRUOC.md.

## Phần E — Ngày ETF cơ cấu (không có danh mục lịch sử → dùng lịch + giá trị giao dịch đột biến làm đại diện)
- Ngày R:
  - ETF ngoại (VanEck, FTSE/Xtrackers, Fubon): thứ Sáu tuần thứ 3 các tháng 3, 6, 9, 12, từ 2010.
  - ETF nội VN30/VNDiamond: phiên cuối trước thứ Hai đầu tiên của tháng 2 và tháng 8, từ 2015.
  - Ngày nghỉ thì lấy phiên liền trước.
- Mã bị ETF tác động (đại diện): GTGD ngày R ≥ 3× TB20.
  - E−: lãi ngày R ≤ −1% (bị bán).
  - E+: lãi ngày R ≥ +1% (được mua).
- Giả thuyết: áp lực giá do quỹ bắt buộc mua/bán là tạm thời, nên sẽ đảo chiều.
- Chiến lược (chỉ mua): mua E− ở mở cửa R+1, giữ k ∈ {3, 5, 10} phiên, bán ở đóng cửa. Luật dời ngày bán nếu đóng cửa sàn giống phần L.
- Đối chứng giả (placebo): cùng điều kiện E− vào mọi thứ Sáu khác không phải ngày cơ cấu. Phải hơn cả rổ và hơn placebo.
- E+ chỉ mô tả (không bán khống được).
- Walk-forward chọn k: train 3 năm → test 1 năm, 2013–2026.
- Đạt: giống phần L (vượt rổ sau phí, t ≥ 2, ≥ 60% năm test dương, còn dương ở phí 0,25%/chiều), thêm điều kiện hơn placebo.

## Phần D — Độ đông đúc (crowding) của tín hiệu 52 tuần
- Mỗi cuối tuần: tín hiệu 52 tuần = đóng cửa / giá cao nhất 250 phiên. Lấy 20 mã cao nhất trong rổ.
- Độ đông đúc = trung vị của (GTGD TB 5 phiên gần nhất / GTGD TB 20 phiên trước đó) của 20 mã, trừ trung vị cùng chỉ số của cả rổ.
- Kết quả đo: lãi 20 phiên tới của 20 mã (chia đều, đóng cửa → đóng cửa) trừ lãi TB của rổ.
- Lấy mẫu 4 tuần/lần để các kỳ không chồng nhau.
- Phép thử chính: tương quan hạng (Spearman) giữa độ đông đúc và kết quả, 2010–2026. Giả thuyết: âm.
- Phép thử phụ (không nhìn trước): cờ "đông" khi độ đông đúc > phân vị 80% của 3 năm trước đó. So sánh kết quả khi có cờ và không có cờ, theo từng năm.
- Mô tả thêm: độ đông đúc theo năm, xem 2023–2026 có tăng không.

## Số biến thể
E: 3 (k) · D: 1 → +4 (cộng dồn ≈ 156).

## Sửa sau
1. (khi viết code, trước khi xem số) Placebo dùng phiên cuối mỗi tuần không phải ngày cơ cấu (thay vì chỉ thứ Sáu) để tuần nghỉ thứ Sáu vẫn có mẫu.
2. Sự cố: l3_dot.py (thư mục t25) gọi lại phần đầu run_t25.py nên đã ghi đè trống out/ket_qua.txt; đã sửa và chạy lại run_t25.py, số không đổi.
