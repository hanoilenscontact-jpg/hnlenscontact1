# Đề xuất chiến lược — q29

## Trạng thái thị trường (dữ liệu 15 tháng, ~315 phiên)
- Rổ đều: lên ~+11% trong 4 tháng đầu, rồi sụt ~−18% (đỉnh 109 → đáy 89,4 ở tháng thứ 10), sau đó hồi mạnh lên đỉnh mới 115,7.
- 3 tháng cuối (rổ đều): −0,42% / +7,53% / +6,56%, tổng +14,11%. Biến động 20 phiên rất thấp (~7%/năm quy năm ở tháng cuối). Đây là **xu hướng tăng, ít dao động, sau một đợt sụt**.
- Nhóm đang thắng (chênh lệch lãi tháng sau giữa 1/5 mã điểm cao nhất và 1/5 thấp nhất, 3 tháng cuối): gần đỉnh cũ (+2,5/+9,5/+2,2 điểm %), động lực 6 tháng (+5,8/+4,7/+8,1), thanh khoản đang tăng (+2,5/+9,2/+4,6). Nhóm dao động thấp đang thua (+2,8/−4,2/−0,4).
- Lưu ý: các chênh lệch này đổi dấu liên tục trong giai đoạn sụt (tháng 8–11), nên "thắng tiếp" chỉ hợp lý khi xu hướng tăng còn giữ.

## Kết quả (sim.py, 3 tháng cuối, sau phí 0,15% mỗi chiều; ≤20 mã, chia đều)
Số biến thể đã thử: 3 (đúng 3 file dưới đây, tham số theo quy ước thông dụng, không dò lưới).
Mốc đối chứng cùng 3 tháng: rổ đều +14,11%; 20 mã chọn ngẫu nhiên trong nhóm đủ điều kiện (500 lần): trung vị +12,0%, khoảng 10%–90% là +5,6% đến +19,2%.

| Chiến lược | T1 | T2 | T3 | Tổng 3 tháng cuối | 5 tháng trước đó (tháng 8–12, giai đoạn sụt rồi hồi) |
|---|---|---|---|---|---|
| cl_1 Gần đỉnh 250 phiên | −0,40% | +13,69% | +5,16% | **+19,08%** | +1,9% (rổ đều +3,2%) |
| cl_2 Động lực 6–1 tháng + dòng tiền tăng | +1,29% | +13,36% | +10,46% | **+26,84%** | −9,1% (rổ đều +3,2%) |
| cl_3 Chuyển trạng thái theo MA100 của rổ | +0,09% | +9,02% | +8,36% | **+18,24%** | +5,2% (rổ đều +3,2%) |
| Rổ đều | −0,42% | +7,53% | +6,56% | +14,11% | +3,2% |

Cột "5 tháng trước đó" chỉ để đối chứng, không phải kiểm định ngoài mẫu đầy đủ (dữ liệu chỉ 15 tháng, cửa sổ 6–12 tháng của tín hiệu còn ngắn ở đầu chuỗi).

## cl_1 — Gần đỉnh cũ
Ý tưởng: mua 20 mã đủ điều kiện có giá đóng cửa gần mức cao nhất 250 phiên nhất; xét lại cuối mỗi tháng.
Vì sao hợp: thị trường vừa vượt đỉnh cũ trong xu hướng tăng ít dao động; mã sát đỉnh không còn lớp người mua kẹt hàng phía trên nên dễ đi tiếp.
Kết quả 3 tháng cuối: +19,08% so với rổ đều +14,11%; nhưng 5 tháng trước đó thua nhẹ rổ đều (+1,9% vs +3,2%).

## cl_2 — Động lực 6–1 tháng + dòng tiền tăng
Ý tưởng: xếp hạng mã theo lãi 6 tháng (bỏ tháng gần nhất) và theo tỷ lệ thanh khoản 20 phiên / 120 phiên, cộng hai hạng, lấy 20 mã điểm cao nhất.
Vì sao hợp: khi thị trường tăng đều, tiền dồn vào mã đang dẫn dắt; thanh khoản tăng xác nhận dòng tiền mới.
Kết quả 3 tháng cuối: +26,84% (cao nhất), nhưng rủi ro nhất: giai đoạn sụt trước đó −9,1% so với rổ đều +3,2% — kiểu chiến lược này gãy mạnh khi thị trường đảo chiều.

## cl_3 — Chuyển trạng thái (đề xuất chính)
Ý tưởng: nếu rổ đều đang trên trung bình 100 phiên thì chọn 20 mã lãi 3 tháng mạnh nhất; nếu dưới thì chuyển sang 20 mã dao động thấp nhất 60 phiên.
Vì sao hợp: hiện rổ đều đang trên MA100 nên nó đang đánh động lực như cl_1/cl_2, nhưng tự phòng thủ nếu xu hướng gãy — chính là rủi ro lớn nhất cho "1–3 tháng tới".
Kết quả 3 tháng cuối: +18,24% so với rổ đều +14,11%; là chiến lược duy nhất thắng rổ đều ở cả giai đoạn trước (+5,2% vs +3,2%).

## Cảnh báo trung thực
- 3 tháng × 1 thị trường là mẫu quá nhỏ: tất cả 3 chiến lược đều nằm quanh/trên vùng 90% của mốc ngẫu nhiên, chưa đủ để kết luận có lợi thế thật.
- Tôi đã xem chênh lệch các nhân tố trong 3 tháng cuối trước khi viết chiến lược, nên kết quả 3 tháng cuối là **trong mẫu**, chỉ để mô tả.
