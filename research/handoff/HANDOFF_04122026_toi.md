# HANDOFF phiên 04/12/2026 (sáng → 22:40): video AI, pha thị trường, Bản 4 và S0 sửa lỗi, các nâng cấp
Tiếp nối `research/20261203_day_nen_WF/HANDOFF_04122026.md`. "ĐÃ ĐO" = số chạy thật. "Ý KIẾN" = nhận định chưa kiểm.
Mọi file của phiên nằm trong `research/20261204_pha_thi_truong/`: các file `LUAT_CHOT_TRUOC_*.md`, `BAO_CAO_*.md`, thư mục `code/` và `out/`.

## 0. Cách anh muốn làm việc (bổ sung)
- **Báo mỗi năm một dòng, có trung vị cạnh trung bình.** Không kết luận bằng số gộp nhiều năm (ví dụ năm 2021 hay làm méo số gộp).
- Chốt luật trước khi chạy, kể cả với phép kiểm lỗi. Anh duyệt rồi mới chạy.
- Trước khi đề xuất thử gì, **đọc danh mục và handoff trên MỌI nhánh**. Phiên này em đã 2 lần đề xuất lại việc đã làm (PEAD ở nhánh `claude/doi-nghien-cuu-20261202`, HMM ở nhánh `claude/hmm-trang-thai-20261201`).
- Video anh gửi: nghe bằng skill `nghe-video` (Whisper qua npm).

## 1. Dựng môi trường (máy làm việc bị xóa sau mỗi phiên)
- Clone nhánh `claude/adoring-thompson-f92rh6`. Code Bản 4 gốc nằm trong file `day_len_repo_03122026.zip` ở thư mục gốc repo, phần `research/20261203_video_v5_ban4/code`.
- Chép code vào `/home/claude/rr`, chép `research/lib/*.py` vào `/home/claude/z`, tạo liên kết `/home/claude/repo/data` → `data/`, rồi chạy `prep.py`.
- Bản 4 gốc chạy lại khớp: 1.707 lệnh, +15,75%/năm.
- Code dùng chung của phiên: `h_common.py` (nạp Bản 4, hàm tài khoản), `audit_ban4.py` / `audit2.py` (Bản 4 thực tế = bản 9b).
- S0: chép `research/lib/*.py` và `research/20261128_loc_MA40_VNI/code/*.py` vào `/home/claude/s0`, chạy `s0_missed.py` / `s0_upgrade.py`. S0 chạy lại khớp 17,0%/năm 2016–2026.

## 2. Kết quả ĐÃ ĐO
### 2.1 Video "Top 3 AI indicators" (TikTok): không dùng
Video thử trên vàng, nến 15 phút, 11 tháng, chỉnh thông số trên chính dữ liệu đó, và có mục đích bán SFX Algo. `BAO_CAO_video_AI_indicators.md`.

### 2.2 Bảng pha thị trường × pha cổ phiếu: không ô nào đạt
`BAO_CAO_pha.md`. Kết luận giống phép thử HMM ngày 01/12: điều kiện theo pha thị trường đổi dấu giữa 2013–19 và 2020–26. (Báo cáo này còn gộp số theo nửa giai đoạn.)

### 2.3 Đã thử trên Bản 4, đều trượt
| Phép thử | Kết quả |
|---|---|
| Né tin xấu (lợi nhuận quý bất ngờ xấu nhất 10%) | 5/9 năm, chỉ 39 lệnh; bỏ mất NVL năm 2021 |
| 1a giữ lâu lệnh lãi ≥10% / 1b mua thêm ở phiên 6 / 1c cả hai | 6/14 năm. Phần mua thêm có lãi trung vị dương 9/14 năm, nhưng tài khoản đã hết tiền |
| Dấu hiệu cú lớn: sóng ngành / tin tốt / khối ngoại | Sóng ngành trượt vì **ngưỡng em đặt sai**; tin tốt gần đạt (5/8 năm); khối ngoại 4/8 năm |
| Tỷ trọng theo thắng/thua (thua ×0,5; thắng về lại 10% hoặc ×1,5) | 10,0% và 8,1% so với 12,5%/năm |

### 2.4 Rà soát lỗi Bản 4 (`BAO_CAO_ra_soat_tong.md`), quan trọng nhất
- **Sàn sai:** code xếp mã theo sàn **hiện tại**. Có 47 mã có ngày chuyển sàn trong file (ACB, DGC, GVR, BSR…) và 72 mã nghi vấn (VIB, LPB, SHB, VND, VIX, VCG…). Làm mất 1,3 điểm/năm.
- **Thứ tự tiền:** code bán ATC rồi mới mua ATO cùng ngày. Sửa lại làm mất 1,1 điểm/năm.
- **Phí có thuế bán 0,1%:** mất 0,8 điểm/năm. **Mua lại mã đang giữ:** mất 0,4 điểm/năm.
- **Bản 4 thực tế (9b) = 12,5%/năm** 2013–2026, sụt vốn −19,8%. Bản gốc 15,75%.
- **Mốc so sánh đúng là ETF VN30** (VN-Index không tính cổ tức). 2017–2026: Bản 4 thực tế 12,9% (sụt −20%), ETF 12,1% (sụt −48%). 2023–2026: Bản 4 thực tế 4,8%, ETF 16,0%.
- **Nhiễu do giới hạn 10 lệnh:** tài khoản chỉ vào được 60% tín hiệu. Bỏ ngẫu nhiên 5% lệnh thì lãi kép dao động 13,7–16,2% và năm 2021 dao động 69–96%. Muốn so biến thể thì dùng hơn rổ từng lệnh, hoặc trung vị của nhiều lần chạy xáo nhẹ.
- Vốn Bản 4 nằm im trung bình 55%.

### 2.5 Tín hiệu bị bỏ lỡ (`BAO_CAO_tin_hieu_bo_lo.md`)
- **Bản 4:** lệnh bỏ lỡ chất lượng gần như lệnh đã vào (trung vị 0,69% so với 0,73%). Năm tăng mạnh (2020, 2025) bỏ lỡ nhiều lãi; năm xấu thì được lợi. Vào mọi tín hiệu (mỗi lệnh 1/43 vốn) chỉ còn 5,9%/năm.
- **S0:** mã bỏ lỡ kém hơn mã đã mua (trung vị 0,08% so với 0,87%, 10/14 năm). Giữ đủ top 20 mỗi tuần: 10,9% so với 17,0%/năm. Luật "thay 2 mã/tuần" là một phần lợi thế.

### 2.6 S0 sửa lỗi + nâng cấp (`BAO_CAO_S0_nang_cap.md`)
- S0 có mua ETF (3,5% vị thế; 77 tuần cầm 2–4 ETF cùng lúc). **Anh chọn giữ ETF.**
- Vốn 200 triệu chia 20 mã: 2024–2026 chỉ mua được trung bình 82% số tiền định mua (lô 100 cổ phiếu). 5,5% vị thế không mua nổi 1 lô.
- **S0 sửa** (phí 0,2%/chiều + không mua gì khi VN-Index dưới MA40) = **18,0%/năm** 2013–2026, sụt vốn −28,2%.
- N1 tối đa 1 ETF: trượt. **N2 tiền nhàn rỗi lãi 4%: 20,0%, sụt vốn −24,1% (nên dùng).** N3 ghép 50/50 với Bản 4: 15,5%, sụt vốn −18,0% (trượt vì mất lãi; với lãi tiền nhàn rỗi 4% thì 17,8%, sụt vốn −15,1%). N4 giảm tỷ trọng khi biến động mạnh: trượt.
- S0 sửa **chưa** sửa được: biên độ giá theo sàn thời điểm, mã hủy niêm yết trước 2022, lô 100 cổ phiếu. Vì vậy so S0 với Bản 4 vẫn thiên vị cho S0.

### 2.7 Order flow
Chưa thử bao giờ. Không có dữ liệu chiều mua/bán chủ động trong quá khứ. Hermes chỉ ghi nến 1 phút (không có chiều mua/bán) từ 02/12.

## 3. Lỗi em mắc trong phiên
1. Đề xuất lại PEAD và bảng pha mà chưa tra các nhánh khác.
2. Luật sóng ngành đặt ngưỡng sai: ngày có tín hiệu Bản 4 thì khoảng 48% mã đã ở gần đỉnh.
3. Báo cáo pha gộp số theo nửa giai đoạn.
4. Luật N4 có lỗi khởi động (năm 2013 chỉ dùng 15% vốn).

## 4. Việc tiếp theo (chờ anh chọn)
1. Chạy giấy: S0 có lãi tiền nhàn rỗi, hoặc bản ghép S0 + Bản 4. Anh chưa trả lời.
2. Sửa script chạy giấy Bản 4 (`research/lib/ban4_paper.py`): thêm thuế bán 0,1%, thêm tài khoản 200 triệu.
3. Nhờ Hermes lấy: lịch sử niêm yết (sàn nào, từ ngày nào), các mã hủy niêm yết 2012–2023 kèm giá, ngành cho 126 mã HOSE còn thiếu (`ma_HOSE_thieu_nganh.csv`), chiều mua/bán chủ động của khớp lệnh (nếu KBS có).
4. Thêm vào `DANH_MUC_CHIEN_LUOC.md`: HMM, bảng pha, các phép thử 03–04/12. Gộp các nhánh để có một danh mục duy nhất.
5. Ý KIẾN: dừng tìm thêm biến thể giá/khối lượng trên dữ liệu cũ (đã khoảng 280–300 lần thử). Ưu tiên sửa dữ liệu và chạy giấy.
