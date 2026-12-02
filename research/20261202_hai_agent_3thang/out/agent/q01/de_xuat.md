# Đề xuất chiến lược — dữ liệu che q01

Đoán năm (ghi trước khi phân tích, xem doan_nam.txt): 2024, đoán bừa.

## 1. Trạng thái thị trường (3 tháng cuối dữ liệu, có dùng 15 tháng để tính tín hiệu)
- Rổ đều 3 tháng cuối: +15,8% → −9,7% → +4,2% (tổng +9,0%). Cả 9 tháng gần nhất chỉ số đi ngang trong vùng 104–136: **đi ngang, biến động mạnh, đảo chiều nhanh**.
- Cuối dữ liệu: chỉ số chỉ cao hơn đường trung bình 50 phiên 0,5%; 45% số mã trên đường trung bình 50 phiên (độ rộng trung tính); biến động năm hóa 20%; **độ phân tán giữa các mã rất cao** (độ lệch chuẩn lãi tháng giữa các mã 21%, gấp đôi các tháng yên) → chọn mã quan trọng hơn đoán hướng chung.
- Kiểu mã thắng 3 tháng cuối (tương quan hạng tín hiệu với lãi tháng sau, theo từng tháng):
  - Mã **thanh khoản tương đối thấp** (mã nhỏ trong rổ đủ điều kiện) thắng cả 3 tháng (−0,36 / −0,02 / −0,24) — tín hiệu ổn định nhất.
  - **Đà trung hạn** (lãi 6 tháng, bỏ tháng gần nhất) dương hoặc bằng 0 cả 3 tháng (+0,34 / 0,00 / +0,13).
  - Mã biến động cao thắng ở tháng tăng, thua ở tháng giảm — đó chỉ là ăn theo thị trường (beta), không phải lợi thế chọn mã.
  - Đà ngắn 1–3 tháng đổi dấu liên tục → không dùng.
- Cảnh báo: qua cả 12 tháng đo được, **không tín hiệu nào giữ dấu ổn định**; mọi bằng chứng đều mỏng.

## 2. Ba chiến lược (luật và tham số chốt trước khi chạy sim, không chỉnh sau; tổng 3 biến thể; xem phan_tich/LUAT_CHOT_TRUOC.md)

| | Ý tưởng | Vì sao hợp trạng thái hiện tại |
|---|---|---|
| **cl_1** | 20 mã có lãi 126 phiên mạnh nhất, bỏ 21 phiên gần nhất (tránh nhiễu đảo chiều ngắn hạn). | Phân tán cao → mã dẫn dắt tách khỏi rổ; đà trung hạn là tín hiệu dương nhất 3 tháng cuối. |
| **cl_2** | Cộng hạng đà trung hạn (như cl_1) với hạng thanh khoản tương đối thấp; lấy 20 mã điểm cao nhất. | Tiền đang xoay vào mã nhỏ trong rổ đủ điều kiện, cộng với đà trung hạn. |
| **cl_3** | Trong nửa trên theo đà trung hạn, mua 20 mã giảm mạnh nhất 5 phiên ("mua nhịp chỉnh trong xu hướng"). | Thị trường đi ngang, đảo chiều nhanh → mua khi mã khỏe bị chỉnh ngắn có lợi thế; ít ăn theo thị trường hơn. |

## 3. Kết quả sim.py — 3 tháng cuối dữ liệu (sau phí 0,15% mỗi chiều)

| Chiến lược | Tháng 1 | Tháng 2 | Tháng 3 | Tổng 3 tháng |
|---|---|---|---|---|
| cl_1 | +19,23% | −10,85% | +6,55% | **+13,25%** |
| cl_2 | +17,46% | −11,19% | +8,50% | **+13,19%** |
| cl_3 | +18,69% | −8,69% | +3,81% | **+12,51%** |
| Rổ đều (mốc) | +15,84% | −9,72% | +4,20% | +8,97% |
| Ngẫu nhiên 20 mã (trung vị 1000 lần) | +13,13% | −9,67% | +3,69% | +6,27% |
| mom.py (đà 63 phiên) | +17,16% | −14,36% | +8,47% | +8,83% |
| vi_du (thanh khoản cao) | +7,04% | −11,92% | −1,33% | −6,97% |

- Cả 3 thắng rổ đều ~4 điểm %, nhưng 8–11% danh mục ngẫu nhiên cũng đạt mức đó → **chưa có ý nghĩa thống kê**, nhất là khi đã thử 3 biến thể.
- cl_1, cl_2 thắng chủ yếu ở tháng tăng và **lỗ hơn rổ ở tháng giảm** → phần lớn lợi thế có thể chỉ là ăn theo thị trường mạnh hơn. cl_3 là bản duy nhất lỗ ít hơn rổ ở tháng giảm.

Kiểm tra thêm 6 tháng trước đó (không thuộc 3 tháng sim, cùng luật): tổng cl_1 −12,24%, cl_2 −10,47%, cl_3 **−8,13%**, rổ đều −10,45%. Chỉ cl_3 thắng rổ ở cả hai đoạn.

## 4. Nhận định và giới hạn
- Ưu tiên nếu phải chọn một: **cl_3** (ổn định nhất qua hai đoạn, ít phụ thuộc hướng thị trường). cl_1/cl_2 chỉ hợp nếu tin thị trường sắp tăng.
- Đây **không phải walk-forward** theo luật của anh (train 3 năm → test 1 năm): dữ liệu chỉ 15 tháng. Ý tưởng chọn sau khi xem tương quan tín hiệu trên cả 15 tháng (gồm 3 tháng cuối), nên con số 3 tháng cuối **một phần là trong mẫu**, chỉ để mô tả. Rổ đủ điều kiện dao động 35–124 mã nên mỗi tháng ít điểm dữ liệu.
- Kỳ vọng thực tế cho 1–3 tháng tới: hơn rổ đều ở mức nhỏ hoặc không hơn; không nên kỳ vọng lặp lại +4 điểm %.
