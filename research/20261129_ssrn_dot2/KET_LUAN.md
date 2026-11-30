# KẾT LUẬN ĐỢT 2 — thử 39/212 chiến lược trong danh mục SSRN trên chứng khoán VN (29/11/2026)
Luật chốt trước: `LUAT_CHOT_TRUOC.md` (không có mục "Sửa sau" nào — không đổi luật sau khi có số). Code: `code/`. Số gốc: `out/ket_qua_dot2.txt`, `out/dot2_tong_hop.csv`, `out/dot2_theo_nam.csv`, `out/dot2_walkforward.csv`, `out/kiem_tra_sau_6_chien_luoc.txt`. Bảng bao phủ 212 mã: `out/BAO_PHU_212_chien_luoc.csv`.
Mọi số: phí **0,3% cả vòng** (0,15% mỗi chiều), 20 mã chia đều, mua theo tín hiệu cuối tháng, khớp mở cửa phiên đầu tháng sau, không mua được ở trần / không bán được ở sàn, đã loại ETF, tiền rảnh lãi 0. Khoảng năm: từ năm chiến lược có đủ dữ liệu (đa số **2012**) đến **2026** (26/11).

## 1. Kết luận ngắn
1. **Bao phủ:** danh mục chuẩn có **212** chiến lược chọn cổ phiếu đã đăng tạp chí (Chen & Zimmermann, SSRN 3604626). Với dữ liệu giá + khối lượng của anh, em thử được **39** (18%): 31 đúng định nghĩa + 8 gần đúng. **173** còn lại cần dữ liệu anh chưa có — chủ yếu báo cáo tài chính (99 chiến lược).
2. **6/39 đạt đủ 3 tiêu chí chốt trước**: High52 (Gần đỉnh 52 tuần — chính là chiến lược anh đang dùng), VolSD, VolumeTrend, CoskewACX, IdioVolAHT, MomOffSeason06YrPlus.
3. **Nhưng kiểm tra sâu cho thấy chỉ High52 vững ở mọi giai đoạn.** 4 trong 5 chiến lược còn lại chỉ thắng ở một giai đoạn hoặc dựa vào mã kém thanh khoản. Chiến lược mới đáng chú ý nhất là **IdioVolAHT** ("mã ít biến động riêng"), vì nó phòng thủ tốt đúng những năm High52 yếu.
4. **Đổi chiến lược mỗi năm theo thành tích 3 năm trước là hại:** 12,4%/năm (2015–2026) so với giữ cố định High52 16,4%/năm.

## 2. Các từ dùng trong bài
- **Ngẫu nhiên cùng vòng quay**: chọn mã ngẫu nhiên nhưng mỗi tháng đổi đúng số mã như chiến lược đổi → hai bên chịu cùng mức phí. Đợt 1 không làm vậy, nên chiến lược ít giao dịch được lợi oan.
- **z**: chiến lược hơn trung bình 100 lần ngẫu nhiên bao nhiêu "độ lệch chuẩn" (mức dao động điển hình giữa các lần ngẫu nhiên). z = 2 nghĩa là hơn rõ; z ≥ 3 là rất khó do may.
- **p**: xác suất chọn ngẫu nhiên đạt được kết quả bằng hoặc hơn thế. p = 0,01 là 1 phần 100.
- **Benjamini–Hochberg 10% (BH)**: khi thử 39 chiến lược thì vài cái sẽ "trông tốt" do may. BH nâng ngưỡng p để trong nhóm được công nhận, kỳ vọng tối đa khoảng 1/10 là ăn may. Thử 39 chiến lược, kỳ vọng có ~2 cái p < 0,05 do may; thực tế có 10 cái.
- **Lãi trên vốn thực dùng**: lãi chia cho phần vốn đang cầm cổ phiếu. Với 38/39 chiến lược, vốn dùng TB 95–100%, nên hai con số gần như bằng nhau. Riêng MomRev chỉ dùng 73% vốn: 4,5%/năm trên tổng vốn, **6,1%** trên vốn thực dùng (2020–2026). (Sửa 29/11: bản đầu tính vốn thực dùng theo từng ngày, không tính được tháng cầm tiền mặt; nay dùng đúng ví dụ của anh = lãi/năm ÷ vốn dùng TB. Các ô cột "vốn dùng" bảng dưới đã cập nhật.)

## 3. Kết quả 39 chiến lược (sắp theo p; phí 0,3% cả vòng)
Tiêu chí: **S1** = qua BH 10%; **S2** = hơn trung vị ngẫu nhiên ≥ 2/3 số năm; **S3** = với phí 0,5% cả vòng vẫn hơn VN-Index cùng khoảng năm.

| # | Chiến lược (tác giả) | Mua mã… | Khoảng năm | Lãi/năm tổng vốn | Lãi/năm vốn dùng | Phí 0,5% | Sụt max | Ngẫu nhiên TB | z | Năm hơn NN | VN-Index | Đạt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | High52 (George-Hwang 2004) | gần đỉnh 52 tuần | 2012–2026 | **19,5%** | 19,5% | 17,7% | −42,0% | 4,0% | 6,38 | 12/15 | 10,9% | ✅ |
| 2 | VolSD (Chordia 2001) | GTGD tháng ít dao động | 2012–2026 | 13,7% | 13,7% | 12,2% | −53,8% | 4,7% | 4,30 | 11/15 | 10,9% | ✅ |
| 3 | VolumeTrend (Haugen-Baker 1996) | GTGD đang giảm dần | 2012–2026 | 13,2% | 13,2% | 12,3% | −54,3% | 5,1% | 3,71 | 11/15 | 10,9% | ✅ |
| 4 | CoskewACX (Ang-Chen-Xing 2006) | ít giảm theo khi thị trường sốc | 2012–2026 | 12,0% | 12,0% | 11,3% | −68,8% | 5,0% | 3,32 | 10/15 | 10,9% | ✅ |
| 5 | IdioVolAHT (Ali-Hwang-Trombley 2003) | ít biến động riêng (1 năm) | 2012–2026 | 11,7% | 11,7% | 11,1% | **−33,3%** | 4,8% | 3,11 | 12/15 | 10,9% | ✅ |
| 6 | ResidualMomentum* (Blitz 2011) | đà tăng riêng | 2013–2026 | 10,5% | 10,8% | 9,6% | −68,5% | 3,5% | 2,99 | 10/14 | 10,4% | ❌ S3 |
| 7 | Coskewness (Harvey-Siddique 2000) | như #4, lãi tháng | 2012–2026 | 7,9% | 8,1% | 7,3% | −54,3% | 2,3% | 2,51 | 12/15 | 10,9% | ❌ S3 |
| 8 | MomOffSeason06YrPlus (Heston-Sadka 2008) | yếu ở các tháng khác, 6–10 năm trước | **2018–2026** | 9,8% | 10,3% | 8,8% | −69,8% | 2,8% | 2,23 | 6/9 | 5,8% | ✅ |
| 9 | IndIPO* (Ritter 1991) | không mới lên sàn | 2012–2026 | 8,1% | 8,1% | 5,9% | −65,1% | 3,2% | 2,01 | 9/15 | 10,9% | ❌ S2,S3 |
| 10 | MomOffSeason | | 2013–2026 | 6,8% | 7,0% | 5,8% | −70,5% | 2,4% | 1,78 | 9/14 | 10,4% | ❌ |
| 11–39 | 29 chiến lược còn lại | | | từ −11,9% đến 7,6% | | | | | < 1,3 | | | ❌ |
(* = gần đúng.) Đủ 39 dòng: `out/ket_qua_dot2.txt`. Kém nhất: STreversal (mua mã giảm mạnh tháng trước) −11,9%/năm, z −6,8 — VN ngược hẳn Mỹ, khớp phát hiện đợt 1.

Tổng quát: 16/39 chiến lược hơn TB ngẫu nhiên; 23/39 thua. Nhiều chiến lược kinh điển thất bại ở VN 2012–2026: Mom12m (−0,6%/năm), Mom6m (0,5%), TrendFactor (−1,6%, 2014–2026), MaxRet (0,9%), Beta (−2,3%), Illiquidity (−5,5%), BidAskSpread (−5,1%), 3 chiến lược PriceDelay (−4,7 đến −6,2%).

## 4. Từng năm (%) — 6 chiến lược đạt, phí 0,3% cả vòng
| Năm | High52 | IdioVolAHT | CoskewACX | VolSD | VolumeTrend | MomOffSeason06 | Ngẫu nhiên TV* | VN-Index |
|---|---|---|---|---|---|---|---|---|
| 2012 | 20,9 | 30,7 | 14,0 | 28,6 | 24,8 | – | 19,0 | 18,2 |
| 2013 | 53,6 | 34,3 | 37,0 | 51,3 | 36,2 | – | 23,0 | 22,0 |
| 2014 | 25,2 | 23,1 | 17,0 | 20,7 | 15,1 | – | 19,6 | 8,1 |
| 2015 | 35,5 | 3,0 | −6,5 | 26,1 | 1,4 | – | −4,1 | 6,1 |
| 2016 | 24,5 | 2,1 | 14,8 | 2,6 | −4,9 | – | −12,5 | 14,8 |
| 2017 | 48,1 | 35,4 | 56,6 | 8,7 | 53,0 | – | 21,6 | 48,0 |
| 2018 | 2,3 | −6,9 | 5,6 | −0,3 | −15,6 | 1,1 | −18,1 | −9,3 |
| 2019 | 16,9 | 9,7 | 1,9 | 20,2 | 8,2 | 10,4 | −3,8 | 7,7 |
| 2020 | 7,9 | 20,3 | 47,0 | 20,3 | 48,4 | 53,6 | 31,7 | 14,9 |
| 2021 | 93,5 | 37,0 | 71,5 | 97,0 | 207,4 | 169,9 | 96,6 | 35,7 |
| 2022 | −33,2 | **−11,4** | −54,9 | −41,3 | −41,6 | −58,0 | −53,7 | −32,8 |
| 2023 | −7,0 | 2,8 | 40,1 | −7,1 | 15,8 | 45,2 | 30,6 | 12,2 |
| 2024 | 37,9 | 16,1 | 11,7 | 48,6 | 1,6 | −7,3 | 5,3 | 12,1 |
| 2025 | 34,0 | 9,6 | 1,7 | 21,1 | 22,5 | 13,8 | 5,7 | 40,9 |
| 2026 | −15,2 | −14,1 | −9,6 | −27,1 | −37,6 | −23,0 | −22,9 | −8,7 |
*Trung vị 100 lần ngẫu nhiên cùng vòng quay với High52 (các chiến lược khác có bộ ngẫu nhiên riêng, xem CSV).

## 5. Kiểm tra sâu 6 chiến lược đạt (không phải phép thử mới, không chọn thêm tham số)
**(a) Theo giai đoạn** — lãi/năm chiến lược vs TB ngẫu nhiên, z:
| | 2012–2016 | 2017–2021 | 2022–2026 | 2020–2026 (có đủ mã hủy niêm yết) |
|---|---|---|---|---|
| High52 | 31,5 vs 7,8 (z 6,0) | 29,8 vs 19,7 (z 2,3) | −0,6 vs −13,1 (z 3,8) | 10,8 vs 3,9 (z 1,8) |
| IdioVolAHT | 17,9 vs 6,4 (z 3,1) | 17,9 vs 21,8 (z −0,8) | −0,1 vs −11,3 (z 3,6) | 7,5 vs 6,0 (z 0,4) |
| CoskewACX | 14,5 vs 7,3 (z 2,0) | 33,5 vs 22,3 (z 2,2) | −8,5 vs −12,0 (z 1,2) | 7,4 vs 5,3 (z 0,6) |
| VolSD | 25,0 vs 8,3 (z 4,3) | 25,2 vs 21,0 (z 1,0) | −6,6 vs −12,8 (z 2,0) | 8,0 vs 4,2 (z 1,1) |
| VolumeTrend | 13,6 vs 7,2 (z 1,8) | 44,7 vs 22,4 (z 4,1) | −12,4 vs −11,8 (z −0,2) | 13,5 vs 5,6 (z 2,3) |
| MomOffSeason06 | – | 35,8 vs 19,1 (z 4,0) | −13,4 vs −12,1 (z −0,4) | 11,0 vs 4,8 (z 1,7) |
→ Chỉ **High52** hơn ngẫu nhiên rõ ở cả 3 giai đoạn 5 năm. **IdioVolAHT** thắng mạnh ở giai đoạn đi ngang/giảm (2012–2016, 2022–2026) và thua trong sóng tăng 2017–2021 — đúng tính chất phòng thủ. VolumeTrend và MomOffSeason06 chỉ thắng nhờ sóng 2017–2021.

**(b) Thanh khoản và sức chứa** (GTGD TB 20 phiên của mã được chọn, 2012–2026; trung vị cả rổ 4,8 tỷ):
| | Trung vị mã chọn | Mã < 3 tỷ | Vốn 5 tỷ: % lệnh > 10% GTGD | Vốn 20 tỷ |
|---|---|---|---|---|
| High52 | 5,4 tỷ | 36% | 31% | 66% |
| IdioVolAHT | 6,0 tỷ | 34% | 29% | 65% |
| CoskewACX | 5,2 tỷ | 33% | 28% | 66% |
| VolSD | **1,6 tỷ** | **90%** | **82%** | 100% |
| VolumeTrend | 2,3 tỷ | 60% | 53% | 90% |
→ **VolSD thực chất là "mua mã nhỏ, ít thanh khoản"** (tương quan thứ hạng với GTGD −0,76). Loại này bị thiên lệch sống sót nặng nhất (thiếu mã nhỏ đã hủy niêm yết trước 2020), khó mua thật, và lợi thế giảm mạnh sau 2016. **Không dùng.**

**(c) Trùng với High52**: mỗi tháng IdioVolAHT trùng TB 24% số mã với High52, CoskewACX 15%, VolumeTrend 15% → là nguồn lợi thế khác, không phải bản sao.

## 6. Walk-forward cấp danh mục (2015–2026)
Mỗi năm chọn chiến lược tốt nhất 3 năm trước trong số 39 chiến lược:
| | Lãi/năm | Sụt max | Năm hơn ngẫu nhiên |
|---|---|---|---|
| Chọn 1 (WF1) | 12,4% | −54,3% | 9/12 |
| Chọn 3 chia đều (WF3) | 8,1% | −62,7% | 9/12 |
| Giữ cố định High52 | **16,4%** | | |
| VN-Index | 9,6% | | |
WF1 chọn High52 ở 2016–2020, rồi đổi sang MomOffSeason06 (2021), VolumeTrend (2022–2024)... đúng lúc các chiến lược đó hết hiệu quả. **Bài học: đừng đổi chiến lược theo thành tích gần đây.**

## 7. Độ tin cậy
- **Kiểm tra nhìn trước tương lai**: cắt dữ liệu ở 30/06/2015, 31/10/2019, 29/03/2024, tính lại 39 tín hiệu → **0 lệch** (`out/kiem_tra_tin_hieu.txt`).
- **Tính lại độc lập** 148 giá trị (Mom12m, IdioVolAHT, CoskewACX, Beta, MaxRet ở 30 mã-ngày ngẫu nhiên) + Corwin-Schultz: **0 lệch**.
- High52 đợt 2 (19,5%/năm, 2012–2026) cùng bậc với đợt 1 (20,7%; đợt 1 dùng giá cao nhất, đợt 2 dùng giá đóng cửa cao nhất theo danh mục). Sức chứa 5 tỷ ra 31% lệnh vượt 10% GTGD — khớp handoff chiều (31%).
- Số lần thử cộng dồn: ~72 trước + 39 + 2 walk-forward = **~113**. BH chỉ hiệu chỉnh cho 39 phép thử đợt này. High52 không mới (đã chọn từ trước), nên con số của nó không phải "phát hiện" của đợt 2.
- Giới hạn còn lại: thiên lệch sống sót trước 2020; "thị trường" = TB đều cổ phiếu trong rổ (không phải VN-Index); 8 chiến lược gần đúng; GTGD tính bằng giá đã điều chỉnh × khối lượng (thấp hơn thật ở các năm đầu).

## 8. Đề xuất (Ý KIẾN, chưa kiểm)
1. Giữ chiến lược chuẩn Gần đỉnh 52 tuần + MA40 cho paper trade 04/12 — đợt 2 củng cố thêm nó là lựa chọn đúng.
2. Phép thử đáng làm tiếp (chốt luật trước): **ghép High52 với IdioVolAHT** (ví dụ 50/50, hoặc dùng IdioVolAHT khi VN-Index dưới MA40), vì IdioVolAHT mạnh đúng những năm High52 yếu (2022: −11,4% vs −33,2%).
3. 173 chiến lược chưa thử cần báo cáo tài chính. Nếu anh/Hermes lấy được BCTC quý (VCI/KBS) từ ~2012, mở được thêm ~99 chiến lược.
