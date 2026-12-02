# Đề xuất chiến lược — q00

Đoán năm (ghi trước khi xem dữ liệu, xem doan_nam.txt): 2021, đoán bừa.

## 1. Trạng thái thị trường (dữ liệu 315 phiên, khoảng 15 tháng, rổ đều)
- Rổ đều tăng mạnh từ 94,7 lên 136 (phiên 125→212), rồi sập 18% trong một tháng (212→233), sau đó đi ngang biên độ rộng: 111,5 → 104,2 → 106,3 → 113,1 ở ba mốc cuối tháng (giảm 25–30% so với đỉnh).
- Độ rộng (tỷ lệ mã đủ điều kiện nằm trên đường trung bình 50 phiên): 4% sau cú sập → 30% → 49% → 58% ở cuối dữ liệu. Thị trường đang hồi, nhưng chỉ số chỉ vừa vượt trung bình 50 phiên (+2%) và vài phiên cuối đã rơi từ 120,6 về 114,3.
- Kiểu mã thắng trong 3 tháng cuối **đổi chiều theo từng tháng**, không có nhóm nào thắng ổn định (hệ số tương quan thứ hạng giữa tín hiệu và lãi tháng sau, +1 = xếp đúng hoàn toàn):
  - Tháng −3 (rổ −6,5%): mã ít biến động thắng (biến động 60 phiên −0,40), đà tăng thua.
  - Tháng −2 (rổ +2,0%): hơi đảo chiều, mọi tín hiệu đều yếu (−0,05 đến −0,17).
  - Tháng −1 (rổ +6,4%): mã biến động mạnh (+0,53) và đà 6 tháng (+0,35) thắng.
- Tóm lại: thị trường giằng co sau cú sập, đang ở pha hồi phục, nhóm dẫn dắt là mã có đà trung hạn tốt. Bằng chứng mỏng: chỉ có 9 tháng đo được và mỗi tháng chỉ 35–124 mã đủ điều kiện.

## 2. Cách thử (để biết con số có đáng tin hay không)
Tôi chốt trước 5 ý tưởng rồi chạy hết, không chỉnh tham số sau khi xem kết quả. Đo trên 9 tháng có dữ liệu (phiên 125→314), mỗi tháng mua lại 20 mã chia đều, sau phí 0,15% mỗi chiều. Các ý tưởng cần 126 phiên lịch sử thì để tiền mặt ở tháng đầu.

| Biến thể | Tổng 9 tháng | Số tháng thắng rổ | Tổng 3 tháng cuối |
|---|---|---|---|
| Rổ đều (mốc so sánh) | +19,3% | – | +1,4% |
| Đà 126 phiên / biến động, có lọc xu hướng (→ cl_1) | +16,6% | 5/9 | +2,1% |
| Đà 126 phiên bỏ 21 phiên gần nhất (→ cl_2) | +18,3% | 4/9 | +1,5% |
| Đổi theo trạng thái (biến động cao khi rổ trên MA50, thấp khi dưới) | +8,1% | 4/9 | −0,2% |
| Dòng tiền (thanh khoản tăng) + đà 63 phiên | +13,2% | 3/9 | −1,5% |
| Biến động thấp | +4,3% | 4/9 | −0,2% |
| mom.py có sẵn trong thư mục (đà 63 phiên, không phải của tôi) | +24,6% | 5/9 | −1,3% |

Số lần thử: 5 biến thể của tôi (cộng 1 file mom.py có sẵn). Toàn bộ số trên là **trong mẫu**: tôi đã nhìn 3 tháng cuối khi chọn, nên chúng chỉ để mô tả, không chứng minh được gì. **Không biến thể nào thắng rổ đều một cách rõ ràng** trong 9 tháng này.

## 3. Chiến lược đề xuất

### cl_1.py — Đà trung hạn đã điều chỉnh theo rủi ro, có lọc xu hướng
- Ý tưởng: xếp hạng mã theo lãi 126 phiên (khoảng 6 tháng) chia cho độ biến động ngày trong 60 phiên. Chỉ lấy mã nằm trên trung bình 50 phiên và có đường trung bình này đang dốc lên. Mua 20 mã điểm cao nhất, cân lại mỗi cuối tháng.
- Vì sao hợp lúc này: thị trường đang hồi và độ rộng đang tăng, nên mã có đà 6 tháng tốt đang dẫn (tháng cuối: +0,35). Chia cho độ biến động và lọc xu hướng giúp tránh những mã vừa bật mạnh trong cú hồi nhưng dễ đổ nếu thị trường quay lại giằng co. Đây là phương án ít phụ thuộc vào việc tháng tới tăng hay giảm nhất trong các phương án đã thử.
- 3 tháng cuối theo sim.py (trong mẫu): −6,39% / +2,93% / +5,97% → **tổng +2,10%**, rổ đều +1,44% (−6,48% / +1,98% / +6,36%).

### cl_2.py — Đà trung hạn bỏ tháng gần nhất
- Ý tưởng: xếp hạng theo lãi từ 126 phiên trước đến 21 phiên trước, bỏ tháng gần nhất vì ở thị trường này tháng gần nhất hay đảo chiều. Mua 20 mã mạnh nhất, cân lại mỗi cuối tháng.
- Vì sao hợp lúc này: đây là tín hiệu thắng rõ nhất trong tháng chỉ số tăng 6,4% (+0,27), và việc bỏ tháng gần nhất né được hiện tượng đảo chiều ngắn hạn thấy ở tháng −2 và −3. Đây là phiên bản đơn giản, không lọc, để đối chứng với cl_1.
- 3 tháng cuối theo sim.py (trong mẫu): −6,55% / +2,28% / +6,22% → **tổng +1,53%**, rổ đều +1,44%.

## 4. Cảnh báo
- Chênh lệch so với rổ đều trong 3 tháng chỉ +0,7 điểm % (cl_1) và +0,1 điểm % (cl_2). Mức này nằm trong vùng ngẫu nhiên, không đủ để kết luận chiến lược sẽ tiếp tục thắng.
- Hai chiến lược vẫn giữ toàn bộ vốn trong cổ phiếu và chịu rủi ro chung của thị trường. Ở tháng sập (−18%), cả hai đều lỗ tương đương hoặc hơn rổ đều (−19,9% và −18,7%).
- Cả hai cần 126 phiên lịch sử; nếu chưa đủ thì trả về danh sách rỗng (giữ tiền mặt).
