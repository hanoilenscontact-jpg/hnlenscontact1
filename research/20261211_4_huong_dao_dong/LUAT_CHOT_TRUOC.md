# LUẬT CHỐT TRƯỚC: 4 hướng mới cho lệnh dao động mạnh (11/12/2026, 06:30)
Anh yêu cầu (06:22): thử các hướng trong REVIEW_dao_dong_manh.md (thư mục 20261211_RSI_BB_sau_mua). Viết trước khi chạy.

## Chung
- **Lệnh dao động mạnh** (định nghĩa như danh sách lệnh 10–11/12): DD60 = độ lệch chuẩn % thay đổi giá đóng cửa ngày trong 60 phiên, tính tại phiên trước ngày mua (S0+A) / ngày tín hiệu (Bản 4). S0+A: DD60 ≥ 3,0; Bản 4: DD60 ≥ 2,5. Ngưỡng cố định, không xếp hạng.
- **Mốc** = chạy lại trên CÙNG dữ liệu hôm nay. S0+A khung tài khoản có tỷ trọng (simw, 20 mã, thay mã kế tiếp, tiền nhàn rỗi hưởng 4%/năm): 23,33%/năm, bỏ 2021 19,16 (khung gốc 23,42 / 19,25). Số trong handoff 10/12 là 23,87 / 19,74; hôm nay 2013–19 khớp (28,8), lệch ở 2020–26 → dữ liệu/mã trên repo đã đổi (repo gộp lại thành 1 commit, không truy được). Bản 4 (accx = account gốc): 12,76 / 8,86, khớp handoff.
- **ĐẠT (mỗi chiến lược riêng) khi CẢ 5** (giống luật 10/12):
  (a) lãi kép bỏ 2021 > mốc VÀ hơn mốc ở cả 2013–19 lẫn 2020–26 (bỏ 2021);
  (b) sụt lớn nhất không tệ hơn mốc quá 2 điểm;
  (c) placebo 50 lần (mô tả từng hướng) → hơn ≥ 45/50 (bỏ 2021);
  (d) độ nhạy: đủ số bộ hơn mốc (bỏ 2021) như ghi từng hướng;
  (e) hơn mốc ≥ 7/13 năm (bỏ 2021).
- Phép thử thứ ~40–43 trên cùng dữ liệu; ý rút từ chính dữ liệu này → đạt cũng phải chạy giấy.

## Hướng 1 — Mua 2 lần
- Lệnh dao động mạnh: lúc mua chỉ mua 50% suất. Phần 50% còn lại mua ở giá mở cửa phiên sau phiên ĐẦU TIÊN giá đóng cửa ≥ giá mua × 1,05 (mở cửa ở giá trần → không mua được, thử phiên sau). Chỉ mua thêm khi mã còn đang giữ. Bán: cả 2 phần cùng lúc theo luật cũ. Lệnh không dao động mạnh: giữ nguyên.
- Phí như khung. Tiền chưa mua: S0+A hưởng 4%/năm như khung; Bản 4 không lãi (như khung). Bản 4: phần mua thêm không chiếm suất mới (vẫn tối đa 10 lệnh); số tiền mua thêm = số tiền phần đầu (nếu đủ tiền).
- Bản chính X = 5%. Độ nhạy (d): X = 3 / 7 / 10% → ≥ 2/3 hơn mốc. Tham khảo (không dùng kết luận): áp cho mọi lệnh.
- Placebo (c): giữ nguyên lệnh nào mua 50%, nhưng phần mua thêm xảy ra NGẪU NHIÊN (không theo +5%): S0+A mỗi phiên mỗi mã đang giữ 50% có xác suất h được mua thêm, h chỉnh để tổng số lần mua thêm ≈ bản chính; Bản 4 chọn ngẫu nhiên đúng số lệnh được mua thêm trong nhóm, vào phiên ngẫu nhiên trong lúc giữ.

## Hướng 2 — Thông báo bán của nội bộ / cổ đông lớn
- Sự kiện: data/giao_dich_noi_bo.csv, loai = "ban" (mọi loại người), ngày công bố trong 30 ngày lịch TRƯỚC ngày tín hiệu (không tính chính ngày tín hiệu). S0+A ngày tín hiệu = thứ Sáu của tuần lập danh mục; Bản 4 = ngày tín hiệu.
- Bước 1 (danh sách lệnh, bài học 22:08): lãi TB lệnh dao động mạnh có thông báo vs không có, từng giai đoạn. Chỉ ghi nhận, không dừng.
- Bước 2 (tài khoản), bản chính: CHẶN mua mới mã dao động mạnh có thông báo (S0+A: lấy mã xếp hạng kế tiếp; Bản 4: loại trước bước chọn top 3; mã đang giữ không bị bán). Bản phụ: mua 50% vốn thay vì chặn.
- Độ nhạy (d): cửa sổ 15 / 60 ngày → ≥ 1/2 hơn mốc, và bản phụ 50% vốn cùng chiều. Tham khảo: áp cho mọi lệnh.
- Placebo (c): chặn ngẫu nhiên đúng số mã đó mỗi tuần (S0+A) / mỗi ngày (Bản 4), chọn trong các mã dao động mạnh đủ điều kiện cùng tuần/ngày.

## Hướng 3 — Dao động phía giảm / phía tăng (giả thuyết RSI của anh)
- TS = (TB độ lớn % các phiên giảm) / (TB % các phiên tăng), 60 phiên đến ngày tín hiệu (phiên đứng giá bỏ qua). TS > 1 = phiên giảm mạnh hơn phiên tăng.
- Mẫu: danh sách lệnh dao động mạnh bỏ 2021 (S0+A 293, Bản 4 277; 20261210_dao_dong_so_dinh/out), TS tính trên dữ liệu ngày tại cột sig.
- So: lãi TB nhóm 1/3 TS cao nhất vs 1/3 thấp nhất (ngưỡng chia lấy từ 2013–19 của từng chiến lược); trung vị TS thắng lớn vs thua lớn. Ghi thêm tương quan TS với DD60.
- "Phân biệt được" khi: chênh lãi TB (cao − thấp) |t| ≥ 3 cả kỳ, CÙNG CHIỀU ở 2013–19 và 2020–26, ở CẢ 2 chiến lược. Chiều KHÔNG định trước (lý thuyết Bollerslev-Li-Zhao 2020 nghiêng ngược giả thuyết). Đạt → chạy tài khoản (chặn 1/3 xấu) theo ĐẠT chung, placebo như hướng 2. Không đạt → dừng.

## Hướng 4 — Chỉ Bản 4: bán khi VN-Index gãy xu hướng
- Lúc đang giữ (từ đóng cửa phiên mua đến trước phiên bán cũ), lần đầu VN-Index đóng cửa < MA50 của chính nó (cùng đường với điều kiện mua của Bản 4) → bán ở giá mở cửa phiên sau.
- Bản chính: áp cho lệnh dao động mạnh. Độ nhạy (d): MA20, MA100 → ≥ 1/2 hơn mốc. Tham khảo: áp cho mọi lệnh.
- Bước 1 (danh sách lệnh): lãi TB cả nhóm cũ vs mới, t ghép cặp, từng giai đoạn; tách thua lớn / thắng lớn / khác. Bước 2: tài khoản (tiền thu về chờ lệnh mới như khung).
- Placebo (c): bán sớm ngẫu nhiên đúng số lệnh đó (trong nhóm), vào phiên ngẫu nhiên trong lúc giữ.
- Ghi chú: ý rút từ số mô tả hôm nay (75% thua lớn trùng thị trường giảm vs 9% thắng lớn) → dễ là quy luật giả nhất trong 4 hướng.
