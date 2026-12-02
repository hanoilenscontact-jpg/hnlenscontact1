# LUẬT CHỐT TRƯỚC — 02/12/2026 — C1b: PEAD biến thể dùng LỢI NHUẬN SAU THUẾ (thay EPS)

Viết và commit TRƯỚC khi chạy, sau khi anh duyệt (02/12/2026 07:57). Là biến thể của C1 (`LUAT_CHOT_TRUOC.md`), +1 lần thử.
Lưu ý trung thực: biến thể này được đề xuất SAU khi đã thấy kết quả C1 2021–2022 → 2021–2022 không còn là thông tin mới; phần thông tin mới thật sự là 2018–2020.

## Khác C1 đúng một điểm
SUE = (LNST_q − LNST_{q−4}) / độ lệch chuẩn của (LNST_k − LNST_{k−4}), k = q−8..q−1. LNST = lợi nhuận sau thuế hợp nhất toàn thể (D1a cột `loi_nhuan_sau_thue`, VCI isa20; D1b CafeF `loi_nhuan_sau_thue` ×1000 — Hermes xác nhận khớp isa20 ở 79,5% cặp quý 2018–2019).
Mọi thứ khác giữ nguyên C1: ngày sự kiện (`ngay_tao`, thiếu → `ngay_cong_bo`, bỏ nếu < cuối quý + 10 ngày; chỉ sự kiện từ D1a vì D1b không có ngày), điểm cắt decile 10 từ quý trước, lọc thanh khoản, mua mở cửa phiên sau, giữ 60 phiên, tối đa 20 mã, phí 0,3% cả vòng, mốc ngẫu nhiên 100 lần, tiêu chí vòng 1.

## Ba điều kiện anh duyệt
1. Loại mọi mã có năm tài chính không kết thúc 31/12 (danh sách `data/financials/nam_tai_chinh_khac.csv` do Hermes lập; mã "chưa xác minh" cũng loại). Chưa có danh sách → chưa chạy.
2. Báo riêng nhóm sự kiện 2018–2019 (phép trừ dùng số quý 2017 của CafeF = chỗ nối 2 nguồn). Nếu 2018–2019 đẹp bất thường so với 2020–2022 → coi là dấu hiệu lỗi ghép nguồn, không kết luận.
3. Báo riêng 2018–2020 (thông tin mới) và 2021–2022 (đã xem qua C1). Tiêu chí vòng 1 áp cho cả 2018–2022, NHƯNG chỉ ghi "đạt" nếu riêng 2018–2020 cũng cùng chiều (lãi vượt > 0 và hơn TB ngẫu nhiên).

## Rủi ro đã biết, chưa xử lý (ghi vào kết luận dù kết quả thế nào)
Lãi/lỗ bất thường một lần; phát hành thêm/chia cổ tức cổ phiếu; 2018–2020 không có ngân hàng (CafeF thiếu); 62 mã hủy niêm yết trước 2022 không có giá; lệch 0,8–1,7% giữa 2 nguồn ở ~20% cặp quý.
