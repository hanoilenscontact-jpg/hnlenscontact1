# Đề xuất chiến lược — q08

## Trạng thái thị trường (đo trên dữ liệu đã che, 15 tháng)
- Rổ đều (index) giảm từ ~100 xuống 47,8 sau 12 tháng (khoảng −52%), có 2 tháng giảm hơn 17%. Sau đó 3 tháng cuối hồi rất mạnh: +10,6%, +21,6%, +9,3% (cộng dồn +46,9%). Biến động ngày giữa các mã tăng dần lên 2,9% ở tháng cuối, cao nhất cả giai đoạn.
- Kiểu cổ phiếu thắng trong 3 tháng cuối (chênh lệch nhóm 20% cao nhất trừ nhóm 20% thấp nhất theo từng yếu tố):
  - Mã giảm mạnh trước đó thắng (đảo chiều): yếu tố "đà 1 tháng" −3,5 / −23,6 / −15,4 điểm %, "đà 3 tháng" +1,6 / −21,0 / −13,5.
  - Mã dao động mạnh, biên độ ngày rộng thắng ở tháng thứ 2 (+19,5 và +25,9).
  - Mã thanh khoản tương đối thấp thắng ở tháng cuối (−17,4).
  - Ngược hẳn với giai đoạn giảm trước đó, khi mã có đà tốt và ít dao động thắng.
- Kết luận: thị trường đang ở pha hồi phục sau một thị trường gấu. Nhóm thắng là cổ phiếu "bị đánh sập", nhạy với thị trường, dao động mạnh.
- Lưu ý: số mã đủ điều kiện ít (25–97 mã), nên mỗi con số trên rất nhiễu.

## Chiến lược (đều 20 mã, chia đều, xét lại cuối mỗi tháng)
Kết quả bên dưới chạy bằng `sim.py` trên 3 tháng cuối, sau phí. **Đây là số TRONG MẪU**: ý tưởng được chọn sau khi đã nhìn chính 3 tháng này, nên không chứng minh được gì về 1–3 tháng tới. Đã thử 3 biến thể, chốt luôn, không chỉnh thêm.

### cl_1.py — Đảo chiều 3 tháng
- Ý tưởng: mua 20 mã đủ điều kiện có mức giảm 3 tháng (63 phiên) lớn nhất.
- Vì sao hợp: sau một nhịp giảm sâu, mã bị bán quá tay thường hồi mạnh nhất. Đây là yếu tố thắng rõ nhất trong 2 tháng cuối.
- Kết quả: +11,01% / +22,38% / +7,68%, cộng dồn **+46,29%**, rổ đều **+46,93%**. Hòa rổ, thua 0,6 điểm.

### cl_2.py — Beta cao 60 phiên
- Ý tưởng: mua 20 mã có beta (mức nhạy theo rổ: rổ tăng 1% thì mã tăng bao nhiêu %) cao nhất trong 60 phiên.
- Vì sao hợp: khi thị trường còn tiếp tục hồi, mã nhạy nhất tăng nhiều nhất.
- Kết quả: +8,85% / +22,40% / +1,19%, cộng dồn **+34,82%**, rổ đều **+46,93%**. Thua rổ 12 điểm.

### cl_3.py — Kết hợp: giảm mạnh + biên độ rộng + thanh khoản thấp
- Ý tưởng: xếp hạng 3 yếu tố (giảm 3 tháng, biên độ cao–thấp trung bình 20 phiên, thanh khoản tương đối 20 phiên thấp), cộng hạng lại rồi lấy 20 mã điểm cao nhất.
- Vì sao hợp: nhóm "cổ phiếu yếu bị đánh sập" thường dẫn đầu nhịp hồi sau thị trường gấu. Cả 3 yếu tố đều thắng ít nhất một trong 3 tháng cuối.
- Kết quả: +8,43% / +21,69% / +9,10%, cộng dồn **+43,95%**, rổ đều **+46,93%**. Thua rổ 3 điểm.

## Đánh giá thẳng
- Không chiến lược nào thắng rổ đều trong 3 tháng cuối, kể cả khi đo trong mẫu. Ví dụ mẫu (thanh khoản cao) đạt +38,74%, cũng thua rổ.
- Rổ chỉ có 25–97 mã mà chọn 20, nên danh mục gần như trùng rổ. Lợi thế của mọi bộ lọc vì thế bị pha loãng.
- Nếu buộc chọn một, ứng viên là **cl_1** (gần rổ nhất, chỉ dùng 1 tham số). Tuy vậy, chưa có bằng chứng nó sẽ thắng rổ trong 1–3 tháng tới. Hiện tượng đảo chiều sau thị trường gấu thường kéo dài vài tháng, nhưng cũng hay tắt đột ngột khi nhịp hồi kết thúc.
- Muốn biết thật thì phải kiểm tra ngoài mẫu (walk-forward: chốt luật trên dữ liệu cũ, kiểm tra trên giai đoạn sau) qua nhiều nhịp hồi sau thị trường gấu.
