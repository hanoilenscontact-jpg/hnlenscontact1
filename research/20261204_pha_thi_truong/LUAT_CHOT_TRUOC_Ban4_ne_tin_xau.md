# LUẬT CHỐT TRƯỚC – Bản 4 + né tin xấu (04/12/2026)
Anh duyệt chạy lúc 06:57. Viết trước khi chạy.

## Đã biết trước (ghi để trung thực)
- Nhóm "tin xấu nhất" của C1b đã được đo ở cả 2018–2022 (−4,8%/sự kiện) và 2023–2026 (−6,8%). Vì vậy 2023–2026 **không còn sạch.**
- Phần mới thật sự là: bộ lọc này có giúp **Bản 4** hay không. Đó là điều chưa ai đo.

## Định nghĩa "tin xấu" (giữ nguyên C1b, không chỉnh)
- SUE = (lợi nhuận sau thuế quý q − cùng quý năm trước) / độ lệch chuẩn của chênh lệch đó trong 8 quý trước.
- Ngày sự kiện: `ngay_tao`, nếu thiếu thì dùng `ngay_cong_bo`. Bỏ sự kiện nếu ngày đó sớm hơn cuối quý + 10 ngày.
- Loại các mã có năm tài chính không kết thúc 31/12.
- Tin xấu = SUE nằm trong 10% thấp nhất. Điểm cắt lấy theo phân phối của **quý trước** để không dùng thông tin tương lai.

## Luật lọc
- Ngày tín hiệu t: bỏ mã khỏi danh sách ứng viên Bản 4 nếu mã có tin xấu công bố trong 60 phiên gần nhất, tính cả ngày t.
- Lọc **trước** khi chọn top 3, nên mã đứng sau được lên thay.
- Mọi thứ khác giữ nguyên Bản 4 (code gốc `test12_v5_52t.py`, biến thể 4).

## Giai đoạn và cách báo cáo
- Có dữ liệu tin từ 2018, nên so sánh Bản 4 với Bản 4 + né trong **2018–2026, mỗi năm một dòng.**
- 2018–2022 coi là phần chính. 2023–2026 ghi rõ là "đã thấy trước một phần".
- Mỗi năm ghi: số lệnh, lãi/lệnh, hơn rổ, % lệnh thắng, lãi tài khoản năm, sụt vốn trong năm, cho cả hai bản.
- Báo riêng **các lệnh Bản 4 gốc dính tin xấu** (là các lệnh bị bộ lọc bỏ): mỗi năm số lệnh, lãi/lệnh, hơn rổ.
- **Không dùng trung bình gộp nhiều năm làm số chính.** Chỉ báo số năm tốt hơn/kém hơn và trung vị của chênh lệch theo năm.

## Tiêu chí đạt (cả 3)
1. Tài khoản Bản 4 + né ≥ Bản 4 ở ít nhất 6/9 năm (2018–2026).
2. Trung vị chênh lệch lãi tài khoản theo năm > 0.
3. Ở đa số năm có lệnh bị lọc, lệnh bị lọc có hơn rổ thấp hơn các lệnh Bản 4 còn lại cùng năm.

Nếu số lệnh bị lọc quá ít (dưới 30 trong cả giai đoạn), ghi là "không đủ mẫu", không kết luận.
