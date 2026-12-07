# Gửi Hermes — đẩy kết quả phiên 06–07/12/2026 lên repo
Soạn 07/12/2026. Việc một lần, không đụng tới dữ liệu giá hay paper trade đang chạy. KHÔNG tự sửa nội dung file.

## Anh Hanoilens gửi cho Hermes 1 file: `S0_phien_07122026.zip`
Trong zip đã có đúng đường dẫn như trong repo:
- `research/20261206_S0_vs_ETF_MA40/` (luật chốt trước, báo cáo, code, bảng số)
- `research/handoff/HANDOFF_07122026_toi.md`
- `research/hermes/Gui_Hermes_day_repo_07122026.md` (chính file này)

## Các bước
1. Vào thư mục gốc repo, đang ở nhánh `claude/adoring-thompson-f92rh6`: `git checkout claude/adoring-thompson-f92rh6 && git pull`.
2. Giải nén zip tại thư mục gốc repo: `unzip -o S0_phien_07122026.zip`. Các file mới nằm trong `research/`. Không có file nào trùng tên file cũ, nếu có file cũ bị ghi đè hãy dừng lại và báo anh.
3. Thêm đúng 1 dòng vào cuối `research/README.md` (không thay cả file):
   `- 20261206_S0_vs_ETF_MA40 — S0 so với ETF VN30 + MA40; RS 10/20/30 + placebo; bỏ họ Vin; ghép Bản 4; lệnh lỗ sâu; mã tăng nóng; nền giá yên + kéo-xả (bộ lọc A đạt); Bản 4 + A. Handoff: handoff/HANDOFF_07122026_toi.md`
4. Kiểm tra trước khi đẩy:
   - `git status` chỉ được thấy file mới trong `research/` (và dòng thêm ở README). Không có file nào trong `data/`, `paper/`.
   - Repo là CÔNG KHAI: `grep -rniE "token|api[_-]?key|secret|password" research/20261206_S0_vs_ETF_MA40 research/handoff/HANDOFF_07122026_toi.md` phải không ra gì. Nếu ra, dừng lại và báo anh.
5. Đẩy: `git add research && git commit -m "research 07/12/2026: S0 vs ETF MA40, RS placebo, bo ho Vin, lo sau, bo loc A" && git push origin claude/adoring-thompson-f92rh6`.
6. Nếu `git push` bị từ chối vì nhánh đã có commit mới: `git pull --rebase` rồi đẩy lại. Không dùng `--force`.
7. Báo anh bằng 1 tin: mã commit, số file đã thêm, và "đã đẩy xong" (hoặc lỗi nếu có).

## Việc thêm nếu tiện (không bắt buộc, báo anh trước khi làm)
Đẩy dữ liệu gộp mã hủy niêm yết đã sửa lỗi nếu Hermes còn sửa: DGC phải là HNX 2014–2020, 8 dòng `lich_su_san.csv` thiếu mã, 154 mã hủy không có giá, đổi các file giá tính theo nghìn đồng sang đồng (VND). Ghi rõ commit nào đã sửa gì.
