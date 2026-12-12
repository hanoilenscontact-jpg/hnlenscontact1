# DANH MỤC CHIẾN LƯỢC — nguồn sự thật duy nhất về "đã thử / chưa thử"

> **Ghi chú 12/12/2026:** mọi kết quả TRƯỚC 12/12 chạy trên khung tính SAI thanh khoản (giá điều chỉnh × KL thật → giá trị quá khứ bị tính thấp; xem `20261212_ra_soat/BAO_CAO_RA_SOAT.md`) và S0+A dùng trendline 2 điểm. Sửa thanh khoản: Bản 4 8,86 → 10,28 (bỏ 2021), S0+A 19,16 → 19,09.

Lập 02/12/2026. **Mọi ý tưởng mới phải ghi vào đây TRƯỚC khi chốt luật**; tra bảng này trước khi đề xuất bất cứ họ nào.
Điều kiện của anh: chỉ mua cổ phiếu cơ sở, không phái sinh, không bán khống, giữ vài tuần, vốn ~200 triệu.
Cột "Nếu thiếu quá khứ": BT = backtest được; PT = chỉ chạy giấy từ nay (không có dữ liệu quá khứ); KO = thị trường không cung cấp dữ liệu → bỏ.
Nguồn đánh dấu (*) là em ghi theo hiểu biết, CHƯA mở và xác minh — phải xác minh trước khi chốt luật.

## Mã dữ liệu (chi tiết và note cho Hermes: `research/hermes/NHO_HERMES_LAY_DU_LIEU_20261202.md`)
G = giá/khối lượng ngày (CÓ, 2007–nay, thiếu mã hủy trước 2022) · D1 BCTC quý + ngày công bố · D2 lịch sử thay đổi rổ chỉ số/ETF · D3 danh sách cắt margin · D4 giao dịch nội bộ/cổ đông lớn · D5 sự kiện doanh nghiệp đầy đủ · D6 khối ngoại + room theo mã · D7 phân ngành + nhóm tập đoàn · D8 vĩ mô/thị trường (dư nợ margin, lãi suất) · D9 mã hủy niêm yết trước 2022 kèm giá · D10 dữ liệu trong phiên (phút)

## A. Dòng tiền bắt buộc (ưu tiên cao nhất)
| # | Chiến lược | Nguồn | Cơ chế | Dữ liệu | Trạng thái |
|---|---|---|---|---|---|
| A1 | Đón ETF cơ cấu rổ (VN30, VNDiamond, VNFIN Lead, FTSE, MVIS) | Harris & Gurel 1986*; Shleifer 1986*; Chen, Noronha & Singal 2004* | Quỹ chỉ số buộc mua/bán theo rổ | D2 + G | Thử bằng ước đoán khối lượng 29/11 (`20261129_etf_dong_duc`): mua mã bị bán −0,83%/lệnh. **02/12: thử VN30 với ngày công bố thật (`20261202_etf_vn30`): mã thêm +1,45%/lệnh sau phí (t 2,10) nhưng 8/13 kỳ dương → trượt sát nút; mã bị loại −2,87% (t −3,43) → ứng viên luật né.** VNDiamond/FTSE/MVIS chưa thử |
| A2 | Mã bị đưa vào/ra danh sách cắt margin | (cần tìm nguồn) | Người vay buộc bán | D3 + G | Chưa thử. Nếu thiếu quá khứ: PT |
| A3 | Mã hết room ngoại | (cần tìm nguồn) | Khối ngoại không mua thêm được | D6 + G | **Đã thử 02/12 (`20261202_a4_c3_a3`): 2019–2022 z 1,47 → không có lợi thế theo luật; nhưng hơn rõ mốc "top 20 thanh khoản" (z −2,85) → chạy lại với mốc cùng thanh khoản: z 1,77 → vẫn không có lợi thế** |
| A4 | Né mã phát hành thêm / chia quyền mua | Loughran & Ritter 1995* | Pha loãng, cung tăng | D5 + G | **Đã thử 02/12: z −3,89 (đạt luật né theo tiêu chí) nhưng top 20 thanh khoản không tín hiệu cũng z −3,67 → KHÔNG xác nhận được** |
| A5 | Hết hạn khóa cổ phiếu phát hành riêng lẻ | Field & Hanka 2001* | Cung bán ra khi hết hạn | D5 + G | Chưa thử |
| A6 | Bán tháo toàn thị trường (≥10% mã sàn) | Brunnermeier & Pedersen 2009* | Gọi ký quỹ dây chuyền | G | Đã thử 29/11: không lợi thế (−0,49%, t −0,5) |
| A7 | Áp lực bán khi hàng về T+2 | — | Lướt sóng bán ngay | G | Đã thử 29/11: có thật nhưng < phí |

## B. Hành vi người trong cuộc và doanh nghiệp
| # | Chiến lược | Nguồn | Cơ chế | Dữ liệu | Trạng thái |
|---|---|---|---|---|---|
| B1 | Lãnh đạo/cổ đông lớn mua vào | Lakonishok & Lee 2001*; Cohen, Malloy & Pomorski 2012* | Người trong cuộc biết nhiều hơn | D4 + G | **Đã thử 02/12 (`20261202_d5_noibo_cotuc`, bản "cơ hội" của Cohen-Malloy-Pomorski, dùng đăng kí mua): 2012–2022 z 1,65, thắng ngẫu nhiên 7/11 năm, vốn dùng 6% → trượt (ít mẫu), hướng đúng; 02/12 phát hiện mốc so sánh thiên lệch (top thanh khoản tự nó z −3,67) → chạy lại 02/12 với mốc ngẫu nhiên cùng thanh khoản (`20261202_moc_thanh_khoan`): z 1,70 → vẫn TRƯỢT** |
| B2 | Mua cổ phiếu quỹ | Ikenberry, Lakonishok & Vermaelen 1995* | Tín hiệu bị định giá thấp | D5 + G | Chưa thử |
| B3 | Tháng được dự báo trả cổ tức | Hartzmark & Solomon 2013 (đã xác minh) | Nhà đầu tư thích cổ tức | D5 + G | **Đã thử 02/12: 2009–2022 z 1,68 (số 1,11 là lần chạy sai nmin=5) → trượt; có thể bị đánh giá thấp do chọn top thanh khoản** |

## C. Thông tin lan chậm
| # | Chiến lược | Nguồn | Cơ chế | Dữ liệu | Trạng thái |
|---|---|---|---|---|---|
| C1 | Phản ứng chậm sau công bố lợi nhuận (PEAD) | Bernard & Thomas 1989 (đã xác minh) | Phản ứng thiếu với tin lợi nhuận | D1 + G | **Đã thử 02/12 (`20261202_pead`): 2021–2022, +8,42%/lệnh vượt VN-Index vs ngẫu nhiên +2,64%, z 2,00, nhưng t theo quý 0,77 (6 quý) → trượt vì ít mẫu. **Biến thể C1b (lợi nhuận sau thuế, 2018–2022): ĐẠT vòng 1** (16,5%/năm vs ngẫu nhiên 3,7%, z 4,36) → chung kết hạng 1. **Đề thi 2023–nay: TRƯỢT** (+15,4% vs ETF VN30 +81,8%; vẫn hơn ngẫu nhiên z 1,89)** |
| C2 | Mùa báo cáo / phần thưởng tháng công bố | Frazzini & Lamont 2007* | Chú ý dồn vào mùa BCTC | D1 + G | Chưa thử |
| C3 | Đà tăng theo ngành | Moskowitz & Grinblatt 1999* | Tin ngành lan chậm | D7 + G | **Đã thử 02/12: 2010–2022 z 2,57, thắng 9/13 năm → ĐẠT vòng 1 (dưới Bonferroni); 2,9%/năm, sụt −62,7% → anh LOẠI 11:18 (thua lãi tiết kiệm)** |
| C4 | Mã lớn dẫn mã nhỏ trong ngành / tập đoàn | Hou 2007*; Cohen & Frazzini 2008* | Thông tin lan chậm theo liên kết | D7 + G | Chưa thử |
| C5 | Đà tăng "êm" (FIP) | Da, Gurun & Warachka 2014 (đã xác minh) | Ít chú ý tin đến từ từ | G | **Đã thử 02/12: trượt** (−1,2%/năm 2012–2022) |

## D. Cơ bản doanh nghiệp (~99 tín hiệu trong danh mục Chen & Zimmermann, cần D1)
| Nhóm | Chiến lược | Nguồn | Cơ chế | Dữ liệu | Trạng thái |
|---|---|---|---|---|---|
| D | Giá trị (P/E, P/B), chất lượng/lợi nhuận gộp (Novy-Marx 2013*), tăng trưởng tài sản (Cooper, Gulen & Schill 2008*), dồn tích (Sloan 1996*), F-score (Piotroski 2000*), … | (từng bài) | | D1 + G | Chưa thử |

## E. Khi nào được chơi (toàn thị trường)
| # | Chiến lược | Nguồn | Cơ chế | Dữ liệu | Trạng thái |
|---|---|---|---|---|---|
| E1 | VN-Index dưới MA40 tuần thì đứng ngoài | — | Xu hướng | G | Đã thử 28/11: **đang dùng** trong chiến lược 52 tuần |
| E2 | Độ rộng thị trường, Stochastic thị trường | — | | G | Đã thử 29/11: loại |
| E3 | Thanh khoản toàn sàn so với trung bình | Amihud 2002* (thanh khoản thị trường) | Thanh khoản cạn → lợi nhuận kém | G | Chưa thấy trong sổ — rà lại trước khi thử |
| E4 | Dư nợ margin toàn thị trường | (cần tìm nguồn) | Đòn bẩy cao → dễ bán tháo | D8 | Chưa thử (dữ liệu quý) |
| E5 | Khối ngoại mua/bán ròng toàn thị trường | Froot, O'Connell & Seasholes 2001* | Dòng tiền ngoại dẫn dắt | D6 | Chưa thử |
| E6 | Lãi suất liên ngân hàng / chính sách NHNN | Jensen, Mercer & Johnson 1996* | Tiền tệ nới → cổ phiếu tốt | D8 | Chưa thử |

## F. Giá và khối lượng (phần lớn ĐÃ THỬ — đừng làm lại)
| # | Chiến lược | Nguồn | Cơ chế | Dữ liệu | Trạng thái |
|---|---|---|---|---|---|
| F1 | Gần đỉnh 52 tuần | George & Hwang 2004 | | G | **Đang dùng** (chiến lược chuẩn S0) |
| F2 | Đảo chiều ngắn hạn | Jegadeesh 1990 | | G | Đã thử 28/11: −14,4%/năm (VN ngược Mỹ) |
| F3 | Rủi ro/biến động thấp, IdioVol, Beta | Ang 2006; Bali 2008; Ali-Hwang-Trombley 2003 | | G | Đã thử 28–29/11: IdioVolAHT phòng thủ tốt nhưng không bền; ghép với 52 tuần đã thử |
| F4 | Đà tăng 6/12 tháng, đà tăng riêng, xu hướng | Jegadeesh-Titman 1993; Blitz 2011 | | G | Đã thử: không |
| F5 | Mua sau phiên trần/sàn | Kim-Rhee 1997 | | G | Đã thử: không |
| F6 | Khối lượng cao bất thường (HVRP) | Gervais, Kaniel & Mingelgrin 2001 | | G | Đã thử 28/11 (−5,0%) và lặp lại 02/12 (2,6% vs ngẫu nhiên 2,7%): không |
| F7 | Lãi qua đêm | Lou, Polk & Skouras 2019 | | G | Đã thử: không |
| F8 | Mùa vụ cùng tháng, Tết, cuối/đầu tháng | Heston-Sadka 2008 | | G | Đã thử: Tết có thật nhưng nhỏ (~2%/năm) |
| F9 | Thanh khoản kém, chênh lệch mua-bán, PriceDelay, MaxRet, Skew, Coskew, VolSD, VolumeTrend… | danh mục Chen & Zimmermann | | G | Đã thử 29/11 (39 tín hiệu): chỉ 52 tuần bền |
| F10 | StochRSI, 3 chỉ báo (video), tăng nóng, đi êm, đường hỗ trợ | — | | G | Đã thử 28–29/11: không thêm vào chuẩn |
| F11 | **Giá vốn bình quân theo khối lượng (lãi/lỗ chưa chốt của đám đông)** | Grinblatt & Han 2005* | Nhà đầu tư neo vào giá mua, ngại bán lỗ → giá chậm điều chỉnh | G | **Đã thử 02/12 (`20261202_f11_cgo`): 2011–2022 z 3,69 (qua Bonferroni), thắng 9/12 năm → ĐẠT vòng 1; nhưng 5,5%/năm < VN-Index, sụt −52% → anh LOẠI 11:18 (thua lãi tiết kiệm)** |
| A8 | Bán mã đang giữ khi bị công bố loại khỏi VN30 (luật né) | như A1 | ETF buộc bán | D2 + G | Đã thử 02/12 ghép vào S0 (`20261202_s0_ne_vn30`): S0 chỉ giữ mã bị loại 1/37 lần → không đủ mẫu, không thêm vào S0. Còn dùng được cho chiến lược giữ mã lớn |
| F12 | Volume profile đúng nghĩa (vùng giá khớp nhiều: POC, value area) | Chưa tìm được nghiên cứu học thuật mạnh — công cụ thực hành (Market Profile) | Vùng giá nhiều người mua làm hỗ trợ/kháng cự | D10 (bản thô từ G) | Chưa thử. Cần dữ liệu phút; nếu chỉ có gần đây: PT |
| F13 | **Kéo về EMA50 + RSI14 (40–60, đang tăng)** | — | Giá hồi về EMA50 trong xu hướng tăng, RSI trung tính đang lên | G | Đã thử 07/12 (`20261207_EMA_RSI_keo_ve`): TRƯỢT |
| F14 | **Xếp hạng MAD (MA21 / MA200)** | — | Độ lệch MA ngắn so MA dài làm thước xếp hạng | G | Đã thử 07/12 (`20261207_MAD`): TRƯỢT |
| F15 | **Kéo về EMA50 + phá trendline + RSI cắt lên 40/50** | — | Hồi về EMA + phá trendline giảm + RSI vượt ngưỡng | G | Đã thử 08/12 (`20261208_EMA_TL_RSI`): TRƯỢT (0–7/50 placebo) |
| F16 | **EMA20 cắt lên EMA50 + VR ≥ 1 + higher high + không rung lắc/kéo xả** | — | Bắt điểm bắt đầu sóng, lọc đầu cơ | G | Đã thử 08/12 (`20261208_EMA_cat_len`): TRƯỢT (29/50 placebo; TK 4,2%/năm) |
| F17 | **EMA20 cắt lên EMA50 + RSI > 50 + MACD > 0 + không rung lắc/kéo xả** | — | Như F16, thay VR/HH bằng RSI/MACD | G | Đã thử 08/12 (`20261208_F17_EMA_RSI_MACD`): TRƯỢT sát (42/50); TK 11,6%/năm, bỏ 2021 còn 6,3%. Lọc lỗ sâu, mã tăng nóng, LNST, góc cắt: đều trượt (`20261208_F17_*`, `20261209_F17_co_ban`, `20261209_goc_cat_EMA`) |
| F18 | **Lọc thêm cho S0+A / Bản 4: chờ về EMA5/10, vượt EMA5/10, góc 5 phiên, góc lúc cắt EMA20/50, "leo đều" (Frog in the Pan; cắt thoải ≥ 60 phiên)** | Da, Gurun & Warachka 2014* (leo đều) | Canh điểm vào / chọn kiểu tăng | G | Đã thử 08–09/12 (`20261208_S0_cho_EMA`, `20261208_S0_vuot_EMA`, `20261209_goc_S0A_Ban4`, `20261209_goc_tai_diem_cat`, `20261209_leo_deu`): TẤT CẢ TRƯỢT. Góc cắt không tách thắng/thua lớn (`20261209_goc_thang_thua`) |
| F19 | **RS so với VN-Index cho S0+A / Bản 4: xếp hạng RS 30/45/60 trong nhóm ≥ 80% đỉnh; RS10 > RS30/60; EMA5 > EMA20 + RS30 > 0; EMA20 cắt EMA200 + RS30 > 1 (tín hiệu riêng)** | — | Mã mạnh hơn thị trường gần đây | G | Đã thử 09/12 (`20261209_RS_xep_hang`, `20261209_RS10_tang_toc`, `20261209_RS10_Ban4`, `20261209_EMA5_RS30`, `20261209_EMA20_200_RS30`): TẤT CẢ TRƯỢT. Xếp theo RS kém hơn xếp theo gần đỉnh 52 tuần (~10%/năm so với 19,7% bỏ 2021) |
| F20 | **Khoảng cách EMA10/EMA200 (lệnh xa EMA200), chia vốn theo khoảng cách** | Avramov-Kaplanski-Subrahmanyam 2021* (MAD, ngược chiều ở VN) | Giá kéo xa đường dài hạn dễ quay đầu | G | Đã thử 09/12 (`20261209_KC_EMA10_200`, `20261209_KC_chia_von`): không phân biệt lãi; chia vốn Bản 4 đạt sát nút, S0+A trượt → coi là nhiễu (~1/24 lần thử) |
| F21 | **Đặc điểm từng lệnh S0+A/Bản 4 (10/12): tuổi cắt EMA, dốc EMA, Bollinger, nhóm điểm 52 tuần, RS từng nhóm, dao động 30–90 phiên, × cơ bản, phiên yếu nhất vs VN-Index, KL phiên giảm, vị trí so với đỉnh** | Ang-Hodrick-Xing-Zhang 2006*, Bali-Cakici-Whitelaw 2011* (dao động/vé số) | Tách lệnh thắng/thua | G | Đã thử 09–10/12 (`20261209_S0A_tuoi_cat_EMA`, `20261210_*`): không đặc điểm nào đạt. Phát hiện mô tả bền duy nhất: dao động mạnh 60 phiên → tỷ lệ thua lớn gấp ≥3 lần (12/12 ô) nhưng thắng lớn không ít hơn, lãi ròng vẫn dương |
| F22 | **Giảm vốn 50% cho lệnh dao động mạnh; không mua "dao động mạnh + vừa lập đỉnh mới"** | như F21 | Né đuôi lỗ dày | G | Đã thử 10/12 (`20261210_chia_von_dao_dong`, `20261210_chan_dd_dinh_moi`): TRƯỢT cả S0+A và Bản 4 (0/27, 0/9 bộ tham số hơn mốc; không hơn chặn/giảm ngẫu nhiên) |
| F23 | **Luật bán sau khi mua cho S0+A/Bản 4 (11/12): RSI < 50/40, chạm BB, EMA5/20 & 9/21 cắt xuống + RSI giảm, nến đỏ mạnh, kém VN-Index 5/10%, cắt lỗ theo MAE (ngưỡng chọn 2013–19, thử 2020–26)** | — | Bán sớm lệnh sắp thua lớn | G | Đã thử 11/12 (`20261211_RSI_BB_sau_mua`): TRƯỢT tất cả — bán ở chỗ trũng, lãi phần còn lại sau tín hiệu ≈ 0 đến dương |
| F24 | **Mua 2 lần: nửa vốn lúc tín hiệu, nửa còn lại khi lệnh đã lên +X%** | Thực hành (nhồi lệnh theo đà); chưa thấy nghiên cứu học thuật | Lệnh thua lớn hầu như không lên (MFE +1–3%) → chỉ mất nửa vốn | G | Đã thử 11/12 (`20261211_4_huong_dao_dong`): TRƯỢT cả 2 (S0+A 18,87 vs 19,16; Bản 4 8,89 vs 8,86 nhưng 2013–19 kém). Sụt giảm (S0+A −16,7, Bản 4 −21,6) chủ yếu do ít vốn |
| F25 | **Lọc/giảm vốn lệnh dao động mạnh có thông báo bán của nội bộ/cổ đông lớn 30 ngày trước** | Lakonishok & Lee 2001 (Mỹ: bán không dự báo — đã xác minh tóm tắt) | Cung bán ra / người trong cuộc thoát hàng | D4 + G | Đã thử 11/12 (`20261211_4_huong_dao_dong`): TRƯỢT — nhóm có thông báo bán vẫn lãi +2,9%/lệnh (S0+A), +0,65% (Bản 4), không kém nhóm còn lại |
| F26 | **Dao động phía giảm / phía tăng 60 phiên trước khi mua** | Bollerslev, Li & Zhao 2020 (đã xác minh: dao động tốt nhiều → lãi sau thấp hơn); Ang, Chen & Xing 2006* | Bất đối xứng dao động | G | Đã thử 11/12 (`20261211_4_huong_dao_dong`): không phân biệt được, 2 chiến lược ngược chiều (S0+A t 0,6; Bản 4 t −1,7) |
| F27 | **Bản 4: bán lệnh dao động mạnh khi VN-Index đóng cửa < MA50 lúc đang giữ** | — | Lệnh thua lớn Bản 4 hay trùng lúc thị trường giảm | G | Đã thử 11/12 (`20261211_4_huong_dao_dong`): TRƯỢT (2020–26 kém mốc, placebo 37/50) |
| F28 | **S0+A: trendline chặt hơn cho mã dao động mạnh (đáy tuần xác nhận nhanh; đường hỗ trợ nến ngày)** | — | Bán sớm hơn khi gãy cấu trúc đáy | G | Đã thử 11/12 (`20261211_S0A_trendline_chat`): TRƯỢT (18,59–19,11 vs mốc 19,16) |
| F29 | **Cắt lỗ −5% cho mã dao động mạnh, mua lại khi hồi +2% so với giá mua** | — | Lệnh thắng hiếm khi xuống −5%, nếu có thì hồi luôn | G | Đã thử 11/12 (`20261211_cat5_mua_lai`): TRƯỢT — S0+A 18,30 vs 19,16; Bản 4 9,31 vs 8,86 nhưng placebo 38/50 (cắt/mua lại ngẫu nhiên cũng 9,02) |
| F30 | **Lệnh dao động mạnh: có tin (tốt/xấu: cổ tức, nội bộ mua/bán, phát hành, LNST quý) vs không có tin 30 ngày trước** | Chan 2003 (Mỹ: biến động không tin → đảo chiều; có tin → đi tiếp) | Biến động không tin = chuẩn bị bay? (ý anh) | D4 + D5 + D1a | Đã thử 11/12 (`20261211_tin_tuc`): không phân biệt được (|t| ≤ 1,4), dừng |
| F31 | **S0+A: mã dao động mạnh chỉ mua khi có phiên tăng mạnh (≥1/2 độ lệch chuẩn + KL, hoặc phá đỉnh 20 phiên)** | — | Mua khi xu hướng rõ (ý anh) | G | Đã thử 12/12 (`20261212_S0A_cho_tang_manh`): TRƯỢT — 2013–19 kém (−1,4 đến −3,1), 2020–26 hơn (+0,3 đến +1,3), bỏ 2021 17,73–18,94 vs 19,16 |
| F32 | **S0+A: đường hỗ trợ 3 điểm (cần lần chạm thứ 3) thay đường 2 điểm; mã không có đường: (1) đường 3 điểm nến ngày, (2) không bán theo trendline, (3) xét top 20 hằng ngày và thay** | Quy tắc 3 điểm (StockCharts/Murphy) | Trendline có xác nhận (ý anh) | G | Đã thử 12/12 (`20261212_trendline_3_diem`): không đạt đủ — Bản 1 đạt 4/5 (sụt kém 2,3 điểm), 20,72 vs 19,09 trên khung đã sửa thanh khoản nhưng 16,21 vs 19,16 trên khung cũ; Bản 2 sụt kém 3,2; Bản 3 kém mốc — **CẢNH BÁO: cách vẽ đường 3 điểm do Claude tự đặt, CHƯA được anh duyệt, đã thấy sai khi vẽ (luôn chuyển sang đường mới nhất/dốc nhất); không coi là kết luận về trendline** |
| F33 | **Bản 1 (F32) + xem xét hằng ngày: thủng đường ngày hoặc rớt top 20 → bán và thay ngay (K1); chỉ thủng đường ngày → thay ngay (K2)** | — | Ý anh | G | Đã thử 12/12 (`20261212_trendline_3_diem`): TRƯỢT — K1 18,44, K2 19,17 vs mốc 19,09 (Bản 1 20,72); khung cũ kém xa — **CẢNH BÁO: cách vẽ đường 3 điểm do Claude tự đặt, CHƯA được anh duyệt, đã thấy sai khi vẽ (luôn chuyển sang đường mới nhất/dốc nhất); không coi là kết luận về trendline** |
| F34 | **S0+A: đường hỗ trợ theo ĐẶC TẢ v2.1 (3 lần chạm, giữ đường dài nhất đến khi gãy, gãy = đóng cửa tuần / 2 phiên ngày, hết hạn sau 52 tuần/120 phiên không chạm); Bản 2 = chỉ đường tuần, Bản 1 = + đường ngày** | StockCharts/Murphy, Bulkowski, CMT | Trendline đúng chuẩn | G | Đã thử 12/12 (`20261212_trendline_3_diem/BAO_CAO_v2.md`): TRƯỢT — Bản 2 20,78 vs 19,09 (khung cũ cũng hơn) nhưng sụt −25,3 vs −21,4, do vốn dùng 71% vs 60%; Bản 1 không hơn placebo (26/50) |

## G. Không phù hợp điều kiện của anh (ghi để khỏi xét lại)
Dispersion, gamma scalping, box spread (cần quyền chọn); funding rate (tiền mã hóa); trái phiếu chuyển đổi, cặp mã (cần bán khống). Mất cân bằng phiên ATC: cần dữ liệu sổ lệnh lúc ATC (D10), chưa chắc sàn VN công bố → kiểm tra, nếu không có: KO.
