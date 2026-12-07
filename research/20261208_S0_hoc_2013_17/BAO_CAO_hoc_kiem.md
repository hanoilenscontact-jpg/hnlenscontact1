# BÁO CÁO: Học quy luật từ lệnh S0+A 2013–2017, kiểm trên 2018–2026 (07/12/2026)
Luật chốt trước: `LUAT_CHOT_TRUOC_hoc_kiem.md` (23:55). Code `hoc_kiem.py`; số `hoc_kiem_tong.csv`, `hoc_kiem_nhom.csv`, `hoc_kiem_lenh.csv`. Mọi số là ĐÃ ĐO.

## Kết luận
- **2013–2017 không có quy luật nào đủ mạnh.** Có 596 lệnh. Không đặc điểm nào trong 12 đặc điểm cho chênh lệch giữa nhóm cao và nhóm thấp đạt hệ số t ≥ 3. Mạnh nhất là "tăng 52 tuần" (t −2,2), nhưng sang 2018–26 lại đổi chiều.
- **Các đặc điểm "đẹp" ở 2018–26 thì không có ở 2013–17, có cái còn ngược chiều.** Ví dụ độ rộng thị trường: 2018–26 chênh +6 đến +7%/lệnh (t gộp 3,3), nhưng 2013–17 là −1,6%. Nếu học từ giai đoạn sau thì sẽ thấy một quy luật mà giai đoạn trước không ủng hộ. Đây chính là cái bẫy overfit.
- **Chỉ có 2 hướng cùng chiều ở cả 3 giai đoạn,** dù từng giai đoạn chưa đủ mạnh:
  - Biến động tăng vọt gần đây (BD cao) thì lệnh kém hơn: −4,7 / −6,0 / −3,9%. Bộ lọc A đã dùng ý này (chỉ chặn khi đi kèm tăng nóng).
  - Mã hạng cao nhất trong rổ thì tốt hơn mã hạng thấp: chênh −3,0 / −4,2 / −3,8% giữa nhóm hạng thấp nhất và nhóm hạng cao nhất. S0 đã dùng ý này.
- **Kết luận:** phần ổn định qua các giai đoạn đều đã nằm sẵn trong S0+A. Không có quy luật mới nào học được từ 2013–17 mà còn tác dụng sau đó.

## Bảng: chênh lãi hơn VN-Index mỗi lệnh, nhóm cao nhất trừ nhóm thấp nhất (%, hệ số t)
| Đặc điểm lúc mua | Học 2013–17 | Kiểm 2018–22 | Kiểm 2023–26 |
|---|---|---|---|
| Thứ hạng (số lớn = hạng thấp) | −3,0 (−1,1) | −4,2 (−1,2) | −3,8 (−0,9) |
| Giá / đỉnh 52 tuần | −1,3 (−0,5) | +5,8 (1,2) | −0,8 (−0,3) |
| Tăng 4 tuần | +0,2 (0,1) | +7,4 (2,1) | +0,1 (0,0) |
| Tăng 12 tuần | +1,9 (0,6) | +5,9 (1,7) | +4,1 (0,8) |
| Tăng 52 tuần | −4,9 (−2,2) | +1,8 (0,5) | +2,0 (0,6) |
| Biến động 20 phiên | −0,4 (−0,1) | +5,4 (1,9) | +1,8 (0,3) |
| Tỷ lệ biến động BD | −4,7 (−1,7) | −6,0 (−1,6) | −3,9 (−2,2) |
| Giá trị giao dịch | +1,0 (0,4) | −2,5 (−0,7) | +1,7 (1,1) |
| Giá cổ phiếu | −3,4 (−1,4) | −12,3 (−2,5) | −0,4 (−0,1) |
| VN-Index cách MA40 | −1,9 (−1,0) | +5,4 (2,0) | +2,4 (1,2) |
| VN-Index tăng 4 tuần | +1,4 (0,6) | +0,1 (0,0) | +0,5 (0,3) |
| Độ rộng thị trường | −1,6 (−0,6) | +6,3 (1,7) | +7,2 (1,3) |

Số lệnh: 596 (2013–17), 436 (2018–22), 461 (2023–26). Lệnh S0+A đếm từ tuần mã vào đến tuần mã rời danh mục, phí 0,4%/vòng.

## Ý KIẾN
596 lệnh trong 5 năm là ít để tìm quy luật ở cấp từng lệnh. Một quy luật thật phải đủ mạnh mới nổi lên được, và lần này không có quy luật nào như vậy. Điều đáng tin nhất từ phép thử: những quy luật nhìn thấy trong một giai đoạn thường không sống sang giai đoạn sau.
