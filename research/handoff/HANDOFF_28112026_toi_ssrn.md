# HANDOFF — phiên 28/11/2026 (tối) — thử chiến lược từ SSRN
Đọc trước: `handoff/HANDOFF_28112026_phien_2.md` (bản chiều). File này chỉ ghi phần mới.

## Đã làm
- Quét bài SSRN/tạp chí, chốt luật trước 22 biến thể / 9 họ (`20261128_ssrn/LUAT_CHOT_TRUOC.md`), chạy walk-forward 2012–2026, chi phí 0,3%/0,5% CẢ VÒNG (0,15%/0,25% mỗi chiều; bản đầu tính gấp đôi, anh đã sửa 29/11), đối chứng 100 lần ngẫu nhiên + VN-Index + bản 52 tuần cùng engine.
- Kết quả bản 2 (29/11): KHÔNG họ nào đạt đủ 3 tiêu chí (xem `20261128_ssrn/KET_LUAN.md`). Gần nhất là "rủi ro thấp": 10,9%/năm (2012–2026, phí 0,3% cả vòng) = ngang VN-Index 10,9%, sụt max −29,4% so với −45,3%; trượt P3 vì ở phí 0,5% cả vòng còn 10,2%. Vốn dùng 100% nên lãi trên vốn thực dùng = lãi trên tổng vốn. "Gần đỉnh 52 tuần" cùng engine: 20,7%/năm, sụt −36,7%.
- Anh sửa 29/11: (1) phí 0,3% là cả vòng mua+bán+thuế; (2) hiệu quả phải báo thêm trên vốn thực dùng (vốn 100, dùng 30, lãi 10 → 33%). Cả hai đã đưa vào luật (mục "Sửa sau" 4–5) và bảng số.
- Phát hiện mới: VN không có đảo chiều ngắn hạn (mã giảm mạnh giảm tiếp); đà tăng 12 tháng hỏng nhưng gần đỉnh 52 tuần chạy; mua sau phiên trần bị phí ăn hết (lãi gộp +2,3%/năm → −11,0% sau phí); 2023–2026 mã trung bình tụt sau VN-Index ~8 điểm %/năm (vấn đề độ rộng thị trường); 5 phiên trước Tết tăng đều (11/15 năm) nhưng nhỏ.
- Engine mới `20261128_ssrn/code/engine.py` (numpy) khớp er3 (tương quan lãi ngày 0,9993; 2016–2026 16,3% vs 16,5%), nhanh ~15 lần (0,35 giây/lần chạy). Cache bảng giá: `code/panel.py` → /home/claude/cache/panel_ssrn.npz (dựng ~15 giây).
- Đã loại ETF/chứng chỉ quỹ (E1VF*, FUE*, FUC*) khỏi rổ trong engine mới. Engine cũ (backtest 52 tuần chuẩn) VẪN gồm ETF — việc dở số 4 của handoff chiều vẫn mở.

## Chưa làm / hỏi anh
1. Có muốn đo "chia một phần vốn cố định vào ETF VN30" để bù giai đoạn thị trường hẹp không (chốt luật trước).
2. Chưa đẩy được lên GitHub: add_repo quyền ghi bị từ chối; repo clone đọc được. Commit đã nằm ở bản clone /home/claude/repo (mất khi hết phiên) — file đã gửi anh qua chat.
3. Số biến thể cộng dồn: ~72.
