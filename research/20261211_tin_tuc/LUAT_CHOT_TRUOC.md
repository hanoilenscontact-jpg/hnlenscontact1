# LUẬT CHỐT TRƯỚC: có tin / không có tin trước khi mua — lệnh dao động mạnh (11/12/2026, 09:50)
Ý anh (08:03, 09:46). Viết trước khi chạy. Mẫu: danh sách lệnh dao động mạnh bỏ 2021 (S0+A DD60 ≥ 3,0: 293 lệnh; Bản 4 ≥ 2,5: 277 lệnh; 20261210_dao_dong_so_dinh/out), ngày tham chiếu = ngày tín hiệu (cột sig).
## Tin (công bố trong 30 ngày lịch TRƯỚC ngày tín hiệu, không tính chính ngày đó)
- TỐT: cổ tức tiền / cổ phiếu (events_doanh_nghiep.csv); nội bộ/cổ đông lớn đăng ký MUA (giao_dich_noi_bo.csv); BCTC quý có LNST > 0 và tăng so với cùng quý năm trước (financials/bctc_quy.csv, ngày = ngay_tao, thiếu thì ngay_cong_bo; chỉ có từ 2018).
- XẤU / CUNG CỔ PHIẾU: phát hành cổ phiếu, phát hành riêng lẻ, quyền mua, niêm yết bổ sung; nội bộ/cổ đông lớn đăng ký BÁN; BCTC quý lỗ hoặc LNST giảm so với cùng kỳ.
- TRUNG TÍNH: mọi sự kiện khác trong events_doanh_nghiep.csv (đại hội cổ đông, thay đổi niêm yết, khác, ...).
- Nhóm lệnh: KHÔNG TIN (không có tin nào kể cả trung tính) / CHỈ TỐT / CHỈ XẤU / CẢ TỐT LẪN XẤU / CHỈ TRUNG TÍNH.
## Hai cách tính
- A (mọi năm 2013–26): chỉ sự kiện + nội bộ, KHÔNG dùng BCTC. Giai đoạn 2013–19 / 2020–26.
- B (2018–26, có BCTC): giai đoạn 2018–19 / 2020–26.
## "Phân biệt được" khi
So CHỈ TỐT với KHÔNG TIN, và CHỈ XẤU với KHÔNG TIN: chênh lãi TB |t| ≥ 3 cả kỳ, CÙNG CHIỀU ở 2 giai đoạn, ở CẢ 2 chiến lược. Chiều không định trước (Chan 2003, Mỹ: biến động không tin → đảo chiều; có tin → đi tiếp — ngược giả thuyết của anh). Ghi thêm % thắng lớn / thua lớn mỗi nhóm. Độ nhạy: cửa sổ 60 ngày (chỉ báo cáo).
Đạt → chạy khung tài khoản (chặn / 50% vốn nhóm xấu) có placebo theo luật chung 11/12. Không đạt → dừng. Phép thử thứ ~46.
