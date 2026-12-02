# Đề xuất chiến lược — thư mục q30

Phạm vi dữ liệu: 315 phiên (~15 tháng, đã che ngày). "3 tháng cuối" = giữ từ phiên 250 → 314 (xét danh mục ở phiên 250, 271, 294). Phí 0,15% mỗi chiều đã trừ (theo sim.py).
Số biến thể đã thử: 3 (cl_1, cl_2, cl_3), luật và tham số chốt một lần, KHÔNG chỉnh lại sau khi xem kết quả.

## Trạng thái thị trường (3 tháng cuối)
- Bối cảnh 15 tháng: rổ đều giảm ~18% (98 → 81, phiên 0–129), hồi mạnh ~+30% (81 → 105, phiên 129–250), rồi **đi ngang / hơi điều chỉnh** ở 3 tháng cuối (rổ đều −1,09%, −1,32%, +0,78%; cộng 3 tháng −1,64%).
- Kiểu cổ phiếu thắng trong 3 tháng cuối (chênh lãi tháng sau giữa nhóm 20% cao nhất và 20% thấp nhất theo từng đặc điểm, mã đủ điều kiện):
  - Đà tăng 3 tháng: +5,1 / +0,4 / +2,2 điểm % (thắng cả 3 tháng; thắng 9/12 tháng trên toàn dữ liệu phiên 64–314).
  - Giá gần đỉnh 1 năm: −2,2 / +3,5 / +4,7 (thắng 9/12 tháng toàn dữ liệu).
  - Biến động thấp (giá ít dao động): −0,6 / +3,0 / +5,3 (thắng 8/12 tháng, mạnh nhất ở tháng thị trường yếu).
  - Thanh khoản cao: thua 2/3 tháng → mã thanh khoản lớn không còn dẫn dắt.
- Đọc: sau một đợt hồi lớn, thị trường tích lũy; tiền ở lại các mã vẫn giữ xu hướng tăng đều, gần đỉnh, ít giật — không phải mã tăng nóng/biến động mạnh.

## Chiến lược 1 — cl_1.py: Gần đỉnh 1 năm
- Ý tưởng: chọn 20 mã có giá hiện tại sát đỉnh cao nhất 250 phiên nhất. Mã gần đỉnh thường tiếp tục đi lên vì người mua ngại "mua đỉnh" nên giá phản ánh tin tốt chậm.
- Vì sao hợp: đặc điểm này thắng 2/3 tháng gần nhất và 9/12 tháng toàn kỳ; trong pha đi ngang, mã giữ được gần đỉnh là mã khỏe nhất.
- Kết quả sim.py (3 tháng cuối, sau phí): −2,80% / +2,55% / +1,67% → **cộng +1,35%** (rổ đều −1,64%). Thắng rổ 2/3 tháng.

## Chiến lược 2 — cl_2.py: Đà tăng 3 tháng chia cho độ biến động
- Ý tưởng: xếp hạng theo lãi 63 phiên chia cho độ lệch chuẩn lãi ngày 60 phiên (tức "tăng nhiều mà ít giật"), lấy 20 mã cao nhất.
- Vì sao (giả thuyết lúc chốt): đà tăng 3 tháng thắng cả 3 tháng gần nhất.
- Kết quả sim.py (3 tháng cuối, sau phí): −5,27% / −4,62% / +3,03% → **cộng −6,91%** (rổ đều −1,64%). **Thua rổ**, không khuyến nghị. Lý do khả dĩ: nhóm 20 mã đầu bảng là các mã vừa tăng dốc nhất, dễ bị chốt lời trong pha đi ngang — chênh lệch nhóm 20% không chuyển thành lãi ở 20 mã cực đầu.

## Chiến lược 3 — cl_3.py: Điểm tổng hợp (gần đỉnh + đà 6 tháng bỏ tháng gần nhất + biến động thấp)  ← ỨNG VIÊN CHÍNH
- Ý tưởng: lấy trung bình thứ hạng của 3 đặc điểm: (a) gần đỉnh 250 phiên, (b) lãi từ 6 tháng trước đến 1 tháng trước (bỏ tháng gần nhất để tránh mã vừa tăng nóng), (c) biến động 60 phiên thấp. Chọn 20 mã điểm cao nhất.
- Vì sao hợp: cả 3 đặc điểm đều thắng đa số tháng; kết hợp lại giảm phụ thuộc vào một yếu tố, và phần "biến động thấp" che chắn nếu pha đi ngang chuyển thành giảm.
- Kết quả sim.py (3 tháng cuối, sau phí): +1,41% / −0,09% / +3,37% → **cộng +4,73%** (rổ đều −1,64%). Thắng rổ cả 3 tháng.

## Đối chứng và cảnh báo
- Mốc đối chứng: rổ đều −1,64%; ví dụ "20 mã thanh khoản cao nhất" (vi_du_chien_luoc.py) −2,36% (cùng 3 tháng cuối).
- Mô tả thêm, TRONG MẪU (việc chọn đặc điểm đã nhìn cả 15 tháng nên không phải kiểm tra độc lập), 12 tháng phiên 64–314, số tháng thắng rổ đều: cl_1 7 thắng/4 thua/1 hòa; cl_2 8/4; cl_3 10/2.
- Chỉ 3 tháng kiểm tra, 3 biến thể: chênh lệch chưa có ý nghĩa thống kê. Chưa đủ để kết luận theo khung walk-forward (train 3 năm → test 1 năm).
- Các file mom.py, xu_huong.txt, HUONG_DAN_2.md có sẵn trong thư mục nhưng không nằm trong hướng dẫn, nên KHÔNG đọc/dùng. Code phân tích phụ: phan_tich/factors.py.
- Dự đoán năm (ghi trước khi phân tích, doan_nam.txt): 2022.
