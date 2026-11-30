# LUẬT CHỐT TRƯỚC — thử các chiến lược từ bài nghiên cứu SSRN trên chứng khoán VN
Chốt lúc 28/11/2026 ~23h, TRƯỚC khi chạy bất kỳ số nào của các chiến lược dưới đây. Không sửa sau khi có kết quả; nếu phải sửa thì ghi thêm mục "Sửa sau" kèm lý do.

## 1. Câu hỏi
Trong các hiện tượng đã được công bố (SSRN và tạp chí), cái nào còn kiếm được tiền ở VN SAU chi phí thật, khi chọn tham số bằng walk-forward (luyện 3 năm → thi 1 năm, cuốn chiếu)? Và có cái nào bù được chỗ yếu của "Gần đỉnh 52 tuần" (kém VN-Index 2023–2026) không?

## 2. Dữ liệu và luật chung (mọi chiến lược giống nhau)
- Dữ liệu: `data/stocks_long` (1.426 mã, đã gồm 159 mã hủy/chuyển sàn), giá ngày đã điều chỉnh, đến 26/11/2026. Biên độ: HOSE 7%, HNX 10%, UPCoM 15%, không rõ → 7%.
- Rổ được mua: GTGD trung bình 20 phiên ≥ 1 tỷ đồng tại ngày ra tín hiệu, có ≥ 250 phiên lịch sử.
- 20 mã, mỗi mã 1/20 vốn (giữ tỷ trọng 1/20 mỗi ngày như engine cũ er3), thiếu mã thì phần còn lại là tiền mặt lãi 0.
- Tín hiệu chốt giá đóng cửa ngày T → khớp giá MỞ CỬA ngày T+1. Mua không khớp nếu mở cửa ≥ giá trần −0,3% (thử lại phiên sau đến kỳ xét kế tiếp); bán không khớp nếu mở cửa ≤ giá sàn +0,3% (treo, thử lại).
- Chi phí CHÍNH: 0,3% mỗi chiều (phí 0,15% + thuế bán 0,1% chia đều + trượt giá). Kiểm độ nhạy: 0,15% và 0,5%.
- Kỳ xét: giữ ~20 phiên = cuối mỗi tháng; giữ 5 phiên = cuối mỗi tuần; sự kiện trần/sàn = mỗi ngày.

## 3. Các họ chiến lược và lưới tham số (22 biến thể)
| Họ | Bài gốc | Điểm xếp hạng (cao → mua) | Lưới |
|---|---|---|---|
| A. Đảo chiều ngắn hạn | Jegadeesh 1990; Lehmann 1990; Butt, Högholm, Sadaqat (SSRN 3105846) cho thị trường mới nổi | −(lãi L phiên) | L ∈ {5, 20} × giữ ∈ {5, 20} → 4 |
| B. Rủi ro thấp / né "vé số" | Ang và cộng sự 2006; Blitz & van Vliet 2007; Bali, Cakici, Whitelaw (SSRN 1262416) | −độ lệch chuẩn 60 phiên; −độ lệch chuẩn 250 phiên; −lãi ngày cao nhất 20 phiên | 3, giữ 20 |
| C. Đà tăng giá | Jegadeesh & Titman 1993; Vo & Truong 2018 (VN) | lãi 250 phiên bỏ 20 phiên gần nhất; lãi 120 bỏ 20 | 2, giữ 20 |
| D. Đà tăng "riêng" (residual) | Blitz, Huij, Martens 2011; bài VN về idiosyncratic momentum 2010–2021 | tổng phần lãi riêng (trừ phần đi theo thị trường, beta ước 250 phiên) từ −250 (hoặc −120) đến −20 phiên, chia độ lệch chuẩn phần riêng | 2, giữ 20 |
| E. Sự kiện trần/sàn | Kim & Rhee 1997 (trì hoãn khám phá giá); Farber, Nguyen, Vuong 2006 (VN, chuỗi chạm biên độ); Farag 2015 | đóng cửa ở giá trần → mua; đóng cửa ở giá sàn → mua (bắt hồi) | {trần, sàn} × giữ ∈ {1, 5} → 4 |
| F. Khối lượng bất thường | Gervais, Kaniel, Mingelgrin 2001 | GTGD 5 phiên / GTGD 60 phiên; thêm bản yêu cầu lãi 5 phiên > 0 | 2, giữ 20 |
| G. Lãi qua đêm | Lou, Polk, Skouras 2019; Aboody và cộng sự 2018 | tổng lãi qua đêm (mở cửa / đóng cửa hôm trước) 20 phiên | giữ ∈ {5, 20} → 2 |
| H. Mùa vụ cùng tháng | Heston & Sadka 2008 | lãi TB của chính tháng lịch này trong 1–5 năm trước (cần ≥ 3 năm) | 1, giữ 20 |
| I. Lịch (chỉ số) | Lakonishok & Smidt 1988; McConnell & Xu 2008; hiệu ứng trước Tết | VN-Index: chỉ cầm phiên cuối tháng + 3 phiên đầu tháng; chỉ cầm 5 phiên trước nghỉ Tết | 2 (đo trên điểm VN-Index, trừ 0,3%/chiều) |
Không thử (lý do): quy mô vốn hóa và giá trị (thiếu số cổ phiếu, BCTC); giá danh nghĩa thấp (giá đã điều chỉnh làm sai giá danh nghĩa quá khứ); khối ngoại (không có dữ liệu).

## 4. Walk-forward và đối chứng
- Năm thi: 2012 → 2026 (2026 tính đến 26/11) = 15 năm. Mỗi năm thi chọn biến thể có (lãi TB ngày / độ lệch chuẩn ngày) cao nhất trong 3 năm luyện ngay trước, trong cùng họ. Họ 1 biến thể = cố định.
- Đối chứng: (1) VN-Index (chỉ có từ 2012, không gồm cổ tức); (2) chọn NGẪU NHIÊN 20 mã cùng rổ, cùng kỳ xét, cùng luật khớp, 100 lần; (3) "Gần đỉnh 52 tuần" bản đơn giản trong cùng engine (top 20 giá/đỉnh 52 tuần, xét cuối tháng) — chỉ để so và tính tương quan, KHÔNG phải ứng viên mới.

## 5. Tiêu chí ĐẠT (chốt trước)
Một họ ĐẠT khi cả 3:
- P1: lãi kép/năm walk-forward 2012–2026 (chi phí 0,3%) cao hơn 95% số lần chọn ngẫu nhiên cùng kỳ xét.
- P2: hơn trung vị ngẫu nhiên ở ≥ 10/15 năm thi.
- P3: với chi phí 0,5% vẫn hơn VN-Index (2012–2026).
Thêm nhãn "BÙ ĐƯỢC 52 TUẦN" nếu: tương quan lãi tháng với bản 52 tuần < 0,7 VÀ lãi 2023–2026 cao hơn bản 52 tuần cùng engine.
Họ đạt → bước 2 (đã chốt): ghép 50/50 với bản 52 tuần, và thử thêm lọc VN-Index < MA40 tuần thì đứng ngoài. Mỗi phép ghép tính là biến thể mới.

## Sửa sau (ghi lại, không giấu)
1. (sau lần chạy 1) Phát hiện họ B "rủi ro thấp" chọn cả chứng chỉ quỹ ETF (E1VFVN30 có mặt 111 tháng, FUEVN100, FUEVFVND…). ETF không phải cổ phiếu → loại mọi mã bắt đầu bằng E1VF/FUE/FUC khỏi rổ và CHẠY LẠI TẤT CẢ. Kết quả lần 1 vẫn lưu ở `out/ket_qua_wf_co_ETF.txt` để đối chiếu.
2. Thêm chạy chi phí 0% và ngẫu nhiên chi phí 0% — chỉ để biết phần thua là do chọn mã hay do phí (chọn ngẫu nhiên mỗi tháng thay gần hết 20 mã nên tốn phí nhiều hơn chiến lược). Không đổi tiêu chí P1–P3.
3. Thăm dò (KHÔNG phải ứng viên, họ B không đạt P3 nên theo luật không có bước 2): ghép 50/50 họ B với bản 52 tuần, chỉ để xem có giảm sụt vốn không. Tính 1 biến thể.

4. (29/11/2026, anh sửa — KHÔNG phụ thuộc kết quả) Chi phí mua + bán + thuế là **0,3% cho cả vòng** = 0,15% mỗi chiều; mục 2 ghi "0,3% mỗi chiều" là SAI (tính gấp đôi). Sửa: chi phí chính 0,15%/chiều; độ nhạy 0,25%/chiều (= 0,5% cả vòng) thay cho 0,5%/chiều; tiêu chí P3 so ở mức 0,25%/chiều. P1, P2 giữ nguyên, chỉ chạy lại với phí đúng. Kết quả lần sai phí để ở `out/ket_qua_wf_phi_gap_doi.txt`.
5. (29/11/2026, anh sửa) Hiệu quả phải tính cả **trên vốn thực dùng** (ví dụ vốn 100, đem đầu tư 30, lãi 10 → 33%, không phải 10%). Cách tính: mỗi ngày lãi chia vốn đang dùng ngày đó (ngày không dùng vốn tính 0), cộng dồn rồi quy ra năm. Báo CẢ HAI con số cạnh nhau (trên tổng vốn và trên vốn thực dùng); tiêu chí P1–P3 vẫn xét trên tổng vốn như đã chốt vì mọi so sánh (ngẫu nhiên, VN-Index) cũng tính trên tổng vốn — tiền rảnh coi lãi 0.

6. (29/11/2026, em tự phát hiện) Cách tính vốn thực dùng ở mục 5 (chia theo từng ngày) sai khi chiến lược có những tháng cầm toàn tiền mặt. Đổi thành: lãi/năm trên tổng vốn ÷ vốn dùng TB. Chỉ đổi con số họ E (−34% → −45%).

## 6. Đếm số lần thử
Trước phiên này ~49 biến thể. Phiên này: 22 + tối đa 4 phép ghép.
