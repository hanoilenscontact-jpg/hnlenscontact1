# BÁO CÁO: lệnh lỗ sâu của S0 (07/12/2026)
Code: s0_trades.py, lo_sau.py, lo_sau_tin.py, lo_sau_dac_diem.py. Dữ liệu mới (mã hủy + lịch sử sàn).
- 1.497 lệnh S0 2013–2026 (vào/ra giá mở cửa đầu tuần, phí 0,4%). Lỗ ≤ −15%: 113 lệnh (7,5%).
- Phân loại: thị trường kéo (thua VNI không quá 10 điểm) 14; nghi lỗi dữ liệu (1 phiên giảm quá biên độ) 2 (SPI 2016, VGR 2026); lỗ riêng mã 97.
- Tin xấu trong dữ liệu (nội bộ/cổ đông lớn đăng ký bán, phát hành, đình chỉ/hủy, LN quý giảm >30% hoặc lỗ): lỗ sâu 36%, lệnh giữa 40%, lệnh thắng >10% 54% → không giải thích lỗ sâu.
- Tra web các ca nặng nhất: HII 12/2025 (5 trần rồi 5 sàn), PIT 9/2026 (tăng nóng rồi quay đầu, công ty mẹ thoái vốn), KHB 9/2021 ("kéo trụ xả penny", kiểm toán từ chối ý kiến), NVT 3/2018 (vào diện kiểm soát do lỗ).
- Điểm chung đo được: mã tăng nóng trước khi mua. Nhóm 20% tăng 20 phiên cao nhất (≥ +31%): tỷ lệ lỗ sâu 17,4% vs 2,3% nhóm thấp nhất; trung vị lãi −4,4%; kém hơn các mã khác 10/14 năm (cả TB và trung vị). Nhưng TB vẫn +3,1% và 11,7% lệnh lãi >30% (có cả cú lớn).
- Giá cổ phiếu, thanh khoản: không khác. Vốn hóa nhỏ: tỷ lệ lỗ cao hơn (9–12% vs 3%), chỉ từ 2018.
- Ngưỡng 31% chọn sau khi xem dữ liệu → cần phép thử chốt trước + chặn ngẫu nhiên.
