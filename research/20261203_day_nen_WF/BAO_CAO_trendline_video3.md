# BÁO CÁO: 3 luật trendline trong video "Trendlines Explained" (04/12/2026)
Luật chốt trước khi chạy: `LUAT_CHOT_TRUOC_trendline_video3.md`. Code: `test15_trendline_video3.py`. Lời video: `Loi_video_Trendlines_Explained.txt`.

## 1. Kết luận ngắn
- **Cả 3 luật đều không đạt.** Không bản nào hơn mua cả rổ một cách đáng tin, và không bản nào có lãi tài khoản gần bằng VN-Index (+10,3%/năm).
- **T1, bật từ trendline có 3 điểm chạm:** gần như hòa vốn. Lãi TB mỗi lệnh khoảng 0%, hơn rổ −0,2% đến +0,1%. Đòi trendline phải có 3 điểm chạm (đúng ý video) không làm kết quả tốt hơn bản 2 điểm của phép thử trước.
- **C1, vùng hội tụ trendline và kháng cự cũ (chiến lược 1):** kém nhất. Thua rổ 0,6–0,9%/lệnh, ở cả 2013–19 lẫn 2020–26. Tài khoản lỗ khoảng 3%/năm.
- **C2, phá trendline giảm rồi test lại (chiến lược 2):**
  - Giai đoạn 2013–19 hơn rổ +0,4–0,6%/lệnh, nhưng 2020–26 lại thua rổ 0,2–0,9%.
  - Thoát theo video (chốt nửa ở đỉnh swing gần nhất, dời cắt lỗ về giá mua): tài khoản 2020–26 lỗ gần 10%/năm.
- **Video nói thắng 35–45% số lệnh là có lãi với R:R 1:3.** Trên HOSE, tỷ lệ thắng thực tế chỉ 28–32%, vừa đủ hòa vốn (T1) hoặc lỗ (C1).
- **Không có gì để thêm vào Bản 4.**

## 2. Cách làm (tóm tắt luật chốt trước)
- **Điểm swing:** đáy hoặc đỉnh của 7 phiên, chỉ dùng sau khi đã xác nhận 3 phiên. Vẽ theo râu nến. Trendline phải có ≥ 3 điểm swing chạm (cách đường ≤ 2%) và chưa bị phá.
- **Nến xác nhận:** nến tăng, đóng cửa cao hơn hôm trước, đóng cửa ở nửa trên nến. Mua ở giá mở cửa phiên sau.
- **T1:** giá đã từng chạy xa trendline tăng ≥ 5%, quay về chạm đường, rồi có nến xác nhận.
- **C1:** như T1, nhưng chỗ chạm phải trùng (cách ≤ 3%) với một kháng cự ngang cũ đã bị phá.
- **C2:** trendline giảm có 3 đỉnh. Một nến tăng đóng cửa vượt đường. Vùng test là biên độ của nến phá. Trong 15 phiên sau, giá lùi về vùng đó và có nến tăng mạnh (thân ≥ 50% biên độ) thì mua.
- **Cách thoát theo video:**
  - T1, C1: cắt lỗ ngay dưới nến xác nhận, chốt lời ở mức gấp 3 lần khoảng cắt lỗ.
  - C2: cắt lỗ ở đáy nến phá. Chốt nửa vị thế ở đỉnh swing gần nhất rồi dời cắt lỗ về giá mua, nửa còn lại chốt ở đỉnh swing kế tiếp.
  - Giữ tối đa 60 phiên.
- **Quy ước chung:** HOSE gồm mã hủy, thanh khoản ≥ 3 tỷ, phí 0,3%, bán sớm nhất phiên t+3 (T+2), 3 mã/ngày, tài khoản 10%/lệnh, tối đa 10 lệnh. Thông số lấy theo video, không dò. Báo riêng 2013–19 và 2020–26.

## 3. Tổng 12 biến thể (2013–2026)
| Luật | Cách thoát | Lọc | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ (t) | Hơn rổ 2013–19 / 2020–26 | Lãi TK/năm |
|---|---|---|---|---|---|---|---|---|
| T1 Bật trendline 3 điểm | giữ 15 phiên | không lọc | 715 | -0,1% | 47,6% | -0,2% (-0,5) | -0,4% / -0,1% | -1,2% |
| T1 Bật trendline 3 điểm | giữ 15 phiên | VNI>MA50 | 528 | +0,0% | 47,9% | +0,1% (0,1) | -0,2% / +0,3% | -0,8% |
| T1 Bật trendline 3 điểm | thoát theo video | không lọc | 707 | -0,1% | 31,4% | -0,1% (-0,2) | +0,0% / -0,2% | -0,6% |
| T1 Bật trendline 3 điểm | thoát theo video | VNI>MA50 | 518 | +0,1% | 31,9% | +0,1% (0,3) | +0,0% / +0,2% | +0,4% |
| C1 Vùng hội tụ | giữ 15 phiên | không lọc | 807 | -0,6% | 44,6% | -0,9% (-1,8) | -1,3% / -0,6% | -3,5% |
| C1 Vùng hội tụ | giữ 15 phiên | VNI>MA50 | 641 | -0,6% | 45,2% | -0,7% (-1,1) | -1,4% / -0,0% | -3,5% |
| C1 Vùng hội tụ | thoát theo video | không lọc | 802 | -0,5% | 28,9% | -0,7% (-1,8) | -0,7% / -0,7% | -3,0% |
| C1 Vùng hội tụ | thoát theo video | VNI>MA50 | 633 | -0,5% | 28,1% | -0,6% (-1,7) | -1,0% / -0,3% | -2,5% |
| C2 Phá trendline giảm + test lại | giữ 15 phiên | không lọc | 1.586 | +0,1% | 47,5% | +0,1% (0,2) | +0,4% / -0,3% | -0,3% |
| C2 Phá trendline giảm + test lại | giữ 15 phiên | VNI>MA50 | 1.080 | +0,1% | 45,9% | +0,1% (0,4) | +0,5% / -0,2% | +0,8% |
| C2 Phá trendline giảm + test lại | thoát theo video | không lọc | 1.578 | -0,3% | 52,9% | -0,2% (-0,8) | +0,4% / -0,8% | -3,9% |
| C2 Phá trendline giảm + test lại | thoát theo video | VNI>MA50 | 1.074 | -0,5% | 53,3% | -0,2% (-0,8) | +0,6% / -0,9% | -3,9% |

VN-Index cùng giai đoạn: +10,3%/năm. Mỗi luật chỉ có 40–110 lệnh/năm, nên vốn nằm không nhiều. Vì thế lãi tài khoản thấp hơn nhiều so với Bản 4.

## 4. Từng năm, thoát theo video, không lọc
### T1 Bật trendline 3 điểm
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 13.0 | -1,0% | 30,8% | -0,9% | -0,3% | +22,0% |
| 2014 | 30.0 | -2,7% | 16,7% | -1,2% | -8,9% | +8,1% |
| 2015 | 18.0 | +1,1% | 38,9% | +2,3% | +1,5% | +6,1% |
| 2016 | 21.0 | -2,1% | 19,0% | -2,0% | -4,0% | +14,8% |
| 2017 | 43.0 | +0,2% | 44,2% | -0,7% | -0,3% | +48,0% |
| 2018 | 43.0 | -0,4% | 32,6% | +1,1% | -2,0% | -9,3% |
| 2019 | 28.0 | -0,9% | 17,9% | -0,4% | +0,0% | +7,7% |
| 2020 | 45.0 | -0,8% | 26,7% | -1,5% | -5,5% | +14,9% |
| 2021 | 107.0 | +2,7% | 42,1% | +1,3% | +31,2% | +35,7% |
| 2022 | 71.0 | -1,8% | 21,1% | +0,3% | -13,5% | -32,8% |
| 2023 | 81.0 | -0,6% | 24,7% | -0,1% | -2,1% | +12,2% |
| 2024 | 68.0 | +0,8% | 39,7% | +1,3% | +6,8% | +12,1% |
| 2025 | 84.0 | +0,6% | 35,7% | +0,3% | +2,2% | +40,9% |
| 2026 | 55.0 | -1,3% | 27,3% | +0,2% | -6,7% | -8,7% |

### C1 Vùng hội tụ (chiến lược 1)
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 12.0 | -3,0% | 25,0% | -2,9% | -2,5% | +22,0% |
| 2014 | 32.0 | -2,8% | 15,6% | -1,8% | -9,8% | +8,1% |
| 2015 | 19.0 | -2,6% | 15,8% | -1,7% | -4,8% | +6,1% |
| 2016 | 23.0 | -0,4% | 39,1% | -0,3% | -1,1% | +14,8% |
| 2017 | 46.0 | +0,8% | 45,7% | +0,0% | +2,9% | +48,0% |
| 2018 | 46.0 | -0,0% | 32,6% | +2,0% | -0,9% | -9,3% |
| 2019 | 37.0 | -0,8% | 24,3% | -0,4% | -1,3% | +7,7% |
| 2020 | 60.0 | +1,1% | 38,3% | -0,1% | +3,4% | +14,9% |
| 2021 | 118.0 | +1,5% | 37,3% | -0,1% | +20,2% | +35,7% |
| 2022 | 72.0 | -2,9% | 13,9% | -0,9% | -19,5% | -32,8% |
| 2023 | 99.0 | -0,5% | 27,3% | -0,3% | -3,6% | +12,2% |
| 2024 | 74.0 | -0,3% | 29,7% | +0,6% | -1,3% | +12,1% |
| 2025 | 110.0 | -0,6% | 28,2% | -0,4% | -7,8% | +40,9% |
| 2026 | 54.0 | -2,1% | 18,5% | -0,7% | -11,0% | -8,7% |

### C2 Phá trendline giảm + test lại (chiến lược 2)
| Năm | Lệnh | Lãi TB/lệnh | % thắng | Hơn rổ | Lãi TK | VN-Index |
|---|---|---|---|---|---|---|
| 2013 | 30.0 | +1,9% | 60,0% | +1,2% | +3,2% | +22,0% |
| 2014 | 62.0 | +0,5% | 61,3% | +0,2% | +4,9% | +8,1% |
| 2015 | 49.0 | +0,3% | 61,2% | +0,6% | +3,2% | +6,1% |
| 2016 | 69.0 | -0,5% | 49,3% | -0,5% | -5,4% | +14,8% |
| 2017 | 89.0 | +1,2% | 65,2% | +0,5% | +10,5% | +48,0% |
| 2018 | 79.0 | -0,5% | 50,6% | +0,8% | -3,0% | -9,3% |
| 2019 | 119.0 | +0,1% | 53,8% | +0,4% | +2,5% | +7,7% |
| 2020 | 104.0 | +0,2% | 60,6% | -2,0% | +0,9% | +14,9% |
| 2021 | 154.0 | -0,3% | 53,2% | -2,3% | -4,3% | +35,7% |
| 2022 | 144.0 | -1,3% | 47,9% | +0,3% | -19,0% | -32,8% |
| 2023 | 168.0 | -0,5% | 51,8% | -0,6% | -9,7% | +12,2% |
| 2024 | 186.0 | -0,7% | 55,4% | -0,5% | -11,4% | +12,1% |
| 2025 | 160.0 | -0,4% | 48,1% | -0,4% | -8,8% | +40,9% |
| 2026 | 165.0 | -1,2% | 43,6% | +0,4% | -13,8% | -8,7% |

## 5. Kiểm tra
- **Đối chiếu tay 1 lệnh C2** (D2D, 07/2021): nến phá ngày 20/07 đóng cửa 22.936, vùng test 22.301–22.936. Ngày 22/07 có nến tăng thân 83% biên độ thì mua. Đúng luật.
- **Đối chiếu tay 1 lệnh C1** (08/2022): cắt lỗ đúng dưới nến xác nhận. Lệnh lỗ 7,4% do giá mở cửa giảm qua điểm cắt lỗ.
- **Số lần thử:** 12 biến thể, thông số theo video, không dò. Không bản nào có hệ số t > 1,5 ở cả 2 nửa.

## 6. Giới hạn
- Vẽ trendline bằng máy (theo điểm swing) có thể khác người vẽ bằng mắt. Video cũng nói "coi trendline như một vùng", và em đã dùng vùng ±1–3%.
- Video không đưa bằng chứng số liệu nào cho lời "đã giúp tôi kiếm nhiều tiền".
