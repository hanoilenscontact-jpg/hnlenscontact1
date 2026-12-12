# Gửi Hermes — đẩy kết quả phiên 11–12/12/2026 lên repo
Soạn 12/12/2026. Việc một lần. Không đụng tới dữ liệu giá hay paper trade đang chạy. KHÔNG tự sửa nội dung file.

## Anh Hanoilens gửi cho Hermes 1 file: `phien_11-12122026.zip`
Trong zip các file đã nằm đúng đường dẫn như trong repo (178 file, khoảng 3 MB). Danh sách đầy đủ ở `research/hermes/DANH_SACH_FILE_12122026.md`.
- 9 thư mục mới trong `research/`: 20261211_4_huong_dao_dong, 20261211_RSI_BB_sau_mua, 20261211_S0A_trendline_chat, 20261211_cat5_mua_lai, 20261211_tin_tuc, 20261212_S0A_cho_tang_manh, 20261212_ra_soat, 20261212_trendline_3_diem, 20261212_trang_web
- `research/handoff/HANDOFF_12122026.md`
- `research/hermes/Gui_Hermes_day_repo_12122026.md` (chính file này) và `research/hermes/DANH_SACH_FILE_12122026.md`
- 1 file SỬA: `research/DANH_MUC_CHIEN_LUOC.md` (thêm dòng F23–F34 và ghi chú đầu file)

## Các bước
1. Vào thư mục gốc repo, chuyển sang nhánh `claude/adoring-thompson-f92rh6` và lấy bản mới nhất: `git checkout claude/adoring-thompson-f92rh6 && git pull`.
2. Lưu lại bản hiện tại của file sẽ bị sửa để so: `cp research/DANH_MUC_CHIEN_LUOC.md /tmp/DANH_MUC_truoc.md`.
3. Giải nén tại thư mục gốc repo: `unzip -o phien_11-12122026.zip`.
4. Kiểm file sửa: `git diff --stat research/DANH_MUC_CHIEN_LUOC.md` và `git diff research/DANH_MUC_CHIEN_LUOC.md`.
   - Đúng: chỉ thấy dòng THÊM (ghi chú đầu file, các dòng F23–F34).
   - Nếu thấy dòng bị XOÁ hoặc đổi nội dung cũ (nghĩa là trên repo đã có người sửa file này sau 10/12): khôi phục bằng `cp /tmp/DANH_MUC_truoc.md research/DANH_MUC_CHIEN_LUOC.md`, rồi DỪNG và báo anh. Không tự gộp.
5. Thêm đúng 1 dòng vào cuối `research/README.md` (không thay cả file):
   `- 20261211–20261212 — lọc/bán sớm lệnh dao động mạnh (F23–F31, đều trượt); rà soát: sửa lỗi thanh khoản, mốc mới S0+A 19,09 / Bản 4 10,28 (bỏ 2021); trendline đặc tả v2.1 (F32–F34, trượt); trang web thử chiến lược (20261212_trang_web). Handoff: handoff/HANDOFF_12122026.md`
6. Kiểm tra trước khi đẩy:
   - `git status`: chỉ thấy các thư mục/file mới trong `research/`, `research/DANH_MUC_CHIEN_LUOC.md` và `research/README.md` bị sửa. Không có file nào trong `data/`, `paper/`.
   - Không có file `.pkl` hay thư mục `__pycache__`: `git status --porcelain | grep -E "\.pkl|__pycache__"` phải không ra gì. Nếu có (ví dụ `research/lib/__pycache__/` có sẵn trên máy), KHÔNG thêm chúng.
   - Repo CÔNG KHAI: `grep -rniE "api[_-]?key|secret|password|token\s*[:=]" research/2026121* research/handoff/HANDOFF_12122026.md` phải không ra gì. (Chữ "tokenize" trong engine.js là tên hàm, không phải khoá — mẫu grep trên đã bỏ qua nó.) Nếu ra kết quả khác, dừng lại và báo anh.
7. Đẩy:
   `git add research/2026121* research/handoff/HANDOFF_12122026.md research/hermes/Gui_Hermes_day_repo_12122026.md research/hermes/DANH_SACH_FILE_12122026.md research/DANH_MUC_CHIEN_LUOC.md research/README.md`
   `git commit -m "research 11-12/12/2026: loc lenh dao dong manh, ra soat thanh khoan, trendline v2.1, trang web thu chien luoc"`
   `git push origin claude/adoring-thompson-f92rh6`
8. Nếu `git push` bị từ chối vì nhánh đã có commit mới: `git pull --rebase` rồi đẩy lại. Không dùng `--force`.
9. Báo anh bằng 1 tin: mã commit, số file đã thêm/sửa, và "đã đẩy xong" (hoặc lỗi nếu có).

## Không đưa lên repo (cố ý)
- Các file `.pkl` (bộ nhớ đệm 9–47 MB, chạy lại code tự tạo).
- Dữ liệu của trang web (`data/gia_v2_*.txt`, khoảng 42 MB): trang đã chạy trên claude.ai; muốn dựng lại thì chạy `research/20261212_trang_web/pack.py` trên dữ liệu gộp.

## Việc dữ liệu (không bắt buộc, báo anh trước khi làm)
`data/lich_su_san.csv` có khoảng 30 mã bị chồng ngày giữa các sàn (ví dụ FLC ghi HOSE đến 25/07/2024; HAI có cả dòng UPCOM và HOSE từ 20/04/2010) và 21 dòng có ngày đầu sau ngày cuối. Nếu Hermes có nguồn để sửa, ghi rõ commit nào đã sửa mã nào.
