# LUẬT CHỐT TRƯỚC — Thoát theo R:R trên lệnh Bản 4 (04/12/2026)
Viết trước khi chạy. Lệnh vào: đúng Bản 4 (code repo, 1.707 lệnh, mua ATO phiên sau). Không dò thông số.

## Điểm cắt lỗ (tính lúc tín hiệu, chỉ dùng dữ liệu đến ngày t)
- S1 đáy swing: đáy swing 5 phiên gần nhất đã xác nhận, thấp hơn giá mua (hàm `swing_low` của phép thử 03/12).
- S2 dưới EMA20: EMA20 của giá đóng cửa ngày t × 0,99. Nếu ≥ giá mua thì bỏ qua cắt lỗ đó, dùng S1.

## Chốt lời
- 1,5R và 2R (R = giá mua − điểm cắt lỗ).
## Khác
- Giữ tối đa 121 phiên (giống phép thử R:R 03/12). Bán sớm nhất T+2, sàn cứng thì dời, khớp cắt lỗ ở mức cắt lỗ hoặc giá mở cửa nếu mở cửa đã thấp hơn.
- So với: Bản 4 giữ 15 phiên.
- 4 biến thể: {S1, S2} × {1,5R, 2R}.

## Đo
Mỗi năm: số lệnh, lãi TB, % thắng, hơn rổ (rổ mua/bán cùng ngày), lãi tài khoản, VN-Index. Tách 2013–19 / 2020–26.
## Đạt khi: lãi tài khoản cao hơn Bản 4 giữ 15 phiên ở CẢ 2 nửa giai đoạn, sụt vốn không sâu hơn.
