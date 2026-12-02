# Đề xuất chiến lược — q17

Đoán năm (ghi trước khi phân tích, xem doan_nam.txt): 2023, đoán bừa.

## Trạng thái thị trường (phân tích trên 15 tháng dữ liệu)
- Rổ đều tăng mạnh 5 tháng liền (khoảng tháng 8–12 của dữ liệu: +11%, +1%, +8%, +14%, +12,5%) rồi đạt đỉnh và gãy: 3 tháng cuối là −13,9%, −5,7%, +4,6% (tổng −15,05%).
- Phiên cuối: rổ thấp hơn đỉnh 18,8%, vẫn dưới đường trung bình 100 phiên (136,6 so với 139,1). Có dấu hiệu hồi: 79% mã đủ điều kiện đã vượt trung bình 50 phiên, và biến động 20 phiên (22%/năm) thấp hơn mức 250 phiên (28%/năm). Gọi gọn: **sau bong bóng, đang điều chỉnh và bắt đầu hồi**.
- Kiểu mã thắng trong 3 tháng cuối: **mã biến động thấp** (nhóm 1/5 biến động thấp nhất hơn trung bình rổ +5,7 và +6,1 điểm % trong 2 tháng giảm, nhưng thua −2,4 điểm % ở tháng hồi). Mã có đà tăng mạnh (momentum) thua rõ ở tháng sập (−8,6 điểm %). Không có yếu tố nào thắng đều qua cả 12 tháng: biến động thấp thắng khi thị trường giảm và thua đậm khi thị trường tăng mạnh.

## Kết quả (sau phí 0,15% mỗi chiều; 20 mã chia đều, đổi danh mục cuối tháng)

| Chiến lược | 3 tháng cuối theo sim.py (từng tháng) | Tổng 3 tháng cuối | 12 tháng (tháng 4–15 của dữ liệu): tổng / số tháng thắng rổ |
|---|---|---|---|
| Rổ đều (mốc) | −13,88% / −5,69% / +4,58% | −15,05% | +35,6% |
| Chọn ngẫu nhiên 20 mã (TB 200 lần) | — | −15,4% (5%–95%: −19,7% đến −10,7%) | +31,3% |
| cl_1 Biến động thấp | −8,79% / +0,90% / +2,12% | **−6,01%** | +20,8% / thắng rổ 4/12 tháng |
| cl_2 Gần đỉnh 1 năm | −13,73% / −6,79% / +3,08% | −17,11% | +61,9% / thắng rổ 6/12 tháng |
| cl_3 Đổi theo trạng thái | −21,71% / −7,81% / +1,89% | −26,46% | +1,0% / thắng rổ 2/12 tháng |

### cl_1 — Biến động thấp
Ý tưởng: chọn 20 mã đủ điều kiện có độ lệch chuẩn lãi ngày trong 60 phiên thấp nhất. Hợp trạng thái hiện tại vì thị trường vừa vỡ đỉnh, còn dưới trung bình 100 phiên, và kiểu mã này là kiểu duy nhất thắng rõ trong 2 tháng giảm. Thắng rổ +9 điểm % trong 3 tháng cuối, nhưng chỉ 4/12 tháng và thua xa rổ trong giai đoạn tăng: đây là chiến lược phòng thủ, sẽ thua nếu đợt hồi thành sóng tăng mới.

### cl_2 — Gần đỉnh 1 năm
Ý tưởng: chọn 20 mã có giá gần đỉnh 250 phiên nhất (giảm từ đỉnh ít nhất), tức mã chịu đòn tốt. Hợp nếu đợt hồi tiếp tục, vì mã giữ giá tốt trong đợt bán tháo thường dẫn đầu khi thị trường hồi. Trong 3 tháng cuối nó KHÔNG thắng (−17,11% so với rổ −15,05%): khi thị trường sập, mã gần đỉnh cũng rơi như rổ.

### cl_3 — Đổi theo trạng thái
Ý tưởng: rổ dưới trung bình 100 phiên thì mua biến động thấp, còn trên thì mua đà tăng 3 tháng. Viết ra để thử ý "đổi theo trạng thái", nhưng nó đã thất bại: đầu tháng sập rổ vẫn trên trung bình, nên chiến lược mua đúng nhóm đà tăng ngay đỉnh (−21,71%). Hiện rổ dưới trung bình nên nó đang chọn trùng cl_1. Tôi giữ nguyên, không chỉnh ngưỡng cho khớp kết quả.

## Cảnh báo (đọc trước khi dùng)
- 3 tháng là quá ít để kết luận. Khoảng 5%–95% của chọn ngẫu nhiên đã rộng 9 điểm %, nên phần thắng của cl_1 (khoảng +9 điểm %) chỉ vừa ra khỏi khoảng nhiễu, và chỉ là một lần quan sát.
- Cả 3 chiến lược đều được nghĩ ra SAU KHI xem bảng yếu tố trên chính 12–15 tháng này, nên mọi con số ở trên là **trong mẫu**, chỉ để mô tả, không phải bằng chứng chúng sẽ tiếp tục thắng. Không có khung walk-forward (dữ liệu chỉ có 15 tháng) và tôi đã thử 3 biến thể chính.
- Nếu bắt buộc chọn một chiến lược cho 1–3 tháng tới: cl_1 (phòng thủ), vì thị trường còn dưới trung bình 100 phiên. Cái giá phải chấp nhận là thua rổ nếu đợt hồi kéo dài.

Phân tích phụ: phan_tich.py (bảng yếu tố theo tháng), danh_gia_tung_thang.py (12 tháng + mốc ngẫu nhiên).
