# KẾT LUẬN 02/12/2026 — C1 PEAD (lợi nhuận bất ngờ): TRƯỢT vòng 1 vì quá ít mẫu, nhưng là tín hiệu tốt nhất từ trước tới nay

Luật chốt trước: `LUAT_CHOT_TRUOC.md` (commit 00f86f1, trước khi chạy; áp ngoại lệ "không tham số" anh duyệt 02/12). Dữ liệu ≤ 31/12/2022. Đề thi 2023–nay chưa mở. Số lần thử: +1 → tổng 171.

## Vì sao chỉ có 2021–2022
Công thức gốc (Foster, Olsen & Shevlin 1984; Bernard & Thomas 1989) cần EPS quý liên tục 12 quý. Dữ liệu trước 2018 (CafeF) không có số cổ phiếu theo quý → theo luật đã chốt, sự kiện chỉ bắt đầu khi dữ liệu VCI (từ 2018) đủ 12 quý → từ 2021. Chỉ có 6 quý công bố trong 2 năm thử.

## Kết quả (phí 0,3% cả vòng; mua mở cửa phiên sau công bố, giữ 60 phiên; tối đa 20 mã)
| | Kết quả |
|---|---|
| Sự kiện tính được SUE | 7.069 (2021: 2.824; 2022: 4.245) |
| Nhóm 10% tin tốt nhất → lệnh vào được | 673 → 102 (lọc thanh khoản ≥ 1 tỷ/phiên, không mua trần, tối đa 20 mã) |
| Lãi vượt VN-Index mỗi lệnh, sau phí | **+8,42%** (so với chọn ngẫu nhiên trong mã công bố cùng tuần: +2,64%) |
| Theo quý công bố (6 quý) | TB +4,57%/quý, t = 0,77, quý dương 4/6 |
| Nhóm 10% tin xấu nhất (mô tả) | −7,81%/sự kiện (256), theo quý t = −1,26 |

| Năm | PEAD trên tổng vốn | trên vốn thực dùng | vốn dùng TB | TB ngẫu nhiên (100 lần) | VN-Index |
|---|---|---|---|---|---|
| 2021 | 57,6% | 134,9% | 43% | 48,2% | 35,7% |
| 2022 | −38,0% | −48,2% | 79% | −48,1% | −32,8% |
Cả 2021–2022: PEAD −1,2%/năm, ngẫu nhiên −12,5%/năm, **z = 2,00**.

## Đối chiếu tiêu chí chốt trước
- (a) lãi vượt > 0 VÀ t ≥ 2 theo quý: **trượt** (t = 0,77 — chỉ 6 quý, quá ít để đạt).
- (b) hơn ngẫu nhiên ở đa số năm: đạt (2/2).
- (c) z ≥ 2: đạt (vừa đúng ngưỡng 2,00).
→ **TRƯỢT vòng 1** theo luật. Không vào danh sách chung kết.

## Đọc kết quả (không phải kết luận)
- Hướng tín hiệu đúng như bài gốc ở cả hai phía: tin tốt hơn ngẫu nhiên rõ, tin xấu kém rõ. Đây là họ đầu tiên trong dự án cho thấy cả hai phía cùng đúng chiều.
- Nhưng 2 năm, 6 quý là quá ít; 2022 vẫn lỗ nặng (thị trường −33%) — PEAD không cứu được năm thị trường sập, chỉ thua ít hơn ngẫu nhiên.
- Lệnh vào được chỉ 102/673 sự kiện: phần lớn mã tin tốt là mã nhỏ thiếu thanh khoản hoặc danh mục đã đủ 20 mã.

## Cách có thêm mẫu (cần anh quyết)
1. **Biến thể dùng lợi nhuận sau thuế thay EPS** (không cần số cổ phiếu) → dùng được lịch sử CafeF từ 2007 → sự kiện từ 2018 → 5 năm thử. Lệch khỏi bài gốc một điểm (EPS → lợi nhuận); tính là biến thể mới, +1 lần thử. Nhược: công ty phát hành thêm cổ phiếu sẽ trông như "tăng trưởng bất ngờ".
2. **Mở đề thi 2023–nay** cho đúng luật hiện tại — nhưng mới 2 năm thử mà đã mở đề thi thì phí đề thi. Em không khuyên.
3. **Chạy giấy từ nay**: dữ liệu ngày công bố có sẵn hằng quý — Hermes ghi lại được.

Chi tiết từng lệnh: `out/lenh.csv`; bảng: `out/bang.md`.
