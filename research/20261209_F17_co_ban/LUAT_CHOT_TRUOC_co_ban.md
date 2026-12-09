# LUẬT CHỐT TRƯỚC — F17: tách "mã tốt thật" khỏi "mã đầu cơ" bằng lợi nhuận, và đánh giá KHÔNG dựa vào năm hi hữu (2021)
Chốt 09/12/2026 09:30 (anh yêu cầu 09:22), trước khi chạy.

## Ghi chú về độ dốc EMA50
Đã kiểm hôm qua: đúng ở 2018–22 nhưng ĐẢO CHIỀU ở 2013–17 và 2023–26 → không dùng làm bộ lọc. Ở đây chỉ báo cáo lại để tham khảo, không xét đạt.

## "Mã tốt thật" (lý thuyết: CANSLIM / đà lợi nhuận — giá tăng có lợi nhuận tăng đi kèm thì bền hơn)
Tại ngày tín hiệu, dùng báo cáo quý MỚI NHẤT ĐÃ CÔNG BỐ:
- G1: Lợi nhuận sau thuế quý gần nhất > cùng quý năm trước (tăng trưởng dương), VÀ
- G2: Tổng lợi nhuận 4 quý gần nhất > 0 (công ty đang có lãi).
Ngày công bố: 2018+ dùng `ngay_tao` (thiếu thì `ngay_cong_bo`); trước 2018 không có ngày → giả định công bố 60 ngày sau cuối quý (hạn luật 45 ngày + đệm).
Dữ liệu: bctc_quy.csv (VND) + bctc_quy_truoc2018.csv (nghìn đồng → ×1000). Mã không có dữ liệu → xếp "không đạt" và báo số lượng riêng.
"Đầu cơ" = mã tăng mà không đạt G1+G2 (lỗ, hoặc lợi nhuận đi xuống).

## Mẫu
Toàn bộ lệnh F17 cặp 20/50 (776 lệnh, 2013–11/2026). Báo riêng nhóm tăng > 10%/5 phiên.

## Loại ảnh hưởng năm hi hữu
- Lãi mỗi lệnh bị chặn trên ở +50% khi tính trung bình (lệnh +155% tính là +50%).
- Báo cả trung vị.
- Mọi tiêu chí tính KHÔNG có năm 2021 (năm 2021 vẫn in ra để xem).

## ĐẠT nếu CẢ 5 (không tính 2021):
1. Lãi TB/lệnh (đã chặn +50%) nhóm "tốt thật" > nhóm "đầu cơ" ở CẢ 2013–19 và 2020–26.
2. Trung vị lãi nhóm "tốt thật" > nhóm "đầu cơ" ở cả 2 nửa.
3. Nhóm "tốt thật" hơn ở ≥ 60% số năm (năm có ≥ 5 lệnh mỗi nhóm).
4. Placebo: chia ngẫu nhiên 500 lần giữ cỡ nhóm; chênh thật lớn hơn ≥ 95% số lần.
5. Tài khoản (tối đa 10 mã, 10%/mã) chỉ mua "tốt thật": lãi kép các năm trừ 2021 cao hơn F17 gốc trừ 2021, sụt tối đa không tệ hơn.
Số rút từ dữ liệu coi là trần.
