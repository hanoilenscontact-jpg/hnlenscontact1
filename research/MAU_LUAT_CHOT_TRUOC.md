# MẪU LUAT_CHOT_TRUOC.md (dùng cho mọi họ chiến lược từ 02/12/2026 11:28)
Chép file này vào thư mục nghiên cứu mới, điền phần <...>. KHÔNG sửa mục "Tiêu chí vòng 1".

# LUẬT CHỐT TRƯỚC — <ngày> — <mã họ>: <tên>
Viết và commit TRƯỚC khi chạy. Anh duyệt: <trích lời + giờ>.
Nguồn: <bài gốc, đã/chưa xác minh>. Cơ chế: <...>.
## Dữ liệu
<file, khoảng thời gian, cắt ≤ 31/12/2022 qua lib/khoa_va_so>
## Tín hiệu và danh mục
<luật; tham số nào chọn trên dữ liệu thì walk-forward train 3 năm → test 1 năm; không tham số thì mọi năm là năm thử>
## Năm thử
<a0>–2022
## Mốc đối chứng
Ngẫu nhiên cùng vòng quay toàn rổ (30 lần); nếu chọn theo thanh khoản: thêm ngẫu nhiên cùng thanh khoản (lib/moc_ngau_nhien.py); ETF VN30 (lib/vong1.moc_etf); gửi tiết kiệm 7%/năm.
## Tiêu chí vòng 1 (nguyên văn prompt_1_nghien_cuu.txt, anh chốt 02/12/2026 11:28)
Đo trên dữ liệu đến 2022, toàn bộ năm thử đã chốt trước, sau phí 0,3% cả vòng, trên TỔNG VỐN (tiền nhàn rỗi lãi 0%), dùng LÃI KÉP bình quân năm. Đạt khi đủ cả 5 điều:
1. Hơn gửi tiết kiệm: lãi kép > 7%/năm.
2. Hơn ETF VN30 cùng kỳ: lãi kép (trên các năm có mốc) > E1VFVN30; trước khi có ETF dùng chỉ số trừ phí quản lý ước tính, ghi nhãn "ước tính".
3. Thắng ETF ở hơn 1/2 số năm có mốc VÀ thắng mốc chọn ngẫu nhiên ở hơn 1/2 số năm thử.
4. Phạt số lần thử: z so với ngẫu nhiên ≥ ngưỡng Bonferroni 5% theo tổng số lần thử cộng dồn trong SO_DEM.csv.
5. Họ nào chọn mã theo thanh khoản thì điều 3–4 phải đạt với CẢ mốc ngẫu nhiên toàn rổ LẪN mốc ngẫu nhiên cùng thanh khoản.
Code gọi lib/vong1.kiem_vong1 để in 5 dòng ✅/❌.
## Số lần thử
+<n>
