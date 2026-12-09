# BÁO CÁO: S0+A chờ giá về EMA5 / EMA10 rồi mới mua — TRƯỢT (08/12/2026)
Luật chốt trước: LUAT_CHOT_TRUOC_cho_EMA.md. Mã: cho_ema.py (chạy `DATA=<data gộp> LIMHIST=1`, cần các file .py của 20261206_S0_vs_ETF_MA40 và research/lib cùng thư mục / /home/claude/s0).
Kiểm mã: dòng S0+A ra đúng 23,87% / −18,3% / 28,8 / 19,08 / 6,98 như handoff 08/12.

## Kết luận
Chờ giá về EMA5 hoặc EMA10 rồi mới mua đều KÉM S0+A (mua giá mở cửa ngay). Cả 4 biến thể trượt tiêu chí 1 và 2, không cần chạy placebo. Giữ nguyên cách mua của S0+A.

## Kết quả (lãi kép %/năm; sụt = sụt tối đa)
| Cách mua | 2013–26 | Sụt | 2013–19 | 2020–26 | 2023–26 | Vốn dùng TB | Lệnh bỏ lỡ | Chờ TB | Năm hơn S0+A |
|---|---|---|---|---|---|---|---|---|---|
| S0+A (mua giá mở cửa) | 23,87 | −18,3 | 28,80 | 19,08 | 6,98 | 58% | 0% | 0 phiên | – |
| Chờ EMA5, không đuổi | 19,58 | −17,1 | 23,97 | 15,31 | 5,20 | 53% | 1,5% | 2,3 phiên | 4/14 |
| Chờ EMA10, không đuổi | 17,53 | −15,2 | 21,72 | 13,44 | 7,24 | 46% | 7,4% | 4,8 phiên | 3/14 |
| Chờ EMA5 tối đa 5 phiên | 21,19 | −19,1 | 25,26 | 17,22 | 5,49 | 54% | 1,3% | 1,9 phiên | 4/14 |
| Chờ EMA10 tối đa 5 phiên | 21,40 | −16,2 | 25,11 | 17,78 | 7,27 | 51% | 5,2% | 2,9 phiên | 4/14 |

## Từng năm (%)
| Năm | S0+A | EMA5 chờ | EMA10 chờ | EMA5 ≤5p | EMA10 ≤5p |
|---|---|---|---|---|---|
| 2013 | 39,2 | 37,2 | 29,9 | 37,7 | 34,2 |
| 2014 | 32,0 | 29,7 | 26,3 | 30,7 | 32,9 |
| 2015 | 9,5 | 3,9 | 1,1 | 2,8 | 2,5 |
| 2016 | 23,2 | 24,1 | 21,6 | 24,5 | 22,9 |
| 2017 | 72,0 | 45,4 | 51,6 | 52,3 | 53,6 |
| 2018 | 13,3 | 7,8 | 7,0 | 9,8 | 11,4 |
| 2019 | 21,6 | 24,8 | 20,8 | 25,5 | 24,6 |
| 2020 | 43,1 | 42,5 | 27,2 | 44,0 | 39,5 |
| 2021 | 91,8 | 64,2 | 45,8 | 80,8 | 75,0 |
| 2022 | −6,5 | −6,3 | −2,1 | −6,7 | −3,7 |
| 2023 | −1,9 | 1,9 | 2,4 | 2,2 | 2,9 |
| 2024 | 23,8 | 18,5 | 20,8 | 22,3 | 23,4 |
| 2025 | 18,8 | 15,9 | 15,1 | 15,9 | 15,7 |
| 2026 | −9,9 | −12,9 | −7,7 | −15,0 | −10,5 |

## Vì sao kém
S0+A mua mã đang sát đỉnh 52 tuần, tức mã đang chạy mạnh. Mã chạy mạnh nhất thường không lùi về EMA5/EMA10 ngay,
nên chờ thì mua muộn hoặc lỡ hẳn đúng những mã tốt nhất. Thiệt nặng nhất ở năm thị trường lên mạnh: 2017 (72% → 45–54%) và 2021 (92% → 46–81%).
Chờ giá về chỉ đỡ chút ở năm đi ngang/xấu (2022, 2023), không bù được phần mất.

## Giới hạn
- Khớp ở đúng giá EMA khi giá thấp nhất chạm là giả định lạc quan (thực tế có thể không khớp hết) → kết quả thật của cách chờ còn kém hơn.
