# LUẬT CHỐT TRƯỚC: Học quy luật từ lệnh S0+A 2013–2017, kiểm trên 2018–2026 — 07/12/2026 23:55 (anh hỏi 23:50)
Viết trước khi chạy số. Giai đoạn kiểm (2018–2026) không được dùng để chọn hay chỉnh quy luật.

## Lệnh
Lệnh S0+A (rổ 20, bộ lọc A, cổng MA40): vào giá mở cửa phiên đầu sau tuần mã vào danh mục, ra giá mở cửa phiên đầu sau tuần mã rời danh mục; phí 0,4%/vòng (cách đếm như `s0_trades.py` phiên 06/12). Kết quả mỗi lệnh: lãi sau phí và lãi hơn VN-Index cùng thời gian giữ.

## Đặc điểm đo lúc mua (chỉ dùng dữ liệu đến tuần quyết định)
Mã: thứ hạng gần đỉnh 52 tuần; giá/đỉnh 52 tuần; tăng 4 tuần; tăng 12 tuần; tăng 52 tuần; biến động 20 phiên; tỷ lệ biến động BD (như bộ lọc A); giá trị giao dịch TB 20 phiên; giá cổ phiếu.
Thị trường: VN-Index cách MA40 tuần bao nhiêu %; VN-Index tăng 4 tuần; độ rộng (% mã đủ điều kiện có giá ≥ 90% đỉnh 52 tuần).

## Cách học (chỉ trên lệnh vào 2013–2017)
Chia mỗi đặc điểm thành 5 nhóm bằng nhau theo ngưỡng tính từ 2013–2017. "Quy luật" = chênh lệch lãi hơn VN-Index giữa nhóm cao nhất và nhóm thấp nhất có hệ số t ≥ 3 (ngưỡng cao vì thử 12 đặc điểm).

## Cách kiểm (2018–2022 và 2023–2026, giữ nguyên ngưỡng 2013–17)
Quy luật "còn tác dụng" khi chênh lệch cùng chiều ở cả 2018–22 và 2023–26, và hệ số t gộp 2018–26 ≥ 2.
Nếu có quy luật còn tác dụng: chạy S0+A bỏ nhóm xấu nhất (theo 2013–17), so bảng từng năm 2018–26 với S0+A.
