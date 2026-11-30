# KẾT LUẬN — Kiểm chứng NHANH chiến lược Gần đỉnh 52 tuần (29/11/2026)
Luật chốt trước: `LUAT_CHOT_TRUOC.md`. Code: `code/`. Số gốc: `out/thi_2008_2011.txt`, `out/so_tuan_can.txt`.

## 1. Sự thật khó nghe: không ai kiểm chứng nhanh được một lợi thế mỏng bằng lãi lỗ
- Sức dự báo theo tháng 2019–2026: IC TB +0,047, độ lệch chuẩn 0,244 → cần **~108 tháng (9 năm)** mới chắc chắn về thống kê (t ≥ 2).
- Theo tuần, trên toàn rổ ~300 mã: IC TB +0,045, độ lệch chuẩn 0,21 → cần **~87–119 tuần (1,7–2,3 năm)**.
- Vậy mốc "12 tháng" chưa bao giờ là bằng chứng chiến lược đúng, chỉ là luật dừng lỗ. Ai nói kiểm chứng được trong vài tháng thì đang tự lừa mình.

## 2. Thi ngay trên giai đoạn để riêng 2008–2011 (KHÔNG ĐẠT theo luật)
Rổ chỉ ~47 mã đủ thanh khoản; phí 0,3% cả vòng; giữ 20 mã, xét cuối tháng.
| 2008–2011 | Lãi/năm tổng vốn | Vốn dùng | Lãi/năm vốn thực dùng | Sụt max | So với ngẫu nhiên cùng vòng quay |
|---|---|---|---|---|---|
| Gần đỉnh 52 tuần (không lọc) | −29,6% | 88% | −33,5% | −76,1% | hơn: z 2,78; 0/100 lần ngẫu nhiên tốt hơn |
| + MA40 (trên chỉ số tự dựng) | **−2,8%** | 32% | −8,8% | −45,4% | z 0,84 (chưa khác ngẫu nhiên) |
| Chỉ số tự dựng (giữ cả rổ) | −23,8% | 100% | | −67,4% | |
| Ngẫu nhiên cùng vòng quay (TB) | −35,0% | | | | |
Từng năm (%, 52 tuần / +MA40 / ngẫu nhiên / chỉ số): 2008 −69,2 / −24,8 / −71,0 / −63,0 · 2009 +70,7 / +41,0 / +66,8 / +104,9 · 2010 −19,4 / −15,9 / −20,3 / −9,2 · 2011 −41,8 / 0,0 / −54,3 / −50,9.
- **Chọn mã vẫn hơn ngẫu nhiên** (tín hiệu sống ở giai đoạn chưa từng dùng), nhưng **thua chỉ số** → không đạt tiêu chí chốt trước.
- Năm 2009 bật hình chữ V: mã gần đỉnh cũ tăng chậm hơn hẳn mã bị đánh sập (+70,7% so với +104,9%). Hiện tượng này được ghi nhận rộng rãi ("momentum crash").
- **MA40 cứu chiến lược trong khủng hoảng**: −2,8%/năm so với −23,8% của chỉ số.
- Lưu ý (không đổi kết luận): chỉ số tự dựng không bị chặn trần/sàn và không chịu phí, trong khi 2009 nhiều mã tăng trần liên tiếp không mua được → chỉ số được lợi. Ngẫu nhiên cùng vòng quay mới là đối chứng cùng điều kiện.

## 3. Bằng chứng quốc tế (không cần chờ)
Liu, Liu & Ma (2011): chiến lược 52 tuần có lãi ở 18/20 thị trường, có ý nghĩa ở 10, nhưng phần lớn mất ý nghĩa sau phí giao dịch. Các nghiên cứu khác thấy momentum mạnh hơn khi thị trường tăng và ít biến động → hợp với việc dùng MA40.

## 4. Kiểm định tuần tự (SPRT) — phát hiện "tín hiệu hỏng" nhanh nhất có thể
Mỗi tuần cập nhật IC của toàn rổ, cộng dồn bằng chứng, dừng khi đủ chắc (sai lầm 10%/10%). Mô phỏng 5.000 lần:
| Nếu sự thật là… | Trung vị số tuần để kết luận | 80% kết luận trong | Kết luận đúng |
|---|---|---|---|
| Tín hiệu **đảo chiều** (IC = −0,045) | **30 tuần** | 46 tuần | 100% |
| Tín hiệu **đã chết** (IC = 0) | 66 tuần | 121 tuần | 90% |
| Tín hiệu còn như 2019–2026 | 66 tuần | 126 tuần | 91% |
| Chỉ còn một nửa | 88 tuần | 174 tuần | 50/50 (không phân biệt được) |

## 5. Khung kiểm chứng đề xuất thay cho "chờ 12 tháng" (Ý KIẾN, chờ anh duyệt)
| Tốc độ | Kiểm tra | Dừng khi |
|---|---|---|
| Ngay | Thi 2008–2011 (đã làm), bằng chứng quốc tế (đã tra) | — |
| 4–8 tuần | Khớp lệnh giấy so với giả định backtest: giá khớp vs giá mở cửa, số lệnh bị chặn trần/sàn, phí thật | trượt giá TB > 0,3%/lệnh hoặc > 20% lệnh không khớp |
| Hằng tuần | Độ rộng B50 + MA40: thị trường đang ở trạng thái thuận hay nghịch cho chiến lược (để không đổ lỗi nhầm cho chiến lược khi thị trường hẹp) | — (chỉ theo dõi) |
| Hằng tuần | SPRT trên IC toàn rổ | SPRT kết luận "đã chết", hoặc IC 26 tuần gần nhất âm có ý nghĩa |
| Bất kỳ lúc nào | Sụt vốn giấy | vượt −35% |
Số lần thử cộng dồn: ~142.
