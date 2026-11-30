# HANDOFF — 30/11/2026 — Kết thúc phiên SSRN + Stochastic + giả thuyết thị trường VN
Đọc trước: `HANDOFF_29112026_ssrn_dot2.md` (chi tiết từng đợt đến Stochastic thị trường), `HANDOFF_28112026_phien_2.md`.
Repo PUBLIC: không đẩy key/token/config. Nhánh `claude/adoring-thompson-f92rh6`, commit cuối `0bda9f3` (local, trước nhánh gốc 13 commit).

## 1. Trạng thái đẩy lên repo — CHƯA ĐƯỢC
- `add_repo` quyền ghi bị bộ phân loại quyền từ chối ("Unauthorized Access") 2 lần (29/11 và 30/11). Em không tìm cách lách.
- 13 commit nằm trên máy phiên (mất khi phiên hết). Bản thay thế duy nhất: các file zip đã gửi anh qua chat. **Anh cần lưu thủ công vào `research/`.** Zip đầy đủ nhất, gồm 2 đợt cuối: `20261129_gia_thuyet_VN.zip` (T+2/trần sàn, ETF/đông đúc, README, handoff 29/11). Các zip trước: `20261129_kiem_chung.zip` (kiểm chứng nhanh).
- Muốn đẩy được: anh cấp quyền ghi cho phiên (hoặc tự `git pull` từ zip). Việc này cần anh quyết định.

## 2. Những gì phiên này đã kết luận (mọi số: ghi kèm giai đoạn)
- Chiến lược chuẩn S0 = High52 (giá/đỉnh 52 tuần) + MA40 VN-Index + xả 2 mã yếu/tuần: 17,0%/năm, Sharpe 1,32, sụt −30,1% (2016–2026, phí 0,3% cả vòng); engine mới khớp bản cũ (16,3% vs 16,5%, tương quan 0,9993). Bản tháng: 16,5% tổng vốn = 24,1% vốn thực dùng (69%), sụt −32,1% (2013–2026).
- SSRN: không quét hết. Danh mục Chen & Zimmermann 212 tín hiệu; 39 thử được; chỉ High52 bền ở cả 3 giai đoạn 5 năm. Đợt 1 không họ nào đạt.
- Không thêm vào chuẩn: ghép IdioVolAHT, StochRSI, chiến lược 3 chỉ báo (video), bộ lọc Stochastic/độ rộng thị trường, trần/sàn, bán tháo, ETF cơ cấu, đông đúc.
- Độ tin cậy High52: IC 0,126 → 0,047 (sau 2019), kỳ vọng thực tế 8–13%/năm, sụt −30 đến −40%. 2019–2026: S0 ≈ 14,9%/năm vs VN-Index ≈ 7,9%.
- Thi ngoài mẫu 2008–2011: chọn mã hơn ngẫu nhiên (z 2,78) nhưng thua rổ (−29,6% vs −23,8%/năm); MA40 cứu (−2,8%). Không đạt.
- Kiểm định tuần tự (SPRT) IC hằng tuần: đảo chiều phát hiện ~30 tuần, chết ~66 tuần; lợi thế còn một nửa không phân biệt được.
- T+2: áp lực bán khi hàng về có thật (chỉ từ 2016, khớp đổi T+3→T+2) nhưng 0,03–0,2% < phí; giá không giảm trung bình (+0,22%/phiên T+3).
- Trần/sàn: đu trần thua rổ 0,87%/lệnh (2/15 năm dương), bắt sàn thua 1,26% (3/15). Bán tháo (≥10% mã sàn): theo đợt 67 đợt không có lợi thế (−0,49%, t −0,5).
- ETF cơ cấu (89 ngày, đại diện bằng GTGD ≥ 3×): mua mã bị bán WF 2013–2026 −0,83%/lệnh (7/14 năm). Mã được ETF mua đẩy thua rổ 1,3–1,8% sau 3–10 phiên (chỉ mô tả, chưa thành luật).
- Đông đúc tín hiệu 52 tuần: không dự báo (Spearman −0,01), chưa tăng 2023–2026.
- Số biến thể cộng dồn ≈ 156.

## 3. Sai lầm đã sửa (đừng lặp lại)
Phí tính 0,3%/chiều (đúng 0,3% cả vòng); ETF lọt rổ; ngẫu nhiên khác vòng quay; công thức vốn thực dùng; đếm trùng ngày bán tháo; file kết quả bị ghi đè do `exec` đầu code (đã sửa); nói quá "quét hết SSRN"; ID bài chưa xác minh (3105846, 1262416, "Vo & Truong 2018") không được coi là đã kiểm.
Bài Liu–Liu–Ma 2011 (JIMF, "52-week high momentum in international markets"): có lãi ở 18/20 thị trường, có ý nghĩa ở 10 (gồm 9/13 châu Âu và Hồng Kông), phần lớn mất ý nghĩa sau phí. **Chưa xác minh danh sách 20 nước** và Việt Nam không có trong đó.

## 4. Anh đã sửa cách làm (đã nằm trong bộ nhớ)
Không gộp nhiều năm làm một con số phán xử; đánh giá theo trạng thái thị trường. Ưu tiên lợi thế có cơ chế (dòng tiền bắt buộc) vì kiểm chứng nhanh hơn chờ 9 năm. Phiên này tìm nhiều mà không có chiến lược mới đạt: bình thường (nghiên cứu chốt-luật-trước loại phần lớn ý tưởng), nhưng em đã (a) chạy ý tưởng không xếp hạng khả năng trước, (b) mắc lỗi phải làm lại, (c) chưa làm các việc phục vụ thẳng chiến lược chuẩn.

## 5. VIỆC TIẾP THEO (ưu tiên)
1. **Note + khung theo dõi hằng tuần cho Hermes** (anh chưa duyệt, em đề xuất soạn): B50, W20, Stoch tuần VN-Index, trạng thái MA40, IC hằng tuần + SPRT, so lệnh giấy với backtest trong 4–8 tuần đầu (trượt giá, lệnh bị chặn trần, phí thật), dừng khi sụt vốn −35%. Paper trade bắt đầu **04/12/2026**. Quy tắc "12 tháng" đã thay bằng khung này (chờ anh duyệt).
2. Hoàn thiện danh sách chưa chạy: danh sách cắt margin và danh mục ETF lịch sử (không có dữ liệu, theo dõi từ nay) — Hermes ghi lại mỗi kỳ công bố.
3. Kiểm tra luật bán "mã được ETF mua đẩy giá" cho chiến lược chuẩn (anh chưa trả lời).
4. Chưa làm: đầu tư tiền nhàn rỗi (~31–43% thời gian) vào tiết kiệm/ETF VN30; tìm dữ liệu BCTC quý để mở thêm ~99 chiến lược; nghiên cứu 52 tuần ở Thái Lan/Indonesia/Philippines.
5. Quy trình "task-observer" trong CLAUDE.md của repo chưa được theo (hỏi anh có muốn không).

## 6. Kỹ thuật
- Cache mất khi hết phiên, dựng lại: `research/20261128_ssrn/code/panel.py` (~15–30 giây, dữ liệu từ `data/stocks_long`), `20261129_ssrn_dot2/code/signals2.py`, `20261129_kiem_chung_nhanh/code/thi_2008_2011.py` (panel_2007.npz). `run2.py` ~11 phút (2 CPU).
- Dùng lại: `20261128_ssrn/code/engine.py` (simulate, stats_used), `20261129_t25_tran_san/code/run_t25.py` (đầu file dựng rổ/biên độ/sự kiện; đừng `exec` lại khi chưa tắt file log).
- Rổ: GTGD TB20 ≥ 1 tỷ, ≥ 250 phiên, bỏ E1VF*/FUE*/FUC*. Biên độ: HOSE 5%→7% (15/01/2013), HNX 7%→10%, UPCoM 10%→15% (01/07/2016). Chu kỳ thanh toán T+3 → T+2 từ 04/01/2016.
- Trạng thái thị trường 26/11/2026: Stoch tuần VN-Index 14, B50 16%, W20 50%, VN-Index dưới MA40 (không mua mới, thu hẹp 2 mã/tuần).
