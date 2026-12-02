# Đề xuất chiến lược (dữ liệu che, 315 phiên ≈ 15 tháng, 1074 mã)

## Trạng thái thị trường 3 tháng cuối
- Rổ đều theo tháng (3 tháng cuối): -6,1%, +7,9%, +1,5% (tổng +2,85%). Thị trường dao động mạnh: một tháng sụt sâu rồi hồi nhanh; rổ đều kết thúc ở mức cao nhất 15 tháng (110,1).
- Kiểu cổ phiếu thắng (chênh lệch nhóm 20% cao nhất trừ 20% thấp nhất theo từng chỉ báo, 3 tháng cuối):
  - ít biến động (63 phiên): +15,3 / +9,5 / +3,0 điểm %;
  - sát đỉnh 1 năm: +10,2 / +5,5 / +6,5;
  - đà tăng 1 tháng: +10,1 / +6,6 / +8,8;
  - "mua mã vừa giảm 5 phiên" (đảo chiều ngắn) thua: -7,3 / -4,7 / -0,7.
- Diễn giải: tiền dồn vào nhóm dẫn dắt, mạnh và ổn định (giữ giá tốt lúc sụt, tăng tiếp lúc hồi), không phải nhóm bắt đáy. "Sát đỉnh 1 năm" là chỉ báo bền nhất cả kỳ: dương ở 10/12 tháng.

## Chiến lược
Cả 3: chọn 20 mã đủ điều kiện, tỉ trọng đều, xét lại cuối mỗi tháng, phí 0,15% mỗi chiều (sim.py).

### cl_1.py — Sát đỉnh 1 năm
- Ý tưởng: xếp mã theo giá hiện tại / giá cao nhất 250 phiên gần nhất, lấy 20 mã sát đỉnh nhất. Mã ở sát đỉnh không bị lượng hàng "kẹp" bên trên đè giá, và thường là nhóm dẫn dắt.
- Hợp trạng thái hiện tại vì: thị trường đang ở đỉnh 15 tháng và nhóm dẫn dắt đang thắng; nhóm này giữ giá tốt trong tháng sụt (-6,1%).
- sim.py, 3 tháng cuối: +0,19% / +12,56% / +1,25%, tổng **+14,18%** (rổ đều +2,85%).

### cl_2.py — Đà tăng ít biến động
- Ý tưởng: cộng thứ hạng lãi 21 phiên với thứ hạng "ít biến động" (độ lệch chuẩn lãi ngày 63 phiên, càng thấp càng tốt). Kết quả là mã đang tăng nhưng tăng êm, tránh mã tăng nóng dễ đảo chiều.
- Hợp trạng thái hiện tại vì: ít biến động và đà 1 tháng là hai chỉ báo thắng đậm nhất 3 tháng cuối; kết hợp hai chỉ báo giúp đỡ phụ thuộc vào một chỉ báo.
- sim.py, 3 tháng cuối: -2,16% / +9,48% / +5,47%, tổng **+12,98%**.

### cl_3.py — Tổng hợp (sát đỉnh + đà 1 tháng + ít biến động)
- Ý tưởng: lấy trung bình thứ hạng của 3 chỉ báo trên. Đây là bản nên ưu tiên nếu chỉ chọn một, vì nó không dựa vào một chỉ báo duy nhất.
- Hợp trạng thái hiện tại vì: gom cả ba đặc điểm của nhóm đang thắng (dẫn dắt, có đà, ổn định).
- sim.py, 3 tháng cuối: +0,09% / +11,31% / +4,63%, tổng **+16,56%**.

## Đối chứng 11 tháng (từ phiên cuối tháng thứ 4 đến hết dữ liệu, cùng bộ máy sim.py)
| | Thắng rổ đều | Ghi chú |
|---|---|---|
| cl_1 | 9/11 tháng | |
| cl_2 | 9/11 tháng | |
| cl_3 | 9/11 tháng | |
| Chọn ngẫu nhiên 20 mã (200 lần, TB) | — | gần rổ đều, thua nhẹ |

## Cảnh báo trung thực
- **Mọi con số trên đều "trong mẫu":** tôi chọn chỉ báo sau khi đã nhìn chính 3 tháng cuối (và cả 15 tháng), nên kết quả sim.py chỉ mô tả, không chứng minh khả năng thắng 1–3 tháng tới.
- Số biến thể đã thử: 3 chiến lược (không chỉnh tham số; tham số 21/63/250 phiên chốt theo thói quen, không dò lưới). Chỉ có ≈15 tháng dữ liệu nên không làm được walk-forward (train 3 năm → test 1 năm).
- Rủi ro chính: nhóm đà tăng/sát đỉnh thường thua nặng khi thị trường đảo chiều đột ngột (đầu kỳ, tháng phiên 81→100 các chỉ báo đà tăng thua 7–8 điểm % khi rổ đều tăng +8,3%).
