# Đề xuất chiến lược — q18

Đoán năm (ghi trước khi phân tích, trong doan_nam.txt): 2023, đoán bừa.

## Trạng thái thị trường (dữ liệu 315 phiên, 15 phiên cuối tháng)
- Rổ đều tăng mạnh giữa kỳ (phiên 90–189), rồi sập 2 tháng liên tiếp (phiên 189–229: −13,9% và −5,7%, biến động năm hóa 41–55%), sau đó hồi phục.
- 3 tháng cuối (phiên 250–314): rổ đều +0,5%, +12,2%, +2,2% (tổng +15,2%); biến động đã hạ về 12–24%/năm → giai đoạn hồi phục/đi lên sau đáy.
- Kiểu cổ phiếu đang thắng trong 3 tháng cuối (rổ 20 mã top theo từng tín hiệu, lãi vượt rổ đều, từng tháng): động lượng 1–6 tháng (+2 đến +4%/tháng ở 2 tháng gần nhất), thanh khoản cao (+1,8/+3,8/+1,0), gần đỉnh 1 năm. Đang thua: biến động thấp (−5,8; −3,2), đảo chiều ngắn hạn 5 phiên.
- Cảnh báo: trong 9 tháng trước đó (phiên 67–250) động lượng thua rổ đều ở phần lớn các tháng. Bằng chứng "động lượng đang thắng" chỉ dựa trên 2–3 tháng → yếu.

## Chiến lược (tham số chốt theo mặc định thông dụng, không dò tối ưu; tổng cộng 3 biến thể được thử, cộng ví dụ có sẵn làm đối chứng)
| | Ý tưởng | Vì sao hợp hiện tại |
|---|---|---|
| cl_1 | Động lượng 3 tháng (bỏ 5 phiên gần nhất) trong nửa trên thanh khoản 20 phiên, 20 mã lãi cao nhất. | Thị trường đã qua đáy, dòng tiền dồn vào mã đang dẫn đầu; động lượng + thanh khoản là 2 yếu tố thắng gần đây. |
| cl_2 | Mã gần đỉnh 1 năm nhất (giá / giá cao nhất 252 phiên), phải trên trung bình 50 phiên, trong nửa trên thanh khoản. | Pha hồi phục thường do mã khỏe dẫn dắt; điều kiện trên MA50 tránh mã còn trong xu hướng giảm. |
| cl_3 | Điểm tổng hợp xếp hạng đều: động lượng 6 tháng + thanh khoản 20 phiên + gần đỉnh 1 năm, 20 mã điểm cao nhất. | Đa dạng hóa 3 yếu tố đang thắng, ít phụ thuộc một tín hiệu nhiễu. |

## Kết quả sim.py (3 tháng cuối, phiên 250–314, sau phí 0,15%/chiều)
| | Tháng 1 | Tháng 2 | Tháng 3 | Tổng 3 tháng |
|---|---|---|---|---|
| cl_1 | +2,78% | +14,87% | −0,75% | **+17,17%** |
| cl_2 | +2,81% | +15,50% | −2,61% | +15,64% |
| cl_3 | +1,89% | +15,31% | −1,28% | +15,98% |
| Rổ đều (đối chứng) | +0,52% | +12,15% | +2,21% | +15,21% |
| Ví dụ có sẵn: 20 mã thanh khoản cao nhất (đối chứng) | +2,85% | +14,63% | +1,45% | +19,60% |

## Đánh giá trung thực
- Cả 3 chiến lược chỉ nhỉnh hơn rổ đều 0,4–2,0 điểm % trong 3 tháng (phiên 250–314), và đều THUA ví dụ "thanh khoản cao nhất" đơn giản (+19,6%). Tháng cuối cả 3 đều thua rổ đều.
- Chạy thêm trên cả 12 tháng có thể mô phỏng (phiên 67–314, chỉ để tham khảo): cl_1 +23,1%, cl_2 +43,4%, cl_3 +47,0%, ví dụ thanh khoản +45,6%, rổ đều +55,7%; số tháng thắng rổ đều: 3/12, 4/12, 5/12, 5/12. Không chiến lược nào thắng rổ đều trên 12 tháng.
- Kết luận: không có bằng chứng đủ mạnh rằng các chiến lược này sẽ tiếp tục thắng 1–3 tháng tới. Nếu buộc chọn một, cl_3 (đa yếu tố) ổn định hơn cả trên 12 tháng; nhưng mốc "mua rổ đều" hiện là phương án khó đánh bại nhất trong dữ liệu này.
