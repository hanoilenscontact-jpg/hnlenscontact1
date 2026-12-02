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
- `so_co_phieu` — CÁCH ĐIỀN: ưu tiên statistics-financial; quý thiếu (là do VCI thiếu hẳn kỳ đó, vd HPG 2022Q1) điền từ **bsa80 (Vốn góp)/10.000** trong bảng CDKT cùng quý (dữ liệu thật, KHÔNG nội suy), trừ cổ phiếu quỹ nếu có; cột `nguon_so_cp` = stat | bctc_vongop. Sau điền: quý còn thiếu **275/40.499 (0,68%)** — mỗi quý phủ 98,4–99,8% (2021Q2 99,4%, 2022Q1 99,4%); năm còn thiếu **484/12.626 (3,83%)**. Lưu ý: giá trị statistics-financial theo quý có chỗ bị lệch kỳ (HPG 2021Q1: stats 4,47 tỷ cp, bsa80 đúng 3,31 tỷ cp) — nếu cần chính xác cho PEAD nên đối chiếu bsa80.
- Giới hạn: KHÔNG có trước 2018 từ nguồn này; loi_nhuan_gop trống với ngân hàng/bảo hiểm (cấu trúc BCTC khác — bank doanh_thu = tổng thu nhập hoạt động isb38, BH = doanh thu phí thuần isi105).

#### Kiểm tra chất lượng D1a (02/12/2026, đối chiếu tin CBTT gốc — 3 điểm BẮT BUỘC đọc trước khi dùng cho PEAD)
1. **Số liệu là BCTC HỢP NHẤT, không phải công ty mẹ.** Đã verify: VNM 2026Q3 LNST 2.962,2 tỷ = tin "LNST hợp nhất 2.962 tỷ" (doanh thu gộp 18.472 vs thuần 18.465 — khớp logic); VNM Q4/2025 2.827,2 tỷ + DT 17.045,4 tỷ = tin khớp tuyệt đối; MWG 2026Q3 3.521,1 tỷ = tin "LNST hợp nhất 3.521 tỷ"; HPG 2026Q3 8.265 tỷ; BFC 2026Q1 DT khớp tin "BCTC hợp nhất". `loi_nhuan_sau_thue` = isa20 (toàn thể). isa22 = phần của cổ đông công ty mẹ (nằm trong hợp nhất), KHÔNG có bảng "công ty mẹ riêng" trên endpoint này.
2. **Quý 4 là số CÔNG BỐ LẦN ĐẦU (chưa kiểm toán).** 9.207 dòng Q4 (1.310 mã), ngay_tao tháng 1–2 năm sau; HPG 2018Q4/2019Q4: ngay_cap_nhat = ngay_tao (dòng Q4 KHÔNG bị ghi đè sau kiểm toán — số kiểm toán chỉ vào dòng NĂM, 2018Y updateDate 19/03). Đối chiếu: HPG Q4/2025 3.888,3 tỷ = tin vietstock 30/01/2026; VNM Q4/2025 2.827 tỷ ✓. Hệ quả: tổng 4 quý ≠ BCTC năm kiểm toán khi có điều chỉnh — muốn số kiểm toán dùng dòng ky=YYYYY.
3. **Nhãn quý của D1a theo QUÝ LỊCH; mã có năm tài chính khác 31/12 → nhãn LỆCH so với CafeF và một số báo cáo.** Đã xác định: HSG, SLS dùng niên độ tài chính kết thúc 30/09 → CafeF gắn nhãn quý theo NĐTC (CafeF "2019Q1" = quý Oct–Dec/2018), VCI gắn theo quý lịch (2018Q4). Giá trị số đúng, chỉ khác nhãn. Danh sách mã: `financials/nam_tai_chinh_khac.csv`.

### D1d: `financials/nam_tai_chinh_khac.csv` — mã có năm tài chính KHÔNG kết thúc 31/12
- Phương pháp: đối chiếu chéo LNST từng quý giữa **CafeF** (`cafef_quy_full.csv`, nhãn quý theo NĐTC) và **VCI** (D1a, nhãn quý theo lịch), thử lag −2..+2 quý, lấy lag khớp cao nhất (ngưỡng khớp 0,15% hoặc 1.000 VND), yêu cầu ≥6 cặp; lag→tháng kết thúc NĐTC. Đây là suy ra từ dữ liệu, không phải đọc từ BCTC gốc.
- 24 mã trong file: **3 xác minh độc lập** (HSG 1/10–30/9, SLS 1/7–30/6, TCH 1/4–31/3 — có nguồn ngoài), **11 theo dữ liệu nhưng CHƯA xác minh độc lập** (CAP, CCC, FIR, GLT, HLA, IDV, KTS, MHL, SBD, SFC, TIX), **10 chưa xác minh** (CMG, CRV, HID, HIG, HVG, ITD, LSS, SBT, SJ1, VDL — tín hiệu yếu; riêng **SBT có xung đột**: đối chiếu gợi ý 30/6 nhưng công ty dùng nhãn "niên độ 2024-2025" + ĐHĐCĐ thường niên 06/12 → cần xác minh BCTC gốc).
- Cột: ma, thang_ket_thuc_ndtc, giai_doan_du_lieu (khoảng năm có cặp khớp — KHÔNG phải giai đoạn áp dụng pháp lý), lag_quy, khop (số cặp khớp/tổng), trang_thai, nguon_goc.
- GIỚI HẠN: chỉ xác định được cho mã có đồng thời dữ liệu CafeF + VCI 2018+; **các mã chỉ có một nguồn (hoặc dữ liệu trước 2018) → KHÔNG xác định được, không đưa vào file** (danh sách trống, không suy đoán). Không xác định được giai đoạn 2007–2017 (thiếu nguồn đối chiếu) và không xác định được mã nào đổi NĐTC giữa chừng trừ khi thấy rõ trong cột giai_doan_du_lieu.

### D1c: `financials/chi_so_nam.csv` — chỉ số tài chính THEO NĂM (CafeF)
- Nguồn: `https://m.cafef.vn/du-lieu/Ajax/PageNew/GetDataChiSoTaiChinh.ashx` (ReportType=NAM, TypeIndicator=EPS). 169.432 dòng / 1.630 mã / 2001→2026.
- Cột: ma, nam, chi_so (EPS, BV, PE, ROA, ROE, ROS, DAR, GOS), gia_tri. Đơn vị: EPS và BV = nghìn đồng/cp; PE = lần; ROA/ROE/ROS/GOS = %; DAR = %.
- **CHỈ CÓ EPS THEO NĂM, KHÔNG CÓ EPS THEO QUÝ** — endpoint quý không được CafeF phục vụ (mọi kỳ trả Quater=0); trang "chi tiết tính EPS" của CafeF là Blazor render client, không có API.
- EPS năm trước 2018: 10.830 dòng (dùng được để tính chuẩn lịch sử dài, KHÔNG dùng để tính std 8 quý).
- CẢNH BÁO: vài giá trị bất thường ở năm rất cũ (vd HPG 2006 EPS 239,76 nghìn — sai rõ ràng) — lọc thêm khi dùng; 8 dòng năm rác (<2000) đã bỏ.

### D1b: `financials/bctc_quy_truoc2018.csv`, `financials/bctc_nam_truoc2018.csv` (2001–2017, KHÔNG ngày công bố)
- Nguồn: CafeF AJAX `https://m.cafef.vn/du-lieu/Ajax/PageNew/FinanceReport.ashx` (Type=1 KQKD, Type=2 CDKT; ReportType=QUY/NAM; EndDate `3-2026`/`2026`). Ngày lấy: 2026-12-02.
- Khoảng thực có: quý 2003Q1→2017Q4 (28.343 dòng, 1.255 mã); năm 2001→2017 (11.738 dòng, 1.607 mã). Độ phủ: doanh_thu 99,2% (quý)/98,0% (năm), LNST và tổng tài sản 100%.
- **KHÔNG CÓ SỐ CỔ PHIẾU VÀ KHÔNG CÓ EPS THEO QUÝ** — CafeF FinanceReport chỉ trả 6 chỉ tiêu (doanh thu, giá vốn, LN gộp, LN trước/sau thuế, LN cty mẹ) + CDKT 5 chỉ tiêu (TS ngắn hạn, tổng TS, nợ ngắn, tổng nợ, VCSH); không có vốn góp/cp lưu hành/EPS. Do đó KHÔNG tính được EPS quý trước 2018 từ bộ này. EPS năm trước 2018 thì có, xem D1c.
- **KHÔNG CÓ NGÀY CÔNG BỐ** — nguồn không cung cấp; lưu riêng theo yêu cầu, KHÔNG trộn với D1a; không tạo ngày ước tính (không tự chế). Nếu cần ngày giả định theo hạn luật định, tự tính ngoài file này.
- Đơn vị: **NGÀN ĐỒNG** (đối chiếu chéo: CafeF = VCI/1000 chính xác trên HPG 2026Q3, 2017Q4).
- Giới hạn: ngân hàng KHÔNG có (endpoint trả lỗi cho VCB — trang ngân hàng CafeF không dùng bảng này); LCTT server trả Value=null → dòng tiền trống ở bộ này (chỉ có từ 2018, trong D1a); mã không có dữ liệu: `financials/errors_cafef.txt` (no_data).
- Bảo hiểm: doanh_thu=ThuPhiBaoHiem, loi_nhuan_gop=LoiNhuanBaoHiem, LNST=NetIncome (BVH 2017 ~303 tỷ — trông thấp so với LNST hợp nhất công bố, cần verify với BCTC gốc trước khi dùng).

## D9 — mã hủy niêm yết trước 2022 + giá ngày
- Có giá: `stocks_delisted/*.csv` (giá 2020-01-01→phiên cuối, VCI — xem phần 27/11 ở trên).
- 62 mã hủy (trước 2022) KHÔNG tìm được giá trên MỌI nguồn khả dụng: VCI gap-chart 0/62 (rỗng), KBS data_day 0/62 (pipeline verify đúng qua HPG 200), MSN chỉ có ~1 năm gần nhất (không phải quá khứ). Danh sách: `stocks_delisted/_missing_before2022.txt`.
- Kết luận: **KHÔNG CÓ QUÁ KHỨ** cho 62 mã này — nguồn giá không giữ dữ liệu; không nội suy.

## D2 — rổ chỉ số ETF (lịch sử thay đổi)
- File: `index_baskets/index_changes.csv` (182 dòng thay đổi, mỗi dòng = 1 mã them/bot trong 1 đợt) + `index_baskets/README.md` (chi tiết nguồn, giới hạn từng chỉ số).
- Chi phối: VN30 111 dòng (30 đợt rà soát bán niên kỳ 2/2012 → kỳ 2/2026, nguồn tin HOSE công bố trên báo chí + 1 đợt BSR chuyển sàn 05/2026); VNDiamond 26 dòng (14 đợt 05/2021→11/2026); VNFIN Lead 4; VNFIN Select 8; FTSE Vietnam 29 dòng (chỉ 2 kỳ có chi tiết: Sep 2025, Sep 2026); MVIS 4 (Q2/2020 số lượng, Q2/2026 MarketVector Vietnam Local).
- NGÀY LẤY: 2026-12-02 (research web, subagent; 182 dòng đều có URL nguồn).
- Giới hạn (đã xác minh, KHÔNG tự chế): FTSE Vietnam trước 09/2025 — notice FTSE Russell có file xlsx đính kèm nhưng không đọc được nội dung; FTSE VN30 (FIVNM30) — không tìm thấy nguồn công khai từng đợt; MVIS 2011–2026 — thông báo chỉ nêu số lượng không nêu mã; VNDiamond 2020/kỳ I+III-2021, VNFIN Lead 2023–2026, VNFIN Select ngoài 05/2022 — chỉ có báo cáo dự báo CTCK, chưa tìm kết quả chính thức. `ty_trong_moi` để trống toàn bộ (báo chí chỉ có ước tính CTCK — không đưa số ước tính). Một số ô ngày trống do nguồn không ghi; ngày hiệu lực VN30 kỳ 2/2016 suy ra từ quy tắc thứ-Hai-thứ-4 của tháng (ghi chú trong index_baskets/README.md để đối chiếu).
- Claude đang dựng đối chiếu từ báo cáo dự báo ETF (ACBS/PHS/VNDIRECT) — dùng bản này để cross-check.

## D5 — sự kiện doanh nghiệp (đầy đủ lịch sử)
- File: `data/events_doanh_nghiep.csv` — **150.004 dòng, 2.151 mã, 2004-01-09 → 2026-12-01**. Nguồn: VCI IQ `https://iq.vietcap.com.vn/api/iq-insight-service/v1/events` (feed toàn thị trường, phân trang, size=5000, 31 trang, 151.601 bản ghi gốc). Ngày lấy: 2026-12-02.
- Cột: ma, loai, ngay_cong_bo (publicDate), ngay_GDKHQ (exrightDate), ngay_het_han_han_che, ty_le (exerciseRatio — tỷ lệ so mệnh giá; 0,1 = 10%), so_luong, event_code, tieu_de (tiêu đề gốc tiếng Việt), record_date (ngày ĐKCC), gia_tri_tren_cp (VND/cp với cổ tức tiền), ngay_phat_hanh (issueDate), nguon.
- Phân loại (`loai`): co_tuc_tien 18.266 · co_tuc_co_phieu 2.712 · quyen_mua 2.342 · phat_hanh_co_phieu 3.864 · phat_hanh_rieng_le 3.151 · niem_yet_bo_sung 4.254 · niem_yet_thay_doi 3.066 · giam_niem_yet 1.746 · niem_yet_moi 1.546 · huy_dinh_chi_giao_dich 911 · chuyen_san 448 · mua_ban_sap_nhap 37 · dai_hoi_co_dong 24.218 · giao_dich_co_dong_lon 76.810 · khac 6.633.
- Độ phủ ngày: 100% có ngay_cong_bo; với nhóm cổ tức/quyền mua, **97% có ngay_GDKHQ** (2.807 dòng thiếu, chủ yếu sự kiện rất cũ).
- GIỚI HẠN: (1) `ngay_het_han_han_che` chỉ có **3 dòng** — feed VCI gần như không phát hành trường này, chỉ 4 tiêu đề nhắc "hạn chế chuyển nhượng"; (2) `so_luong` chỉ điền khi tiêu đề ghi số rõ ràng (5.502 dòng), phần còn lại để trống — KHÔNG suy ra từ tỷ lệ; (3) **mua cổ phiếu quỹ không có mã sự kiện riêng** — chỉ 7 dòng lẻ trong "khac"; (4) 76.810 dòng `giao_dich_co_dong_lon` nằm trong file này nhưng thuộc phạm vi D4 (feed dùng chung) — khi làm D4 sẽ cắt riêng; (5) 1.597 bản ghi trùng bị loại khi dedupe (cùng mã + mã sự kiện + tiêu đề + ngày công bố).
- So với bộ cũ (VCI cap ~50 sự kiện/mã): bộ này không cap, chiều sâu tới 2004.


## D6 — khối ngoại mua/bán ròng theo ngày + room (2018-08 → nay)
- Nguồn: VNDIRECT FisFin API `https://api-finfo.vndirect.com.vn/v4/foreigns?q=code:<MA>&size=1000&page=N&sort=tradingDate:asc` (public, không cần key). Ngày lấy: 2026-12-02.
- File: `data/khoi_ngoai/khoi_ngoai_<NĂM>.csv` (2018…2026). Tổng **3.267.535 dòng, 1.811 mã**, 2018-08-30 → 2026-12-02.
- Cột: ngay, ma, kl_mua, kl_ban, kl_rong, gt_mua, gt_ban, gt_rong (VND), room_con_lai, room_tong (cổ phiếu), san.
- Số dòng theo năm: 2018 125.439 (từ 30/08) · 2019 378.417 · 2020 397.855 · 2021 406.951 · 2022 404.777 · 2023 400.260 · 2024 401.882 · 2025 399.987 · 2026 351.967 (đến 02/12).
- GIỚI HẠN: (1) **KHÔNG CÓ QUÁ KHỨ trước 2018-08-30** — API VNDIRECT bắt đầu từ đó; yêu cầu 2015→nay chỉ đáp ứng được từ 08/2018. Không tìm thấy nguồn công khai khác có khối ngoại theo ngày trước 2018 (đã thử VCI IQ, KBS, TCBS, CafeF: không có endpoint lịch sử). (2) `room_con_lai` là room còn lại tại ngày giao dịch; 1,2% dòng có room_con_lai > room_tong (điều chỉnh room của nguồn) — giữ nguyên, không sửa. (3) 62 mã không trả dữ liệu (mã hủy niêm yết/UPCoM ít giao dịch nước ngoài) — danh sách trong `data/khoi_ngoai/_empty.txt`. (4) Chưa có tỷ lệ sở hữu nước ngoài (%) trực tiếp — tính được từ room: %SHNN = (room_tong − room_con_lai)/room_tong × tổng cp lưu hành (cần ghép D1).


## D4 — giao dịch nội bộ / cổ đông lớn (bản ĐĂNG KÝ)
- File: `data/giao_dich_noi_bo.csv` — **77.724 dòng, 1.820 mã, 2004-01 → 2026-12**. Nguồn: VCI IQ `/v1/events`, các `eventCode` DDIND (cá nhân), DDINS (tổ chức), DDRP (người liên quan). Cùng ngày lấy 2026-12-02.
- Cột: ma, nguoi, chuc_vu, loai (mua/ban/thuong/tang), so_luong_dang_ky, so_luong_thuc_hien, ngay_cong_bo, ngay_bat_dau, ngay_ket_thuc, loai_nguoi, event_code, tieu_de, nguon.
- Loại: mua 40.477 · bán 37.082 · thưởng 154 · tặng 11. Theo loại người: cá nhân 42.465 · tổ chức 28.032 · người liên quan 7.227.
- Độ phủ: `so_luong_dang_ky` 51.013/77.724 (66% — chỉ điền khi tiêu đề ghi số lượng); `ngay_ket_thuc >= ngay_bat_dau` ở 99,7% dòng.
- GIỚI HẠN NGHIÊM TRỌNG: (1) **`so_luong_thuc_hien` TRỐNG TOÀN BỘ** — nguồn này chỉ phát hành thông báo ĐĂNG KÝ, không có thông báo KẾT QUẢ giao dịch. Muốn có kết quả phải lấy từ Vietstock corporateaz (chưa dò được endpoint insider) hoặc tin CBTT gốc; (2) **`chuc_vu` TRỐNG** — feed chỉ phân biệt cá nhân/tổ chức/người liên quan, không có chức danh; (3) 3.701 dòng có ngay_cong_bo < ngay_bat_dau (feed đôi khi gắn ngày công bố là ngày đăng tin lại) — giữ nguyên.


## D3 — chứng khoán không đủ điều kiện giao dịch ký quỹ
Yêu cầu của tài liệu là danh sách HOSE + HNX công bố định kỳ. Thực tế thu được:
### D3a: `data/margin/khong_ky_quy_events.csv` — sự kiện vào/ra danh sách (HNX)
- Nguồn: hnx.vn, AJAX `POST /ModuleReportStockETFs/Report_Stock_ETFs_ListStocks/SearchForTinCKKKQ_Listed` (form `pCurrentPage`, `pRecordOnPage`, `pIsSearch`), dữ liệu SSR/JSON không cần key. Ngày lấy 2026-12-02.
- **921 dòng, 2016-12-21 → 2026-10-09, chỉ sàn HNX.** Cột: ngay_cong_bo, ma, hanh_dong (vao 843 · danh_sach_quy 38 · khac 28 · ra 12), tieu_de, san, ngay_dang_goc.
- Diễn giải: "vao" = đưa/bổ sung vào danh sách không được ký quỹ; "ra" = đưa ra khỏi danh sách; "danh_sach_quy" = thông báo công bố danh sách cả quý (không gắn 1 mã). Chỉ 12 thông báo "ra" trong 10 năm vì HNX thường công bố lại toàn bộ danh sách theo quý thay vì thông báo riêng từng mã ra — muốn có ngày ra chính xác của từng mã phải đọc file đính kèm từng quý (chưa làm).
### D3b: `data/margin/hnx_khong_ky_quy_hien_tai.csv` — ảnh chụp hiện tại HNX
- 67 mã, cột stt, ma, ten_cong_ty, ngay_thong_bao, ly_do (nguồn cùng endpoint `SearchForChungKhoanKhongKyQuy_Listed`).
### D3c: `data/margin/danh_muc_ky_quy_ctck.csv` — danh mục ký quỹ theo 10 CTCK (VNDIRECT)
- Nguồn: `https://api-finfo.vndirect.com.vn/v4/stock_margin?q=code:<MA>&size=1000`. **189.458 dòng, 829 mã, 2023-02-08 → 2026-11-30**, 10 CTCK (FPTS 47.172 · MASC 40.350 · TCBS 32.167 · VPS 20.458 · VND 18.951 · SSI 16.201 · KIS 5.296 · MBS 4.079 · VCSC 3.522 · HSC 1.262).
- Cột: ma, san, ctck, ty_le_ky_quy_pct, tu_ngay, den_ngay, trang_thai. Đây là **danh mục của từng CTCK**, không phải danh sách cấp sàn — CTCK có thể chặt hơn sàn, nên dùng để suy "mã có được ký quỹ hay không" theo từng broker, KHÔNG thay thế danh sách sàn.
### GIỚI HẠN CHUNG
- **HOSE: KHÔNG CÓ QUÁ KHỨ, và chưa lấy được cả danh sách hiện tại** — trang `hsx.vn/vi/giao-dich-ky-quy` là SPA (React), dữ liệu tải qua `api.hsx.vn` mà endpoint không dò được từ bundle JS; thử 20 tổ hợp path đều 404. Không có API công khai thay thế.
- HNX chỉ có từ 12/2016 (điểm bắt đầu lưu trữ của trang); HOSE hoàn toàn không có → theo quy tắc 3 của tài liệu, phần HOSE coi như "KHÔNG CÓ QUÁ KHỨ"; muốn có dữ liệu HOSE từ nay phải có endpoint/nguồn khác (có thể dùng danh mục CTCK ở D3c làm proxy cập nhật hằng tuần).


## D7 — phân ngành ICB (cấp 2/3/4) + cổ đông lớn & nhóm tập đoàn
### D7a: `data/phan_nganh.csv` — 1.781 mã
- Nguồn: VCI IQ `GET /v1/company/<MA>` (mỗi mã 1 request, 1.873 mã đã gọi, 1.781 mã có dữ liệu). Ngày lấy 2026-12-02.
- Cột: ma, ten_cong_ty, sector, sector_vn, icb_lv2, nganh_c2, icb_lv3, nganh_c3, icb_lv4, nganh_c4, free_float_cp, free_float_pct, ty_le_nuoc_ngoai, room_toi_da_pct, ty_le_nha_nuoc, ngay_niem_yet, dang_niem_yet.
- VCI chỉ trả mã ICB cấp 2 và cấp 4; **nganh_c3 suy ra từ cây ICB** (`company/icb_tree.csv`, 177 nút: 11 cấp 1, 19 cấp 2, 40 cấp 3, 107 cấp 4) bằng quy tắc "cấp 3 gần nhất có mã ≤ mã cấp 4" — không phải trường gốc. 2 mã thiếu ICB.
- Thêm dữ liệu sẵn có trong cùng profile: free float, tỷ lệ sở hữu nước ngoài hiện tại, room tối đa, tỷ lệ nhà nước, ngày niêm yết.
### D7b: `data/co_dong_lon.csv` — 28.485 dòng, 1.762 mã
- Nguồn: VCI IQ `GET /v1/company/<MA>/shareholder`. Cột: ma, co_dong, loai (INDIVIDUAL 23.154 / CORPORATE 5.331), chuc_vu (có với cá nhân nội bộ), so_luong_cp, ty_le, ngay_cong_bo (snapshot 2025-2026).
### D7c: `data/nhom_tap_doan.csv` — 2.392 quan hệ cổ đông tổ chức ≥5%, 1.406 nhóm
- Suy ra từ D7b: mỗi cổ đông tổ chức nắm ≥5% một mã → quan hệ (nhom, co_dong, ma_con, ma_me, ty_le, ngay_cong_bo). `ma_me` = mã niêm yết của chính cổ đông đó nếu tên khớp tên công ty niêm yết (693/2.392 quan hệ khớp được → quan hệ mẹ–con giữa 2 mã).
- GIỚI HẠN: (1) nhóm là **suy luận từ danh sách cổ đông ≥5%**, không phải danh mục tập đoàn chính thức — công ty cùng họ mà nắm <5% sẽ không xuất hiện; (2) khớp tên mẹ–con theo chuỗi đã chuẩn hoá nên có thể sót/khớp nhầm (vd "Tập đoàn Hòa Phát" vs "Công ty CP Tập đoàn Hòa Phát" là 2 nhóm khác nhau); (3) trường "nhom" là tên cổ đông đã chuẩn hoá, dùng để groupby.


## D8 — dư nợ margin toàn thị trường + lãi suất liên ngân hàng
### D8a: `data/macro/margin_toan_thi_truong.csv` — 14 quý, Q2-2023 → Q3-2026
- Nguồn: smoney.com.vn/du-no-margin (tổng hợp BCTC của **46 CTCK** đã công bố). Ngày lấy 2026-12-02.
- Cột: ky, du_no_margin_ty_dong, tang_truong_qoq_pct, margin_tren_vcsh_pct, du_no_vay_cp_ty, du_no_trai_phieu_ty, du_dia_margin_con_lai_ty, nguon.
- Q3-2026: dư nợ margin 390.946,7 tỷ; margin/VCSH 99,7%; dư địa còn 181.023,5 tỷ.
- LƯU Ý SỐ LIỆU KHÁC NGUỒN BÁO CHÍ: bài báo tháng 10/2026 ghi dư nợ margin toàn thị trường "hơn 457.000 tỷ" — con số đó gồm nhiều CTCK hơn (không chỉ 46 CTCK đã có BCTC). Hai số KHÔNG cùng phạm vi; file này là chuỗi đồng nhất 46 CTCK (so sánh được giữa các quý), không dùng để khớp tuyệt đối với báo chí.
### D8b: `data/macro/margin_top10_ctck.csv` — top 10 CTCK Q3-2026 (TCX 54.368 tỷ · VPX 39.691 · SSI 38.122 · HCM 29.170 · VCK 25.363 …)
### D8c: lãi suất liên ngân hàng qua đêm / 1 tuần — **KHÔNG KHẢ DỤNG**
- Đã thử: SBV (www.sbv.gov.vn — bị WAF chặn "Request Rejected"), VNDIRECT finfo (`interbank_rates`, `interest_rates` → 404), 24hmoney API (404), CafeF (404), Vietstock (404), smoney (403 Cloudflare / 500). Không có nguồn công khai trả được chuỗi lãi suất liên ngân hàng theo ngày.
- Hệ quả: KHÔNG CÓ QUÁ KHỨ và cũng chưa có nguồn để bắt đầu ghi từ nay tự động. Nếu cần, phương án là đọc bài tổng hợp thị trường tiền tệ hằng ngày trên CafeF/Vietstock và bóc số bằng tay — sai số cao, chưa làm.


## D10 — dữ liệu trong phiên (nến 1 phút + ATC)
- KHẢO SÁT NGUỒN (2026-12-02): không có nguồn miễn phí nào trả dữ liệu phút lịch sử.
  - VCI `chart/OHLCChart/gap-chart` với `timeFrame=ONE_MINUTE` → trả rỗng.
  - KBS `GET /iis-server/investment/trade/history/<MA>?page=1&limit=100000` → **chỉ có khớp lệnh của NGÀY HIỆN TẠI** (page=2 rỗng), có cả khớp ATC (FT 14:45–15:00) ⇒ không có quá khứ, đúng luật "dưới 3 năm = KHÔNG CÓ QUÁ KHỨ".
  - 24hmoney / CafeF / Vietstock: không có API khớp lệnh hay nến phút.
- GIẢI PHÁP: ghi lại từ nay hằng ngày.
  - Script: `/data/.hermes/scripts/d10_intraday_recorder.py` (ghi) + `d10_intraday_cron.sh` (ghi + commit + push). Cron `5f73306ceb90`, chạy **15:20 giờ VN, thứ 2–thứ 6**.
  - Rổ theo dõi: mã có GTGD bình quân 20 phiên ≥ 1 tỷ đồng (tính từ price_db; giá trong price_db là nghìn đồng nên nhân 1.000) → hiện **145 mã**.
  - Output: `data/intraday_1m/<YYYY-MM-DD>.csv.gz` (time, ma, open, high, low, close, volume — nến 1 phút, ~7,4 nghìn dòng/ngày lúc 10:38, ước ~120 KB nén/ngày) và `data/atc/<YYYY-MM-DD>.csv` (ngay, ma, kl_atc, gt_atc — tổng khớp 14:45–15:00).
  - OHLC dựng từ khớp lệnh: open = giá lệnh sớm nhất trong phút, close = lệnh muộn nhất, high/low = min/max trong phút (tape KBS trả mới→cũ nên phải so thời gian, không lấy phần tử đầu).
- VỀ "MẤT CÂN BẰNG LỆNH PHIÊN ATC": chỉ có được **khối lượng/giá trị khớp ATC** (từ tape). Cân bằng mua/bán trong sổ lệnh ATC (dư mua – dư bán) KHÔNG có nguồn công khai ⇒ không làm được.
- File ngày 2026-12-02 chạy thử giữa phiên đã xoá khỏi repo; bản đầy đủ do cron ghi sau 15:20.

