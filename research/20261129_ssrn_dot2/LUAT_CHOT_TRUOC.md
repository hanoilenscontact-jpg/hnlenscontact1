# LUẬT CHỐT TRƯỚC — ĐỢT 2: thử mọi chiến lược trong danh mục SSRN làm được bằng dữ liệu giá VN
Chốt 29/11/2026 ~5h sáng, TRƯỚC khi chạy bất kỳ số nào của đợt 2. Không sửa sau khi có kết quả; nếu phải sửa thì ghi vào mục "Sửa sau" kèm lý do.

## 0. Bài học từ đợt 1 (để không lặp lại)
| Lỗi đợt 1 | Đợt 2 làm thế nào |
|---|---|
| Phí tính gấp đôi (0,3% mỗi chiều) | 0,15% mỗi chiều = **0,3% cả vòng**; độ nhạy 0,25% mỗi chiều = 0,5% cả vòng |
| Lẫn chứng chỉ quỹ ETF vào rổ | Loại E1VF*, FUE*, FUC* ngay từ đầu (đã có trong engine) |
| Đếm vốn đang dùng bị trùng | Dùng bản đã sửa (lấy số lớn hơn giữa đầu ngày và cuối ngày, tối đa 100%) |
| Đối chứng ngẫu nhiên mua bán nhiều hơn chiến lược → chiến lược được lợi về phí | Đối chứng ngẫu nhiên **CÙNG VÒNG QUAY**: mỗi kỳ, ngẫu nhiên đổi đúng số mã mà chiến lược đổi |
| Tự tạo lưới tham số rồi tự chọn → nhiều lần thử ẩn | Mỗi chiến lược dùng **đúng 1 định nghĩa và đúng chiều (mua cao hay thấp) theo bài gốc**, không dò tham số |
| Nói "quét SSRN" nhưng không có mẫu số | Mẫu số = **212 chiến lược "Predictor"** trong danh mục Chen & Zimmermann (bài SSRN 3604626, bản GitHub OpenSourceAP/CrossSection, tải 29/11/2026). Bảng từng mã: `out/BAO_PHU_212_chien_luoc.csv` |
| Trích dẫn chưa kiểm | Tác giả/năm/định nghĩa lấy thẳng từ file SignalDoc.csv của danh mục |
| Thiếu kiểm "nhìn trước tương lai" | Kiểm tự động: tính tín hiệu trên dữ liệu cắt ở 3 ngày bất kỳ, phải trùng khớp với tín hiệu tính trên toàn bộ dữ liệu |
| Không hiệu chỉnh cho việc thử nhiều | Kiểm định nhiều phép thử Benjamini–Hochberg (giải thích ở mục 5) |

## 1. Bao phủ (đã đếm trước khi chạy)
212 chiến lược trong danh mục: **39 thử được** (31 đúng định nghĩa + 8 gần đúng), **173 không thử được** (99 cần báo cáo tài chính, 18 cần dự báo chuyên viên, 9 cần quyền chọn, 8 cần dữ liệu quỹ, 39 cần dữ liệu khác: ngành, vốn hóa, số cổ phiếu, ngày công bố KQKD, lịch sử ≥ 15 năm…). Lý do từng mã trong file CSV.
Lưu ý: SSRN có nhiều bài hơn danh mục này. Danh mục chỉ gồm các chiến lược chọn cổ phiếu đã đăng trên tạp chí có phản biện và được nhóm Chen–Zimmermann chạy lại được. Chiến lược cho tiền tệ, hàng hóa, quyền chọn, phái sinh không nằm trong đây và không hợp với cách anh chơi (chỉ cổ phiếu, không phái sinh).

## 2. Luật chung (giống đợt 1, đã sửa phí)
- Dữ liệu `data/stocks_long` đến 26/11/2026, giá đã điều chỉnh; bỏ ETF/chứng chỉ quỹ.
- Rổ mua được: GTGD TB 20 phiên ≥ 1 tỷ, ≥ 250 phiên lịch sử, có giá trị tín hiệu.
- **Mỗi cuối tháng** xếp hạng, mua **20 mã** đứng đầu theo đúng chiều của bài gốc, mỗi mã 1/20 vốn. Chiến lược dạng có/không (MomRev, IndIPO): trong nhóm được chọn, xếp theo tiêu chí phụ ghi ở mục 3.
- Khớp mở cửa phiên đầu tháng sau; không mua được khi mở cửa ở trần, không bán được khi ở sàn (thử lại phiên sau). Tiền rảnh lãi 0.
- "Thị trường" trong các công thức beta/phần lãi riêng = trung bình đều lãi ngày (hoặc tháng) của các mã trong rổ.
- Báo cả **lãi trên tổng vốn** và **lãi trên vốn thực dùng**.

## 3. 39 chiến lược (định nghĩa theo danh mục; T = cuối tháng ra tín hiệu, "tháng −k" = k tháng trước tháng T; dấu: + mua giá trị cao, − mua giá trị thấp)
Nhóm đà tăng / đảo chiều: Mom12m (+, lãi tháng −11..−1), Mom6m (+, −5..−1), IntMom (+, −11..−6), LRreversal (−, −35..−12), MRreversal (−, −17..−12), STreversal (−, tháng T), MomRev (+, nhóm 20% Mom6m cao nhất VÀ 20% lãi −35..−12 thấp nhất; xếp phụ theo Mom6m), ResidualMomentum* (+, phần lãi riêng theo CAPM 36 tháng; TB/độ lệch chuẩn tháng −11..−1), High52 (+, giá đóng cửa / giá đóng cửa cao nhất 250 phiên), TrendFactor (+, Han-Zhou-Zhu: 11 đường trung bình 3–1000 phiên chia giá, hồi quy chéo từng tháng, hệ số TB 12 tháng), FirmAgeMom* (+, Mom6m trong nhóm 20% mã "trẻ" nhất, bỏ mã < 12 tháng).
Nhóm mùa vụ (Heston-Sadka): MomSeason (+, TB lãi cùng tháng lịch năm 2–5), MomSeasonShort (+, cùng tháng năm trước), MomSeason06YrPlus (+, năm 6–10), Mom12mOffSeason (+, TB lãi các tháng khác trong năm qua), MomOffSeason (−, TB các tháng khác năm 2–5), MomOffSeason06YrPlus (−, năm 6–10).
Nhóm rủi ro / phân phối lãi: MaxRet (−, lãi ngày cao nhất tháng T), RealizedVol (−, độ lệch chuẩn lãi ngày tháng T), IdioVol3F* (−, độ lệch chuẩn phần lãi riêng CAPM tháng T), IdioVolAHT (−, như trên nhưng 250 phiên, cần ≥ 100), ReturnSkew (−, độ lệch phân phối lãi ngày tháng T), ReturnSkew3F* (−, của phần lãi riêng), CoskewACX (−, đồng lệch với thị trường, lãi ngày 1 năm), Coskewness (−, lãi tháng 60 tháng), Beta (+, 60 tháng, cần ≥ 20), BetaFP (+, tương quan lãi 3 ngày 5 năm (≥ 3 năm) × độ lệch chuẩn mã/thị trường 1 năm), BetaTailRisk* (+, beta với rủi ro đuôi, 60 tháng ≥ 36), BetaLiquidityPS* (+, beta với cú sốc thanh khoản thị trường, 60 tháng ≥ 36).
Nhóm thanh khoản / khối lượng / giá chậm: DolVol (−, log GTGD tháng T−1), Illiquidity (+, Amihud: TB |lãi ngày|/GTGD 250 phiên), VolSD (−, độ lệch chuẩn GTGD tháng, 36 tháng ≥ 24), VolumeTrend (−, độ dốc GTGD tháng theo thời gian 60 tháng ≥ 30, chia GTGD TB), BidAskSpread (+, chênh lệch mua-bán ước bằng giá cao/thấp Corwin-Schultz, TB tháng T), PriceDelayRsq / PriceDelaySlope / PriceDelayTstat (+, độ trễ phản ứng giá với thị trường, hồi quy lãi ngày theo thị trường và 4 phiên trễ, mỗi tháng 7 tính lại cho 12 tháng sau).
Nhóm tuổi / IPO: FirmAge* (−, số tháng từ phiên đầu trong dữ liệu), IndIPO* (−, 1 nếu lên sàn 6–36 tháng trước; mua nhóm = 0, xếp phụ ngẫu nhiên cố định hạt giống).
(* = gần đúng, lý do trong CSV.) Quy ước dữ liệu: GTGD dùng thay khối lượng cổ phiếu khi bài gốc dùng khối lượng (VolSD, VolumeTrend), vì khối lượng cổ phiếu không điều chỉnh chia tách.

## 4. Đối chứng
- **Ngẫu nhiên cùng vòng quay** (chính): 100 lần cho mỗi chiến lược. Mỗi cuối tháng bỏ mã hết đủ điều kiện, rồi bỏ ngẫu nhiên thêm cho đủ số mã mà chiến lược đổi kỳ đó, mua ngẫu nhiên mã mới cho đủ 20.
- VN-Index (chưa cộng cổ tức, chỉ từ 2012). Chiến lược chuẩn Gần đỉnh 52 tuần nằm sẵn trong danh sách (High52).

## 5. Thống kê và tiêu chí ĐẠT (chốt trước)
Năm thi: từ năm đầu tiên chiến lược có đủ dữ liệu (≥ 2012) đến 2026 (26/11).
- z = (lãi kép/năm của chiến lược − TB 100 lần ngẫu nhiên) / độ lệch chuẩn 100 lần ngẫu nhiên; p một phía từ phân phối chuẩn.
- **Benjamini–Hochberg 10%**: sắp 39 giá trị p từ nhỏ đến lớn; giá trị p thứ k được coi là "thật" nếu ≤ 10% × k/39. Ý nghĩa đời thường: trong các chiến lược được công nhận, kỳ vọng tối đa ~1/10 là ăn may.
- S1: qua Benjamini–Hochberg 10%.
- S2: hơn trung vị ngẫu nhiên ở ≥ 2/3 số năm thi.
- S3: phí 0,5% cả vòng vẫn hơn VN-Index cùng khoảng năm.
- **ĐẠT = S1 + S2 + S3.**

## 6. Walk-forward cấp danh mục (chỉ phép này mới là "thi ngoài mẫu" cho việc CHỌN chiến lược)
Mỗi năm thi Y (2015–2026): trong các chiến lược có đủ 3 năm lãi trước đó, chọn chiến lược có (lãi TB ngày / độ lệch chuẩn ngày) cao nhất ở Y−3..Y−1 → dùng cho năm Y. Hai bản: chọn 1 (WF1) và chọn 3 chia đều vốn (WF3). So với VN-Index, ngẫu nhiên, và High52 cố định.

## 7. Kiểm tra bắt buộc trước khi báo kết quả
1. Không nhìn trước tương lai: cắt dữ liệu ở 3 ngày cuối tháng (2015, 2019, 2024), tính lại 39 tín hiệu, so với bản toàn dữ liệu tại các cuối tháng trước điểm cắt → phải trùng (sai lệch < 1e-9).
2. High52 phải ra cùng bậc với đợt 1 (bản 52 tuần đơn giản đợt 1 dùng giá cao nhất; bản này dùng giá đóng cửa cao nhất theo danh mục → khác nhỏ là bình thường).
3. Mọi bảng: ghi khoảng năm cạnh số, kết quả từng năm, số lần thử.

## 8. Đếm số lần thử
Trước đợt 2: ~72. Đợt 2: 39 chiến lược + 2 walk-forward cấp danh mục = 41 → cộng dồn ~113.

## 9. Chi tiết kỹ thuật chốt khi viết code (vẫn TRƯỚC khi có số)
- Lãi tháng = giá đóng cửa cuối tháng / cuối tháng trước − 1; tháng không có phiên nào của mã → coi là thiếu.
- Mùa vụ (MomSeason, MomSeasonShort, MomSeason06YrPlus): cần đủ mọi tháng trễ. Ngoài mùa vụ: Mom12mOffSeason cần ≥ 8/11 tháng, MomOffSeason ≥ 30/44, MomOffSeason06YrPlus ≥ 40/55.
- Chỉ số trong tháng (MaxRet, RealizedVol, IdioVol3F, ReturnSkew, ReturnSkew3F, BidAskSpread): cần ≥ 15 phiên (BidAskSpread ≥ 10 cặp phiên trong tháng; ước lượng âm → 0).
- CoskewACX, IdioVolAHT, Illiquidity: cửa sổ 250 phiên, cần ≥ 150 / 100 / 200 phiên. BetaFP: tương quan 1.250 phiên (≥ 750), độ lệch chuẩn 250 phiên (≥ 120). Coskewness 60 tháng (≥ 36).
- BetaLiquidityPS: cú sốc thanh khoản = thay đổi tháng của −log(TB Amihud toàn rổ) — không ước mô hình trên toàn mẫu để tránh nhìn trước.
- PriceDelay: cuối tháng 6 mỗi năm, hồi quy 250 phiên gần nhất (≥ 150); dùng cho cuối tháng 6 năm đó đến cuối tháng 5 năm sau; PriceDelayTstat cắt 10%/90% theo từng năm.
- TrendFactor: cần đủ 11 đường trung bình (mã có ≥ 1.000 phiên); hồi quy chéo cần ≥ 30 mã.
- FirmAge, FirmAgeMom, IndIPO: ngày đầu lấy từ `universe_history.first_date`.
- Nếu số mã có tín hiệu < 20 (MomRev, FirmAgeMom có thể gặp): mua tất cả mã có (từ 5 mã trở lên), mỗi mã vẫn 1/20 vốn, phần còn lại tiền mặt; dưới 5 mã → đứng ngoài tháng đó.

## Sửa sau
(chưa có)
