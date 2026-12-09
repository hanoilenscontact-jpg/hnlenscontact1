# LUẬT CHỐT TRƯỚC — F16: EMA ngắn cắt lên EMA dài + VR + Higher high + không rung lắc/kéo xả
Chốt 08/12/2026 22:10 (anh duyệt hướng lúc 22:08: bỏ điều kiện 88% đỉnh 52 tuần; thêm không rung lắc/kéo xả, VR ≥ 1, Higher high). Không sửa sau khi chạy.

## Rổ mã
Mỗi ngày: mã đang niêm yết HOSE (lich_su_san.csv), giá trị giao dịch TB 20 phiên ≥ 3 tỷ, có ≥ 220 phiên dữ liệu. 2013-01-01 → 2026-11-26. Dữ liệu gộp có mã hủy niêm yết.

## Tín hiệu ngày i (chỉ dùng dữ liệu đến hết ngày i)
1. Cắt lên: EMA ngắn > EMA dài hôm nay, và hôm trước EMA ngắn ≤ EMA dài. Cặp chính EMA20/EMA50; cặp phụ EMA10/EMA30.
2. VR ≥ 1,0: khối lượng ngày i / TB khối lượng 20 phiên (gồm ngày i), như Bản 4.
3. Higher high: 2 đỉnh gần nhất đã xác nhận trong 60 phiên qua, đỉnh sau CAO hơn đỉnh trước.
   Đỉnh = High cao nhất trong 3 phiên trước và 3 phiên sau; chỉ biết chắc sau 3 phiên.
4. Không rung lắc: BD ≤ 1,1. BD = độ lệch chuẩn lãi ngày 40 phiên gần (bỏ 20 phiên mới nhất) / 60 phiên trước đó — đúng công thức bộ lọc A.
5. Không kéo xả: trong ~5 tháng qua không có lần nào giá tăng ≥ 30% trong 20 phiên rồi giảm ≥ 20% trong 10 phiên sau đó — đúng định nghĩa "kéo-xả" (KX) trong nen_yen.py.
6. VN-Index ≥ MA40 tuần (tuần gần nhất đã đóng).
Cùng một mã: đang giữ thì không mua thêm.

## Vào / ra
Mua giá mở cửa phiên i+1 (không khớp nếu ≥ trần − 0,3%). Bán giá mở cửa phiên sau ngày giá đóng cửa < EMA dài của cặp
(EMA50 với cặp 20/50, EMA30 với cặp 10/30). Phí 0,15% mỗi chiều.

## Đo
- Mức lệnh: tỷ lệ thắng, lãi TB/lệnh, "hơn rổ" (trừ lãi TB cả rổ cùng ngày mua/bán), từng năm.
- Placebo: 50 lần, mỗi tín hiệu thay bằng 1 mã ngẫu nhiên cùng ngày trong rổ đang có EMA ngắn > EMA dài; ra theo cùng luật.
- Tài khoản (tham khảo): tối đa 10 mã, mỗi mã 10% vốn lúc mua, tiền nhàn rỗi lãi 0; so với VN-Index và Bản 4 (12,76%/năm).
- Tham khảo (không xét đạt): chỉ điều kiện 1 + 6 ("cắt lên thuần") để xem các bộ lọc thêm vào giúp gì.

## ĐẠT nếu cặp chính (20/50) thỏa CẢ 4; "đạt chắc" khi cặp 10/30 cũng đạt
1. Hơn rổ TB > 0 ở CẢ 2013–19 và 2020–26 (sau phí).
2. Hơn placebo ≥ 45/50.
3. Mỗi nửa ≥ 30 lệnh (thiếu → "không đủ mẫu").
4. Hơn rổ dương ở ≥ 60% số năm có ≥ 5 lệnh.
Số rút từ dữ liệu coi là trần.
