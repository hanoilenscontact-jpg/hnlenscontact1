# Đề xuất chiến lược (dữ liệu che, 15 tháng)

## Trạng thái thị trường
- Rổ đều (mua đều mọi mã đủ điều kiện) lên đỉnh ở tháng thứ 9 (~113,5) rồi đi xuống; 3 tháng cuối: -7,74% / -3,85% / -5,37%, cộng dồn -16,05%. Đây là pha giảm, mức đủ điều kiện mua cũng co lại (137 → 109 mã).
- Kiểu mã thắng (so 20% mã cao nhất với 20% thấp nhất theo từng đặc điểm, đo tháng sau): mã **biến động thấp** (giá dao động ngày ít) thắng ở cả 6 tháng gần nhất. Đà tăng giá (momentum) thắng ở pha đi ngang nhưng **đảo chiều thua** ở tháng cuối; mã thanh khoản cao thua rõ ở tháng cuối (-9,9% so với -1,0%).
- Kết luận: thị trường giảm, tiền rút khỏi mã nóng/thanh khoản cao; nhóm phòng thủ, ít dao động giữ giá tốt nhất.

## Chiến lược (cả 3 giữ đều 20 mã, xét lại cuối mỗi tháng, phí 0,15% mỗi chiều)

| | Ý tưởng | Kết quả 3 tháng cuối theo sim.py (từng tháng, sau phí) | Tổng 3 tháng | Rổ đều |
|---|---|---|---|---|
| cl_1 | Biến động thấp: 20 mã có độ lệch chuẩn lãi ngày 60 phiên thấp nhất | -3,81% / -2,04% / -0,59% | **-6,33%** | -16,05% |
| cl_2 | Phòng thủ kết hợp: xếp hạng biến động thấp + giá gần đỉnh 250 phiên | -4,54% / +0,44% / -8,32% | -12,10% | -16,05% |
| cl_3 | Sụt từ đỉnh 60 phiên nhỏ nhất | -4,78% / -0,88% / -9,28% | -14,38% | -16,05% |

Mốc đối chứng: ví dụ "20 mã thanh khoản cao nhất" (vi_du_chien_luoc.py) cùng kỳ -21,21%.

**cl_1 (chọn chính).** Mã ít dao động thường là mã lớn, cơ bản ổn, ít bị bán tháo khi thị trường giảm. Hợp trạng thái hiện tại vì đặc điểm này thắng đều cả 6 tháng gần nhất (cả pha ngang lẫn pha giảm) và là bản duy nhất thắng rổ cả 3 tháng cuối.
**cl_2.** Thêm điều kiện "giá gần đỉnh 1 năm" để lấy mã sức mạnh tương đối. Hợp pha giảm nhẹ/đi ngang, nhưng tháng cuối thua rổ (-8,32% so với -5,37%) do yếu tố gần đỉnh (thực chất là momentum) bị đảo chiều.
**cl_3.** Cũng là phòng thủ nhưng đo bằng mức sụt; tháng cuối thua rổ nặng (-9,28%) vì mã ít sụt trước đó lại bị bán đuổi sau.

## Cảnh báo trung thực
- Số lần thử: 3 biến thể (+ 1 đối chứng); yếu tố được chọn **sau khi nhìn** chính 3 tháng cuối nên kết quả trên là **trong mẫu**, chỉ để mô tả, không phải bằng chứng.
- Chạy cùng luật trên tháng 4–14 (11 tháng, cũng trong mẫu): cl_1 thắng rổ 6/11 tháng, cl_2 6/11, cl_3 8/11; cl_1 **thua rổ khi thị trường tăng** (vd +2,3% so với +4,0%). Tức cl_1 là bảo hiểm cho pha giảm, sẽ tụt hậu nếu thị trường hồi phục.
- 3 tháng mẫu quá ngắn để kết luận thống kê; cần walk-forward trên dữ liệu dài hơn.
