# BÁO CÁO — Không mua mã "dao động mạnh + vừa lập đỉnh 52 tuần mới" (S0+A, Bản 4) (10/12/2026)
Luật: LUAT_CHOT_TRUOC.md (chốt 22:12, trước khi chạy). Code: s0a.py, b4.py, b4_sut.py. Số: out/.
Luật: mã dao động 60 phiên thuộc 20% cao nhất thị trường cùng ngày VÀ vừa lập đỉnh 52 tuần mới trong 10 phiên (S0+A: 2 tuần) → không mua mới.

**Kết luận: TRƯỢT cả hai.**
- **S0+A: kém đi rõ** — 17,46%/năm bỏ 2021 so với 19,74; còn kém hơn cả chặn ngẫu nhiên (0/50). Với S0+A, nhóm mã này lại là mã TỐT: S0+A mua mã đang ở đỉnh mới, và mã đỉnh mới dao động mạnh là động lực lãi của nó.
- **Bản 4: nhỉnh hơn rất ít** (+0,09 điểm/năm bỏ 2021, sụt −21,2% so với −25,5%) nhưng không hơn chặn ngẫu nhiên (28/50), chỉ 3/9 bộ tham số hơn mốc, 5/13 năm hơn. Phần sụt nhẹ đi cũng gần bằng chặn ngẫu nhiên (hơn 34/50).

## Kết quả (lãi kép %/năm)
| | Cả kỳ | Bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt | Năm hơn mốc | % bị chặn | Hơn placebo |
|---|---|---|---|---|---|---|---|---|
| S0+A (mốc) | 23,87 | 19,74 | 28,80 | 9,84 | −18,3 | – | – | – |
| S0+A + chặn | 20,98 | 17,46 | 27,67 | 6,42 | −17,5 | 2/13 | 3,1% mã đủ ĐK/tuần | 0/50 (TV 19,34) |
| Bản 4 (mốc) | 12,76 | 8,86 | 10,70 | 6,73 | −25,5 | – | – | – |
| Bản 4 + chặn | 12,95 | 8,95 | 10,76 | 6,85 | −21,2 | 5/13 | 5,3% ứng viên | 28/50 (TV 8,89) |

## Độ nhạy (bỏ 2021) — mức dao động × đỉnh mới trong bao lâu
| | 10% | 20% | 30% |
|---|---|---|---|
| S0+A — 1 / 2 / 4 tuần | 18,80 / 18,20 / 18,10 | 18,23 / 17,46 / 17,50 | 18,31 / 17,13 / 17,48 |
| Bản 4 — 5 / 10 / 20 phiên | 9,01 / 8,83 / 8,74 | 8,97 / 8,95 / 8,77 | 8,58 / 8,65 / 8,54 |
Mốc: S0+A 19,74; Bản 4 8,86. S0+A 0/9 bộ hơn mốc; Bản 4 3/9 (chênh +0,09 đến +0,15). Sụt Bản 4 nhẹ hơn mốc ở cả 9 bộ (−18,6 đến −24,5).

## Đối chiếu tiêu chí
| | S0+A | Bản 4 |
|---|---|---|
| (a) Lãi bỏ 2021 > mốc, hơn cả 2 giai đoạn | trượt | đạt (sát: +0,06 / +0,12) |
| (b) Sụt không tệ hơn quá 2 điểm | đạt | đạt |
| (c) Placebo ≥ 45/50 | trượt (0/50) | trượt (28/50) |
| (d) Độ nhạy ≥ 6/9 | trượt (0/9) | trượt (3/9) |
| (e) ≥ 7/13 năm | trượt (2/13) | trượt (5/13) |

## Từng năm (%)
| Năm | S0+A | S0+A + chặn | Bản 4 | Bản 4 + chặn |
|---|---|---|---|---|
| 2013 | 39,2 | 37,3 | 2,9 | 2,9 |
| 2014 | 32,0 | 30,1 | 43,9 | 45,5 |
| 2015 | 9,5 | 9,0 | 2,8 | 5,5 |
| 2016 | 23,2 | 27,2 | 7,9 | 7,7 |
| 2017 | 72,0 | 61,0 | 27,7 | 25,4 |
| 2018 | 13,3 | 11,3 | −4,8 | −5,9 |
| 2019 | 21,6 | 24,4 | 1,8 | 1,8 |
| 2020 | 43,1 | 40,3 | 57,6 | 52,6 |
| 2021 | 91,8 | 77,1 | 77,5 | 79,7 |
| 2022 | −6,5 | −8,7 | −7,2 | −3,7 |
| 2023 | −1,9 | −4,0 | −3,4 | −3,5 |
| 2024 | 23,8 | 13,6 | −4,2 | −1,5 |
| 2025 | 18,8 | 15,9 | 12,0 | 9,3 |
| 2026 | −9,9 | −10,9 | −3,1 | −3,2 |

## Đọc kết quả
- Mô tả (10/12) cho thấy lệnh thua lớn hay "dao động mạnh + đỉnh mới gần đây", nhưng khi chặn thật thì mất luôn các mã thắng cùng kiểu, và (S0+A) mã thay thế kém hơn.
- Phép thử thứ ~33. Dấu hiệu overfit nếu nhìn riêng Bản 4 bản chính: lãi "hơn" ở cả 2 giai đoạn, sụt nhẹ đi — nhưng placebo, độ nhạy và số năm đều cho thấy đó là nhiễu.

## Bổ sung 22:25 — vì sao quan sát và backtest khác nhau (nhom_bi_chan.py, nhom_bi_chan_ket_qua.txt)
Lãi TB của đúng nhóm "dao động mạnh (ngưỡng cố định) + đỉnh mới ≤ 10 phiên" trên danh sách lệnh (bỏ 2021):
S0+A 235 lệnh +2,44%/lệnh (còn lại +4,00%) — nhóm này VẪN LÃI, chặn là bỏ lệnh có lãi; mã thay thế kém hơn.
Bản 4 147 lệnh −0,77%/lệnh (còn lại +2,13%) — nhưng luật chạy dùng "20% cao nhất thị trường cùng ngày" nên chỉ chặn 5,3% ứng viên (không khớp nhóm quan sát ~12%),
và tài khoản tối đa 10 lệnh nên nhiều tín hiệu nhóm này vốn không được mua. Lỗi phương pháp: chưa đo lãi TB của đúng nhóm sẽ chặn trước khi đặt luật; định nghĩa luật khác định nghĩa lúc quan sát.
