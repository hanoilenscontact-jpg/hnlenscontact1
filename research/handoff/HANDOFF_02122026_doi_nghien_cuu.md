# HANDOFF — 02/12/2026 — Phiên "đội nghiên cứu" (prompt nghiên cứu + chạy đợt 1)
Đọc trước: `research/README.md`, `research/DANH_MUC_CHIEN_LUOC.md` (danh mục tổng), `research/DANH_SACH_CHUNG_KET.md`, `HANDOFF_30112026_phien_3.md` (phiên trước).
Nhánh làm việc: `claude/doi-nghien-cuu-20261202`, commit cuối `4f77ea7`. Dữ liệu Hermes ở nhánh `claude/adoring-thompson-f92rh6` (đã gộp D1, D2, D5, D9 một phần).
Repo PUBLIC: không đẩy key/token/config.

## 1. Kết luận chính
**Chưa có chiến lược nào qua cả hai vòng → chưa kích hoạt prompt vận hành.**

| Chiến lược | Dữ liệu ≤ 2022 | Đề thi 2023–nay | Kết luận |
|---|---|---|---|
| FIP (Da–Gurun–Warachka 2014) | CAGR 2009–2022 âm ở cả 4 biến thể | không mở | Loại |
| HVRP (Gervais–Kaniel–Mingelgrin 2001) | tốt nhất +1,4%/năm (W1, lọc, N20), còn lại âm | không mở | Loại |
| A1 đón VN30 / A8 né VN30 | không có lợi thế / S0 chỉ giữ mã bị loại 1/37 lần | không mở | Loại |
| C1 PEAD bản EPS | z 2,0 (chỉ 2021–2022) | không mở | Thiếu dữ liệu, bỏ |
| **C1b PEAD bản LNST** (SUE decile 10, giữ 60 phiên) | **z 4,36**, t_q 2,98, 5/5 năm | **TRƯỢT**: +15,4% vs ETF VN30 +81,8% (2023 → 01/12/2026) | Vẫn hơn ngẫu nhiên (z 1,89) nhưng thua ETF → không đạt |
| B1 cơ hội nội bộ (Cohen–Malloy–Pomorski) | z 1,65 | không mở | Trượt (z < 2) |
| B3 tháng cổ tức (Hartzmark–Solomon) | z 1,11 ở lần chạy đầu, 1,68 ở lần chạy lại | không mở | Trượt (z < 2). **Chênh 1,11 vs 1,68 cần kiểm tra lại trước khi trích số** |

Đề thi 2023–nay đã mở **1 lần duy nhất** (C1b, anh đồng ý 02/12 09:19). Mở lần nữa với cùng luật bị chặn bằng mã băm.

## 2. Bằng chứng về ETF VN30 và chiến lược của anh
- ETF VN30 (E1VFVN30): 11,9%/năm 2016–2026, sụt vốn lớn nhất −47,7%. Là mốc khó nhất.
- Bảng chuẩn (`vnbacktest\bang_ket_qua\BANG_KET_QUA_CHUAN.md`, phí 0,3% cả vòng, đến 23/11/2026), tính trên tổng vốn:
  - Cộng dồn 2019–2026: Không chạm+êm +219%, V5+êm +201%, Ghép +230%, ETF VN30 +127%.
  - Cộng dồn 2023–2026: Không chạm +63%, V5 +41%, Ghép +47%, ETF +87% (**thua ETF**).
  - Sụt vốn lớn nhất: −11,9% / −12,3% / −16,4% vs ETF −42,3%. Năm 2022: −0,7% / −3,4% / −5,8% vs ETF −32,9%.
- Cảnh báo: số **trong mẫu**. Bộ lọc "đi lên êm" thêm ngày 25/11 sau khi đã thấy dữ liệu; không lọc thì 2022–2026 Không chạm +1,4%/năm, V5 +2,5%/năm. Chưa tính trượt giá, làm tròn lô; chỉ 410 mã HOSE còn sống.
- Bằng chứng sạch duy nhất: chạy giấy tài khoản ghép từ 24/11/2026 (cần vài tháng, tốt nhất qua một nhịp tăng và một nhịp giảm).
- Hướng em khuyến nghị (thông tin, không phải tư vấn đầu tư): ETF VN30 làm lõi, mua dần; chạy giấy tài khoản ghép; chuyển dần tiền chỉ khi chạy giấy chứng minh được. **Anh chưa chốt kế hoạch cụ thể (tỷ lệ lõi/vệ tinh, lịch mua).**

## 3. Hạ tầng khóa/đếm (đã dựng, dùng lại)
- `research/lib/khoa_va_so.py`: `doc_gia(ma, den)` chặn đọc giá sau 31/12/2022 (PermissionError); `ghi_so(...)` ghi `research/SO_DEM.csv`; `tong_so_lan_thu()`.
- `research/lib/mo_de_thi.py`: mở đề thi, ghi `research/NHAT_KY_DE_THI.csv`, từ chối lần 2 cùng mã băm luật hoặc thiếu câu đồng ý của anh. Phải chạy từ thư mục `lib` (không dùng `-I` từ ngoài).
- **Tổng số lần thử cộng dồn: 174** (156 từ 28–30/11 + 18 phiên này, đã trừ các lần chạy lỗi bằng dòng âm). Ngưỡng Bonferroni z ≈ 3,44 ở 172 lần thử.
- Quy tắc: chốt luật `LUAT_CHOT_TRUOC.md` và commit **trước** khi chạy; mọi lần chạy ghi sổ tự động; xếp hạng chỉ trên dữ liệu ≤ 2022; đề thi chỉ đạt/trượt.

## 4. Dữ liệu đã có (`data/`)
BCTC quý 2018Q1–2026Q3 kèm ngày công bố (`financials/bctc_quy.csv`), CafeF trước 2018 (ngàn đồng, **không có ngày công bố**), `chi_so_nam.csv`, `nam_tai_chinh_khac.csv` (24 mã năm tài chính khác 31/12), `index_baskets/index_changes.csv`, `events_doanh_nghiep.csv` (150.004 dòng), danh sách mã thiếu giá hủy niêm yết.
**Hermes còn đang làm:** D6 (khối ngoại/room) → D4 (nội bộ) → D3 (danh sách cắt margin) → D7 (ngành) → D8 (vĩ mô) → D10 (trong ngày). Nhờ Hermes lấy: `research/hermes/NHO_HERMES_LAY_DU_LIEU_20261202.md`.

## 5. Sai lầm đã sửa (đừng lặp lại)
- Gọi HVRP là "mới" trong khi phiên 28/11 đã thử → thêm `DANH_MUC_CHIEN_LUOC.md` để tra trước khi thử.
- Sổ đếm đếm trùng/thiếu nhiều lần (FIP −4, B1 −1/−2): chạy lỗi giữa chừng phải ghi dòng âm.
- B1 dùng `nmin=5` mặc định của engine, trái luật chốt (mua nếu ≥ 1 mã): đã sửa `nmin=1`, chạy lại.
- Lỗi thiếu VN-Index 2009–2011 (KeyError) và giá mở cửa rỗng: đã thêm kiểm tra.
- Danh sách chiến lược lúc đầu liệt kê theo trí nhớ về các anomaly nổi tiếng, bỏ sót nhóm sự kiện; Volume profile, CGO (Grinblatt–Han) còn chưa thử.
- Lẫn mốc thời gian ETF 2026 (−10,1% đến 23/11 vs −12,7% đến 26/11): luôn ghi ngày kèm số.

## 6. Việc tiếp theo (ưu tiên)
1. Chờ Hermes giao D6 → kiểm chất lượng (ngày công bố, thiên lệch sống sót) → chốt luật → chạy A2/A3, E4–E6, C3/C4 theo danh mục.
2. Chạy lại B3 để làm rõ z 1,11 vs 1,68 (đọc `20261202_pead` và `KET_LUAN` B1/B3 trước).
3. Chưa thử: F11 CGO (cần giá vốn tích lũy theo khối lượng), F12 volume profile (cần dữ liệu trong ngày, có thể chỉ chạy giấy), PEAD bản EPS khi đủ số cổ phiếu (Hermes đã vá, thiếu 0,68%), sự kiện VNDiamond/FTSE/MVIS, né phát hành thêm.
4. Anh duyệt (hoặc không) hai đề xuất: (a) note cho Hermes chạy giấy "luật né tin xấu" (bán/tránh decile SUE thấp nhất) và "ETF VN30 lõi + PEAD phần nhỏ"; (b) soạn kế hoạch ETF lõi + vệ tinh.
5. Chạy giấy: tài khoản ghép từ 24/11; chiến lược 52 tuần (S0) dự kiến từ 04/12/2026; Hermes báo Telegram khi có lệnh.
6. Ghi so sánh ETF VN30 vào `BANG_KET_QUA_CHUAN.md` (anh chưa yêu cầu).

## 7. Kỹ thuật
- `device_bash` trên máy anh lỗi (ổ đĩa đầy): đọc file bằng `device_list_dir` + `device_stage_files`.
- Code tái dùng: `engine.py` (Mkt, simulate, stats), `common2.py` (`plan_rank2`, `plan_random_matched`), `signals2.py`. PEAD: `20261202_pead/code/run_c1b.py` (SUE = (LNST_q − LNST_{q−4}) / độ lệch chuẩn 8 quý trước, mua mở cửa sau `ngay_tao`, giữ 60 phiên, tối đa 20 mã, GTGD TB20 ≥ 1 tỷ).
- Chi phí 0,3% cả vòng; báo cả tổng vốn và vốn thực dùng; mọi số ghi khoảng thời gian.
- Task-observer: 1 quan sát (`0001-pinned-path-mismatch-cloud-clone`). Nhật ký ở `.task-observer/` phải commit và đẩy cuối phiên.
