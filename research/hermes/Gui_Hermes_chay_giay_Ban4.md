# Gửi Hermes: chạy thử trên giấy "Bản 4" (6:00 ATO và 14:20 ATC), tắt job trùng giờ, giữ chạy 52 tuần
Ngày soạn: 03/12/2026. Người soạn: Claude, theo yêu cầu của anh Hanoilens.
Chỉ chạy thử trên giấy, **KHÔNG đặt lệnh thật**. Không tự sửa quy tắc. Gặp lỗi thì báo, không đoán.

## 0. Tóm tắt việc cần làm
1. **Tắt toàn bộ cron job đang chạy lúc 06:00 và 14:20** (ví dụ V6 chốt sổ 6:00, cảnh báo Không chạm 14:20). Tắt luôn các job chỉ phục vụ chúng, như so khớp Không chạm lúc 20:05. Giữ nguyên file log cũ, không xóa.
2. **Không đụng** các job sau: cập nhật giá 19:30, chiến lược 52 tuần 19:45, ghi dữ liệu trong phiên 15:20 (D10).
3. **Thêm 2 job mới cho Bản 4:** 06:00 (mua ATO) và 14:20 (mua ATC).
4. **Chiến lược 52 tuần vẫn bắt đầu từ thứ 6 04/12/2026** như note `research/hermes/Gui_Hermes_paper_trade_G2_MA40.md`. Không đổi gì.

## 1. Bản 4 là gì
V5 gốc, cộng 2 thay đổi: giá phải ≥ 88% đỉnh 52 tuần, và ngưỡng khối lượng hạ từ 1,3 xuống 1,0 lần trung bình. Backtest 2013–2026: lãi tài khoản 15,8%/năm, sụt vốn lớn nhất −21,9%, năm 2022 chỉ −4,1%.

Một mã được chọn khi đạt **đủ 9 điều kiện**, tính đến hết phiên tín hiệu:
1. Mã sàn HOSE, có ít nhất 200 phiên dữ liệu.
2. Giá trị giao dịch trung bình 20 phiên ≥ 3 tỷ đồng.
3. VN-Index đóng cửa trên MA50 của chính nó.
4. Đóng cửa trong khoảng 65–85% biên độ nến. Công thức: (đóng − thấp) / (cao − thấp).
5. Đóng cửa cao hơn hôm trước.
6. MA5 > MA20 (tính trên giá đóng cửa).
7. Điểm ≥ 2. Điểm = điểm mức tăng 60 phiên + điểm RSI Wilder 14:
   - mức tăng 60 phiên 15–40%: +2; 10–15%: +1; trên 40%: −2; dưới −20%: +1;
   - RSI > 80: +2; RSI > 75: +1.
8. VR ≥ 1,0. VR = khối lượng phiên tín hiệu / trung bình khối lượng 20 phiên (tính cả phiên đó).
9. Giá đóng cửa ≥ 88% giá cao nhất 250 phiên (tính cả phiên đó).

**Chọn mã:** xếp theo Điểm giảm dần, rồi RSI giảm dần, rồi VR giảm dần, lấy tối đa 3 mã mỗi ngày. Mã đã được chọn trong 15 ngày lịch trước đó thì bỏ qua.

**Script làm sẵn:** `ban4.py` (gửi kèm). Lưu vào `research/lib/ban4.py`. Script đã được kiểm khớp 29/29 lệnh với backtest quý 2/2025. Nếu dữ liệu ngày chưa cập nhật, script báo lỗi "chưa cập nhật giá" và dừng. Khi đó báo anh, đừng chạy tiếp.

**Lưu ý:** hiện VN-Index đang dưới MA50, nên có thể nhiều ngày liền không có mã nào. Đó là đúng luật, không phải lỗi.

## 2. Hai tài khoản giấy, tách riêng
| Tài khoản | Mua | Bán |
|---|---|---|
| `B4_ATO` | ATO sáng hôm sau ngày tín hiệu | ATC đúng 15 phiên sau phiên mua |
| `B4_ATC` | ATC ngay trong ngày tín hiệu (theo danh sách 14:20) | ATC đúng 15 phiên sau phiên mua |

Quy tắc chung cho cả 2 tài khoản:
- Vốn 1 tỷ mỗi tài khoản. Mỗi lệnh 10% giá trị tài khoản lúc mua, làm tròn lô 100 cổ phiếu. Giữ tối đa 10 lệnh cùng lúc; nếu đã đủ 10 thì bỏ mã mới theo thứ tự xếp hạng.
- Phí 0,15% mỗi chiều. Không cắt lỗ.
- **Không mua** nếu giá khớp ≥ giá đóng cửa hôm trước × 1,068 (sát trần, khó khớp). Ghi "bo_qua_tran".
- Lệnh bán mà giá nằm sàn thì thử lại ATC phiên sau.

## 3. Job 06:00 mỗi ngày giao dịch
Điều kiện trước: giá phiên hôm qua đã nằm trong `data/stocks_long` và `data/VNINDEX.csv` (job 19:30/19:45 đã làm).
1. **Chốt sổ phiên hôm qua (D−1) cho cả 2 tài khoản:**
   - Khớp mua: `B4_ATO` theo giá mở cửa D−1; `B4_ATC` theo giá đóng cửa D−1.
   - Khớp bán cho các lệnh đến hạn D−1, theo giá đóng cửa.
2. **Chạy tín hiệu cuối ngày của D−1:**
   `python3 research/lib/ban4.py --data data --date <D-1> --mode eod --log paper_ban4/log_ATO.csv --out paper_ban4/tin_hieu_ATO_<D-1>.csv`
3. **Gửi Telegram trước 8:30:** danh sách mua ATO hôm nay (mã, điểm, RSI, VR, % đỉnh 52 tuần, giá đóng cửa D−1), kèm các lệnh đến hạn bán ATC hôm nay. Không có mã thì gửi 1 dòng "Bản 4: hôm nay không có tín hiệu".

## 4. Job 14:20 mỗi ngày giao dịch
1. Chụp bảng giá như cách đã làm cho Không chạm. Lưu `snapshot_1420.csv` với các cột `ma,open,high,low,price,volume`, **thêm 1 dòng `VNINDEX`** (giá hiện tại của chỉ số).
   - Đơn vị phải khớp với `data/stocks_long`: giá tính bằng đồng (HPG ≈ 19.800, không phải 19,8); khối lượng tính bằng cổ phiếu.
2. Chạy:
   `python3 research/lib/ban4.py --data data --date <hôm nay> --mode 1420 --snapshot snapshot_1420.csv --log paper_ban4/log_ATC.csv --out paper_ban4/tin_hieu_ATC_<ngày>.csv`
3. **Gửi Telegram trước 14:25:** danh sách mua ATC hôm nay. Không có mã thì gửi 1 dòng báo không có.
4. **So khớp:** sáng hôm sau, sau khi job 06:00 có danh sách cuối ngày của cùng ngày, ghi 1 dòng vào `paper_ban4/so_khop_1420.csv` gồm: ngày, mã 14:20, mã cuối ngày, số mã trùng. Lúc 14:20 khối lượng mới có một phần của ngày, nên VR thấp hơn cuối ngày. Không chỉnh số, chỉ ghi lại để đo tỷ lệ khớp.

## 5. File và báo cáo
- Thư mục `paper_ban4/`: `log_ATO.csv`, `log_ATC.csv`, `tin_hieu_*.csv`, `orders_ATO.csv`, `orders_ATC.csv` (mọi lệnh kể cả bỏ qua), `trades_ATO.csv`, `trades_ATC.csv` (lệnh đã đóng, lãi/lỗ ròng), `equity.csv` (giá trị 2 tài khoản mỗi ngày + VN-Index), `so_khop_1420.csv`.
- Đẩy `paper_ban4/` lên GitHub mỗi ngày. Repo **công khai**: tuyệt đối không đẩy key, token, cấu hình.
- Thứ 6 hằng tuần gửi Telegram báo cáo ngắn: giá trị 2 tài khoản, so với VN-Index, số lệnh đang giữ, tỷ lệ khớp 14:20 tích lũy.

## 6. Báo lại sau khi cài
Ghi vào `TRA_LOI_HERMES_BAN4.md`:
- danh sách job đã tắt (tên, giờ);
- danh sách job đang chạy sau khi đổi (tên, giờ, file ra);
- kết quả chạy thử: `python3 research/lib/ban4.py --data data --date 2025-06-20 --mode eod --log /tmp/l.csv --out /tmp/o.csv`. Phải ra dòng `ung vien=1, chon=['VAB']`. Chạy xong xóa `/tmp/l.csv` và `/tmp/o.csv`.

Đây là chạy thử để đo, không phải tư vấn đầu tư.
