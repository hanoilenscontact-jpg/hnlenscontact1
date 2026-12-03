# Paper trade Bản 4 (chạy thử trên giấy — KHÔNG đặt lệnh thật)

2 tài khoản giấy, vốn 1 tỷ mỗi tài khoản:
- B4_ATO: mua ATO sáng hôm sau ngày tín hiệu (theo danh sách cuối ngày D-1), bán ATC đúng 15 phiên sau phiên mua.
- B4_ATC: mua ATC ngay trong ngày tín hiệu (theo danh sách 14:20), bán ATC đúng 15 phiên sau phiên mua.

Quy tắc: 10% giá trị tài khoản/lệnh, lô 100 cp, tối đa 10 lệnh cùng lúc, phí 0,15%/chiều, không cắt lỗ,
bỏ qua mã có giá khớp >= đóng cửa hôm trước x 1,068 (sát trần), bán khi giá sàn thì thử lại phiên sau.

Script: research/lib/ban4.py (tín hiệu, chốt 03/12/2026) + research/lib/ban4_paper.py (kế toán 2 tài khoản).
File: log_ATO/log_ATC.csv (log tín hiệu), tin_hieu_*.csv, orders_*.csv, trades_*.csv, equity.csv, so_khop_1420.csv, messages/.
