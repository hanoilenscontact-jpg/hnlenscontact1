# V5: chỉ báo kỹ thuật nào phân biệt được lệnh thắng và lệnh thua? (03/12/2026)

## Kết luận
**Không có chỉ báo nào.** Em thử 22 chỉ báo và mẫu nến trên 1.715 lệnh V5 (2013–2026, gồm cả mã đã hủy niêm yết). Không chỉ báo nào tách được lệnh thắng với lệnh thua một cách ổn định qua cả 3 giai đoạn. Kết quả này khớp với lần thử bằng lưới ghép chỉ số ngày 16/11.

## Cách đo
- **Lệnh thắng:** lệnh giữ 15 phiên, lời sau khi trừ phí. Tính chung, 51% số lệnh thắng.
- **Chỉ báo dạng số** (RSI, ADX...): chia các lệnh thành 5 nhóm bằng nhau theo giá trị chỉ báo, so tỷ lệ thắng của nhóm cao nhất với nhóm thấp nhất.
- **Chỉ báo dạng có/không** (nến nhấn chìm, Ichimoku...): so tỷ lệ thắng của lệnh có đặc điểm đó với lệnh không có.
- **Điều kiện để một chỉ báo "đạt":** chênh lệch cùng chiều ở cả 3 giai đoạn (2013–18, 2019–22, 2023–26), và lớn hơn mức chênh mà xáo trộn ngẫu nhiên tạo ra. Mức ngẫu nhiên là 10,7 điểm %: dán nhãn thắng/thua lộn xộn 500 lần, 95% số lần chênh lệch không vượt quá mức này.

## Kết quả: chênh tỷ lệ thắng
| Chỉ báo | 2013–18 | 2019–22 | 2023–26 | Đạt? |
|---|---|---|---|---|
| MACD histogram cao | +5,2 | +13,2 | +4,9 | Không (chênh nhỏ nhất 4,9 < 10,7) |
| Có nến nhấn chìm tăng | −7,1 | −6,0 | −4,6 | Không |
| Giá xa MA20 | +4,2 | +5,0 | +5,0 | Không |
| Bóng nến dưới dài | +4,0 | +5,4 | +6,3 | Không |
| Tăng mạnh trong ngày | −6,4 | −4,8 | −3,8 | Không |
| Trên mây Ichimoku | −8,3 | +1,4 | +14,8 | Không (đổi chiều) |
| MA20 > MA50 > MA200 | +5,8 | +0,1 | −7,0 | Không (đổi chiều) |
| RSI cao | 0,0 | +3,8 | +13,6 | Không (đổi chiều) |
| Biến động ATR cao | +1,0 | −5,1 | −18,5 | Không (đổi chiều) |
| Đang ở đỉnh mới (không có kháng cự phía trên) | +2,7 | −1,5 | −1,3 | Không (đổi chiều) |

Mỗi ô là chênh tỷ lệ thắng, đơn vị điểm %. Ví dụ: ở 2019–22, nhóm MACD histogram cao nhất thắng nhiều hơn nhóm thấp nhất 13,2 điểm %.

12 chỉ báo còn lại (bóng nến trên, thân nến, gap mở cửa, inside bar, doji, 3 nến tăng liên tiếp, vượt đỉnh 20 phiên, ADX, vị trí trong dải Bollinger, khối lượng đột biến, tăng 5 phiên, khoảng cách VN-Index đến MA50) cũng không đạt. Bảng đủ nằm trong `t10_ket_qua.csv`.

**Ý KIẾN (chưa kiểm):**
- Vài chỉ báo cùng chiều ở cả 3 giai đoạn nhưng mức chênh chỉ 4–6 điểm %, nằm trong vùng ngẫu nhiên.
- MACD histogram cao và giá xa MA20 cùng nói một điều: mã đang tăng mạnh thì thắng nhiều hơn một chút. Đây chính là thứ V5 đã chọn sẵn.
- Nếu muốn thử tiếp, chỉ nên thử 1 chỉ báo đã chọn trước, rồi kiểm bằng kết quả chạy giấy từ nay về sau, không kiểm trên dữ liệu cũ.

## Xem biểu đồ nến
File `nen_v5_thang_thua.png`: 6 lệnh thắng và 6 lệnh thua, chọn ngẫu nhiên. Mỗi biểu đồ gồm 40 phiên trước tín hiệu và 15 phiên giữ lệnh.
- Cả 2 nhóm đều có những dạng giống nhau: tăng đều (thắng: REE, NVL; thua: FCN, DPG) và bật mạnh khỏi nền phẳng (thắng: DLG, DGC; thua: STB).
- Trước ngày tín hiệu không thấy dấu hiệu nào khác biệt. Lệnh thắng hay thua chỉ thấy rõ sau khi đã vào lệnh.

Xem 12 biểu đồ bằng mắt chỉ để minh họa, không phải bằng chứng. Bằng chứng là bảng ở trên.

Code: `test10_v5_ta.py`.
