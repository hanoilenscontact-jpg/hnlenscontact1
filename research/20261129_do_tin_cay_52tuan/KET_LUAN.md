# Độ tin cậy của chiến lược Gần đỉnh 52 tuần khi "ai cũng dùng AI tìm chiến lược" (29/11/2026)
Đo mô tả (không phải phép thử chiến lược mới, không cộng vào số lần thử). Code `code/ic_theo_thoi_gian.py`, số gốc `out/ic_theo_thoi_gian.txt`, `out/ic_theo_thang.csv`.

## 1. Sức dự báo của tín hiệu đang yếu dần (ĐÃ ĐO)
IC = tương quan thứ hạng giữa điểm "gần đỉnh 52 tuần" cuối tháng và lãi 20 phiên sau, rổ GTGD ≥ 1 tỷ. Rổ chia 3 nhóm theo thanh khoản.
| | 2012–2018 | 2019–2026 | Xu hướng mỗi năm (p) |
|---|---|---|---|
| Cả rổ | +0,126 | +0,047 | −0,008 (0,07) |
| Nhóm nhỏ | +0,131 | +0,071 | −0,005 (0,28) |
| Nhóm vừa | +0,112 | +0,043 | −0,007 (0,20) |
| Nhóm lớn | +0,129 | **+0,032** | **−0,012 (0,02)** |
Theo năm (cả rổ): 2013 0,22 · 2015 0,21 · 2016 0,15 · 2019 0,13 · 2020 −0,04 · 2021 0,02 · 2022 0,06 · 2023 −0,05 · 2024 0,12 · 2025 0,04 · 2026 0,11.
→ Lợi thế còn, nhưng **khoảng một nửa so với giai đoạn đầu**. Ở cổ phiếu lớn, lợi thế gần như đã mất. Phần còn lại nằm chủ yếu ở cổ phiếu nhỏ và vừa, đúng nhóm khó mua với vốn lớn. Điều này khớp với nghiên cứu McLean & Pontiff (2016): các hiện tượng được công bố yếu đi rõ rệt sau khi nhiều người biết và dùng. Thị trường cũng đông hơn: số mã đủ thanh khoản tăng từ ~90 (2012) lên ~340 (2025).

## 2. Bảng chấm độ tin cậy
| Bằng chứng | Kết quả | Đánh giá |
|---|---|---|
| Hơn chọn ngẫu nhiên | 200/200 lần (handoff); đợt 2: z 6,4; hơn ngẫu nhiên ở cả 3 giai đoạn 5 năm | ✅ mạnh |
| Có lý thuyết giải thích | George & Hwang 2004: nhà đầu tư "neo" vào đỉnh cũ nên phản ứng chậm với tin tốt. VN không bán khống, nhiều nhà đầu tư cá nhân → hiện tượng khó bị triệt tiêu | ✅ |
| Không phải do dò tham số | Định nghĩa chuẩn từ bài gốc; nhiều bộ lọc thêm vào đều không cải thiện | ✅ |
| Lợi thế đang giảm | IC giảm một nửa sau 2019, gần mất ở cổ phiếu lớn | ⚠️ |
| Lãi tập trung | 5% số lệnh tạo 98% lãi; trung vị lệnh −1,3% (handoff) → phải chịu nhiều lệnh lỗ nhỏ liên tiếp | ⚠️ |
| Thua VN-Index khi thị trường hẹp | 2023–2026: chiến lược 10,8%/năm (phí 0,3%, bản tháng) vs VN-Index 13,2% | ⚠️ |
| Bộ lọc MA40 chọn trên chính dữ liệu kiểm tra | Chưa có bài thi sạch | ⚠️ |
| Thiên lệch sống sót trước 2020 | Thiếu mã hủy niêm yết → số trước 2020 có thể đẹp hơn thật | ⚠️ |
| Sức chứa | Ổn ở 1 tỷ; 5 tỷ → ~31% lệnh vượt 10% thanh khoản phiên | ⚠️ với vốn lớn |
| Số lần thử | ~140 biến thể trên cùng bộ dữ liệu | ⚠️ cần trừ kỳ vọng |

## 3. Kỳ vọng hợp lý (Ý KIẾN)
- Dùng giai đoạn gần (2019–2026) làm gốc, không dùng toàn bộ 2012–2026. Chiến lược chuẩn 2019–2026 (tính gộp từ số từng năm, phí 0,3% cả vòng): khoảng **15%/năm trên tổng vốn**. VN-Index cùng kỳ khoảng 8%/năm (chưa cổ tức).
- Trừ thêm suy giảm tiếp theo và trượt giá thật: **8–13%/năm**, sụt vốn **−30% đến −40%**, có thể thua VN-Index liên tục 2–3 năm. Giữ đúng mức handoff 28/11 đã đề xuất.
- Phán quyết: **có lợi thế thật nhưng mỏng và đang yếu dần**. Đủ để chạy giấy và chạy thật với vốn nhỏ có giới hạn lỗ; chưa đủ để dồn vốn lớn.

## 4. Điều gì sẽ chứng minh nó sai (chốt trước khi chạy giấy)
Đề xuất (chờ anh duyệt): sau 12 tháng chạy giấy, nếu lãi ròng sau phí 0,4% mỗi chiều thấp hơn VN-Index quá 5 điểm % VÀ không hơn chọn ngẫu nhiên cùng vòng quay, thì bỏ. Sụt vốn vượt −35% thì dừng xem lại. Theo dõi IC hằng tháng: nếu IC 12 tháng gần nhất ≤ 0 hai lần liên tiếp thì coi như tín hiệu đã hết.
