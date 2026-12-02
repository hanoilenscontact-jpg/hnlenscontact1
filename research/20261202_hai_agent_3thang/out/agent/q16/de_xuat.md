# Đề xuất chiến lược (dữ liệu che, 315 phiên ≈ 15 tháng, 636 mã)

## Trạng thái thị trường (3 tháng cuối)
- Rổ đều tăng mạnh liên tục: +8,0%, +13,9%, +12,5% (3 tháng cuối); trước đó 6 tháng tăng nhẹ sau giai đoạn giảm. Số mã đủ điều kiện tăng từ ~95 lên 150 (thanh khoản lan rộng), độ biến động tăng lại (~1,7%/ngày), 70–86% mã tăng mỗi tháng → **sóng tăng lan tỏa, ưa rủi ro**.
- Kiểu mã thắng (nhóm 20 mã tốt nhất so với trung bình rổ, cộng 3 tháng cuối): beta cao +10,1 điểm %, biến động cao +11,6, gần đỉnh 1 năm +10,1, mới đủ điều kiện +4,7. Kiểu thua: động lượng 3 tháng −15,5 (mã tăng trước bị mã chậm đuổi kịp), biến động thấp −15,0, thanh khoản lớn −3,4.
- Lưu ý: chỉ 8 tháng có đủ dữ liệu để đo các yếu tố này, mỗi tháng đổi dấu nhiều — tín hiệu rất nhiễu.

## Chiến lược 1 — Beta cao (cl_1.py)
- Ý tưởng: mỗi cuối tháng mua đều 20 mã đủ điều kiện có beta 60 phiên với rổ đều cao nhất (beta = mức cổ phiếu khuếch đại biến động của thị trường).
- Vì sao hợp: trong sóng tăng lan tỏa, mã beta cao tăng mạnh hơn rổ; đây là kiểu mã thắng rõ nhất 3 tháng cuối.
- sim.py (3 tháng cuối, sau phí): +1,33% / +18,64% / +23,90% → **tổng +48,94% so với rổ đều +38,38%**.
- Rủi ro: thị trường quay đầu thì mất nhiều hơn rổ (ví dụ một tháng trước đó thua rổ 6,6 điểm %).

## Chiến lược 2 — Mới vào rổ, thanh khoản tăng vọt (cl_2.py)
- Ý tưởng: mua các mã hôm nay đủ điều kiện nhưng 63 phiên trước chưa đủ, ưu tiên mã có thanh khoản 20 phiên tăng mạnh nhất so với 100 phiên trước đó.
- Vì sao hợp: rổ đang nở ra (dòng tiền lan sang mã mới), yếu tố "mới đủ điều kiện" dương ở 6/8 tháng đo được.
- sim.py (3 tháng cuối, sau phí): +1,11% / +14,79% / +12,25% → **tổng +30,28%, THUA rổ đều +38,38%**. Giữ lại làm đối chứng, không khuyến nghị dùng một mình.

## Chiến lược 3 — Đổi theo trạng thái (cl_3.py)
- Ý tưởng: nếu rổ đều nằm trên trung bình 50 phiên → mua 20 mã beta cao nhất; nếu dưới → chuyển sang 20 mã dao động thấp nhất.
- Vì sao hợp: hiện thị trường đang trên trung bình nên nó giữ đúng Chiến lược 1, nhưng có lối thoát phòng thủ khi sóng tăng gãy — hợp với yêu cầu chạy tiếp trên dữ liệu mới.
- sim.py (3 tháng cuối, sau phí): giống hệt Chiến lược 1 (cả 3 tháng đều ở trạng thái tăng) → **tổng +48,94% so với rổ đều +38,38%**.

## Cảnh báo trung thực
- Kết quả 3 tháng trên là **trong mẫu**: tôi chọn yếu tố sau khi đã xem chính 3 tháng đó, nên chúng không chứng minh được gì về 1–3 tháng tới. Đã thử 12 yếu tố, viết 3 chiến lược.
- Kiểm tra mô tả trên 12 tháng có đủ dữ liệu (cuối tháng thứ 4 → cuối dữ liệu): cả 3 chiến lược đều thắng rổ 7/12 tháng — gần như tung đồng xu. Phần thắng của beta cao dồn chủ yếu vào tháng cuối (+11,4 điểm %).
- Ưu tiên nếu phải chọn: Chiến lược 3 (cùng kết quả với 1 nhưng có cơ chế phòng thủ). Nên kiểm định ngoài mẫu trên dữ liệu mới trước khi dùng tiền thật.
