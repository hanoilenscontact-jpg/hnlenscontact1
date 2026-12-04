# LUẬT CHỐT TRƯỚC — Dấu hiệu phân phối (Wyckoff, clip "5 nhịp") trên lệnh Bản 4 (03/12/2026)
Viết trước khi chạy. Thông số chốt theo lý thuyết, KHÔNG dò. Lệnh gốc: Bản 4 (code repo, 1.707 lệnh, mua ATO t+1, bán ATC t+16).

## Định nghĩa (chỉ dùng dữ liệu đến phiên t)
- **Nhịp 1 — Nến hưng phấn** tại phiên k trong [t−40, t−3]: KL ≥ 2,5 × TB 20 phiên; giá tăng ≥ 3% so với phiên trước;
  râu trên ≥ 30% biên độ nến; giá cao của nến ≥ 95% đỉnh 250 phiên. Nắp hộp = giá cao của nến đó.
- **Nhịp 2 — Đỉnh không còn mới:** từ k+1 đến t không phiên nào vượt nắp hộp; và có ≥ 2 phiên chạm vùng nắp
  (giá cao ≥ 97% nắp) nhưng đóng cửa < 97% nắp (bị đạp xuống).

## Thử 1 — Lọc khi mua
- L1: bỏ lệnh nếu có Nhịp 1.
- L2: bỏ lệnh nếu có Nhịp 1 + Nhịp 2 ("thấy 2 nhịp đầu là đủ").
Đo: hơn rổ của lệnh BỊ BỎ so với lệnh GIỮ (hệ số t theo tháng); lãi tài khoản sau lọc. Báo riêng 2013–19 và 2020–26.

## Thử 2 — Thoát sớm khi đang giữ (xét giá đóng cửa từ phiên mua, bán mở cửa phiên sau; tối đa vẫn 15 phiên)
- Hộp lúc mua: nắp = giá cao nhất 20 phiên đến t; đáy = giá thấp nhất 20 phiên đến t.
- T1 Phá đỉnh giả: phiên d có giá cao > mọi giá cao trước đó từ lúc mua và > nắp hộp, nhưng đóng cửa < nắp hộp cũ (vượt rồi rút về).
- T2 Thủng hộp: đóng cửa < đáy hộp.
- T3: T1 hoặc T2.

## Tiêu chí có ích
- Thử 1: lệnh bị bỏ phải thua lệnh giữ (hơn rổ thấp hơn) với t ≤ −2, cùng chiều ở cả 2013–19 và 2020–26, và lãi TK không giảm.
- Thử 2: lãi TK cao hơn Bản 4 gốc ở cả 2 nửa giai đoạn.
