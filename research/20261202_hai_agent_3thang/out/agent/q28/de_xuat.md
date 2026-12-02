# Đề xuất chiến lược (dữ liệu đã che, 15 tháng)

## Trạng thái thị trường
- Rổ đều theo tháng: tăng đều 6 tháng đầu, đi ngang 4 tháng, rồi giảm mạnh 3 tháng liền (-7,7%, -3,8%, -5,4%). **3 tháng cuối là pha hồi phục**: +1,8%, +8,3%, +2,9% (cộng +13,45%). Biến động của rổ thấp dần (khoảng 9% → 6,7%/năm quy đổi), tức đà hồi đang êm.
- Kiểu mã thắng trong 3 tháng cuối (so 1/5 mã có chỉ số cao nhất với 1/5 thấp nhất): **mã thanh khoản lớn** thắng (+3,1 điểm %/tháng); **mã gần đỉnh 1 năm** và **mã biến động thấp** thắng nhẹ, không đều (+2,4 và +2,0); **đà giá 3–6 tháng và 12 tháng thua** (mã giảm sâu trong pha bán tháo hồi mạnh hơn). Đà rất ngắn (5 phiên) có tính tiếp diễn ở 12/14 tháng của cả dữ liệu.
- Lưu ý trung thực: chỉ có 3 tháng để chấm, ba chiến lược dưới đây được chốt luật và tham số trước khi chạy sim.py, không chỉnh lại sau. Ba tháng là quá ít để kết luận chắc chắn.

## Chiến lược 1 — cl_1.py: Thanh khoản dẫn dắt
- Ý tưởng: trong 60 mã có thanh khoản trung bình 20 phiên cao nhất, mua 20 mã tăng mạnh nhất 1 tháng qua.
- Vì sao hợp: pha hồi phục đang được dẫn bởi mã lớn, thanh khoản cao; dòng tiền quay lại thường vào nhóm này trước.
- Kết quả sim.py (3 tháng cuối, sau phí): +1,43% / +7,50% / +3,52% → **+12,87%**, rổ đều +13,45% (thua 0,6 điểm).

## Chiến lược 2 — cl_2.py: Đà ngắn hạn 5 phiên
- Ý tưởng: mua 20 mã tăng mạnh nhất 5 phiên gần nhất, bỏ mã tăng >25% trong 5 phiên (tránh mã đầu cơ).
- Vì sao hợp: trong pha hồi, mã vừa bứt lên thường chạy tiếp; tính tiếp diễn 5 phiên đúng ở phần lớn các tháng.
- Kết quả sim.py: +5,22% / +13,78% / -1,27% → **+18,20%**, rổ đều +13,45% (thắng 4,8 điểm). Cảnh báo: lợi thế gần như đến từ một tháng; chạy trên 12 tháng có đủ dữ liệu (mô tả, trong mẫu) chỉ thắng rổ 6/12 tháng (+2,9% so với rổ +3,1%) → không ổn định.

## Chiến lược 3 — cl_3.py: Xu hướng êm
- Ý tưởng: trong nửa số mã có biến động 60 phiên thấp hơn trung vị, mua 20 mã gần đỉnh 250 phiên nhất.
- Vì sao hợp: thị trường đang hồi êm, biến động giảm; mã ít dao động mà vẫn sát đỉnh là mã khỏe, ít rủi ro nếu đà hồi gãy.
- Kết quả sim.py: +2,24% / +4,79% / +2,67% → **+10,00%**, rổ đều +13,45% (thua 3,5 điểm, do pha hồi mạnh ưu tiên mã giảm sâu). Mô tả trong mẫu trên 12 tháng: thắng rổ 9/12 tháng (+21,3% so với rổ +3,1%), ổn định nhất trong ba.

## Nếu chỉ chọn một
Chọn cl_3 làm phương án chính vì ổn định nhất trên toàn dữ liệu và ít rủi ro nếu pha hồi kết thúc. cl_2 chỉ là phương án đánh theo đà hồi: nó thắng 3 tháng cuối nhưng thiếu bằng chứng ổn định. Mọi con số trên 12 tháng là trong mẫu, chỉ để mô tả.
