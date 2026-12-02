# Đề xuất chiến lược — q09

## Trạng thái thị trường
- Rổ đều (mua đều các mã đủ điều kiện) qua 15 tháng: sập khoảng -40% (98,9 → 56,7), rồi bật mạnh khoảng +75% trong 4 tháng (56,7 → 99,5), sau đó điều chỉnh 2 tháng liền (-11,3%, -6,6%).
- 3 tháng cuối (khoảng chấm điểm): +19,3% / -11,3% / -6,6% (tổng -1,17%). Trạng thái: **sau đỉnh sóng hồi, đang điều chỉnh, biến động rất cao**.
- Kiểu mã thắng (chênh lệch nhóm 20% mã tốt nhất trừ nhóm 20% mã kém nhất theo từng tín hiệu, tháng sau): ở 2 tháng giảm cuối, **mã biến động thấp** thắng (+9,3, +4,4 điểm %), **mã tăng tốt 12 tháng trừ tháng gần nhất** thắng ở tháng -11,3% (+8,5), **mã vừa tăng mạnh 1 tháng qua thua** (-5,8, -2,0: có đảo chiều ngắn hạn), mã thanh khoản cao hơi thua. Ở tháng tăng mạnh, chiều ngược lại (mã biến động cao, mã yếu bật mạnh hơn).

## Lưu ý trung thực (đọc trước khi dùng số)
- Tôi chọn tín hiệu sau khi xem chính 3 tháng chấm điểm, nên **kết quả sim.py dưới đây là trong mẫu**, chỉ để mô tả, không phải bằng chứng chiến lược sẽ thắng.
- Số biến thể đã thử: 3 (không chỉnh tham số; cửa sổ 60/250/20 phiên là mặc định chọn trước, không quét lưới).
- Cả 3 đều là cược **phòng thủ** (mã ít dao động): chúng thắng rổ chủ yếu vì giảm ít hơn khi thị trường giảm và tăng ít hơn khi thị trường tăng. Nếu 1–3 tháng tới thị trường bật lại mạnh, chúng sẽ thua rổ đều.
- Mốc đối chứng: rổ đều (sim.py) và file ví dụ (20 mã thanh khoản cao nhất).

## Chiến lược 1 — `cl_1.py`: Biến động thấp
- Ý tưởng: mỗi cuối tháng mua đều 20 mã đủ điều kiện có độ lệch chuẩn lãi ngày 60 phiên thấp nhất (giá ít nhảy nhất).
- Vì sao hợp: thị trường đang điều chỉnh sau sóng hồi lớn, biến động cao; mã ít dao động là nhóm thắng rõ nhất ở 2 tháng giảm gần nhất.
- Kết quả sim.py, 3 tháng cuối (trong mẫu): +13,32% / -3,82% / -3,67% → **tổng +4,99%** so với rổ đều -1,17%.

## Chiến lược 2 — `cl_2.py`: Đà 12-1 + biến động thấp
- Ý tưởng: xếp hạng mỗi mã theo (a) mức tăng từ khoảng 250 phiên trước đến cuối tháng trước (bỏ tháng gần nhất) và (b) độ biến động 60 phiên thấp; cộng hai hạng, lấy 20 mã cao nhất.
- Vì sao hợp: trong pha điều chỉnh, mã có xu hướng dài hạn tốt và ít dao động giữ giá tốt hơn; bỏ tháng gần nhất để tránh mua đúng mã vừa tăng nóng (đang bị đảo chiều).
- Kết quả sim.py, 3 tháng cuối (trong mẫu): +11,52% / -5,69% / -4,75% → **tổng +0,18%** so với rổ đều -1,17%.

## Chiến lược 3 — `cl_3.py`: Phòng thủ + đảo chiều ngắn
- Ý tưởng: cộng ba hạng: biến động 60 phiên thấp, giá gần đỉnh 250 phiên, và giảm nhiều nhất 20 phiên qua (mua mã khỏe dài hạn đang bị chỉnh ngắn hạn); lấy 20 mã cao nhất.
- Vì sao hợp: dữ liệu cho thấy mã vừa tăng mạnh 1 tháng thì tháng sau thua, còn mã ít dao động/gần đỉnh giữ giá tốt khi thị trường giảm.
- Kết quả sim.py, 3 tháng cuối (trong mẫu): +10,40% / -5,84% / -4,09% → **tổng -0,29%** so với rổ đều -1,17%.

## Đối chiếu thêm (cùng bộ mô phỏng, 12 tháng có đủ lịch sử, sau phí)
| | Tổng 12 tháng | Sụt vốn lớn nhất (theo tháng) | Số tháng thắng rổ |
|---|---|---|---|
| Rổ đều | +3,7% | -32,1% | — |
| cl_1 | +15,5% | -23,8% | 6/12 |
| cl_2 | +9,1% | -24,7% | 8/12 |
| cl_3 | +10,8% | -23,3% | 7/12 |
| Ví dụ (thanh khoản cao) | — | — | 4/12 |

Chỉ có 12 tháng nên chưa đủ để kết luận có hiệu quả thật; đây là mô tả, không phải kiểm định.

**Ưu tiên nếu chỉ chọn một: cl_1** (đơn giản nhất, không cần chọn trọng số giữa các tín hiệu).
