# Luật chốt trước — Hàng về T+2 và hiệu ứng trần/sàn (29/11/2026)

Chốt trước khi chạy. Không sửa sau khi thấy kết quả; mọi sửa ghi ở mục "Sửa sau".

## Dữ liệu chung
- Giá ngày đã điều chỉnh (stocks_long + delisted), 06/2008 → 26/11/2026. Biên độ: HOSE 5%→7% (15/01/2013), HNX 7%→10%, UPCoM 10%→15% (01/07/2016).
- Rổ: GTGD TB 20 phiên (tính đến T−1) ≥ 1 tỷ, ≥ 250 phiên lịch sử, bỏ ETF/quỹ (E1VF*, FUE*, FUC*).
- Chu kỳ thanh toán: 2009–2015 = T+3 (CP mua về sáng T+3); từ 04/01/2016 = T+2 (CP về chiều T+2, thường gọi T+2,5).
- Phí 0,15%/chiều (0,3% cả vòng); độ nhạy 0,25%/chiều.
- Đối chứng: trung bình tất cả mã trong rổ cùng ngày vào/ra (= kỳ vọng của việc chọn mã ngẫu nhiên). Thống kê t gom theo ngày (lấy TB chênh lệch mỗi ngày rồi t trên các ngày) để tránh đếm trùng các mã cùng ngày.

## Phần M — Giả thuyết của anh: mua phiên T, 2 phiên tăng, hàng về thì bị bán
- Sự kiện E: phiên T tăng giá và GTGD ≥ 1,5× TB20 (phiên mua vào sôi động); T+1 và T+2 đều tăng giá.
- Đối chứng C1: giống E nhưng phiên T tăng với GTGD < 1,0× TB20 (phiên T ít người mua → ít hàng về).
- Kết quả đo:
  - Y1 = lãi phiên T+3 (đóng cửa T+3 / đóng cửa T+2 − 1).
  - Y2 = rút chân cuối phiên T+2 = đóng cửa T+2 / giá cao nhất T+2 − 1.
  - Y3 = mở cửa T+3 / đóng cửa T+2 − 1.
  - Y4 = lãi T+3→T+5 (đóng cửa).
- Phép thử chính: E − C1 trên Y1 (âm = đúng giả thuyết).
- Thí nghiệm tự nhiên: nếu áp lực do hàng về, thì sau 2016 (hàng về chiều T+2) E − C1 trên Y2 phải xấu đi so với 2009–2015 (hàng về sáng T+3, nên áp lực rơi vào Y3).
- Kiểm tra phụ: hồi quy cắt ngang theo ngày (Fama–MacBeth): lãi ngày d+1 theo GTGD bất thường ở d, d−1, d−2 và lãi d, d−1, d−2.

## Phần L — Trần/sàn (chiến lược giao dịch được, chỉ mua)
- Ngày chạm trần: lãi ≥ biên độ − 0,6% và đóng cửa ≥ 99,9% giá cao nhất. Ngày chạm sàn: lãi ≤ −(biên độ − 0,6%) và đóng cửa ≤ 100,1% giá thấp nhất.
- L1 (trần): mua mở cửa T+1. Nếu mở cửa T+1 cũng ở giá trần thì coi như không mua được, bỏ lệnh và đếm tỷ lệ.
- L2 (sàn, đại diện bị ép bán/giải chấp): phiên sàn có GTGD ≥ 1× TB20; mua mở cửa T+1.
- L3 (bán tháo toàn thị trường): ngày có ≥ 10% số mã trong rổ đóng cửa sàn; mua cả rổ chia đều ở mở cửa T+1.
- Giữ k ∈ {3, 5, 10} phiên, bán ở đóng cửa. Nếu ngày bán đóng cửa sàn thì không bán được, dời sang phiên sau (tối đa 5 phiên).
- Walk-forward: mỗi năm test chọn k tốt nhất theo 3 năm train trước đó (lãi ròng TB/lệnh so với đối chứng); báo kết quả năm test.
- Đạt: lãi ròng sau phí so với đối chứng > 0 với t ≥ 2 trên giai đoạn test 2012–2026, ≥ 60% số năm test dương, và vẫn > 0 ở phí 0,25%/chiều.

## Số biến thể
Phần M: 1 giả thuyết (4 kết quả đo, mô tả). Phần L: 3 sự kiện × 3 k = 9. Cộng dồn trước đợt này ≈ 142 → ≈ 152.

## Không thử được (thiếu dữ liệu lịch sử)
Dòng tiền ETF cơ cấu, danh sách cắt margin: repo không có lịch sử danh mục ETF/ngày công bố hay danh sách margin. Chỉ theo dõi được từ nay về sau.

## Sửa sau
1. (diễn giải, trước khi xem số) Y4 = từ đóng cửa T+2 đến đóng cửa T+5 (gồm 3 phiên T+3..T+5).
2. (diễn giải, trước khi xem số) "So với đối chứng" ở phần L: lãi ròng sau phí của lệnh trừ lãi giữ cả rổ cùng kỳ KHÔNG trừ phí, để phí có tác dụng thật.
3. (thêm SAU khi xem số) L3 theo ngày cho t 2,0 và 12/13 năm dương, nhưng các ngày bán tháo dính liền nhau nên bị đếm trùng. Đã kiểm tra thêm theo "đợt" (ngày đầu, không có ngày bán tháo trong 10 phiên trước): 67 đợt, k=10 −0,49%/đợt (t −0,5). Kết luận L3 KHÔNG đạt; ghi rõ đây là kiểm tra thêm sau khi thấy số.
