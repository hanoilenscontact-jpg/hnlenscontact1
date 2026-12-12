# BÁO CÁO — S0+A chỉ mua mã dao động mạnh khi mã tăng mạnh (12/12/2026)
Luật: LUAT_CHOT_TRUOC.md (10:40). Code: cho.py. Số: out/tong.csv, out/nam.csv, log.txt.
**Kết luận theo luật: TRƯỢT — cả 3 cách đều kém mốc (bỏ 2021) và kém ở 2013–19; không chạy placebo.**

| | Bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt | Năm hơn mốc | Lần chờ / được mua / phiên chờ TB |
|---|---|---|---|---|---|---|
| Mốc S0+A | 19,16 | 28,69 | 8,79 | −18,2 | — | — |
| T1: tăng ≥ 1 độ lệch chuẩn ngày + KL ≥ TB20 | 18,72 | 26,58 | **10,05** | −16,5 | 6/13 | 353 / 212 / 4,5 |
| T2: tăng ≥ 2 độ lệch chuẩn + KL ≥ TB20 | 17,73 | 25,55 | **9,11** | −16,0 | 5/13 | 343 / 123 / 8,6 |
| T3: đóng cửa vượt đỉnh 20 phiên | 18,94 | 27,31 | **9,75** | −16,0 | 7/13 | 355 / 257 / 3,0 |

## Từng năm (%)
| Năm | Mốc | T1 | T2 | T3 |
|---|---|---|---|---|
| 2013 | 39,7 | 38,6 | 27,2 | 34,8 |
| 2014 | 31,1 | 29,7 | 27,6 | 29,9 |
| 2015 | 9,4 | 9,8 | 11,5 | 10,4 |
| 2016 | 23,5 | 24,3 | 28,3 | 23,9 |
| 2017 | 71,8 | 60,4 | 57,2 | 67,5 |
| 2018 | 13,1 | 11,9 | 12,6 | 13,3 |
| 2019 | 21,5 | 18,0 | 19,4 | 19,0 |
| 2020 | 39,1 | 45,0 | 38,1 | 43,8 |
| 2021 | 92,1 | 66,4 | 53,6 | 66,7 |
| 2022 | −7,0 | −5,0 | −3,5 | −5,4 |
| 2023 | −4,3 | −2,8 | −1,7 | −3,2 |
| 2024 | 23,8 | 22,4 | 21,9 | 22,2 |
| 2025 | 19,0 | 18,2 | 14,3 | 18,0 |
| 2026 | −9,9 | −9,2 | −8,3 | −8,8 |

- Cả 3 cách đều sụt ít hơn (−16 đến −16,5 so với −18,2) và đều hơn mốc ở 2020–26 (bỏ 2021): +0,3 đến +1,3 điểm/năm, chủ yếu nhờ giảm lỗ ở các năm xấu 2022, 2023, 2026.
- Nhưng 2013–19 kém rõ ở cả 3 (−1,4 đến −3,1 điểm/năm), nhất là 2013 và 2017 — những năm mã dao động mạnh chạy tốt ngay sau khi vào danh mục, chờ tăng mạnh thì mua đắt hơn hoặc lỡ.
- Chờ làm suất để tiền: 353 lần chờ, 141 lần (T1) không bao giờ mua vì mã rời danh mục trước khi tăng mạnh; vốn dùng TB giảm từ 58,3% xuống 53–56%. Một phần "sụt ít hơn" đến từ ít vốn hơn.
- Năm 2021 (bị bỏ khi kết luận) kém rất xa (66 so với 92).
- Giai đoạn đổi chiều (2013–19 kém, 2020–26 hơn) giống nhiều phép thử trước — đây là dấu hiệu không bền theo luật đã chốt.
Phép thử thứ ~47. Dữ liệu: data_gop chép 11/12 (repo cập nhật 11/12 19:54 nhưng em giữ dữ liệu cũ để so được với mốc 11/12).

## Bổ sung 11:35 — Còn lệnh thua lớn không? Trendline có bị vẽ sai không? (phan_tich.py, tl_kiem.py, ve.py; out/lenh_*.csv, out/thua_lon_moc_chi_tiet.csv, out/vi_du_thua_lon.png)
### Lệnh thua lớn (≤ −15%), lệnh dao động mạnh, bỏ 2021 (tính trên khung tài khoản)
| | Số lệnh | Lãi TB | Thua lớn | Thắng lớn (≥ +30%) | Lý do bán của lệnh thua lớn |
|---|---|---|---|---|---|
| Mốc S0+A | 295 | +1,96% | 30 (10,2%) | 21 | bị thay khi xoay vòng tuần (2 mã điểm thấp nhất danh mục): 17, nằm sàn: 9, gãy trendline: 4 |
| T1 (chờ tăng mạnh) | 149 | +0,78% | 18 (12,1%) | 10 | bị thay khi xoay vòng tuần: 10, nằm sàn: 5, gãy trendline: 3 |
→ Chờ tăng mạnh không giảm tỷ lệ thua lớn (12,1% so với 10,2%); chỉ mua ít lệnh hơn.
### Kiểm trendline
- Code: em viết lại hàm vẽ trendline có ghi giá trị đường từng tuần; trạng thái mở/đóng trùng 100% với hàm gốc swing_gate ở mọi mã kiểm. Đáy chỉ được dùng sau khi đã đủ 2 tuần xác nhận → không nhìn trước tương lai. Không thấy lỗi.
- Nhưng trendline gần như không phải thứ bán lệnh thua lớn: chỉ 4/30 lệnh. Trung vị lệnh thua lớn chỉ giữ 1 tuần; lúc mua, đường hỗ trợ nằm thấp hơn giá mua trung vị 40% (mã vừa tăng rất mạnh, 2 đáy gần nhất ở rất xa bên dưới). Lỗ xảy ra trong vài phiên, trước khi đường kịp có tác dụng; lệnh bị bán chủ yếu vì bị thay trong lần xoay vòng tuần (là 1 trong 2 mã có điểm gần đỉnh 52 tuần thấp nhất danh mục; bán đầu tuần sau) hoặc nằm sàn.
- Ví dụ (ảnh vi_du_thua_lon.png): HUT 2014 (gãy trendline, −38,6%), VHG 2013 (rớt top, −16,7%), AGM 2022 (nằm sàn, −37,7%).

> Sửa 12/12 13:30: các chỗ trước ghi "rớt khỏi top 20" là mô tả sai; luật thật là mỗi tuần thay 2 mã có điểm gần đỉnh 52 tuần thấp nhất trong danh mục (xem 20261212_ra_soat/BAO_CAO_RA_SOAT.md mục A3).
