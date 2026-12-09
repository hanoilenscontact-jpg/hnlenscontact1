# LUẬT CHỐT TRƯỚC — Góc cắt EMA20/EMA50 có phân biệt được cắt "khỏe" và cắt "bẫy" không? (09/12/2026 09:40, anh hỏi 09:37)
Chốt trước khi chạy.

## Giả thuyết (chiều định trước)
Cắt DỐC (EMA20 đi lên nhanh hơn hẳn EMA50) = sóng khỏe. Cắt THOẢI = dễ là bẫy (cắt lên rồi rớt lại).

## Đo góc cắt tại ngày tín hiệu
Góc = tốc độ EMA20 − tốc độ EMA50, mỗi tốc độ = % thay đổi trong 5 phiên: (EMA20[i]/EMA20[i−5] − 1) − (EMA50[i]/EMA50[i−5] − 1).
Tham khảo (không xét đạt): góc chia cho biến động 20 phiên (để mã biến động mạnh không tự nhiên "dốc" hơn).

## Mẫu
Chính: "cắt lên thuần" EMA20/50 + cổng VN-Index ≥ MA40 tuần (1.330 lệnh) — gần nhất với ý "điểm bắt đầu sóng".
Phụ (báo cáo): F17 (776 lệnh). Mua mở cửa hôm sau, bán khi đóng cửa < EMA50. Phí 0,15%/chiều.

## Cách chia
Mốc "dốc/thoải" = trung vị góc của các lệnh 2013–2019, giữ nguyên cho 2020–26 (2020–26 là phần kiểm thật).
Kèm bảng 5 nhóm góc (mốc 2013–19) để xem có tăng đều không.
"Bẫy" = lệnh lỗ và bị bán trong ≤ 10 phiên.

## ĐẠT nếu CẢ 5 (BỎ năm 2021; lãi mỗi lệnh chặn ở +50% khi lấy trung bình):
1. Lãi TB/lệnh nửa "dốc" > nửa "thoải" ở CẢ 2013–19 và 2020–26.
2. Tỷ lệ bẫy nửa "dốc" < nửa "thoải" ở cả 2 nửa.
3. Nửa "dốc" hơn ở ≥ 60% số năm (năm có ≥ 5 lệnh mỗi nửa).
4. Placebo: chia ngẫu nhiên 500 lần giữ cỡ nhóm, chênh thật > 95% số lần (trên 2020–26).
5. Tài khoản (tối đa 10 mã, 10%/mã) chỉ mua cắt "dốc": lãi kép bỏ 2021 > cắt thuần bỏ 2021, sụt không tệ hơn.
Nếu chiều NGƯỢC (thoải tốt hơn) cũng ghi nhận, nhưng không tính là đạt (chưa định trước).
