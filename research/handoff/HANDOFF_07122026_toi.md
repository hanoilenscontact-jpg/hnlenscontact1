# HANDOFF phiên 06–07/12/2026: S0 vs ETF VN30 + MA40, RS, bỏ họ Vin, ghép Bản 4, lỗ sâu, mã tăng nóng, bộ lọc A
Tiếp nối `handoff/HANDOFF_04122026_toi.md`. "ĐÃ ĐO" = số chạy thật. "Ý KIẾN" = nhận định chưa kiểm.
Mọi file của phiên nằm trong `research/20261206_S0_vs_ETF_MA40/`: `LUAT_CHOT_TRUOC_*.md` (luật chốt trước khi chạy), `BAO_CAO_*.md` (kết quả), code `*.py`, số `*.csv`.

## 0. Cách anh muốn làm việc (nhắc lại và bổ sung)
- Anh dùng điện thoại, trả lời tiếng Việt, em xưng "em", gọi "anh". Giải thích thuật ngữ bằng ví dụ cụ thể.
- **Chốt luật trước, anh duyệt rồi mới chạy.** Mỗi phép thử phải có: luật đạt/trượt viết trước, **bảng từng năm** (không gộp nhiều năm), hai nửa 2013–19 và 2020–26, và **phép đối chứng "bỏ ngẫu nhiên đúng chừng ấy mã" 50 lần** (đạt khi hơn ≥45/50).
- Anh cảnh giác overfit: ý tưởng rút từ chính dữ liệu thì phải nói rõ và coi số là mức trần.
- Trước khi đề xuất thử gì, đọc danh mục và handoff trên MỌI nhánh (tránh đề xuất lại việc đã làm).
- Cuối câu trả lời: một đề xuất cụ thể + một câu hỏi. Không hỏi lan man.
- File anh cần đọc hoặc chuyển cho Hermes: gửi thành file trong chat, không chỉ lưu vào máy.

## 1. Dựng môi trường (máy làm việc bị xóa sau mỗi phiên)
- Dữ liệu gộp = `data/` của repo + dữ liệu mã hủy niêm yết của Hermes (nhánh `hermes/ma-huy-2012-2023`, commit f27b47e: `stocks_delisted/` 490 mã, `lich_su_san.csv` 2.148 dòng). Phiên này gộp vào `/home/claude/repo2/data` (VNINDEX.csv, lich_su_san.csv, stocks_long 1.600 file, universe_history.csv). Chưa đẩy lên repo.
- Chép `research/lib/*.py` và `research/20261128_loc_MA40_VNI/code/*.py` vào `/home/claude/s0`, thêm các file `.py` của thư mục này.
- S0: `s0_upgrade.py` và `s0_missed.py` (bản đã vá, có công tắc môi trường): `DATA=<thư mục data> LIMHIST=1` để dùng biên độ giá theo sàn tại từng ngày (`lich_su_san.csv`). Hàm chính `simulate(targets, 0.002, fix=True)`, `tg2(score, buyok)`, `DR(0.04)` lãi tiền nhàn rỗi.
- Bản 4: code gốc trong `day_len_repo_03122026.zip` (thư mục gốc repo) → chép vào `/home/claude/rr`; `b4_new.py` chạy với cwd `/home/claude/rr`, dùng `panel_new.pkl` (dựng từ dữ liệu gộp).

## 2. Kết quả ĐÃ ĐO (theo thứ tự làm)
### 2.1 S0 so với mốc "ETF VN30 + luật MA40" (`BAO_CAO_S0_vs_ETF_MA40.md`)
- S0 sửa (phí 0,2%/chiều, MA40, lãi 4%) 2013–26 = 17,9%/năm, sụt −28,0% (bảng 04/12: 18,0% / −28,2%). Từng năm lệch bảng 04/12 tới ~3 điểm (2016, 2017); đã chạy lại với seed khác, ra cùng số; **chưa rõ nguyên nhân**.
- 2016–22 (dữ liệu cũ): S0 24,9% so với ETF+MA40 13,5%, thắng 6/7 năm. 2023–26: S0 7,1% so với 9,8% (ETF+MA40) và 16,6% (giữ ETF). **S0 yếu ở 2023–26.**
- Anh nhận xét luật có thể overfit vì em đã biết ETF có lãi; Bản 4 kém S0.

### 2.2 Thêm mã hủy niêm yết (`BAO_CAO_RS10_30_va_ma_huy.md`)
- 2016–22: S0 29,7%/năm, sụt −15,5%, thắng mốc 6/7 năm → ĐẠT. 2023–26: S0 6,4%, ETF+MA40 9,8%, giữ ETF 16,6%.
- 2013–26 S0 sửa + lãi 4%: **21,9–22,1%** (dữ liệu cũ 19,9%). Thêm mã hủy làm S0 tốt lên (27 mã mới được mua). 2021 nhảy 69% → 100% do hiệu ứng dây chuyền → **số từng năm của S0 rất nhạy**.
- Lỗi dữ liệu Hermes: 8 dòng `lich_su_san` thiếu mã; DGC ghi UPCOM 2014–2020 (thực tế HNX); 154 mã hủy không có giá; một số file giá hủy tính theo nghìn đồng.

### 2.3 Luật RS (sức mạnh tương đối: lãi 20 phiên của mã ≤ VN-Index thì không mua mới)
- Gần đỉnh 20 tuần + RS: TRƯỢT (17,2% vs S0 19,9%). Chỉ RS: 20,5% vs 19,9%, hơn quá ít (`BAO_CAO_S0_20tuan_RS.md`).
- RS 10/20/30 phiên so với chặn ngẫu nhiên (dữ liệu cũ): hơn 39/50, 45/50, 44/50. Chỉ RS20 đạt, sát ngưỡng. Hơn S0 chỉ 0,1–0,85 điểm/năm (`BAO_CAO_RS_placebo.md`, `BAO_CAO_RS10_30_va_ma_huy.md`).
- 2023–26 trên dữ liệu mới: RS 6,85% vs S0 6,32%, hơn ngẫu nhiên 25/50 → TRƯỢT (`BAO_CAO_RS20_2023_2026.md`). **Kết luận: không dùng RS.**

### 2.4 Bỏ họ Vin khỏi chỉ số (`BAO_CAO_bo_ho_Vin.md`)
- Chỉ số bỏ VIC, VHM, VRE, VPL (tính từ vốn hóa, tương quan 0,985 với VN-Index). Cổng MA40 bỏ Vin và RS theo chỉ số này đều TRƯỢT (21,47% và 21,80% vs S0 21,93% / S0+RS 22,70%). 2025–26 gần như trùng cổng gốc. **Không dùng.**

### 2.5 Ghép điều kiện S0 và Bản 4 (`BAO_CAO_ghep_S0_Ban4.md`)
- Bản 4 thực tế dữ liệu mới: 1.620 lệnh, 12,24%/năm, sụt −21,0%, 2023–26 2,95%.
- Phép 1 (Bản 4 chỉ vào mã top 20 S0): 3,69%/năm, TRƯỢT. Phép 2 (S0 chỉ mua mã có tín hiệu Bản 4): 10,88% vs 21,93%, kém cả ngẫu nhiên. **Ghép làm hỏng cả hai.**

### 2.6 Lệnh lỗ sâu của S0 (`BAO_CAO_lo_sau_S0.md`)
- 1.497 lệnh, lỗ ≤ −15%: 113 lệnh (7,5%): 14 do thị trường kéo, 2 nghi lỗi dữ liệu, 97 lỗ riêng mã.
- Tin xấu trong dữ liệu (nội bộ/cổ đông lớn bán, phát hành, đình chỉ, lợi nhuận quý giảm >30%) **không** giải thích lỗ sâu (36% vs 40% lệnh giữa). Các ca web: HII 12/2025, PIT 9/2026, KHB 9/2021, NVT 3/2018 (tăng nóng rồi quay đầu, kéo trụ xả penny, bị kiểm soát).
- Điểm chung đo được: **mã tăng nóng trước khi mua**. Nhóm 20% tăng 20 phiên mạnh nhất (≥ +31%): tỷ lệ lỗ sâu 17,4% vs 2,3% nhóm thấp nhất. Nhưng trung bình vẫn +3,1% và 11,7% lệnh lãi >30%.

### 2.7 Bỏ hẳn mã tăng nóng (`BAO_CAO_loai_tang_nong.md`): TRƯỢT
- Bỏ mã tăng >30%/20 phiên: 21,32% vs S0 21,93%; hơn ngẫu nhiên 8/50; năm 2021 mất 32 điểm (nhóm nóng chứa các cú thắng lớn).

### 2.8 Nền giá yên và kéo-xả (`BAO_CAO_nen_yen_keo_xa.md`): bản A ĐẠT
Tỷ lệ biến động BD = độ lệch chuẩn lãi ngày phiên −60..−21 chia độ lệch chuẩn phiên −140..−81.
| Bản | Lãi kép 13–26 | Sụt | 13–19 | 20–26 | 23–26 | Chặn %/tuần | Hơn ngẫu nhiên |
|---|---|---|---|---|---|---|---|
| S0 | 21,93 | −19,8 | 27,09 | 16,93 | 6,37 | – | – |
| **A** (không mua mã tăng >30%/20 phiên VÀ BD>1,1) | **23,87** | −18,3 | 28,80 | 19,08 | 6,98 | 1,7 | 50/50 (23–26: 43/50) |
| B (bỏ mọi mã BD>1,1) | 21,02 | −20,0 | 25,16 | 16,97 | 4,24 | 37,4 | 23/50 |
| C (B + bỏ mã có kéo-xả trước) | 19,11 | −20,6 | 23,33 | 14,99 | 5,16 | 43,4 | 6/50 |
- A hơn S0 11/14 năm, hơn ở cả hai nửa, 12/12 bộ ngưỡng (nóng 25/30/35% × BD 1,0–1,3) đều hơn S0 (23,0–24,2%). Số lệnh gần như không đổi (1.497 vs 1.493).
- Giới hạn: ý tưởng và ngưỡng rút từ cùng dữ liệu → **coi ~24% là mức trần**; 2023–26 chỉ hơn +0,6 điểm; chỉ chạm 1,7% mã mỗi tuần.

### 2.9 Bản 4 + bộ lọc A (`BAO_CAO_Ban4_locA.md`): TRƯỢT sát ngưỡng
- Chặn 51/2.554 tín hiệu. 12,97% vs 12,24%, sụt −20,1 vs −21,0, 2023–26 3,55 vs 2,95. Hơn ngẫu nhiên 44/50 (cần 45). **Chỉ dùng A cho S0, Bản 4 giữ nguyên.**

## 3. Còn tồn tại / chưa sửa
1. **Lô 100 cổ phiếu với vốn 200 triệu / 20 mã** (S0 và S0+A): chưa sửa. Đề xuất đã nêu cho anh, **anh chưa trả lời**. Đã đo ở phiên 04/12: 2024–26 chỉ mua được ~82% số tiền định mua.
2. Khớp ATO của mã nhỏ: giả định khớp ở giá mở cửa, có thể lạc quan.
3. Thiết kế và kiểm trên cùng dữ liệu (overfit); bản A chưa có dữ liệu ngoài mẫu → cần chạy giấy.
4. Chưa làm: cập nhật `DANH_MUC_CHIEN_LUOC.md`, sửa `ban4_paper.py`, nhờ Hermes đối chiếu danh sách hủy niêm yết 2012 với thông báo HOSE/HNX, dữ liệu ngành cho mã HOSE còn thiếu, dữ liệu chiều mua/bán chủ động.
5. Chưa rõ vì sao từng năm S0 lệch bảng 04/12 (2.1).

## 4. Việc tiếp theo đề xuất
1. Chốt luật lô 100 cổ phiếu (vốn 200 triệu, 20 ô, giá mở cửa, phí 0,2%/chiều, tiền nhàn rỗi 4%), chạy S0 và S0+A từng năm gồm 2023–26. Chờ anh duyệt.
2. Viết ghi chú cho Hermes chạy giấy cạnh nhau: S0, S0+A, ETF VN30 + MA40.
3. Đẩy các file phiên này lên repo (Hermes làm, xem `hermes/Gui_Hermes_day_repo_07122026.md`).

## 5. Lỗi em mắc trong phiên
1. Ban đầu ghi luật ETF+MA40 mà đã biết kết quả ETF có lãi (anh chỉ ra overfit); sau đó chốt luật trước mọi lần chạy.
2. Một số lỗi code đã sửa: tách chuỗi `R = {}` sai chỗ; thiếu hàm `cg()` ở `rs_placebo.py`; `run` chưa định nghĩa ở `nen_yen_nhay.py`.
