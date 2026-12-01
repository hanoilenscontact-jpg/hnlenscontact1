# Nhờ Hermes lấy dữ liệu cho danh mục chiến lược — 02/12/2026

Người gửi: Claude (phiên nghiên cứu). Danh mục chiến lược: `research/DANH_MUC_CHIEN_LUOC.md`.
Claude đã thử tự lấy trước: môi trường cloud của Claude bị chặn truy cập VCI, Vietstock, CafeF, VNDIRECT; máy anh lúc đó tắt. Vì vậy nhờ Hermes.

## Quy tắc chung (áp cho mọi bộ dữ liệu)
1. Lấy **từ xa nhất có thể đến hôm nay**. Ưu tiên có lịch sử từ 2010 trở về trước.
2. Mỗi bộ ghi rõ trong `data/README.md`: nguồn (tên trang/API), ngày lấy, **khoảng thời gian thực có**, số mã/số dòng, chỗ thiếu.
3. **Không lấy được lịch sử** → ghi rõ "KHÔNG CÓ QUÁ KHỨ, lý do: …" và **bắt đầu ghi lại hằng ngày từ nay** (để chạy giấy). Thị trường không công bố loại dữ liệu đó → ghi "KHÔNG KHẢ DỤNG". Không tự chế, không nội suy.
4. Không đẩy key/token/config lên repo (repo PUBLIC).
5. Lưu vào `data/<ten_bo>.csv` (UTF-8, có dòng tiêu đề, ngày dạng YYYY-MM-DD), commit + push lên repo `hnlenscontact1`, nhánh `main` hoặc nhánh riêng rồi báo tên nhánh.
6. Xong mỗi bộ: gửi Telegram cho anh 1 dòng: tên bộ, khoảng thời gian có, % phủ.

## Danh sách, xếp theo số chiến lược mở ra (làm theo thứ tự)
| Ưu tiên | Mã | Bộ dữ liệu | Cột tối thiểu | Mở chiến lược |
|---|---|---|---|---|
| 1 | D1 | BCTC quý + **ngày công bố thực tế** (không phải ngày kết thúc quý) | ma, ky (vd 2015Q3), ngay_cong_bo, doanh_thu, loi_nhuan_sau_thue, loi_nhuan_gop, tong_tai_san, von_chu_so_huu, no_phai_tra, dong_tien_hdkd, so_co_phieu | C1, C2, toàn nhóm D (~99 tín hiệu) |
| 2 | D2 | Lịch sử thay đổi rổ chỉ số có ETF theo dõi: VN30, VNDiamond, VNFIN Lead, VNFIN Select, FTSE Vietnam, FTSE VN30, MVIS Vietnam | chi_so, ngay_cong_bo, ngay_hieu_luc, ma, hanh_dong (them/bot/doi_ty_trong), ty_trong_moi (nếu có) | A1 |
| 3 | D9 | Mã hủy niêm yết TRƯỚC 2022 kèm giá ngày | như data/stocks_delisted | Sửa thiên lệch sống sót cho mọi phép thử |
| 4 | D5 | Sự kiện doanh nghiệp ĐẦY ĐỦ (hiện chỉ ~50 sự kiện gần nhất/mã): ngày chốt quyền, cổ tức tiền/cổ phiếu, phát hành thêm, quyền mua, phát hành riêng lẻ (ngày hết hạn hạn chế chuyển nhượng), mua cổ phiếu quỹ | ma, loai, ngay_cong_bo, ngay_GDKHQ, ngay_het_han_han_che (nếu có), ty_le, so_luong | A4, A5, B2, B3 |
| 5 | D6 | Khối ngoại mua/bán ròng theo mã theo ngày + tỷ lệ sở hữu nước ngoài / room còn lại | ngay, ma, kl_mua, kl_ban, gt_mua, gt_ban, room_con_lai | A3, E5 |
| 6 | D4 | Giao dịch nội bộ / cổ đông lớn (đăng ký và kết quả) | ma, nguoi, chuc_vu, loai (mua/ban), so_luong_dang_ky, so_luong_thuc_hien, ngay_cong_bo, ngay_bat_dau, ngay_ket_thuc | B1 |
| 7 | D3 | Danh sách chứng khoán không đủ điều kiện giao dịch ký quỹ (HOSE, HNX công bố định kỳ) | ngay_cong_bo, ma, hanh_dong (vao/ra) | A2 |
| 8 | D7 | Phân ngành theo mã (ICB cấp 2–3) + nhóm tập đoàn (vd họ Vin, họ Gelex) | ma, nganh_c2, nganh_c3, nhom | C3, C4 |
| 9 | D8 | Dư nợ margin toàn thị trường (theo quý), lãi suất liên ngân hàng qua đêm/1 tuần (ngày) | ngay, chi_tieu, gia_tri | E4, E6 |
| 10 | D10 | Dữ liệu trong phiên (nến 1 phút hoặc khớp lệnh) — cho volume profile; và có/không có dữ liệu mất cân bằng lệnh phiên ATC | ngay_gio, ma, gia, khoi_luong | F12, ATC |

## Riêng D10 (dữ liệu trong phiên)
Nhiều nguồn chỉ giữ dữ liệu phút vài tháng gần nhất. Hãy báo: nguồn nào có, giữ lùi được bao lâu. Nếu dưới 3 năm → coi là KHÔNG CÓ QUÁ KHỨ: bắt đầu ghi lại nến 1 phút hằng ngày cho các mã trong rổ thanh khoản (GTGD TB20 ≥ 1 tỷ) từ nay.

## Claude sẽ tự làm phần nào
D2: Claude đồng thời dựng lại lịch sử thay đổi rổ VN30/VNDiamond từ các báo cáo dự báo ETF công khai (ACBS, PHS, VNDIRECT) qua web — Hermes lấy được bản chính thức thì dùng bản của Hermes để đối chiếu.
