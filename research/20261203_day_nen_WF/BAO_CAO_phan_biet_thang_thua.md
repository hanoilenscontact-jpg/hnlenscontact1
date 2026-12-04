# BÁO CÁO: Có phân biệt được lệnh thắng / thua bằng nến và chỉ báo kỹ thuật không? (03/12/2026)
Luật chốt trước khi chạy: `LUAT_CHOT_TRUOC_thang_thua.md`. Code: `t7_thang_thua.py`, `t7b.py`. Số gốc: `out_t7.txt`.

## 1. Kết luận ngắn
- **Không có chỉ tiêu nào đủ tin cậy để lọc lệnh.**
- **Cách thử:** chọn chỉ tiêu trên dữ liệu 2013–2019, rồi kiểm trên 2020–2026 (dữ liệu chưa dùng để chọn). Thêm walk-forward: mỗi năm chỉ được học từ các năm trước.
- **Đối chứng gần đỉnh 88% (C, 4.567 lệnh):** không chỉ tiêu nào qua. Walk-forward chỉ tách được 0,07%/lệnh, ngang với xáo trộn ngẫu nhiên (hơn 56% số lần xáo trộn).
- **Nền gần đỉnh (A, 1.052 lệnh):** walk-forward tách được 2,6%/lệnh, hơn 98% số lần xáo trộn. Nhưng kết quả này **không bền**:
  - Phần lớn đến từ 5 lệnh năm 2022.
  - Chỉ đúng chiều ở 6/10 năm.
  - Tính bình quân theo lệnh thì chênh chỉ còn khoảng 0,4%.
  - Chỉ tiêu được chọn gần như mọi năm là "giá càng cao hơn MA200 càng tốt", tức lại là quán tính giá.
- **Gần đáy 52 tuần (D1, 2.631 lệnh):** có 3 chỉ tiêu qua được cả train lẫn test:
  - Biến động 20 phiên thấp thì tốt hơn.
  - ATR% thấp thì tốt hơn.
  - Lãi 20 phiên cao thì tốt hơn.

  Nhưng nửa "tốt" vẫn thua rổ ở 8/10 năm. Nghĩa là lọc được lệnh đỡ tệ, chứ không biến chiến lược thành có lãi.

## 2. Cách làm
- **Biến dự báo:** hơn rổ của từng lệnh 15 phiên (lãi lệnh trừ lãi rổ HOSE cùng ngày).
- **25 chỉ tiêu,** đều tính đến giá đóng cửa ngày tín hiệu (không nhìn trước):
  - Nến: thân nến, bóng trên, vị trí đóng cửa, gap, % tăng trong ngày.
  - Đà giá: lãi 5/20/60/120 phiên, RSI14, RSI2, khoảng cách tới MA20/50/200, giá so với đỉnh và đáy 52 tuần.
  - Biến động và khối lượng: độ lệch chuẩn 20 phiên, ATR%, KL ngày / TB 20, KL 5 phiên / TB 60, giá trị giao dịch.
  - Thị trường: VN-Index lãi 20 phiên, VN-Index cách MA50, % mã trên MA50, tháng trong năm.
- **Chia đôi:** chỉ tiêu được chọn khi nhóm 20% cao nhất và nhóm 20% thấp nhất chênh nhau với hệ số t ≥ 2 trên 2013–2019. Chỉ tiêu đạt khi trên 2020–2026 vẫn cùng chiều và t ≥ 2.
- **Walk-forward 2017–2026:**
  - Mỗi năm chọn chỉ tiêu bằng dữ liệu các năm trước.
  - Chấm điểm lệnh của năm đó, chia thành nửa trên và nửa dưới.
  - So hơn rổ của 2 nửa.
- **Xáo trộn ngẫu nhiên 200 lần:** đảo hơn rổ giữa các lệnh trong cùng tháng, chạy lại walk-forward. Mục đích là biết chênh lệch bao nhiêu thì có thể chỉ do may.

## 3. Kết quả chia đôi (chỉ tiêu được chọn trên 2013–2019)
| Bộ lệnh | Chỉ tiêu chọn trên train (t) | Trên test 2020–2026 (t) | Đạt? |
|---|---|---|---|
| C gần đỉnh 88% | KL 5 phiên / TB 60 thấp thì tốt (−2,6) | −1,2 | Không |
| C gần đỉnh 88% | Giá trị GD thấp thì tốt (−3,0) | +0,6 (đổi chiều) | Không |
| A nền gần đỉnh | Lãi 5 phiên cao thì tốt (+2,3) | +1,1 | Không |
| A nền gần đỉnh | Cách MA200 xa thì tốt (+3,1) | −0,1 | Không |
| D1 gần đáy | Lãi 20 phiên cao thì tốt (+2,0) | +2,6 | Đạt |
| D1 gần đáy | Cách MA20 xa thì tốt (+2,9) | +2,0 | Sát ngưỡng, không |
| D1 gần đáy | Cách MA50 xa thì tốt (+2,1) | +1,9 | Không |
| D1 gần đáy | Biến động 20 phiên thấp thì tốt (−2,9) | −2,2 | Đạt |
| D1 gần đáy | ATR% thấp thì tốt (−2,8) | −2,9 | Đạt |

Với 25 chỉ tiêu, ngẫu nhiên đã có khoảng 1–2 chỉ tiêu trông như "có ý nghĩa" ở mỗi bộ lệnh. Các chỉ tiêu về nến ngày tín hiệu (thân, bóng, gap, vị trí đóng cửa) không chỉ tiêu nào được chọn ở cả 3 bộ.

## 4. Walk-forward từng năm: hơn rổ TB của nửa trên / nửa dưới (%/lệnh)
| Năm | C nửa trên | C nửa dưới | A nửa trên (số lệnh) | A nửa dưới (số lệnh) | D1 nửa trên | D1 nửa dưới |
|---|---|---|---|---|---|---|
| 2017 | +0,3 | +1,4 | +0,7 (64) | +1,7 (49) | −1,6 | −1,2 |
| 2018 | +3,2 | −0,2 | −2,9 (10) | −2,8 (10) | −1,2 | +0,3 |
| 2019 | +1,3 | +0,1 | +6,2 (13) | −1,0 (48) | −0,5 | −1,4 |
| 2020 | +0,2 | −0,0 | −1,3 (40) | −1,2 (38) | −3,7 | −2,7 |
| 2021 | −0,2 | −0,1 | +0,5 (108) | −1,6 (24) | −2,1 | −5,5 |
| 2022 | −0,6 | +2,7 | +13,5 (5) | −1,0 (26) | −1,2 | −1,2 |
| 2023 | −0,3 | +0,2 | −0,3 (57) | −0,8 (45) | −1,7 | −0,6 |
| 2024 | +0,7 | +0,1 | −0,2 (59) | +1,1 (137) | −1,1 | −1,4 |
| 2025 | +0,1 | +0,1 | +1,4 (53) | +0,8 (103) | −0,8 | −0,7 |
| 2026 | +1,8 | +1,6 | +4,2 (13) | +1,2 (27) | −0,2 | −1,1 |
| **TB năm** | chênh +0,07 | | chênh +2,55 | | chênh +0,15 | |
| **Vượt bao nhiêu % lần xáo trộn** | 56% | | 98% | | 57% | |

**Đọc bảng A:** nếu bỏ năm 2022 (5 lệnh nửa trên), chênh còn 1,2%/lệnh. Tính bình quân theo lệnh thay vì theo năm thì chênh khoảng 0,4%. Em cũng đã thử 3 bộ lệnh, nên một kết quả "98%" trong 3 lần thử chưa đủ để tin.

## 5. Về overfit
- **Phép thử hôm nay chưa bị overfit theo kiểu dò thông số:** luật và thông số chốt trước khi chạy (theo lý thuyết, không dò). Không chọn bản tốt nhất rồi báo như kết quả thật. Mỗi phép thử đều báo riêng 2013–18 và 2019–26. Hơn nữa không bản nào đạt ngay cả khi dùng toàn bộ dữ liệu, mà walk-forward chỉ làm kết quả xấu đi chứ không tốt lên, nên kết luận "không đạt" không đổi.
- **Nơi rủi ro overfit thật sự là các luật đã chọn trước đây:** ngưỡng 88% và VR 1,0 của Bản 4 được chọn sau khi đã xem dữ liệu 2019–2026 (handoff mục 6). Chạy giấy là phép thử sạch nhất cho Bản 4.
- **Từ nay mọi phép thử lọc hay chọn chỉ tiêu** sẽ đi kèm train/test hoặc walk-forward như báo cáo này.

## 6. Giới hạn
- Chỉ tiêu "tháng trong năm", "% mã trên MA50" và "VNI cách MA50" không chia được nhóm ở bộ C và A (vì mọi lệnh đều đã lọc VNI > MA50), nên không đánh giá được.
- Thiếu mã hủy niêm yết trước 2022.
