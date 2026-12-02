# Data giá chứng khoán VN — xuất cho kiểm tra "công thị trường"

Xuất ngày 2026-11-26. Repo PUBLIC, chỉ chứa file giá — KHÔNG có key/token.

## data/VNINDEX.csv
VN-Index giá ngày. Cột: date,open,high,low,close,volume (giá điểm, volume cổ phiếu).
Phạm vi: **2012-01-03 → 2026-11-26** (gộp 2 nguồn: backfill VCI đến 13/11 + price_db hàng ngày đến 26/11).
Lưu ý: yêu cầu từ 28/07/2000 nhưng KHÔNG có nguồn local nào có data trước 2012 — chỉ xuất được từ 2012.

## data/stocks/<MA>.csv
Giá ngày của từng mã, từ price_db (`/data/.hermes/scripts/price_db`) — dữ liệu fetch từ KBS API,
cập nhật hằng ngày (cron 19:30). Cột: date,open,high,low,close,volume.
- **341 mã** — toàn bộ mã còn trong universe KBS.
- Lịch sử bắt đầu **2020-01-01** (giới hạn của nguồn KBS, không phải 2000).
- **30 mã bị KBS gỡ khỏi universe từ 26/11/2026** (small/mid cap) nên KHÔNG có trong xuất này:
  ELE HOA KCJ NAM RHC SEC SFD SFE TLC TLE TTJ TWG VCH VCV VHI VKP VNN VPK VPM VRO WCT WGC XTL YEN ZGC ZIG ZJL ZNG ZPC ZTC.
- **Mã hủy niêm yết: KHÔNG có** — price_db chỉ chứa mã đang trong universe hiện tại của KBS.
- Điều chỉnh chia tách/cổ tức: update_price_db có logic phát hiện corporate action (|Δclose| > 10% → fetch lại full)
  nhưng KHÔNG có nhãn cột nào xác nhận từng dòng đã điều chỉnh. Người kiểm tra nên tự cross-check
  các ngày cổ_div/split với giá để tránh lệch cơ sở.

## data/v6_signals.csv
Lịch sử tín hiệu V6 đã phát: date,symbol (mỗi dòng 1 tín hiệu mua, chon=1).
Phạm vi: **2026-11-13 → 2026-11-25** (hệ V6 mới bắt đầu chạy từ 13/11/2026) — 17 tín hiệu.


## Update 2026-11-27: dữ liệu toàn thị trường (thêm 4 nhóm file)

- `universe_history.csv`: 1521 mã ({'dang_giao_dich': 1295, 'huy_dang_ky_gd': 97, 'chuyen_san': 65, 'huy_bat_buoc': 64}) — nguồn Vietstock corporateaz API + 30 mã KBS gỡ.
  first_date/last_date lấy từ data thật; mã không fetch được data để trống.
- `stocks_delisted/`: 159 file (226 mã hủy/chuyển từ Vietstock + 30 mã KBS gỡ; 94 mã VCI không serve giá → chỉ có trong universe).
  Giá 2020-01-01 → phiên cuối (VCI).
- `stocks_long/`: 1426 file, lịch sử từ ~2007-11-15 (hoặc ngày GD đầu) → 2026-11-26 (raw VCI gap-chart API, countBack=10000).
- `corporate_actions.csv`: 9998 sự kiện / 1237 mã (ex_date, type, ratio). Type: DIV=co_tuc_tien, ISS=phat_hanh_quyen hoặc cổ tức bằng cổ phiếu (VCI không phân biệt rõ 2 loại trong event_code).
  GIỚI HẠN: nguồn là VCI events, chỉ trả ~50 sự kiện gần nhất/mã — với mã ít sự kiện có thể phủ sâu; mã nhiều giao dịch nội bộ sẽ chỉ có từ ~2022 trở lại. KHÔNG phải lịch sử đầy đủ 2020-2026.
- 95 mã không fetch được giá nào (niêm yết mới chưa GD, hoặc VCI rỗng): xem universe_history first_date trống.

**Điều chỉnh giá (README quan trọng):** giá stocks_long/stocks_delisted từ VCI gap-chart ("gap-chart" = bỏ gap cổ tức/split) — so khớp giá hiện tại với price_db KBS là khớp, tức có dấu hiệu đã điều chỉnh. NHƯNG không có nhãn điều chỉnh từng dòng — để kiểm tra chính xác, đối chiếu với corporate_actions.csv (đặc biệt 71 mã có phiên nhảy >15,5%).

# Update 2026-12-02: dữ liệu cho danh mục chiến lược (yêu cầu của Claude — NHO_HERMES_LAY_DU_LIEU_20261202.md)

## D1 — BCTC + ngày công bố

### D1a: `financials/bctc_quy.csv`, `financials/bctc_nam.csv` (2018→nay, CÓ ngày công bố)
- Nguồn: VCI IQ raw API `https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/{sym}/financial-statement` (GET, section=INCOME_STATEMENT/BALANCE_SHEET/CASH_FLOW) + `.../statistics-financial` (số cp). Ngày lấy: 2026-12-02.
- Bao phủ: 1.781/1.873 mã có dữ liệu (95,1%); mã còn lại VCI trả `data:null` vĩnh viễn (phần lớn UPCoM/mã hủy NY không có BCTC trên VCI) — liệt kê `financials/errors.txt`.
- Khoảng thực có: quý 2018Q1→2026Q3; năm 2018→2025. Mã niêm yết sau 2018 chỉ có từ kỳ trước niêm yết gần nhất.
- % mã có ≥1 quý theo năm: 2018-2025 ~66-68%, 2026 65% (đến Q3).
- publicDate: 0 quý thiếu. **CẢNH BÁO CHẤT LƯỢNG NGÀY:** `ngay_cong_bo` (publicDate VCI) đôi khi TRỄ so với ngày công bố thật — HPG 2026Q2 thật 30/07 (file CBTT `20260730-hpg-bctc...`), publicDate 03/09. `ngay_tao` (createDate VCI) sát thật hơn (HPG Q3/2026=29/10 khớp CBTT hoaphat.com.vn, Q2=30/07, Q4/2025=30/01 khớp). CSV ghi cả 3 cột (ngay_tao, ngay_cong_bo, ngay_cap_nhat) — tự chọn ngày khi dựng event; ~2% quý thiếu ngay_tao.
- Đơn vị: VND. Mapping field từng mã (title → cột) lưu `financials/raw/{ma}.json` (đơn vị trong raw = gốc VCI).
- Giới hạn: KHÔNG có trước 2018 từ nguồn này; loi_nhuan_gop trống với ngân hàng/bảo hiểm (cấu trúc BCTC khác — bank doanh_thu = tổng thu nhập hoạt động isb38, BH = doanh thu phí thuần isi105).

### D1b: `financials/bctc_quy_truoc2018.csv`, `financials/bctc_nam_truoc2018.csv` (2004/2007–2017, KHÔNG ngày công bố)
- Nguồn: CafeF AJAX `https://m.cafef.vn/du-lieu/Ajax/PageNew/FinanceReport.ashx` (Type=1 KQKD, Type=2 CDKT; ReportType=QUY/NAM; EndDate `3-2026`/`2026`). Ngày lấy: 2026-12-02.
- Khoảng thực có: quý 2007Q1→2017Q4; năm 2004→2017.
- **KHÔNG CÓ NGÀY CÔNG BỐ** — nguồn không cung cấp; lưu riêng theo yêu cầu, KHÔNG trộn với D1a; không tạo ngày ước tính (không tự chế). Nếu cần ngày giả định theo hạn luật định, tự tính ngoài file này.
- Đơn vị: **NGÀN ĐỒNG** (đối chiếu chéo: CafeF = VCI/1000 chính xác trên HPG 2026Q3, 2017Q4).
- Giới hạn: ngân hàng KHÔNG có (endpoint trả lỗi cho VCB — trang ngân hàng CafeF không dùng bảng này); LCTT server trả Value=null → dòng tiền trống ở bộ này (chỉ có từ 2018, trong D1a); mã không có dữ liệu: `financials/errors_cafef.txt` (no_data).
- Bảo hiểm: doanh_thu=ThuPhiBaoHiem, loi_nhuan_gop=LoiNhuanBaoHiem, LNST=NetIncome (BVH 2017 ~303 tỷ — trông thấp so với LNST hợp nhất công bố, cần verify với BCTC gốc trước khi dùng).

## D9 — mã hủy niêm yết trước 2022 + giá ngày
- Có giá: `stocks_delisted/*.csv` (giá 2020-01-01→phiên cuối, VCI — xem phần 27/11 ở trên).
- 62 mã hủy (trước 2022) KHÔNG tìm được giá trên MỌI nguồn khả dụng: VCI gap-chart 0/62 (rỗng), KBS data_day 0/62 (pipeline verify đúng qua HPG 200), MSN chỉ có ~1 năm gần nhất (không phải quá khứ). Danh sách: `stocks_delisted/_missing_before2022.txt`.
- Kết luận: **KHÔNG CÓ QUÁ KHỨ** cho 62 mã này — nguồn giá không giữ dữ liệu; không nội suy.

## D2 — rổ chỉ số ETF
- (đang thu thập — cập nhật sau)
