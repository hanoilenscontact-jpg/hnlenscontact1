# LUẬT CHỐT TRƯỚC — 02/12/2026 — Hai họ mới: FIP và HVRP

Viết và commit TRƯỚC khi chạy. Dữ liệu: chỉ đến 31/12/2022 (qua `lib/khoa_va_so.NGAY_KHOA`; code tự dừng nếu lọt ngày sau mốc).
Cả hai họ chưa có trong 39 tín hiệu đã thử ngày 28–29/11 (kiểm tra danh sách tên tín hiệu trong `20261129_ssrn_dot2/code/signals2.py` và KET_LUAN đợt 1).

## Nguồn (đã mở và đọc tóm tắt ngày 02/12/2026)
1. **FIP — "Ếch trong nồi"**: Da, Gurun & Warachka (2014), *Frog in the Pan: Continuous Information and Momentum*, Review of Financial Studies 27(7), 2171–2218, doi:10.1093/rfs/hhu003.
   - Cơ chế: nhà đầu tư ít chú ý tới tin tốt đến từ từ, đều đặn (nhiều phiên tăng nhỏ) hơn là tin đến một lần (vài phiên tăng vọt) → mã tăng "êm" tiếp tục tăng lâu hơn.
   - Bằng chứng gốc: Mỹ; đà tăng giảm dần từ 5,94% (thông tin liên tục) xuống −2,07% (thông tin rời rạc) với cùng mức tăng quá khứ.
   - VN: chưa có bằng chứng ở VN. Lưu ý: đà tăng thường (Mom12m) ở VN 2012–2026 ≈ −0,6%/năm (đợt 2) → FIP là phép thử xem đà tăng "êm" có khác không.
2. **HVRP — Phần thưởng khối lượng cao**: Gervais, Kaniel & Mingelgrin (2001), *The High-Volume Return Premium*, Journal of Finance 56(3), 877–919, doi:10.1111/0022-1082.00349.
   - Cơ chế: khối lượng bất thường làm mã được chú ý hơn → nhu cầu mua tăng trong tháng sau.
   - Bằng chứng gốc: Mỹ; mã có khối lượng ngày/tuần cao bất thường (so với 50 ngày trước) tăng giá trong tháng sau.
   - VN: chưa có bằng chứng ở VN.

## Luật (chép theo bài, chỉnh cho VN liệt kê ở dưới)
Rổ, khớp lệnh, phí: như engine đợt 1–2 (`20261128_ssrn/code/engine.py`): rổ GTGD TB20 ≥ 1 tỷ, ≥ 250 phiên, bỏ ETF/chứng chỉ quỹ; tín hiệu cuối tháng, khớp giá mở cửa phiên sau; chặn mua trần/bán sàn; tỷ trọng 1/N; **phí 0,15% mỗi chiều (0,3% cả vòng)**.

**FIP**: tại cuối tháng k: PRET = lãi từ cuối tháng k−L−1 đến cuối tháng k−1 (bỏ tháng gần nhất như bài). ID = dấu(PRET) × (% phiên giảm − % phiên tăng) trong cùng cửa sổ. Chỉ xét 30% mã có PRET cao nhất trong rổ; xếp theo ID thấp nhất (thông tin liên tục nhất); mua top N.
**HVRP**: tại cuối tháng: tỷ số khối lượng = GTGD TB của W phiên cuối / GTGD TB 50 phiên trước đó. Bài gốc kiểm soát lãi kỳ hình thành, nên: biến thể "lọc lãi" chỉ xét mã có lãi W phiên cuối nằm trong 60% giữa của rổ (bỏ 20% tăng mạnh nhất và 20% giảm mạnh nhất); biến thể "không lọc". Mua top N theo tỷ số khối lượng. Giữ 1 tháng (đổi danh mục cuối tháng).

## Lưới tham số (chốt trước)
- FIP: L ∈ {6, 12} tháng × N ∈ {10, 20} → 4 biến thể.
- HVRP: W ∈ {1, 5} phiên × lọc lãi ∈ {có, không} × N ∈ {10, 20} → 8 biến thể.
Tổng 12 biến thể (ghi sổ).

## Quy tắc chọn tham số (walk-forward)
Mỗi năm thử Y (2012 → 2022): chọn biến thể có lãi kép/năm sau phí cao nhất trong 3 năm Y−3..Y−1; dùng nguyên biến thể đó cho các tín hiệu trong năm Y. Ghép thành một kế hoạch lệnh liên tục rồi mô phỏng một lần (phí đổi biến thể được tính thật). Năm thử đầu 2012 (luyện 2009–2011).

## Mốc đối chứng (chốt trước)
1. Rổ đều (mọi mã đủ điều kiện, tỷ trọng đều, chưa trừ phí) — đại diện "mua đại trà".
2. Ngẫu nhiên cùng vòng quay: 30 lần, cùng số mã và số mã đổi mỗi tháng như chiến lược.
3. VN-Index (2012–2022).
(ETF VN30 chỉ có từ 2016: báo kèm 2016–2022.)

## Tiêu chí vòng 1 (đến 2022)
Đạt khi CẢ BA: (a) lãi kép/năm sau phí của chuỗi walk-forward 2012–2022 > rổ đều và > TB ngẫu nhiên; (b) thắng TB ngẫu nhiên ở ≥ 7/11 năm thử; (c) z so với phân phối ngẫu nhiên ≥ 2 trên cả giai đoạn. Báo kèm sụt vốn lớn nhất, vốn thực dùng TB.
Lưu ý đã biết: giai đoạn 2008–2021 thiếu gần như toàn bộ mã hủy niêm yết → kết quả có thể đẹp hơn thật; HVRP/FIP chọn mã thanh khoản đủ 1 tỷ nên bị ảnh hưởng ít hơn mã nhỏ, nhưng vẫn ghi nhãn.
