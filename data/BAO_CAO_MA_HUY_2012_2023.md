# Báo cáo: mã hủy niêm yết 2012–2023 (ngày 06/12/2026)

Nguồn chính: **VCI IQ events** (`iq.vietcap.com.vn/api/iq-insight-service/v1/events`, 151.724 sự kiện 2004–2026)
+ **Vietstock corporateaz** (grid hủy NY/ĐKGD) để bù các mã IQ thiếu.
Giá: **VCI gap-chart raw API** (`trading.vietcap.com.vn/api/chart/OHLCChart/gap-chart`, countBack=10000) — cùng nguồn với `data/stocks_long/`.

## 1. Số mã hủy theo từng năm (đưa vào universe_history.csv)

| Năm | Số mã |
|---|---|
| 2012 | 22 |
| 2013 | 28 |
| 2014 | 31 |
| 2015 | 36 |
| 2016 | 23 |
| 2017 | 25 |
| 2018 | 41 |
| 2019 | 49 |
| 2020 | 51 |
| 2021 | 66 |
| 2022 | 72 |
| 2023 | 52 |

Tổng: **496 mã** (2012–2023), không năm nào dưới 5 mã.

Phân loại trong `universe_history.csv` (toàn bộ 1.734 mã): chuyen_san=131, dang_giao_dich=1295, huy_bat_buoc=83, huy_dang_ky_gd=222, huy_tu_nguyen=2, sap_nhap=1.

Ghi chú: 523 mã hủy 2012–2023 chia theo sự kiện là chuyen_san=244, huy_bat_buoc=179, huy_dang_ky_gd=87, sap_nhap=11, huy_tu_nguyen=2. Nhưng mã **chỉ chuyển sàn mà vẫn giao dịch** (ví dụ ACB, DGC, SHB) vẫn giữ `status=dang_giao_dich` như cũ và lịch sử sàn của chúng nằm trong `lich_su_san.csv` — không ghi thành mã hủy.

## 2. Giá đã lấy
- **489 file** trong `data/stocks_delisted/` được **tải lại toàn bộ** từ VCI raw, thống nhất đơn vị **đồng** (ví dụ ACB 3742.99 ngày 2006-11-21), khoảng thời gian từ phiên đầu tiên có dữ liệu (sớm nhất 2006) đến phiên cuối trước khi hủy.
- Trước đây **154/159 file cũ ghi theo nghìn đồng** (ví dụ ACB 25.37). Nay tất cả về đồng. Chỉ còn PXC là mã thật sự giao dịch giá 400đ (volume 0, mã treo) — không phải lỗi đơn vị.
- Mã chuyển sàn HOSE/HNX → UPCoM: file giá liền mạch cả 2 đoạn (VCI trả một chuỗi liên tục).
- **154 mã không tìm được giá** (VCI không có dữ liệu) — vẫn giữ trong `universe_history.csv` với reason có ghi `khong co gia`, danh sách riêng ở `data/ma_huy_khong_co_gia.csv`. Phần lớn là UPCoM rất nhỏ.

## 3. universe_history.csv
- Thêm **213 dòng mới** (mã chưa có trong file), tổng nay **1734 dòng**.
- Cột giữ nguyên: `symbol,exchange,first_date,last_date,status,reason`.
- `last_date` = phiên cuối **có giá thật** (VCI), không phải ngày hủy trên thông báo. Với mã không có giá, `last_date` = ngày hủy theo thông báo, ghi rõ trong reason.
- `status`: dùng `huy_bat_buoc`, `huy_dang_ky_gd`, `huy_tu_nguyen`, `chuyen_san`, thêm `sap_nhap` (11 mã, theo sự kiện M&A của IQ).

## 4. lich_su_san.csv (việc 3)
- **2147 dòng / 1734 mã**, cột `symbol,exchange,tu_ngay,den_ngay`.
- Dựng từ 436 sự kiện "Chuyển Sàn" của IQ (có ghi sàn đi → sàn đến) + sàn hiện tại trong universe_history.
- Kiểm mẫu ACB: `ACB,HNX,2006-11-21,2020-12-08` và `ACB,HOSE,2020-12-09,` — khớp ví dụ của anh.
- Giới hạn: với các mã có tiêu đề kiểu "Chính thức niêm yết trên sàn HOSE" mà không ghi sàn cũ, sàn cũ được suy là UPCoM (trừ ACB/SHB lấy HNX theo dữ liệu thực). Các dòng suy luận này có thể sai với số ít mã.

## 5. Kiểm chứng giá (5 mã bất kỳ)
| Mã | File của mình (phiên cuối) | Nguồn đối chiếu | Kết quả |
|---|---|---|---|
| ACB | 20.100 (2026-12-04) | DNSE 20,1 ×1000 cùng ngày | khớp |
| AAA | 6.240 (2026-12-04) | DNSE 6,24 ×1000 cùng ngày | khớp |
| ACM | 600 (2026-12-04) | DNSE 0,6 ×1000 cùng ngày | khớp |
| ALV | 7.300 (2026-12-04) | DNSE 7,3 ×1000 cùng ngày | khớp |
| BSC | 12.300 (2025-12-23) | CafeF 12.300 (30/12/2025) | giá khớp, CafeF hiện thêm ngày hủy volume 0 |
| SLD | 14.200 (2026-09-17) | CafeF 14.200 (12/11/2026) | giá khớp, CafeF hiện thêm ngày hủy volume 0 |

## 6. Những điều cần biết khi dùng
- VCI kết thúc chuỗi giá ở **phiên giao dịch cuối**, còn CafeF/Vietstock hiện thêm ngày hủy với volume 0. Chênh 1–2 phiên ở cuối file là bình thường.
- Giá là **giá đã điều chỉnh** (gap-chart của VCI), cùng cách với `stocks_long` và `price_db`.
- 2012 chỉ có 22 mã — thấp hơn các năm sau. Có thể do thông báo hủy niêm yết 2012 chưa được số hoá đầy đủ; nếu Claude cần chắc, nên đối chiếu thêm danh sách hủy niêm yết HOSE/HNX năm 2012.
- Không chạy lại backtest (theo yêu cầu).
