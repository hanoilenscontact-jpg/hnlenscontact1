# LUẬT CHỐT TRƯỚC: "Tuổi" của lần cắt EMA lúc mua có liên quan lãi lệnh S0+A không (09/12/2026, 12:45)
Ý anh (12:39). Viết trước khi chạy.
Lưu ý: phép thử 20261209_goc_thang_thua đã so số phiên kể từ cắt (EMA20/50, EMA10/20) giữa nhóm thắng lớn và thua lớn → không khác. Lần này xét TẤT CẢ lệnh, chia nhóm theo tuổi, và thêm cặp EMA9/21.

## Dữ liệu: 1.625 lệnh S0+A (out/s0a_lenh.csv của 20261209_goc_thang_thua, từ mô phỏng gốc 23,87%/năm).
## Tuổi cắt = số phiên từ lần EMA ngắn cắt lên EMA dài gần nhất đến phiên trước ngày mua (EMA ngắn đang trên EMA dài).
Nhóm: 0 = EMA ngắn đang DƯỚI EMA dài; 1 = 0–10 phiên ("vừa cắt"); 2 = 11–30; 3 = 31–60; 4 = 61–120; 5 = >120 ("cắt lâu rồi").
Cặp: EMA20/50 và EMA9/21.
## Báo: số lệnh, lãi TB, trung vị, % lệnh có lãi; theo 2013–19 và 2020–26, bỏ 2021.
## "Có tác dụng" khi CẢ 3: (a) lãi TB nhóm 1 khác nhóm 5 (hoặc khác cả nhóm 4+5) với |t| ≥ 3 khi bỏ 2021;
(b) cùng chiều ở cả 2013–19 và 2020–26; (c) mỗi giai đoạn mỗi nhóm có ≥ 30 lệnh (nếu ít hơn thì ghi "ít lệnh, không kết luận").
