# Kết luận — Hàng về T+2 và hiệu ứng trần/sàn (29/11/2026)

Luật chốt trước: LUAT_CHOT_TRUOC.md. Code: code/run_t25.py, code/l3_dot.py. Số liệu: out/.
Rổ: GTGD TB20 ≥ 1 tỷ, ≥ 250 phiên, bỏ ETF. Phí 0,15%/chiều (0,3% cả vòng). Số biến thể đợt này: 10 (cộng dồn ≈ 152).
"Đối chứng" = trung bình cả rổ cùng ngày (kỳ vọng của việc chọn mã ngẫu nhiên). t tính theo ngày (không đếm trùng các mã cùng ngày).

## 1. Giả thuyết của anh: mua phiên T, 2 phiên tăng, hàng về thì bị bán làm giá giảm

Sự kiện E: phiên T tăng và GTGD ≥ 1,5× bình thường; T+1, T+2 đều tăng. Đối chứng C1: giống E nhưng phiên T ít giao dịch (< 1× bình thường).

| Đo (đã trừ trung bình rổ cùng ngày) | 2009–2015 (T+3) E − C1 | 2016–2026 (T+2) E − C1 |
|---|---|---|
| Lãi phiên T+3 | −0,36% (t −2,9) | −0,06% (t −1,1) |
| Rút chân cuối phiên T+2 (đóng/cao) | −0,11% (t −2,5) | −0,18% (t −8,4) |
| Mở cửa T+3 | −0,09% (t −1,0) | +0,02% (t 0,5) |
| Đóng T+2 → đóng T+5 | −0,37% (t −1,6) | +0,36% (t 3,2) |

- Giá thô phiên T+3 sau E (chưa trừ rổ), 2016–2026: **+0,22%/phiên**, tỷ lệ phiên T+3 giảm ≈ 50% (C1 ≈ 46%). → Giá **không** giảm trung bình.
- Hồi quy cắt ngang theo ngày (Fama–MacBeth), lãi ngày d+1 theo GTGD bất thường:
  - mua ở d−1 (d+1 = ngày hàng về chiều T+2): 2009–2015 +0,5bp (t 0,3) → 2016–2026 **−2,6bp (t −3,2)**. Chỉ xuất hiện sau khi đổi sang T+2 → khớp cơ chế hàng về.
  - mua ở d−2 (d+1 = T+3): −10,6bp cả hai giai đoạn (t −6,6 / −13,1).
  - (1bp = 0,01%; hệ số tính cho phiên GTGD gấp ~2,7 lần bình thường.)
- Từng năm (lãi T+3, E − C1): 2009 −0,44 · 2010 −0,39 · 2011 +0,51 · 2012 −0,26 · 2013 −0,72 · 2014 −0,55 · 2015 −0,25 · 2016 +0,01 · 2017 +0,07 · 2018 −0,24 · 2019 −0,29 · 2020 −0,31 · 2021 −0,14 · 2022 −0,42 · 2023 +0,21 · 2024 −0,13 · 2025 +0,40 · 2026 +0,13 (%).

**Kết luận:** áp lực bán khi hàng về **có thật** (lần ra dấu vết rõ nhất là thí nghiệm tự nhiên đổi T+3 → T+2 năm 2016), nhưng **nhỏ** (0,03–0,2%) và bị lực mua hấp thụ: giá không giảm trung bình, và cổ phiếu có phiên mua sôi động còn tốt hơn trong 3 phiên sau (2016–2026). Không thành chiến lược được: không bán khống được, hiệu ứng nhỏ hơn phí 0,3%. Dùng được nhiều nhất như mẹo khớp lệnh: tránh mua ATC chiều T+2 sau phiên sôi động (lợi ~0,18%).

## 2. Trần / sàn (chiến lược chỉ mua), walk-forward 2012–2026

| Chiến lược | Vượt rổ sau phí, cả 2009–2026 (k=3/5/10) | Walk-forward test 2012–2026 | Năm dương |
|---|---|---|---|
| L1 mua mở cửa sau phiên trần | −0,87 / −0,78 / −0,78%/lệnh (t −8,3 / −6,0 / −4,5) | −0,87%/lệnh (t −5,3) | 2/15 |
| L2 mua mở cửa sau phiên sàn mạnh | −0,96 / −1,21 / −1,94%/lệnh | −1,26%/lệnh (t −5,9) | 3/15 |
| L3 mua cả rổ sau ngày ≥10% mã sàn (đếm theo ngày) | +0,34 / +0,58 / +0,83% | +1,32%/lần (t 2,0) | 12/13 |
| L3 đếm theo đợt (67 đợt, ngày đầu) | +0,16 / −0,13 / −0,49%/đợt (t 0,3 / −0,2 / −0,5) | — | — |

- 17% số phiên trần: mở cửa hôm sau vẫn trần → không mua được.
- L1, L2: **không đạt**, âm rõ. Đu trần hay bắt đáy mã giảm sàn đều thua giữ cả rổ.
- L3: theo luật chốt trước thì vừa chạm ngưỡng (t 2,0), nhưng các ngày bán tháo dính liền nhau nên bị đếm trùng. Kiểm tra theo đợt (thêm sau khi xem số): không có lợi thế. **Không đạt.**

## 3. Không thử được
Dòng tiền ETF cơ cấu và danh sách cắt margin: không có lịch sử. Theo dõi từ nay về sau (đúng ý anh: chiến lược của tương lai không có trong quá khứ).
