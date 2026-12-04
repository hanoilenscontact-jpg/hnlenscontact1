# BÁO CÁO: Dấu hiệu phân phối (Wyckoff, clip "5 nhịp") trên lệnh Bản 4 (03/12/2026)
Luật chốt trước khi chạy: `LUAT_CHOT_TRUOC_phan_phoi.md`. Code: `test14_phan_phoi.py` (chạy trên code V5/Bản 4 của repo). Thông số đặt theo lý thuyết, không dò.

## 1. Kết luận ngắn
- **Không áp dụng được cho Bản 4.** Cả lọc khi mua lẫn thoát sớm đều không cải thiện kết quả.
- **Nhịp 1 (nến hưng phấn):**
  - Chỉ có 106/1.707 lệnh Bản 4 (6%) mua sau nến hưng phấn.
  - Các lệnh này **không kém** lệnh còn lại: hơn rổ +1,2% so với +1,3% mỗi lệnh, hệ số t −0,1.
  - Ở 2013–19 chúng hơi kém hơn, ở 2020–26 lại hơi tốt hơn, tức không có chiều nhất quán.
- **Nhịp 1 + 2 ("thấy 2 nhịp đầu là đủ"):** chỉ 11 lệnh trong 14 năm, quá ít để có tác dụng.
- **Thoát khi phá đỉnh giả (nhịp 3):**
  - Xảy ra ở 43% số lệnh, vì cổ phiếu vượt đỉnh rồi rút về là chuyện rất thường.
  - Lãi tài khoản giảm từ 15,6% xuống 11,5%/năm, giảm ở cả 2 nửa giai đoạn.
- **Thoát khi thủng hộp (nhịp 5):** xảy ra ở 7% số lệnh. Lãi tài khoản giảm nhẹ, từ 15,6% xuống 14,9%/năm.
- **Vì sao không ăn:** Bản 4 chỉ giữ 15 phiên, ngắn hơn nhiều so với một chu kỳ phân phối, vốn kéo dài hàng tháng. Ngoài ra, Bản 4 đã có sẵn điều kiện "nến đóng cửa ở 65–85% biên độ", nên đã loại sẵn phần lớn nến râu trên dài.

## 2. Định nghĩa (chốt trước)
- **Nhịp 1, nến hưng phấn:** xuất hiện trong khoảng 3–40 phiên trước ngày tín hiệu, thỏa cả 4 điều kiện:
  - Khối lượng ≥ 2,5 lần TB 20 phiên.
  - Tăng ≥ 3% so với phiên trước.
  - Râu trên ≥ 30% biên độ nến.
  - Giá cao của nến ≥ 95% đỉnh 52 tuần.

  Giá cao của nến này là "nắp hộp".
- **Nhịp 2, đỉnh không còn mới:** từ sau nến hưng phấn đến ngày tín hiệu, giá không vượt nắp hộp. Ngoài ra có ít nhất 2 phiên giá chạm vùng nắp (≥ 97%) nhưng đóng cửa bị đạp xuống dưới 97%.
- **Phá đỉnh giả:** trong lúc giữ lệnh, có phiên giá cao vượt nắp hộp 20 phiên và vượt mọi đỉnh từ lúc mua, nhưng đóng cửa lại dưới nắp. Bán ở giá mở cửa phiên sau.
- **Thủng hộp:** trong lúc giữ lệnh, giá đóng cửa dưới đáy 20 phiên tính đến ngày tín hiệu. Bán ở giá mở cửa phiên sau.

## 3. Thử 1: lọc khi mua (hơn rổ mỗi lệnh, lệnh bị bỏ so với lệnh giữ lại)
| Lọc | Giai đoạn | Lệnh bị bỏ | Hơn rổ lệnh bị bỏ | Lệnh giữ lại | Hơn rổ lệnh giữ lại | Hệ số t |
|---|---|---|---|---|---|---|
| Bỏ nếu có nhịp 1 | 2013–2026 | 106 | +1,2% | 1.601 | +1,3% | −0,1 |
| | 2013–2019 | 41 | +0,9% | 461 | +2,0% | −0,7 |
| | 2020–2026 | 65 | +1,4% | 1.140 | +1,0% | +0,4 |
| Bỏ nếu có nhịp 1 + 2 | 2013–2026 | 11 | +0,6% | 1.696 | +1,3% | +0,5 |

Muốn bộ lọc có ích thì lệnh bị bỏ phải thua rõ lệnh giữ lại (t ≤ −2) ở cả 2 giai đoạn. Không bộ lọc nào đạt.

## 4. Lãi tài khoản từng năm (%)
| Năm | Bản 4 gốc | Lọc nhịp 1 | Lọc nhịp 1+2 | Thoát khi phá đỉnh giả | Thoát khi thủng hộp | Thoát khi có 1 trong 2 | VN-Index |
|---|---|---|---|---|---|---|---|
| 2013 | +2,9 | +3,3 | +2,9 | +0,7 | +2,6 | +0,4 | +22,0 |
| 2014 | +40,0 | +36,2 | +40,0 | +16,4 | +40,3 | +16,4 | +8,1 |
| 2015 | +1,8 | +0,4 | +1,8 | −1,2 | +2,3 | −0,7 | +6,1 |
| 2016 | +14,2 | +13,1 | +13,0 | +16,9 | +13,3 | +16,7 | +14,8 |
| 2017 | +33,7 | +34,6 | +31,9 | +29,5 | +33,9 | +29,9 | +48,0 |
| 2018 | +4,0 | +4,2 | +4,0 | −0,6 | +2,8 | −0,7 | −9,3 |
| 2019 | +6,0 | +6,8 | +6,0 | +2,2 | +5,5 | +1,9 | +7,7 |
| 2020 | +55,4 | +60,8 | +57,6 | +51,8 | +54,9 | +49,8 | +14,9 |
| 2021 | +81,3 | +82,9 | +81,3 | +75,8 | +76,8 | +69,1 | +35,7 |
| 2022 | −4,1 | −3,9 | −4,1 | +0,7 | −1,7 | +1,3 | −32,8 |
| 2023 | +0,3 | +0,7 | +0,3 | −5,0 | −1,2 | −6,1 | +12,2 |
| 2024 | +2,8 | +1,1 | +1,8 | −5,2 | +3,5 | −5,1 | +12,1 |
| 2025 | +13,4 | +15,4 | +13,2 | +13,0 | +9,6 | +10,6 | +40,9 |
| 2026 | −1,9 | −5,6 | −1,9 | −5,2 | −4,4 | −6,1 | −8,7 |
| **TB/năm 2013–26** | **15,6** | 15,5 | 15,5 | 11,5 | 14,9 | 10,8 | |
| TB/năm 2013–19 | 13,8 | 13,3 | 13,4 | 8,6 | 13,5 | 8,6 | |
| TB/năm 2020–26 | 17,5 | 17,7 | 17,6 | 14,6 | 16,4 | 13,1 | |

Thoát sớm chỉ đỡ được năm sập 2022 (từ −4,1% lên +0,7%). Bù lại, nó mất nhiều ở các năm tăng như 2014.

## 5. Giới hạn
- Định nghĩa từng nhịp bằng số là một cách hiểu. Người đọc biểu đồ bằng mắt có thể nhận diện khác.
- Phép thử chỉ áp lên lệnh Bản 4 (mua gần đỉnh, giữ 15 phiên). Dùng phân phối Wyckoff để bán cổ phiếu nắm giữ dài hạn là câu hỏi khác, chưa thử.
