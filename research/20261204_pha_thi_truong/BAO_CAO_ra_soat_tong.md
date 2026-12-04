# BÁO CÁO RÀ SOÁT – các chiến lược đã thử (28/11 → 04/12/2026)
Rà toàn bộ repo: danh mục chiến lược, 9 file handoff, code lõi của Bản 4 và S0, file chạy giấy. Các lỗi nghi ngờ đều đã được **chạy kiểm bằng số** theo `LUAT_CHOT_TRUOC_ra_soat_Ban4.md`, viết trước khi chạy. "ĐÃ ĐO" là số chạy thật. "Ý KIẾN" là nhận định chưa kiểm.

## 1. Kết luận ngắn
1. **Con số 15,75%/năm của Bản 4 là quá lạc quan.** Sửa 5 giả định thiếu thực tế thì còn **khoảng 12,5%/năm** (2013–2026). Phần sửa nặng nhất là dữ liệu sàn sai và thứ tự tiền trong tài khoản.
2. **So đúng mốc thì lợi thế lãi gần như mất.** VN-Index không tính cổ tức nên thấp hơn khoản đầu tư thụ động thật khoảng 2,7 điểm/năm. Giai đoạn 2017–2026, ETF VN30 lãi 12,1%/năm, còn Bản 4 bản thực tế lãi 12,9%/năm. **Lợi thế thật của Bản 4 là sụt vốn nhỏ** (−20% so với −48% của ETF), không phải lãi cao hơn.
3. **Kết quả tài khoản từng năm có nhiễu lớn** vì tối đa 10 lệnh nên chỉ thực hiện được 60% tín hiệu. Chỉ cần bỏ ngẫu nhiên 5% tín hiệu, lãi năm 2021 đã dao động từ 69% đến 96%. Nhiều phép so sánh "biến thể thắng Bản 4 ở X năm" trước đây nằm trong vùng nhiễu này.
4. **Vốn nằm im trung bình 55%** và đang được tính lãi 0. Chưa phép thử nào cho phần tiền này sinh lãi.
5. Không phát hiện lỗi nhìn trước tương lai trong tín hiệu Bản 4. Việc mua sát trần và bán khi nằm sàn chỉ ảnh hưởng không đáng kể.

## 2. Lỗi đã xác nhận bằng số (Bản 4, 2013–2026)
Ngưỡng "đáng kể" chốt trước: lãi kép thay đổi ≥ 1 điểm/năm, hoặc lãi tài khoản lệch ≥ 2 điểm ở ít nhất 3 năm.

| # | Lỗi | Lãi kép | Thay đổi | Số năm lệch ≥ 2 điểm | Đáng kể? |
|---|---|---|---|---|---|
| 0 | Bản 4 gốc | 15,75% | – | – | – |
| 1 | **Mã chưa lên HOSE vẫn bị tính là HOSE** (47 mã có ngày chuyển sàn trong file) | 14,42% | −1,34 | 5 | **Có** |
| 1b | Như 1, cộng ước lượng thêm mã chuyển sàn qua biên độ giá | 14,47% | −1,28 | 7 | **Có** |
| 2 | Lệnh có phiên giá nhảy quá ±7,5% (nghi lỗi dữ liệu) | 15,14% | −0,62 | 3 | Có (theo số năm) |
| 3 | Chọn mã dựa vào giá mở cửa ngày mai (mua sát trần) | 15,75% | 0,00 | 0 | Không (chỉ 4 lệnh) |
| 4 | Bán khi giá nằm sàn | 15,85% | +0,10 | 1 | Không (40 lệnh) |
| 5 | **Tiền bán lúc đóng cửa được dùng để mua lúc mở cửa cùng ngày** | 14,62% | −1,13 | 10 | **Có** |
| 6 | Mua lại mã đang giữ (146 lần) | 15,35% | −0,41 | 4 | Có (theo số năm) |
| 7 | Phí 0,4% khứ hồi (có thuế bán 0,1%) | 14,91% | −0,84 | 1 | Gần ngưỡng |
| 7 | Phí 0,5% | 14,08% | −1,67 | 5 | Có |
| 9b | **Gộp 1, 1b, 3, 4, 5, 6 + phí 0,4% = "Bản 4 thực tế hơn"** | **12,48%** | **−3,28** | 12 | **Có** |

**Giải thích lỗi 1.** File `universe_history.csv` ghi sàn **hiện tại** của mã, nên code coi mọi mã đang ở HOSE là HOSE từ năm 2013. Ví dụ theo chính file này: ACB ở HNX đến 12/2020, DGC ở HNX đến 07/2020, GVR ở UPCoM đến 03/2020, BSR ở UPCoM đến 01/2025. Bản 4 có 64 lệnh trên các mã này **trước khi chúng lên HOSE**, nhiều nhất là ACB (13 lệnh) và BSR (9 lệnh). Ngoài 47 mã có ngày chuyển, còn 72 mã HOSE có ít nhất 3 phiên giá nhảy quá ±7,5%. Điều này không thể xảy ra trên HOSE, nên nhiều khả năng các mã này từng ở HNX hoặc UPCoM: ví dụ VIB, LPB, SHB, VND, VIX, VCG, ORS. Lỗi này là nhìn trước tương lai, vì mình chỉ biết mã sẽ lên HOSE sau khi nó đã thành công.

**Giải thích lỗi 5.** Lệnh mua ATO khớp lúc 9h15, lệnh bán ATC khớp lúc 14h45. Code cũ cho bán trước rồi mới mua trong cùng một ngày. Như vậy suất trống và tiền bán chiều nay được dùng cho lệnh mua sáng nay, điều không làm được trong thực tế.

**20 lệnh lãi lớn nhất đều sạch.** Không lệnh nào có phiên nhảy quá biên độ, trừ CTR 2019 (khi còn ở UPCoM) và VIB 2020 (nghi còn ở UPCoM). Phần "vài cú lớn" của Bản 4 là có thật.

## 3. Mỗi năm một dòng: lãi tài khoản (%)
| Năm | Bản 4 gốc | Bản 4 thực tế hơn | Thực tế hơn + lãi tiền nhàn rỗi 4%/năm* | ETF VN30 | VN-Index (không cổ tức) | Vốn nằm im (Bản 4) |
|---|---|---|---|---|---|---|
| 2013 | +2,9 | +2,6 | +5,9 | – | +22,0 | 80% |
| 2014 | +40,0 | +37,0 | +40,8 | – | +8,1 | 67% |
| 2015 | +1,8 | +2,8 | +5,8 | – | +6,1 | 71% |
| 2016 | +14,2 | +6,9 | +9,6 | – | +14,8 | 57% |
| 2017 | +33,7 | +26,2 | +28,1 | +59,1 | +48,0 | 31% |
| 2018 | +4,0 | −0,4 | +2,4 | −11,6 | −9,3 | 69% |
| 2019 | +6,0 | −0,0 | +2,8 | +3,1 | +7,7 | 65% |
| 2020 | +55,4 | +46,5 | +49,8 | +22,0 | +14,9 | 52% |
| 2021 | +81,3 | +69,1 | +70,4 | +43,5 | +35,7 | 14% |
| 2022 | −4,1 | −11,5 | −8,9 | −32,9 | −32,8 | 74% |
| 2023 | +0,3 | +9,0 | +11,7 | +12,1 | +12,2 | 60% |
| 2024 | +2,8 | +7,2 | +8,9 | +20,8 | +12,1 | 37% |
| 2025 | +13,4 | +1,2 | +2,8 | +53,7 | +40,9 | 35% |
| 2026 | −1,9 | +1,9 | +4,5 | −12,7 | −8,7 | 68% |

\* Chỉ để minh họa, chưa phải phép thử chốt trước: giả định lãi cố định 4%/năm cho phần tiền nằm im.

| Chỉ số | Bản 4 gốc | Thực tế hơn | + lãi tiền nhàn rỗi* | ETF VN30 | VN-Index |
|---|---|---|---|---|---|
| Lãi kép 2017–2026 | 16,6% | 12,9% | 15,3% | 12,1% | 9,4% |
| Sụt vốn lớn nhất 2017–2026 | −21,9% | −19,8% | −19,3% | −47,7% | −45,3% |
| Lãi kép 2023–2026 | 3,5% | 4,8% | 7,0% | 16,0% | 12,1% |

Ý KIẾN: phép walk-forward ngày 03/12 cho thấy chọn thông số trên chính dữ liệu làm số đẹp thêm khoảng 2–3 điểm/năm. Trừ phần này, kỳ vọng thực tế cho Bản 4 là khoảng **9–11%/năm**, chưa tính lãi tiền nhàn rỗi, với sụt vốn khoảng −20%. Từ 2023 đến nay, Bản 4 thua ETF VN30 rõ rệt.

## 4. Nhiễu do giới hạn 10 lệnh (ĐÃ ĐO)
- 1.707 tín hiệu nhưng tài khoản chỉ thực hiện **1.034 lệnh (60%)**. 40% tín hiệu bị bỏ vì đã đủ 10 lệnh.
- Bỏ ngẫu nhiên 5% tín hiệu, chạy 200 lần. Khoảng giữa p10 và p90 (80% số lần chạy nằm trong khoảng này):

| Năm | Bản 4 gốc | p10 | Trung vị | p90 | Độ rộng |
|---|---|---|---|---|---|
| 2013 | 2,9 | 1,1 | 2,9 | 4,4 | 3,3 |
| 2014 | 40,0 | 33,5 | 37,6 | 40,0 | 6,5 |
| 2015 | 1,8 | 0,2 | 1,8 | 3,1 | 2,8 |
| 2016 | 14,2 | 10,7 | 13,8 | 15,8 | 5,1 |
| 2017 | 33,7 | 27,3 | 31,9 | 35,3 | 8,0 |
| 2018 | 4,0 | 0,1 | 3,5 | 6,2 | 6,0 |
| 2019 | 6,0 | 2,8 | 6,0 | 7,4 | 4,6 |
| 2020 | 55,4 | 51,6 | 58,4 | 65,2 | 13,6 |
| 2021 | 81,3 | 69,4 | 83,9 | 95,6 | 26,3 |
| 2022 | −4,1 | −8,1 | −4,1 | −1,8 | 6,4 |
| 2023 | 0,3 | −2,0 | −0,0 | 1,8 | 3,8 |
| 2024 | 2,8 | −5,0 | −0,8 | 3,1 | 8,0 |
| 2025 | 13,4 | 7,2 | 11,7 | 15,8 | 8,6 |
| 2026 | −1,9 | −4,6 | −1,9 | 0,4 | 5,0 |

- Lãi kép: p10 13,7%, trung vị 15,0%, p90 16,2%. Bản 4 gốc (15,75%) nằm gần đầu trên, tức là một lần chạy hơi "may".
- **Hệ quả:** mọi phép so sánh theo "số năm tốt hơn Bản 4" trước đây (cách thoát, bộ lọc, giữ lâu, mua thêm, walk-forward) đều có nhiễu ±3 đến ±13 điểm mỗi năm. Từ nay nên so bằng **lãi hơn rổ từng lệnh** (không phụ thuộc chỗ trống) và **trung vị của 200 lần chạy xáo nhẹ**, không dùng một lần chạy duy nhất.

## 5. Vấn đề chưa đo được hoặc chưa sửa được
| Vấn đề | Ảnh hưởng | Cách xử lý |
|---|---|---|
| **Thiếu mã hủy niêm yết trước 2024.** File chỉ ghi 26 mã rời HOSE xuống UPCoM (2024–2026), không có mã HOSE nào hủy trước đó | Chưa đo được. Với Bản 4 có lẽ nhỏ, vì mã sắp hủy hiếm khi ở gần đỉnh. Với S0 (cả 3 sàn) lớn hơn | Nhờ Hermes lấy danh sách và giá các mã hủy 2012–2023 (mục D9 trong danh mục) |
| **Ngày chuyển sàn thiếu**: mới có ngày cho 47 mã, thêm 72 mã nghi vấn | Như lỗi 1 | Nhờ Hermes lấy lịch sử niêm yết: sàn nào, từ ngày nào |
| **Mã bị tái sử dụng**: VHM có 48 phiên nhảy quá biên độ năm 2014–2016, nghi là của công ty khác trước khi Vinhomes niêm yết năm 2018 | Ghép giá 2 công ty vào một chuỗi | Kiểm ngày niêm yết; cắt dữ liệu trước ngày niêm yết thật |
| **S0 dùng biên độ giá theo sàn hiện tại** | Với mã từng ở HNX/UPCoM, chặn trần/sàn tính sai | Sửa cùng lúc với dữ liệu ngày chuyển sàn |
| **S0: mã bán vì giảm sàn vẫn có thể bị mua lại tuần sau** (handoff 28/11 ghi là chưa sửa) | Chưa đo | Kiểm lại code S0 và `paper_v2.py` |
| **Chạy giấy Bản 4 tính phí 0,15%/chiều, chưa có thuế bán 0,1%** | Lạc quan khoảng 0,8 điểm/năm | Sửa `ban4_paper.py`: thêm 0,1% khi bán |
| Chạy giấy dùng vốn 1 tỷ; vốn thật của anh khoảng 200 triệu | Lô 100 cổ phiếu làm lệnh bị làm tròn xuống. Ví dụ giá 80.000 đồng thì lệnh 20 triệu chỉ mua được 2 lô = 16 triệu (80%) | Thêm tài khoản giấy 200 triệu |
| So sánh với VN-Index (không cổ tức) thay vì ETF VN30 | Làm chiến lược trông tốt hơn khoảng 2,7 điểm/năm | Từ nay so với ETF VN30 |
| Phân tích từng lệnh dùng cả 1.707 tín hiệu, nhưng tài khoản chỉ làm 1.034 lệnh | Bộ lọc tốt trên danh sách tín hiệu chưa chắc tốt trên tài khoản | Báo cả hai |
| Bản 4 chưa từng có "đề thi" sạch: 2023–2026 đã xem nhiều lần | Không có số ngoài mẫu | Chỉ còn chạy giấy (đang chạy từ 04/12) |
| Các điều kiện nến gốc của V5 chưa walk-forward | Có thể còn số đẹp do chọn trên dữ liệu | Walk-forward nếu muốn, nhưng sẽ thêm lần thử |
| Đã thử khoảng 260–300 biến thể trên cùng bộ dữ liệu | Ngưỡng "có ý nghĩa" sau khi trừ số lần thử là z khoảng 3,5 | Dừng tìm biến thể giá/khối lượng mới |
| Báo cáo pha thị trường (04/12) gộp 2 nửa; luật sóng ngành đặt ngưỡng sai | Đã ghi trong báo cáo | – |
| Sáng 04/12 em chạy bảng pha thị trường mà **chưa đọc phép thử HMM ngày 01/12** (nhánh `hmm-trang-thai-20261201`, chưa có trong danh mục). Kết luận hai bên giống nhau: điều kiện theo trạng thái thị trường đổi dấu giữa hai nửa giai đoạn | Tốn công lặp lại, không sai kết luận | Thêm HMM và bảng pha vào `DANH_MUC_CHIEN_LUOC.md`; mỗi phiên đọc danh mục trên **mọi nhánh** trước khi đề xuất |

## 6. Chiến lược chưa thử
Tra theo `DANH_MUC_CHIEN_LUOC.md`, cộng thêm những thứ chưa có trong danh mục.

**Nên làm trước (có cơ chế rõ, ít rủi ro "đẹp do may"):**
1. **Tiền nhàn rỗi của Bản 4** (tiết kiệm, quỹ tiền tệ hoặc ETF VN30). Vốn nằm im trung bình 55%. Minh họa ở mức 4%/năm thêm khoảng 2,6 điểm/năm. Chưa thử.
2. **Lõi ETF VN30 + vệ tinh Bản 4.** Đã đề xuất 02/12, anh chưa chốt tỷ lệ.
3. **A5 Hết hạn khóa cổ phiếu phát hành riêng lẻ** và **B2 Doanh nghiệp mua cổ phiếu quỹ.** Dữ liệu sự kiện đã có. Cả hai đều chưa thử.

**Có dữ liệu nhưng lịch sử ngắn (từ 2018):**
4. Nhóm D cơ bản doanh nghiệp: giá trị (P/E, P/B), chất lượng, F-score, dồn tích. Khoảng 99 tín hiệu, chưa thử cái nào.
5. C2 Mùa báo cáo; C4 Mã lớn dẫn mã nhỏ trong ngành hoặc tập đoàn (cần sửa file ngành trước); E5 Khối ngoại mua/bán ròng toàn thị trường; E3 Thanh khoản toàn sàn.
6. A1 Cơ cấu rổ VNDiamond, FTSE, MVIS (mới thử VN30).

**Chỉ chạy giấy được (không có dữ liệu quá khứ):**
7. Order flow (mua/bán chủ động); A2 Danh sách cắt margin; F12 Volume profile theo nến phút; E6 Lãi suất liên ngân hàng (chưa có nguồn).

## 7. Đề xuất thứ tự việc
1. Lấy **"Bản 4 thực tế hơn"** làm số chuẩn mới, so với ETF VN30, và đánh giá bằng trung vị của nhiều lần chạy xáo nhẹ.
2. Sửa chạy giấy: thêm thuế bán 0,1%, thêm tài khoản 200 triệu.
3. Nhờ Hermes lấy lịch sử niêm yết (ngày lên/xuống từng sàn) và các mã hủy niêm yết 2012–2023.
4. Chốt luật cho phép thử "tiền nhàn rỗi" và "lõi ETF + vệ tinh". Đây là 2 việc có lợi rõ nhất mà chưa làm.

## File
`code/audit_ban4.py`, `code/audit2.py`, `code/audit3.py`, `code/audit_movers.py`; kết quả trong `out/audit_*.csv`.
