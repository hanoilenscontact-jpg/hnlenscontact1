# LUẬT CHỐT TRƯỚC (06/12/2026, 13:55)
## 1. RS 10 phiên và 30 phiên
Giống hệt phép thử RS 20 phiên (LUAT_CHOT_TRUOC_RS_placebo.md), chỉ đổi số phiên. Dữ liệu cũ (như phép 20 phiên) để so cùng điều kiện.
Mỗi biến thể: so S0 (19,9%) và 50 lần chặn ngẫu nhiên đúng số mã biến thể đó chặn mỗi tuần.
Đạt nếu lãi kép 2013–2026 cao hơn ≥ 45/50 lần ngẫu nhiên.
Lưu ý: đã thử 3 mức (10/20/30). Nếu chỉ 1 mức đạt sát nút thì coi là có thể do chọn may; chỉ tin nếu cả 3 mức cùng chiều.

## 2. Chạy lại S0 vs ETF VN30 + MA40 với dữ liệu Hermes (nhánh hermes/ma-huy-2012-2023, commit f27b47e)
Rổ = stocks_long + các mã chỉ có trong stocks_delisted (stocks_long ưu tiên nếu trùng). universe_history mới.
- Bản A: thêm mã hủy, biên độ theo sàn hiện tại (như cũ).
- Bản B: thêm mã hủy + biên độ theo sàn tại thời điểm (lich_su_san.csv).
Tiêu chí giữ nguyên như LUAT_CHOT_TRUOC_S0_vs_ETF_MA40.md: chấm 2016–2022, S0 đạt nếu thắng mốc ETF+MA40 ≥ 5/7 năm VÀ lãi kép cao hơn. Mã hủy: giữ đến phiên cuối có giá rồi coi như bán ở giá đóng cửa cuối (giới hạn: thực tế có thể tệ hơn).
