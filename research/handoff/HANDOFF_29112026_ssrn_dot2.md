# HANDOFF — 29/11/2026 sáng — SSRN đợt 2
Đọc trước: `handoff/HANDOFF_28112026_phien_2.md`, `handoff/HANDOFF_28112026_toi_ssrn.md`.

## Anh sửa trong phiên (đã ghi vào luật)
- Phí mua + bán + thuế = 0,3% CẢ VÒNG (0,15%/chiều). Đợt 1 bản đầu tính gấp đôi → đã chạy lại (KET_LUAN đợt 1 bản 2).
- Hiệu quả phải báo cả trên vốn thực dùng (vốn 100, dùng 30, lãi 10 → 33%).
- Anh yêu cầu làm cẩn thận, không ẩu như đợt 1.

## Đợt 2 đã làm (`20261129_ssrn_dot2/`)
- Mẫu số: 212 chiến lược "Predictor" của Chen & Zimmermann (SSRN 3604626; GitHub OpenSourceAP/CrossSection, SignalDoc.csv). Thử được 39 (31 đúng + 8 gần đúng); 173 không thử được (99 cần BCTC). Bảng: `out/BAO_PHU_212_chien_luoc.csv`.
- Cải tiến so với đợt 1: đúng 1 định nghĩa/chiều theo bài gốc (không dò tham số); ngẫu nhiên CÙNG VÒNG QUAY 100 lần/chiến lược; z, p, Benjamini–Hochberg 10%; kiểm nhìn trước (0 lệch) + tính lại độc lập (148/148 khớp).
- Kết quả (2012–2026, phí 0,3% cả vòng): 6/39 đạt: High52 19,5%, VolSD 13,7%, VolumeTrend 13,2%, CoskewACX 12,0%, IdioVolAHT 11,7% (sụt −33,3%), MomOffSeason06YrPlus 9,8% (2018–2026). VN-Index 10,9%.
- Kiểm tra sâu: chỉ High52 hơn ngẫu nhiên rõ ở cả 3 giai đoạn 5 năm. IdioVolAHT phòng thủ (thắng 2012–2016, 2022–2026; thua 2017–2021). VolSD = mua mã nhỏ kém thanh khoản (90% mã < 3 tỷ) → không dùng.
- Walk-forward cấp danh mục (chọn chiến lược tốt nhất 3 năm trước): 12,4%/năm 2015–2026 < giữ High52 16,4%.
- Số lần thử cộng dồn ~113.

## Việc tiếp / hỏi anh
1. Đề xuất phép thử tiếp: ghép High52 + IdioVolAHT (chốt luật trước).
2. Chưa đẩy được GitHub (add_repo quyền ghi bị từ chối) — file đã gửi anh qua chat.
3. Cache: `/home/claude/cache/panel_ssrn.npz`, `signals2.npz` (mất khi hết phiên; dựng lại ~15 giây + ~15 giây). Chạy chính `code/run2.py` ~11 phút (2 CPU).

## Bổ sung 29/11 ~5h30 — phép ghép High52 + IdioVolAHT (`20261129_ghep_52tuan_IdioVol/`)
- G1 50/50: 15,0%/năm, sụt −29,6%; G2 (dưới MA40 đổi sang IdioVolAHT): 17,4%, sụt −38,2%; bản đang dùng (High52 + MA40 tiền mặt, bản tháng): 16,5% trên tổng vốn = 24,1% trên vốn thực dùng (69%), sụt −32,1% (2013–2026, phí 0,3% cả vòng). Cả hai KHÔNG đạt → giữ chuẩn.
- Em tự sửa công thức vốn thực dùng = lãi/năm ÷ vốn dùng TB (bản cũ chia theo ngày, không tính tháng tiền mặt). Engine `20261128_ssrn/code/engine.py` đã sửa; số đợt 1/2 đã cập nhật, không kết luận nào đổi.
- Số lần thử cộng dồn ~115.

## Bổ sung 29/11 ~6h — Stochastic RSI (`20261129_stochrsi/`)
- SSRN: không có bài kiểm định đúng "StochRSI cắt 50 + cắt lỗ dưới MA".
- Phần A (chiến lược riêng, walk-forward 2012–2026): 8,9%/năm, vốn dùng 90% → 9,9%, sụt −53,2%; z 3,09 vs ngẫu nhiên cùng nhịp; phí 0,5% thua VN-Index → KHÔNG ĐẠT.
- Phần B (bộ lọc cho chuẩn, 2016–2026): S0 chạy lại khớp handoff (17,0% / 1,32 / −30,1%). Không tổ hợp nào hơn; cắt lỗ MA20 Sharpe −0,41 (90%: −0,58..−0,27). Walk-forward 15,8% → KHÔNG THÊM.
- Số lần thử cộng dồn ~129. Code `phan_b.py` có hàm simulate = er2 + cắt lỗ MA (dùng lại được).

## Bổ sung 29/11 ~6h15 — chiến lược 3 chỉ báo từ video TraderDNA (`20261129_stoch3/`)
- Riêng (WF 2012–2026): 6,8%/năm tổng vốn, vốn dùng 54% → 12,7%; z 3,67; phí 0,5% thua VN-Index → KHÔNG ĐẠT. Tỷ lệ thắng lệnh 47,6% (giữ 15 phiên) / 32,3% (bán khi S14/RSI ≤ 50).
- Bộ lọc cho chuẩn (2016–2026): WF 15,9% vs 17,0%, sụt −26,0% vs −30,1% (chưa đủ ngưỡng 5 điểm) → KHÔNG THÊM.
- Số lần thử cộng dồn ~135.

## Bổ sung 29/11 ~9h — Stochastic cấp thị trường (`20261129_stoch_thi_truong/`)
- Stochastic VN-Index (ngày/tuần) không dự báo VN-Index (0/16 vùng, 2012–2026).
- Độ rộng B50 (% cổ phiếu Stoch14 > 50): vùng 20–40 xấu (VN-Index 20 phiên −0,9 điểm %, chuẩn −1,3); 60–80 tốt cho chuẩn (+0,9 / +1,7). 8/52 vùng có thông tin (kỳ vọng may ~5).
- Thay/bổ sung MA40 (R1–R4): Sharpe 1,28–1,32 ≈ S0; walk-forward 16,0% vs 17,0% → KHÔNG THÊM.
- 2025: VN-Index +40,5% nhưng chỉ 41% ngày B50 > 50; 2026: 27% → thị trường hẹp.
- Hiện tại 26/11/2026: VNI-tuần 14, B50 16%, W20 50%, dưới MA40.
- Đề xuất: đưa B50/W20/VNI-tuần vào báo cáo Hermes làm chỉ số theo dõi (chưa làm, chờ anh).
- Số lần thử cộng dồn ~140.

## Bổ sung 29/11 (chiều)
- 20261129_do_tin_cay_52tuan: IC tín hiệu 52 tuần giảm 0,126 → 0,047 sau 2019; kỳ vọng 8–13%/năm, sụt vốn −30 đến −40%.
- 20261129_kiem_chung_nhanh: thi 2008–2011 chọn mã hơn ngẫu nhiên (z 2,78) nhưng thua rổ; MA40 cứu (−2,8% vs −23,8%/năm). Kiểm định tuần tự: đảo chiều ~30 tuần, chết ~66 tuần.
- Sửa đánh giá: không gộp nhiều năm làm phán xử; đánh giá theo trạng thái thị trường; ưu tiên lợi thế cấu trúc.
- 20261129_t25_tran_san: xem KET_LUAN.md. Không có chiến lược mới đạt.
- 20261129_etf_dong_duc: xem KET_LUAN.md. Không chiến lược nào đạt; mã được ETF mua đẩy giá thua rổ sau đó (gợi ý luật bán, chưa kiểm chứng).
- Tổng kết danh sách giả thuyết 29/11: T+2 (có thật, nhỏ), trần/sàn (không đạt), bán tháo/ép bán (không đạt), ETF (không đạt), độ rộng (đã thử ở 20261129_stoch_thi_truong, không thay được MA40), đông đúc (không dự báo), danh sách margin (không có dữ liệu).
