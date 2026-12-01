# LUẬT CHỐT TRƯỚC — 02/12/2026 — A8: Luật né "bán mã bị loại khỏi VN30" ghép vào chiến lược 52 tuần (S0)

Viết và commit TRƯỚC khi chạy. Nguồn ý tưởng: phát hiện mô tả trong `20261202_etf_vn30/KET_LUAN.md` (mã bị loại khỏi VN30: lãi vượt −2,87%/lệnh, t −3,43, 2014H2–2022H2) — cơ chế: ETF theo VN30 buộc bán (Harris & Gurel 1986*; Shleifer 1986*).
Lưu ý trung thực: luật này sinh ra từ chính dữ liệu 2013–2022 vừa xem (bước mô tả), nên kết quả đến 2022 là **trong mẫu cho phần sự kiện bị loại**. Phép thử thật sự sạch chỉ là đề thi 2023–nay (chưa mở) và chạy giấy. Phép thử dưới đây chỉ trả lời: luật có kích hoạt đủ thường xuyên và có hại gì cho S0 không.

## Chiến lược nền S0 (giữ nguyên, không sửa)
Y nguyên `20261129_stochrsi/code/phan_b.py`, biến thể M0_C0: `tgG_shrink(2, mode=0)` (High52 = giá/đỉnh 52 tuần, 20 mã, rổ GTGD TB20 ≥ 1 tỷ, VN-Index dưới MA40 tuần thì không mua mới và xả 2 mã yếu/tuần, cổng swing_gate k=2) + `simulate(cost=0,0015, ma=None)`.
Dữ liệu cắt ở 31/12/2022 bằng `factor_lab.END = "2022-12-31"` trước khi nạp.

## Luật né A8 (một luật, không lưới)
- Sự kiện: mã BỊ LOẠI khỏi VN30 trong `data/vn30_thay_doi_ro.csv` có ngày công bố (xac_minh / uoc_tinh), công bố ≤ 31/12/2022.
- Nếu S0 đang giữ mã đó ở cuối phiên ngày công bố → bán ở giá mở cửa phiên kế tiếp (như lệnh bán thường: không khớp được nếu mở cửa ở giá sàn thì thử lại phiên sau).
- Cấm S0 mua lại mã đó cho tới hết ngày hiệu lực (thiếu ngày hiệu lực → thứ Hai tuần thứ 4 của tháng). Sau đó S0 hoạt động bình thường.
- Tiền bán ra để không (như S0 khi thiếu mã).

## Báo cáo
- Số lần luật kích hoạt (S0 đang giữ mã bị loại), liệt kê từng lần: mã, ngày, lãi của mã từ lúc bán đến lúc S0 lẽ ra bán theo luật thường (hoặc đến ngày hiệu lực + 10 phiên).
- Lãi từng năm 2013–2022 của S0 và S0 + A8 (sau phí 0,3% cả vòng), sụt vốn lớn nhất, vốn thực dùng.

## Tiêu chí (chốt trước)
- Nếu luật kích hoạt < 5 lần trong 2014H2–2022: ghi "không đủ mẫu để đánh giá" — quyết định dùng hay không dựa trên cơ chế + chạy giấy, không dựa vào con số.
- Nếu ≥ 5 lần: đạt khi TB lỗ né được mỗi lần > 0 VÀ lãi kép 2013–2022 của S0 + A8 không thấp hơn S0, sụt vốn không sâu hơn.

## Số lần thử
+1.
