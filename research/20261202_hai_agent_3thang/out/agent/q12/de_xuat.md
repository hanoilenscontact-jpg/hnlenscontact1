# Đề xuất chiến lược (q12)

## Trạng thái thị trường (dữ liệu đã che, 15 tháng)
- Rổ đều: tăng mạnh 4 tháng đầu (~+60%), giảm dài 7 tháng (~-37% từ đỉnh), hồi mạnh 2 tháng (+15%, +12%), rồi chững lại: 3 tháng cuối rổ đều +12,1% / +0,7% / -4,8% (tổng +7,45%). Số mã đủ điều kiện co lại (85 → 60) — dòng tiền đang rút, sóng hồi đang mất đà.
- Kiểu cổ phiếu thắng trong 3 tháng cuối (chênh lệch nhóm 20% trên trừ 20% dưới, TB 3 tháng): ít dao động (dao động 60 phiên thấp thắng ~4,2 điểm %/tháng), giá sát đỉnh 52 tuần (+3,7), xu hướng 12-1 tháng (+2,0). Đà tăng 3 tháng và thanh khoản cao không ổn định (đổi dấu giữa các tháng).

## Cảnh báo về độ tin cậy (đọc trước)
- Cả 3 chiến lược được chọn SAU khi xem phân tích 3 tháng cuối → kết quả sim.py 3 tháng cuối là số TRONG MẪU, chỉ để mô tả, không phải bằng chứng.
- Kiểm tra phụ trên 9 tháng trước đó (chưa dùng để chọn luật, nhưng tham số 60/120/126 phiên tự đặt, không có lưới thử): xem bảng. Chỉ 3 biến thể được thử, không có walk-forward (dữ liệu 15 tháng không đủ cho train 3 năm → test 1 năm).

## Chiến lược
### cl_1 — Gần đỉnh + ít dao động
Ý tưởng: xếp hạng tổng hợp (giá/đỉnh 120 phiên cao + dao động 60 phiên thấp), lấy 20 mã tốt nhất, xét lại cuối tháng. Hợp trạng thái hiện tại vì sóng hồi đang chững: mã vừa giữ được xu hướng vừa ít giật thường chịu điều chỉnh tốt hơn.
Kết quả sim.py 3 tháng cuối (trong mẫu, sau phí): +14,84% / +0,79% / +0,22% → tổng +16,00% (rổ đều +7,45%; 200 rổ ngẫu nhiên 20 mã: trung vị +8,6%, p90 +13,5%).

### cl_2 — Ít dao động thuần
Ý tưởng: 20 mã đủ điều kiện có độ lệch chuẩn lãi ngày 60 phiên thấp nhất. Phòng thủ cho giai đoạn thị trường mất đà/rút tiền.
Kết quả sim.py 3 tháng cuối (trong mẫu): +16,88% / -2,45% / +0,23% → tổng +14,28% (rổ đều +7,45%).

### cl_3 — Xu hướng 6 tháng bỏ tháng gần nhất, trong nửa ít dao động
Ý tưởng: lọc nửa ít dao động của rổ, rồi lấy 20 mã có lãi từ t-126 đến t-21 cao nhất. Bắt mã dẫn đầu sóng hồi nhưng tránh mã giật mạnh.
Kết quả sim.py 3 tháng cuối (trong mẫu): +13,93% / -0,70% / +0,53% → tổng +13,74% (rổ đều +7,45%).

## Kiểm tra phụ 9 tháng trước 3 tháng cuối (lãi từng tháng sau phí, %)
| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Tổng | Thắng rổ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rổ đều | +19,3 | -11,3 | -6,6 | -1,6 | -9,7 | -9,2 | -1,5 | -4,2 | +15,3 | -13,1 | – |
| cl_1 | +18,5 | -11,6 | -3,8 | -1,3 | -6,8 | -3,7 | -0,3 | -1,2 | +9,8 | -3,4 | 6/9 |
| cl_2 | +13,3 | -3,8 | -3,7 | -0,9 | -7,4 | -4,2 | +0,6 | -2,2 | +10,7 | +0,6 | 7/9 |
| cl_3 | +18,5 | -8,3 | -5,9 | -0,4 | -9,5 | -5,2 | -0,4 | -2,3 | +10,1 | -6,4 | 7/9 |
Ngẫu nhiên 20 mã (200 lần) cùng 9 tháng: trung vị -15,3%, p10 -21,7%, p90 -7,8%.
Nhận xét: cả 3 chủ yếu thắng nhờ giảm ít hơn khi thị trường giảm và tụt lại khi thị trường bật mạnh (T9: kém rổ 5–6 điểm). Nếu 1–3 tháng tới là sóng tăng mạnh mới, chúng sẽ kém rổ; nếu thị trường tiếp tục chững/giảm, chúng có lợi thế. Ưu tiên: cl_2 (đều nhất) và cl_1.
