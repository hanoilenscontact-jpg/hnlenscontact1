# LUẬT CHỐT TRƯỚC — Thêm điều kiện "góc dốc" vào S0+A và Bản 4 (09/12/2026 09:47, anh hỏi 09:44)
Chốt trước khi chạy.

## Góc
Góc = (EMA20[t]/EMA20[t−5] − 1) − (EMA50[t]/EMA50[t−5] − 1), tức EMA20 đang đi lên nhanh hơn EMA50 bao nhiêu % trong 5 phiên.
"Dốc" = góc ≥ 1,07% — ngưỡng LẤY SẴN từ phép thử góc cắt (trung vị lệnh cắt lên 2013–19), không dò lại.
Tham khảo (không xét đạt): ngưỡng góc ≥ 0 (EMA20 đi lên nhanh hơn EMA50 là đủ).

## S0+A
Giữ nguyên mọi thứ (mã S0+A gốc, LIMHIST=1, dữ liệu gộp). Chỉ thêm: mã MỚI chỉ được mua nếu góc tại tuần xét ≥ 1,07% (ghép vào bộ lọc mua A).
Mã đang giữ không bị ép bán.

## Bản 4
Dựng lại Bản 4 theo đúng luật trong research/lib/ban4.py (HOSE, ≥3 tỷ, VNI > MA50, đóng cửa 65–85% biên độ, C > C hôm trước,
MA5 > MA20, Điểm ≥ 2, VR ≥ 1, giá ≥ 88% đỉnh 52 tuần; top 3/ngày theo Điểm, RSI, VR; nghỉ 15 ngày lịch; mua ATO, bỏ nếu mở cửa ≥ 1,068 × đóng cửa;
giữ 15 phiên; phí 0,15%/chiều; tài khoản 10%/lệnh, tối đa 10 lệnh). Sàn HOSE theo lich_su_san (theo ngày).
Bản 4 dựng lại có thể lệch chút so với 12,76% cũ — so sánh luôn là bản dựng lại có/không có góc, cùng mã.
Thêm: ứng viên phải có góc ≥ 1,07% tại ngày tín hiệu.

## ĐẠT (mỗi chiến lược xét riêng) nếu CẢ 4:
1. Lãi kép cao hơn bản gốc ở CẢ 2013–19 và 2020–26, VÀ cao hơn khi bỏ năm 2021.
2. Hơn bản gốc ở ≥ 9/14 năm.
3. Sụt tối đa không tệ hơn quá 2 điểm %.
4. Placebo (chỉ chạy nếu 1–3 đạt): chặn ngẫu nhiên đúng tỷ lệ ứng viên bị chặn, 50 lần; hơn ≥ 45/50.
