# BÁO CÁO – Đổi tỷ trọng theo lệnh thắng/thua trên Bản 4 thực tế (04/12/2026, 22:40)
Chạy đúng `LUAT_CHOT_TRUOC_ty_trong_theo_thang_thua.md`.
A = thua thì tỷ trọng × 0,5 (thấp nhất 2,5%), thắng thì về lại 10%. B = thua thì × 0,5, thắng thì × 1,5 (cao nhất 15%).

## Kết luận: cả A và B đều TRƯỢT
| | Gốc (10%/lệnh) | A | B |
|---|---|---|---|
| Lãi kép 2013–2026 | 12,5% | 10,0% | 8,1% |
| Sụt vốn lớn nhất | −19,8% | −15,8% | −18,2% |
| Số năm ≥ gốc | – | 3/14 | 3/14 |
| Chênh lệch năm điển hình | – | −2,5 điểm | −3,0 điểm |
| Bỏ ngẫu nhiên 5% lệnh, 100 lần: trung vị lãi kép | 11,8% | 9,5% | 7,9% |

Thắng/thua của các lệnh liên tiếp có đi thành chuỗi, nhưng yếu (tương quan 0,19).

## Lãi và sụt vốn mỗi năm (%)
| Năm | Lãi gốc | Lãi A | Lãi B | Sụt gốc | Sụt A | Sụt B |
|---|---|---|---|---|---|---|
| 2013 | +2,6 | +0,3 | +0,6 | −6,7 | −6,7 | −7,8 |
| 2014 | +37,0 | +29,3 | +24,8 | −8,6 | −7,6 | −8,5 |
| 2015 | +2,8 | +0,4 | −1,2 | −10,1 | −6,9 | −6,7 |
| 2016 | +6,9 | +7,4 | +6,3 | −6,7 | −3,8 | −5,3 |
| 2017 | +26,2 | +14,0 | +7,1 | −9,5 | −8,2 | −8,0 |
| 2018 | −0,4 | −3,0 | −8,1 | −12,3 | −13,0 | −16,9 |
| 2019 | −0,0 | −3,2 | −0,8 | −7,1 | −5,3 | −2,4 |
| 2020 | +46,5 | +39,7 | +32,9 | −9,7 | −7,6 | −9,2 |
| 2021 | +69,1 | +59,2 | +54,8 | −16,6 | −11,9 | −10,4 |
| 2022 | −11,5 | −5,1 | −5,7 | −16,4 | −7,2 | −7,6 |
| 2023 | +9,0 | +6,5 | +3,7 | −11,2 | −9,7 | −5,6 |
| 2024 | +7,2 | +6,1 | +11,1 | −10,7 | −8,3 | −7,2 |
| 2025 | +1,2 | +1,1 | +1,5 | −19,8 | −10,5 | −6,6 |
| 2026 | +1,9 | +4,0 | +1,2 | −7,8 | −6,0 | −6,4 |

## Vì sao
- Bản 4 chỉ thắng khoảng 50% số lệnh, nên tỷ trọng thường xuyên bị cắt.
- Lãi của Bản 4 nằm ở khoảng 10% lệnh rất lớn. Các cú lớn này thường đến ngay đầu sóng tăng, sau một chuỗi lệnh thua lúc thị trường đi ngang hoặc giảm. Đó lại đúng là lúc tỷ trọng đang bị cắt nhỏ nhất.
- B còn tệ hơn A: tăng tỷ trọng sau lệnh thắng thường rơi vào cuối sóng.
- Phần được: sụt vốn nhỏ hơn ở các năm xấu (2022: −7% so với −16%). Nhưng phải đổi bằng 2,5–4,4 điểm lãi mỗi năm.

Code: `code/sizing.py`; kết quả: `out/sizing_*.csv`.
