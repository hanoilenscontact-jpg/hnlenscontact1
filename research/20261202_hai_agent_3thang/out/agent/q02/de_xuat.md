# Đề xuất chiến lược (dữ liệu q02, 315 phiên ≈ 15 tháng)

## Trạng thái thị trường (đo đến phiên cuối, t = 314)
- Rổ đều đang **giảm, nằm trong xu hướng xấu**: thấp hơn đỉnh 15 tháng khoảng 30%, thấp hơn đường trung bình 50 phiên 5%, chỉ khoảng 22% số mã đủ điều kiện nằm trên đường trung bình 50 phiên của chính nó (độ rộng thị trường yếu).
- 3 tháng cuối (lãi của rổ đều): -0,73%, **-14,00%**, -0,09% → tổng -14,71%. Tháng giữa là một cú sập mạnh, tháng cuối đi ngang ở vùng đáy.
- Kiểu cổ phiếu thắng trong 3 tháng này (so 20 mã đứng đầu mỗi tiêu chí với trung bình các mã đủ điều kiện): **mã dao động thấp** (+4,0 / +6,9 / -0,2 điểm % mỗi tháng), **mã mạnh hơn thị trường 1–3 tháng qua** (lãi 1 tháng: +4,1 / +5,2 / -1,2; lãi 3 tháng: -0,1 / +4,2 / -0,5), mã gần đỉnh 6 tháng (-3,2 / +6,2 / -1,3). Mã thanh khoản cao nhất thua (-2,5 / -1,6 / +1,0). Tóm lại: thị trường giảm thì mã **phòng thủ, ít dao động, đã giữ giá tốt** thua ít hơn.

## Chiến lược 1 — `cl_1.py`: Phòng thủ + sức mạnh tương đối
- **Ý tưởng:** chấm điểm mỗi mã đủ điều kiện = thứ hạng mức dao động 60 phiên (càng thấp càng tốt) + thứ hạng lãi 63 phiên (càng cao càng tốt); mua đều 20 mã điểm cao nhất, xét lại cuối mỗi tháng.
- **Vì sao hợp lúc này:** trong pha giảm, độ rộng yếu, hai đặc tính đã thắng rõ nhất là ít dao động và giữ giá tốt hơn thị trường; ghép cả hai cho danh mục có mức nhạy với thị trường thấp, thua ít khi thị trường còn giảm tiếp.
- **Kết quả 3 tháng cuối (sim.py, sau phí):** -3,18% / -5,43% / -1,59% → **tổng -9,89%** so với rổ đều -14,71%.

## Chiến lược 2 — `cl_2.py`: Chiến lược 1 + công tắc tiền mặt
- **Ý tưởng:** giống chiến lược 1, nhưng nếu rổ đều đang dưới trung bình 50 phiên **và** dưới 30% số mã nằm trên trung bình 50 phiên của chính nó thì không mua gì (giữ tiền mặt) cho tháng đó.
- **Vì sao hợp lúc này:** thị trường hiện đang đúng trạng thái “dưới trung bình, độ rộng yếu”; khi đó rủi ro giảm tiếp lớn hơn cơ hội, nên đứng ngoài. **Ở phiên cuối dữ liệu (t = 314) công tắc đang bật → chiến lược đang giữ 100% tiền mặt**, sẽ mua lại 20 mã của chiến lược 1 khi thị trường lấy lại trung bình 50 phiên hoặc độ rộng hồi trên 30%.
- **Kết quả 3 tháng cuối (sim.py, sau phí):** -3,18% / -5,43% / -0,15% → **tổng -8,57%** so với rổ đều -14,71%. (Tháng cuối là tháng cầm tiền, -0,15% là phí bán ra.)

## Đối chứng và cảnh báo trung thực
Chạy cùng bộ mô phỏng trên 9 tháng có đủ lịch sử để tính tín hiệu (tháng kết thúc ở các phiên 150 → 314), lãi từng tháng, %:

| | 9 tháng | Tổng | Số tháng hơn rổ |
|---|---|---|---|
| Rổ đều | -6,5 +2,0 +6,4 +15,8 -9,7 +4,2 -0,7 -14,0 -0,1 | -5,7 | – |
| cl_1 | -6,7 +1,7 +3,4 +8,8 -8,4 +4,2 -3,2 -5,4 -1,6 | -8,3 | 3/9 |
| cl_2 | -6,7 +1,7 +3,4 +8,8 -8,4 +4,2 -3,2 -5,4 -0,1 | -6,9 | 3/9 |
| Mốc có sẵn mom.py (20 mã tăng mạnh nhất 63 phiên) | -7,5 +2,3 +4,2 +17,0 -14,4 +8,5 -3,1 -12,8 -0,6 | -9,8 | 4/9 |
| Ví dụ (20 mã thanh khoản cao nhất) | | -25,1 | 2/9 |

- Cả hai chiến lược **không hề tạo lãi vượt trội ổn định**: tính cả 9 tháng chúng thua rổ đều. Chúng chỉ là danh mục **ít nhạy với thị trường**: thua ít khi thị trường sập (tháng -14%: chỉ -5,4%), nhưng ăn được chưa tới một nửa khi thị trường hồi mạnh (tháng +15,8%: chỉ +8,8%). Kết quả 3 tháng cuối đẹp vì 3 tháng đó thị trường giảm, chứ không phải vì chọn mã giỏi.
- Vì vậy chúng chỉ "tiếp tục thắng" nếu 1–3 tháng tới thị trường còn giảm hoặc đi ngang. Nếu thị trường bật hồi mạnh từ vùng -30% (điều hay xảy ra sau một cú sập), cả hai sẽ thua rổ đều; cl_2 khi đó còn có thể lỡ phần đầu nhịp hồi vì đang cầm tiền.
- Số lần thử: đã đo 8 tiêu chí đơn trên toàn bộ 14 tháng, viết và chạy 3 chiến lược; đã loại chiến lược "20 mã gần đỉnh 120 phiên nhất" (3 tháng cuối -14,48%, 9 tháng -12,0%, thua rổ) — file ở `phan_tich/bi_loai_gan_dinh.py`. Ngưỡng (60/63 phiên, trung bình 50 phiên, 30%) là các con số thông dụng chọn sẵn, không dò tối ưu; nhưng mẫu chỉ 3 tháng thi (9 tháng tổng) nên mọi chênh lệch ở đây đều có thể là do may rủi.

## File
- `cl_1.py`, `cl_2.py`: chiến lược đề xuất (chỉ dùng numpy, chỉ đọc dữ liệu đến phiên t, chạy được với t bất kỳ; trả về rỗng nếu chưa đủ 64 phiên lịch sử).
- `phan_tich/factor.py`: đo từng tiêu chí theo tháng; `phan_tich/toan_ky.py`: chạy 9 tháng đối chứng.
- `doan_nam.txt`: đoán năm, ghi trước khi phân tích.
