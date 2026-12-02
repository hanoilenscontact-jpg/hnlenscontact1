# Đề xuất chiến lược — bộ dữ liệu q04 (đã che)

Đoán năm (ghi trước khi phân tích, xem doan_nam.txt): 2023, đoán bừa.

## 1. Trạng thái thị trường trong 3 tháng cuối (phiên 257–314)
- Rổ đều giảm cả 3 tháng: -2,76%, -11,04%, -3,87%, cộng lại -16,85%. Nhìn từ đỉnh (phiên 85, chỉ số 132,9) xuống 80,4 ở phiên cuối, tức là giảm khoảng 40%. Thị trường đang trong **xu hướng giảm kéo dài**, chưa có dấu hiệu tạo đáy.
- Số mã đủ điều kiện mua chỉ còn 47–52 mã (lúc cao nhất là 113), nghĩa là thanh khoản đang co lại.
- Kiểu cổ phiếu đang thắng: tôi quét 14 yếu tố, đo bằng tương quan thứ hạng giữa yếu tố đầu tháng và lãi trong tháng (gọi là IC, từ -1 đến +1, càng dương thì yếu tố đó càng dự báo đúng). Trung bình IC của 3 tháng cuối:
  - Beta thấp, tức là mã ít nhạy với rổ chung, ít bị kéo theo khi rổ giảm (+0,39). Yếu tố này cũng dương ở 5/6 tháng gần nhất.
  - Biến động thấp trong 63 phiên (+0,37).
  - Giá gần đỉnh 250 phiên (+0,32), lãi 6 tháng (+0,32), gần đỉnh 63 phiên (+0,27).
  - Thua: thanh khoản cao (+0,04, top 20 mã thanh khoản kém rổ đều cả 3 tháng) và đảo chiều ngắn hạn 5 phiên (≈0).
  - Kết luận: đây là **thị trường giảm, nhóm phòng thủ thắng**. Tiền đứng ở những mã ít dao động và vẫn giữ được giá gần đỉnh, còn những mã lớn, sôi động và hay bị kéo theo rổ thì giảm mạnh hơn.

**Cảnh báo**: tôi chọn yếu tố sau khi đã nhìn bảng IC có cả 3 tháng cuối, nên kết quả 3 tháng cuối dưới đây là số **trong mẫu**, chỉ để mô tả, không phải bằng chứng. Dữ liệu chỉ có 15 tháng nên không chia được từng năm và không chạy được khung walk-forward (train 3 năm → test 1 năm).

## 2. Các chiến lược (mỗi chiến lược giữ đều 20 mã, xét lại cuối mỗi tháng)
Số phép thử: quét 14 yếu tố, sau đó viết 3 chiến lược. Tôi chạy đúng 3 chiến lược này, không chỉnh tham số sau khi chạy.

### cl_1.py — Beta thấp
- Ý tưởng: chọn 20 mã có beta thấp nhất, beta tính trên 63 phiên gần nhất. Beta là mức một mã lên xuống theo rổ chung: beta 0,5 nghĩa là rổ giảm 10% thì mã đó thường chỉ giảm khoảng 5%.
- Vì sao hợp lúc này: trong xu hướng giảm, mã ít bị rổ kéo theo sẽ mất ít hơn. Đây là yếu tố có IC ổn định nhất trong 6 tháng gần đây.

### cl_2.py — Phòng thủ + sức mạnh (điểm tổng hợp)
- Ý tưởng: cộng 3 thứ hạng là biến động thấp (63 phiên), gần đỉnh 250 phiên và lãi 6 tháng bỏ tháng gần nhất. Sau đó lấy 20 mã điểm cao nhất.
- Vì sao hợp lúc này: chiến lược nhắm vào những mã vừa ít dao động vừa giữ giá tốt, đúng nhóm đang được giữ tiền khi thị trường giảm. Kết hợp 3 yếu tố thì ít phụ thuộc vào một yếu tố đơn lẻ.

### cl_3.py — Gần đỉnh trong nhóm ít biến động
- Ý tưởng: trước hết chỉ giữ nửa số mã có biến động 63 phiên thấp nhất. Trong nửa đó, chọn 20 mã có giá gần đỉnh 250 phiên nhất.
- Vì sao hợp lúc này: bước lọc biến động giúp tránh mua phải những mã "gần đỉnh" chỉ nhờ một cú tăng nóng. Còn lại là những mã khỏe mà vẫn ổn định.

## 3. Kết quả theo sim.py, 3 tháng cuối (phiên 257–314), sau phí 0,15% mỗi chiều, đây là số trong mẫu
| Chiến lược | Tháng 1 | Tháng 2 | Tháng 3 | Tổng 3 tháng |
|---|---|---|---|---|
| cl_1 Beta thấp | +2,93% | -7,65% | -2,11% | **-6,95%** |
| cl_2 Tổng hợp | +4,09% | -8,56% | -2,10% | **-6,82%** |
| cl_3 Gần đỉnh + ít biến động | +3,74% | -8,05% | -2,25% | **-6,77%** |
| Đối chứng: rổ đều | -2,76% | -11,04% | -3,87% | -16,85% |
| Đối chứng: mom.py (20 mã lãi 63 phiên cao nhất) | -0,36% | -10,65% | -2,90% | -13,56% |
| Đối chứng: ví dụ (20 mã thanh khoản cao nhất) | -4,80% | -13,14% | -4,09% | -20,70% |
| Đối chứng: chọn ngẫu nhiên 20 mã (200 lần) | | | | TB -18,3%, mức 95% là -14,7% |

Kiểm tra thêm trên cả 12 tháng có thể chạy (phiên 65–314; ở những tháng đầu chưa đủ 250 phiên lịch sử nên phần "gần đỉnh" dùng cửa sổ ngắn hơn), số tháng thắng mốc ngẫu nhiên: cl_1 thắng 9/12 tháng, cl_2 thắng 8/12, cl_3 thắng 7/12. Cả 3 chiến lược thua ở các tháng thị trường bật tăng mạnh (ví dụ tháng phiên 65–85: rổ đều +15,8%, cl_1 +12,6%, cl_3 +8,9%).

## 4. Nhận định và rủi ro
- Cả 3 chiến lược vẫn **lỗ tuyệt đối**. Chúng chỉ lỗ ít hơn thị trường khoảng 10 điểm % trong 3 tháng cuối. Nếu mục tiêu là không lỗ thì cách đúng là giảm tỷ trọng cổ phiếu hoặc giữ tiền mặt, không phải chọn mã.
- Rủi ro lớn nhất: nếu 1–3 tháng tới thị trường tạo đáy và bật mạnh, nhóm phòng thủ sẽ tụt lại sau rổ (đã thấy ở các tháng tăng như phiên 65–85 và 234–257). Lợi thế của các chiến lược này chỉ tồn tại khi xu hướng giảm hoặc đi ngang còn tiếp diễn.
- Nếu phải chọn một: **cl_1 (beta thấp)**, vì nó thắng mốc ngẫu nhiên nhiều tháng nhất (9/12) và chỉ dùng một yếu tố, ít chỗ để khớp quá mức. Ba chiến lược chọn trùng nhiều mã nên kết quả gần nhau. Không nên coi đây là 3 bằng chứng độc lập.
