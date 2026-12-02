# Lịch sử thay đổi rổ chỉ số Việt Nam có ETF theo dõi

Dữ liệu: `index_changes.csv` (UTF-8). Mỗi dòng = 1 mã được thêm/bớt trong 1 đợt rà soát.
Ngày lấy dữ liệu: 01-02/12/2026 (theo giờ hệ thống, múi giờ UTC).

## Phạm vi thực tế đạt được

| Chỉ số | Số đợt có nguồn | Khoảng thời gian thực có | Ghi chú |
|---|---|---|---|
| VN30 (HOSE) | 30 đợt rà soát bán niên kỳ 2/2012 → kỳ 2/2026, + 1 đợt điều chỉnh ngoài lịch (BSR, 05/2026) | 07/2012 – 08/2026 | Công bố ~15–21/01 và ~15–21/07, hiệu lực đầu tháng 2 và đầu tháng 8. Rà soát kỳ 1/2017, kỳ 1/2022, kỳ 1/2024, kỳ 2/2024 không đổi thành phần (không sinh dòng CSV). |
| VNDiamond (HOSE) | 14 đợt (rà soát theo quý, hiệu lực ~tháng 2/5/8/11) | 05/2021 – 11/2026 | Chỉ số ra đời 15/01/2020; các kỳ 2020 và 2021 (kỳ I/2021, III/2021) chưa thu thập được. |
| VNFIN Lead (HOSE) | 4 đợt | 05/2021 – 08/2022 | Tìm được rải rác; các kỳ 2023–2026 chưa có kết quả chi tiết (dùng chung lịch rà soát HOSE-Index). |
| VNFIN Select (HOSE) | 1 đợt | 05/2022 | Không có ETF nào theo dõi → báo chí rất ít. |
| FTSE Vietnam (FTSE Russell) | 2 đợt review (Sep 2025, Sep 2026) | 09/2025 – 09/2026 | Xem phần thiếu. |
| MVIS / MarketVector (VNM ETF) | 1 đợt có chi tiết (Q2/2026) + 1 đợt chỉ số lượng (Q2/2020) | 06/2020 – 06/2026 | Xem phần thiếu. |

## Các kỳ có nguồn nhưng KHÔNG có thay đổi thành phần (không sinh dòng CSV)

- VN30: kỳ 1/2017 (vietstock.vn/2017/01/hose-danh-muc-co-phieu-thanh-phan-cua-bo-chi-so-hose-index-ky-12017-tu-23012017-den-2172017-830-513361.htm), kỳ 1/2022 (vietstock.vn/2022/01/dao-vn30-ky-thang-12022-giu-nguyen-danh-muc-830-925174.htm), kỳ 1/2024 (vietstock.vn/2024/01/dao-danh-muc-vn30-ky-thang-12024-khong-co-thay-doi-trong-ro-chi-so-chinh-3358-1145998.htm), kỳ 2/2024 (vietstock.vn/2024/07/dao-danh-muc-vn30-ky-thang-72024-...-1208140.htm).
- VNDiamond: kỳ hiệu lực 07/02/2022 (dautucophieu.net .../cap-nhat-chi-so-vn-diamond-vnfin-select-thang-1-2022/), kỳ hiệu lực 05/08/2024 (thuongtruong.com.vn .../124020.html), kỳ hiệu lực 03/02/2025 (thoibaotaichinhvietnam.vn .../167403.html).

## Những chỗ thiếu và lý do

1. **FTSE Vietnam trước 09/2025**: FTSE Russell công bố kết quả qua notice (research.ftserussell.com) kèm file xlsx đính kèm — nội dung file không đọc được tự động; tin nhắn báo chí theo từng kỳ 2010–2024 không thu thập kịp trong phiên này. Đã xác nhận tồn tại notice "FTSE Vietnam Index Series Quarterly Review 07 March 2025" (id=2615264, hiệu lực 24/03/2025) nhưng danh sách thêm/bớt nằm trong file đính kèm → chưa có dòng CSV. Lịch sử 2010–2024 (khi FTSE đưa VN vào FTSE Global/All-World, nhiều đợt semi-annual) cần lấy thủ công từ các notice FTSE hoặc tin VinaCapital/VOF.
2. **FTSE Vietnam 30 (FIVNM30, "FTSE VN30")**: chỉ số này tồn tại (theo dõi bởi CSOP FTSE Vietnam 30 ETF, mã 3004.HK) nhưng không tìm thấy bài/notice công khai kể chi tiết thay đổi thành phần → 0 dòng.
3. **MVIS Vietnam (MVVNM, chỉ số gốc của VanEck VNM từ 2011)**: MVIS công bố kết quả rà soát theo quý (Business Wire, ví dụ Q2/2020: thêm 1/bớt 1, hiệu lực 19/06/2020) nhưng bảng tóm tắt không nêu mã cụ thể; lịch sử 2011–2026 chưa dựng lại được. Đã có chi tiết cho benchmark hiện tại của VNM ETF — **MarketVector Vietnam Local Index** (MVVNML) kỳ Q2/2026 (thêm VPL, MSB; bớt HDG, CTR, hiệu lực 22/06/2026). Kỳ Q1/2025 NAB được thêm vào MarketVector Vietnam Local chỉ có nguồn Facebook (NACTD) → chưa đưa vào CSV vì nguồn yếu.
4. **VNFIN Lead 2023–2026 và VNFIN Select ngoài 05/2022**: có báo cáo dự báo (SSI/BSC/ACBS) nhưng kết quả chính thức từng kỳ chưa tổng hợp được trong phiên này.
5. **VNDiamond 2020 và kỳ I/2021, III/2021**: kết quả từng kỳ chưa tìm thấy bài viết lưu trữ đầy đủ.
6. **Tỷ trọng (ty_trong_moi)**: để trống toàn bộ — các nguồn tin báo chí chỉ nêu tỷ trọng do CTCK ước tính cho từng quỹ ETF, không phải tỷ trọng chính thức của chỉ số; không tự chế số liệu.

## Lưu ý về ngày

- `ngay_cong_bo` = ngày HOSE/FTSE/MVIS công bố kết quả rà soát (lấy theo bài báo nguồn; một số ô trống do bài không ghi rõ ngày công bố).
- `ngay_hieu_luc` = ngày danh mục mới bắt đầu áp dụng. Ô trống = bài nguồn không nêu, chưa xác minh được (ví dụ FTSE Sep 2025 — FTSE thường áp dụng ngày thứ Hai tuần thứ 3 của tháng nhưng chưa có nguồn trực tiếp).
- Quy tắc HOSE giai đoạn 2012–2018: hiệu lực vào thứ Hai thứ 4 của tháng rà soát; từ 2019: đầu tháng kế tiếp (tháng 2 và tháng 8). Ô ngày hiệu lực kỳ 2/2016 (25/07/2016) suy ra từ quy tắc này chứ không có bài trực tiếp nêu — cần đối chiếu lại nếu dùng chặt.
- Kỳ 2/2015: nguồn vinanet.vn ghi rổ bị loại gồm "IJC, SJS, DRC" nhưng đối chiếu 2 file PDF chính thức (kỳ 1/2015 vs kỳ 2/2015) cho thấy 3 mã bị loại là IJC, DRC, **OGC** (SJS đã rời rổ chính từ kỳ 2/2012) → CSV ghi theo PDF, vinanet có thể nhầm.
- VN30 05/2026: BSR được thêm hiệu lực 13/05/2026 theo cơ chế đưa cổ phiếu chuyển sàn vào rổ tính chỉ số; bài nguồn không nêu rõ mã bị loại đồng thời → CSV chỉ ghi "them".

## Nguồn chính

- Bài báo/viestock/cafef/tttc/baodautu/nhandan/sggp/phs.vn/funan/viettimes/24hmoney/dautucophieu/bnews/nhadautu/dff (URL đầy đủ trong cột `nguon_url`).
- File PDF công bố chính thức của HOSE (đăng tải trên vietstock/aseansc): kỳ 1/2015, kỳ 2/2015, kỳ 2/2016.
- FTSE Russell notices: research.ftserussell.com (id=2615264, id=2621877).
- MV Index Solutions / MarketVector: businesswire.com (Q2/2020), vietstock.vn (Q2/2026).
