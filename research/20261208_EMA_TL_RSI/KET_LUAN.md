# F15 — Kéo về EMA50 + phá trendline + RSI cắt lên 40/50: TRƯỢT
Chạy 08/12/2026. Luật chốt trước: LUAT_CHOT_TRUOC_TL_RSI.md (viết trước khi chạy, không sửa).

## Kết luận một dòng
Thêm "phá trendline" và "RSI cắt lên 40/50" KHÔNG làm chiến lược kéo về EMA50 tốt lên. Cả 6 tổ hợp đều trượt. Không ghép vào S0+A.

## Chiến lược đã kiểm (ví dụ thật)
PVD ngày 22/10/2026: giá trên EMA200; trước đó 1 tuần giá lùi xuống dưới EMA50 (đường 50 phiên); ngày 22/10 nến tăng
đóng cửa 18.900, trên EMA50 (18.465); giá vượt đường nối 2 đỉnh thấp dần của nhịp giảm; RSI14 nhảy từ 45,9 lên 58,3 (cắt lên 50).
→ Mua giá mở cửa 23/10 (19.100). Giữ 15 phiên: lỗ khoảng 13%, kém rổ 10 điểm %.

## Kết quả (rổ = mã HOSE, thanh khoản ≥ 3 tỷ/phiên, 2013 → 11/2026, đã trừ phí 0,15% mỗi chiều)
"Hơn rổ" = lãi của lệnh trừ lãi trung bình mọi mã trong rổ cùng ngày mua/bán. Dương = chọn mã giỏi hơn mua đại cả rổ.
"Placebo" = 50 lần thay mỗi tín hiệu bằng 1 mã ngẫu nhiên cùng ngày cũng đang trên EMA200. Cần thắng ≥ 45/50.

| Biến thể | Thoát | Số lệnh | Tỷ lệ thắng | Lãi TB/lệnh | Hơn rổ 2013–19 | Hơn rổ 2020–26 | Năm dương | Thắng placebo |
|---|---|---|---|---|---|---|---|---|
| RSI cắt 40 | giữ 15 phiên | 373 | 46,9% | +0,27% | −0,58% | −0,57% | 7/13 | 1/50 |
| RSI cắt 40 | giữ 30 phiên | 368 | 45,4% | +0,45% | −0,91% | −1,09% | 6/13 | 0/50 |
| RSI cắt 40 | cắt lỗ đáy, chốt 1:3 | 370 | 34,6% | +0,87% | −0,56% | −0,61% | 7/13 | 7/50 |
| RSI cắt 50 | giữ 15 phiên | 1.972 | 45,5% | +0,19% | +0,03% | −0,06% | 8/14 | 5/50 |
| RSI cắt 50 | giữ 30 phiên | 1.966 | 44,4% | +0,53% | +0,21% | −0,17% | 7/14 | 4/50 |
| RSI cắt 50 | cắt lỗ đáy, chốt 1:3 | 1.969 | 32,8% | +0,37% | +0,48% | −0,42% | 8/14 | 2/50 |

Trung vị placebo hơn rổ khoảng +0,2 đến +0,4%/lệnh: mua ĐẠI một mã đang trên EMA200 còn tốt hơn chờ đủ tín hiệu.

## Từng điều kiện thêm vào giúp gì (tham khảo)
| Biến thể | Số lệnh | Hơn rổ (giữ 15 / 30 phiên / cắt lỗ) |
|---|---|---|
| Chỉ kéo về EMA50 rồi nẩy (B0) | ~7.300 | −0,01 / −0,07 / −0,06 |
| + phá trendline | ~2.660 | −0,18 / −0,16 / −0,23 |
| + RSI cắt 40 (không trendline) | ~1.330 | +0,12 / +0,03 / +0,07 |
| + cả hai (chiến lược anh hỏi) | xem bảng trên | đều âm hoặc ≈ 0 |
→ Trendline làm KÉM đi. RSI cắt 40 nhích dương rất nhỏ (+0,03 đến +0,12%/lệnh, nhỏ hơn cả placebo), không đáng tin.

## Theo từng năm (hơn rổ %/lệnh, trong ngoặc là số lệnh)
Xem theo_nam_R40_R50.csv. Không có năm nào tốt đều; năm tốt (2014, 2016) và năm xấu (2018, 2020, 2021) xen kẽ.

## Vì sao trượt (giải thích dễ hiểu)
Tín hiệu "nẩy khỏi EMA50 + phá trendline + RSI cắt lên" thường xuất hiện ĐÚNG lúc giá vừa tăng mạnh 1 phiên
(PVD +5% ngày tín hiệu). Mua giá mở cửa hôm sau là mua sau cú nhảy, nên phần lợi nhuận đã mất trước khi vào.
Kết quả này khớp với H1 hôm 07/12 (F13): kéo về EMA50 dạng nào cũng chưa thắng chọn ngẫu nhiên trên thị trường VN.

## Giới hạn
- Định nghĩa trendline là một cách vẽ máy móc (nối 2 đỉnh thấp dần gần nhất trong 40 phiên, đỉnh xác nhận sau 3 phiên). Người vẽ tay có thể vẽ khác.
- Chưa ghép vào S0+A vì đã trượt ở bước 1 (đúng luật chốt).
- Các thư mục 20261207_* chưa có trên repo nên em dựng lại phép kiểm từ đầu, cùng rổ (HOSE, ≥3 tỷ) và cùng cách thoát với F13.

## Tệp
- LUAT_CHOT_TRUOC_TL_RSI.md — luật chốt trước
- f15.py — mã chạy; tong_hop.py — tổng hợp
- out/lenh.csv — từng lệnh; out/tong_hop.csv; out/theo_nam_R40_R50.csv
Dữ liệu: data/stocks_long + nhánh hermes/ma-huy-2012-2023 (stocks_delisted, lich_su_san.csv).
