# Đề xuất chiến lược (dữ liệu che, 15 tháng, 771 mã)

## Trạng thái thị trường (phân tích trên toàn 15 tháng, đo theo từng tháng)
- Rổ đều đi ngang ~13 tháng (quanh 95–105), rồi tăng đều 3 tháng cuối: +3,55%, +2,93%, +3,97% (tổng +10,83%). Số mã đủ điều kiện tăng từ ~100–120 lên 160 → sóng tăng lan rộng.
- Kiểu cổ phiếu thắng (chênh lệch lãi tháng sau: 20% mã điểm cao nhất trừ 20% thấp nhất):
  - Động lượng 3–6 tháng và gần đỉnh 1 năm: dương ở 3/3 tháng cuối (mom6 +10,9 / +4,3 / +10,3 điểm %; gần đỉnh +8,0 / +3,9 / +13,2), và dương ở đa số tháng trước đó.
  - Thanh khoản cao THUA: −0,6 và −12,4 điểm % ở 2 tháng cuối (mã vừa/nhỏ dẫn dắt).
  - Biến động thấp nhỉnh hơn biến động cao (−1,4 / −1,0 / −3,6 cho nhóm biến động cao).
  - Đảo chiều ngắn hạn 1 tháng không có tác dụng.

## Chiến lược (mỗi cái 20 mã, chia đều, xét lại cuối tháng; số dưới đây do sim.py in ra, 3 tháng cuối, sau phí 0,15%/chiều)
Lưu ý trung thực: cả 3 được chọn SAU KHI đã nhìn 3 tháng này (chỉ thử đúng 3 biến thể, không chỉnh tham số), nên đây là số **trong mẫu**, chỉ để mô tả, không phải bằng chứng sẽ thắng tiếp.

### cl_1 — Động lượng 6 tháng + gần đỉnh 1 năm
- Ý tưởng: xếp hạng mỗi mã theo lãi 6 tháng và theo giá/đỉnh 250 phiên, cộng hai hạng, lấy 20 mã cao nhất.
- Hợp thị trường: sóng tăng lan rộng sau giai đoạn tích lũy, mã đang dẫn và vượt đỉnh là nhóm thắng ổn định nhất.
- Kết quả: +9,14% / +2,85% / +8,04% → **+21,28%** so với rổ đều +10,83%.

### cl_2 — Động lượng 6 tháng trong nửa thanh khoản thấp
- Ý tưởng: chỉ xét nửa rổ có thanh khoản tương đối 20 phiên ≤ trung vị, lấy 20 mã lãi 6 tháng cao nhất.
- Hợp thị trường: tiền đang chảy sang mã vừa/nhỏ (mã thanh khoản cao thua rõ), kết hợp với động lượng.
- Kết quả: +4,63% / +5,42% / +6,94% → **+17,95%** so với rổ đều +10,83% (thắng cả 3 tháng, đều nhất).

### cl_3 — Động lượng 3 tháng điều chỉnh rủi ro
- Ý tưởng: điểm = lãi 3 tháng / độ lệch chuẩn lãi ngày 60 phiên, bỏ 1/4 mã biến động cao nhất, lấy 20 mã điểm cao nhất.
- Hợp thị trường: xu hướng tăng đều (không giật), mã tăng "êm" bền hơn, nhóm biến động cao đang thua.
- Kết quả: +7,14% / +4,55% / +14,97% → **+28,78%** so với rổ đều +10,83%.

## Rủi ro
Động lượng thua nặng khi thị trường đảo chiều đột ngột (dữ liệu này có tháng chênh lệch động lượng 1 tháng −6,9 điểm %). Nếu rổ đều quay đầu giảm, cả 3 chiến lược cùng chịu vì đều dựa trên động lượng — chúng không đa dạng hóa cho nhau.
