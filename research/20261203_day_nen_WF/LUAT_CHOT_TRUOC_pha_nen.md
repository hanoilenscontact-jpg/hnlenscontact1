# LUẬT CHỐT TRƯỚC — Phá nền tích lũy (03/12/2026)
Viết trước khi chạy số. Quy ước chung (HOSE, thanh khoản ≥ 3 tỷ, mua mở cửa t+1, giữ 15 phiên, phí 0,3%, 3 mã/ngày, cách 15 phiên, tài khoản 10%/lệnh tối đa 10 lệnh, hơn rổ, hệ số t theo tháng) giống `LUAT_CHOT_TRUOC_day52_rsi.md`.

## Nền (tính trên 40 phiên t-40 … t-1, không gồm ngày phá)
- Đỉnh nền = giá cao nhất, đáy nền = giá thấp nhất trong 40 phiên.
- Nền chặt: đỉnh nền / đáy nền − 1 ≤ 20%.
- Co hẹp (bản ĐỦ): biên độ 10 phiên cuối nền ≤ 60% biên độ cả nền.
- Cạn khối lượng (bản ĐỦ): KL TB 10 phiên cuối nền < KL TB 40 phiên nền.

## Phá nền (ngày t)
- Đóng cửa > đỉnh nền, và KL ngày t ≥ 1,5 × KL TB 20 phiên trước.
- Xếp ưu tiên: tỷ lệ KL ngày t / KL TB 20 phiên, cao nhất trước.

## Vị trí nền (so đỉnh 52 tuần tính đến t-1)
- Đáy: đỉnh nền < 75% đỉnh 52 tuần (kiểu tích lũy Wyckoff sau khi đã giảm).
- Giữa: 75–90%.
- Gần đỉnh: ≥ 90% (kiểu Darvas / VCP).

## Biến thể: {cơ bản, đủ} × {đáy, giữa, gần đỉnh} × {không lọc, VN-Index > MA50} = 12.

## Đối chứng
- Rổ; VN-Index.
- "Gần đỉnh 88% + nến vượt đỉnh hôm trước, VNI>MA50" trên cùng engine (thay cho Bản 4, vì code V5 không có trong repo; Bản 4 theo handoff là +15,8%/năm).

## Tiêu chí đạt (cả 3): hơn rổ dương t ≥ 2,5; dương ở cả 2013–18 và 2019–26; lãi TK/năm > VN-Index.
## Câu hỏi phụ: với mã đã đạt đối chứng gần đỉnh, có thêm điều kiện phá nền thì tốt hơn không (chỉ mô tả).
