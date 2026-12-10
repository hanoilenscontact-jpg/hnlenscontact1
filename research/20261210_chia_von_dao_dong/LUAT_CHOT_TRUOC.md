# LUẬT CHỐT TRƯỚC: chiến lược mới — giảm vốn cho lệnh dao động mạnh (S0+A, Bản 4) + kiểm overfit (10/12/2026, 22:05)
Anh yêu cầu (21:58): đề xuất chiến lược từ phát hiện mới, chạy, và kiểm khả năng overfit. Viết trước khi chạy.

## Ý tưởng (từ phát hiện 10/12)
Mã dao động mạnh trong 60 phiên trước: nhiều lệnh thua lớn hơn hẳn (12/12 ô), nhưng vẫn có thắng lớn.
→ KHÔNG loại bỏ (bản B ngày 07/12 loại bỏ đã kém đi), mà CHỈ GIẢM VỐN cho các lệnh này.
Không dùng thêm "vừa lập đỉnh mới" (bằng chứng yếu hơn, chưa đạt ở Bản 4) để hạn chế số lần thử.

## Luật (bản chính, 2 tham số, không dò)
- DD60 = độ lệch chuẩn lãi/lỗ từng ngày 60 phiên trước ngày tín hiệu.
- "Dao động mạnh" = DD60 thuộc 20% cao nhất TOÀN THỊ TRƯỜNG đủ thanh khoản CÙNG NGÀY (xếp hạng theo ngày, không dùng ngưỡng số cố định
  → không có con số rút từ dữ liệu quá khứ, tự cập nhật theo thời gian).
  S0+A: so với mọi mã đủ điều kiện S0 (≥ 1 tỷ/phiên) cuối tuần. Bản 4: so với mọi mã HOSE ≥ 3 tỷ cùng ngày.
- Lệnh dao động mạnh: 50% cỡ bình thường. Còn lại 100%. Mọi luật khác giữ nguyên.
  S0+A: cỡ thường 1/20 vốn, tiền thừa lãi 4%. Bản 4: cỡ thường 1/10 tài sản, tối đa 10 lệnh, tiền thừa không lãi.

## Mốc: chính S0+A / Bản 4 chạy cùng khung (tỷ trọng 100% mọi lệnh).

## Kiểm overfit
1. Hai giai đoạn: 2013–19 và 2020–26 (bỏ 2021) — phải hơn ở cả hai.
2. Placebo: giảm 50% vốn cho đúng TỶ LỆ lệnh đó nhưng chọn NGẪU NHIÊN, 50 lần. Phải hơn ≥ 45/50.
3. Độ nhạy: 27 bộ = mức chọn (10/20/30% cao nhất) × tỷ trọng (30/50/70%) × cửa sổ (DD30/DD60/DD90).
   Kết quả thật thì phải tốt ở hầu hết các bộ, không chỉ 1 điểm. Tiêu chí: ≥ 20/27 bộ hơn mốc (bỏ 2021).
4. Từng năm: số năm hơn mốc (bỏ 2021).
5. Ghi rõ số lần thử của cả dự án (≈ 30 phép thử) và giới hạn: không có dữ liệu chưa xem.

## ĐẠT (mỗi chiến lược riêng) khi CẢ 4
(a) Lãi kép bỏ 2021 > mốc VÀ hơn ở cả 2013–19 lẫn 2020–26;
(b) sụt lớn nhất không tệ hơn mốc;
(c) placebo ≥ 45/50;
(d) độ nhạy ≥ 20/27.
Báo thêm Sharpe (lãi/biến động, năm hóa) để xem lợi nhuận trên rủi ro.
