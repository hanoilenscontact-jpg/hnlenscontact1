# KẾT LUẬN (bản 2, 29/11/2026) — 8 họ chiến lược từ SSRN thử trên chứng khoán VN
Bản 1 tính phí gấp đôi (0,3% mỗi chiều). Bản này đã sửa theo anh: **phí mua + bán + thuế = 0,3% cho cả vòng (0,15% mỗi chiều)**, và báo thêm **lãi trên vốn thực dùng**. Bản 1 lưu ở `out/ket_qua_wf_phi_gap_doi.txt`.
Luật chốt trước: `LUAT_CHOT_TRUOC.md` (mục "Sửa sau" ghi cả 5 lần sửa). Code: `code/`. Số gốc: `out/ket_qua_wf.txt`, `out/wf_theo_nam.csv`, `out/calendar.txt`.
Mọi số dưới đây: walk-forward (luyện 3 năm → thi 1 năm, cuốn chiếu), năm thi **2012–2026** (2026 đến 26/11), phí **0,3% cả vòng**, 20 mã chia đều, khớp giá mở cửa phiên sau, không mua được khi giá ở trần, không bán được khi giá ở sàn, đã loại chứng chỉ quỹ ETF, tiền rảnh lãi 0.

## 1. Kết luận một câu
**Không họ nào trong 8 họ (22 biến thể) đạt đủ 3 tiêu chí chốt trước.** Gần nhất là "rủi ro thấp": đạt 2/3 tiêu chí, lãi ngang VN-Index nhưng sụt vốn nhỏ hơn nhiều. Chiến lược mạnh nhất vẫn là "Gần đỉnh 52 tuần" anh đang có.

## 2. Cách tính "hiệu quả" (theo góp ý của anh)
- **Lãi trên tổng vốn**: vốn 100, lãi 10 → 10%. **Lãi trên vốn thực dùng**: vốn 100, đem đầu tư 30, lãi 10 → 33%. Cách tính (sửa 29/11): lãi/năm trên tổng vốn ÷ tỷ lệ vốn đang dùng trung bình cùng khoảng năm — đúng ví dụ của anh. Bản trước chia theo từng ngày nên không tính được những tháng cầm tiền mặt. Bảng dưới báo cả hai, kèm tỷ lệ vốn đang dùng trung bình.
- Các họ chọn xếp hạng (A, B, C, D, F, G, H) luôn cầm đủ 20 mã nên dùng 99–100% vốn → hai con số gần như trùng nhau. Riêng "rủi ro thấp": 10,9% trên tổng vốn = 10,9% trên vốn thực dùng, vì nó không để tiền rảnh.
- Họ E (mua sau phiên trần/sàn) chỉ dùng ~26% vốn. Tính trên vốn thực dùng thì còn tệ hơn: **−45%/năm** (= −11,7% ÷ 26%; sửa 29/11 — bản trước ghi −34% do cách tính theo từng ngày), vì phí đánh vào phần vốn nhỏ mà quay vòng liên tục.

## 3. Bảng tổng hợp (2012–2026, walk-forward)
"Hơn ngẫu nhiên" = số năm (trên 15) hơn trung vị của 100 lần chọn 20 mã ngẫu nhiên cùng luật và cùng phí.

| Họ (bài gốc) | Vốn dùng TB | Lãi/năm trên tổng vốn | Lãi/năm trên vốn thực dùng | Lãi/năm nếu phí 0,5% cả vòng | Sụt vốn max | Hơn ngẫu nhiên | Đạt? |
|---|---|---|---|---|---|---|---|
| A. Đảo chiều ngắn hạn (Jegadeesh 1990) | 100% | −14,4% | −14,4% | −14,0% | −94,6% | 2/15 | Không |
| B. Rủi ro thấp (Ang 2006, Bali 2008) | 100% | **10,9%** | **10,9%** | 10,2% | −29,4% | 10/15 | Đạt P1, P2; trượt P3 (10,2% < VN-Index 10,9%) |
| C. Đà tăng 12 tháng (Jegadeesh-Titman 1993) | 100% | −1,7% | −1,7% | −2,4% | −76,0% | 6/15 | Không |
| D. Đà tăng "riêng" (Blitz 2011) | 100% | 2,4% | 2,4% | 2,1% | −70,7% | 9/15 | Không |
| E. Mua sau phiên trần / sàn (Kim-Rhee 1997) | 26% | −11,7% | −45,0% | −19,3% | −89,3% | 8/15 | Không |
| F. Khối lượng bất thường (Gervais 2001) | 94% | −5,0% | −5,1% | −6,9% | −73,7% | 6/15 | Không |
| G. Lãi qua đêm (Lou-Polk-Skouras 2019) | 100% | −6,7% | −6,7% | −8,3% | −85,3% | 5/15 | Không |
| H. Mùa vụ cùng tháng (Heston-Sadka 2008) | 99% | 4,8% | 4,9% | 2,8% | −76,4% | 9/15 | Không |
| Đối chứng: VN-Index (chưa cộng cổ tức) | | 10,9% | | | −45,3% | | |
| Đối chứng: 20 mã ngẫu nhiên (trung vị / tốt nhất 5%) | | 3,6% / 7,6% | | | | | |
| Tham chiếu: Gần đỉnh 52 tuần bản đơn giản, cùng engine | | 20,7% | | | −36,7% | | (đã dùng) |

Tiêu chí chốt trước: P1 = hơn 95% số lần chọn ngẫu nhiên; P2 = hơn trung vị ngẫu nhiên ≥ 10/15 năm; P3 = ở phí 0,5% cả vòng vẫn hơn VN-Index.

**Họ I (lịch, đo trên điểm VN-Index 2012–2026, phí 0,3% cả vòng):** cầm quanh cuối/đầu tháng 2,0%/năm (dương 8/15 năm) → không. **5 phiên trước Tết: +0,49%/phiên so với +0,04% ngày thường, năm dương 13/15, nhưng chỉ ~2,1%/năm vì chỉ cầm 75 phiên** — có thật nhưng nhỏ.

## 4. Nhìn kỹ họ B "rủi ro thấp"
- Cùng lãi/năm với VN-Index (10,9% cả hai, 2012–2026) nhưng **sụt vốn max −29,4% so với −45,3%**; tỷ lệ lãi/dao động 0,84 so với 0,66. Ở phí 0,5% cả vòng thì thua VN-Index 0,7 điểm % → trượt P3 sát nút. VN-Index ở đây chưa cộng cổ tức, nên so sánh hơi có lợi cho B.
- Không tính phí: B 12,5%/năm (LV250), ngẫu nhiên trung vị 7,0%, tốt nhất 5% ngẫu nhiên 11,1% (2012–2026). Tức B hơn ngẫu nhiên thật, nhưng phần hơn không lớn.
- Chia 5 nhóm theo độ dao động 250 phiên: nhóm dao động mạnh nhất lãi 20 phiên sau chỉ +0,14%, các nhóm còn lại ~+0,9–1,2% (đo hằng tháng 2012–2026, chưa trừ phí). Cái có giá trị thật là **né nhóm mã dao động mạnh**, trùng phát hiện "đi lên êm" phiên trước.
- Năm 2022: B −8,0% (VN-Index −32,8%). Nhưng B kém ở các năm thị trường bùng nổ (2021 chỉ 33,1% vs ngẫu nhiên 86,7%).

| Năm | B. Rủi ro thấp | Ngẫu nhiên trung vị | 52 tuần (tham chiếu) | VN-Index |
|---|---|---|---|---|
| 2012 | 29,1 | 18,6 | 21,7 | 18,2 |
| 2013 | 24,7 | 27,9 | 52,0 | 22,0 |
| 2014 | 12,9 | 21,4 | 34,1 | 8,1 |
| 2015 | 12,5 | −6,0 | 38,8 | 6,1 |
| 2016 | 0,5 | −13,8 | 16,6 | 14,8 |
| 2017 | 29,1 | 19,0 | 51,3 | 48,0 |
| 2018 | 4,0 | −16,5 | 5,7 | −9,3 |
| 2019 | 4,7 | −3,3 | 22,1 | 7,7 |
| 2020 | 13,7 | 34,7 | 15,5 | 14,9 |
| 2021 | 33,1 | 86,7 | 67,2 | 35,7 |
| 2022 | −8,0 | −55,0 | −27,3 | −32,8 |
| 2023 | 2,5 | 24,3 | −5,1 | 12,2 |
| 2024 | 15,2 | 5,3 | 41,5 | 12,1 |
| 2025 | 7,9 | 6,6 | 36,2 | 40,9 |
| 2026 | −9,0 | −24,8 | −18,6 | −8,7 |

## 5. Những điều mới học được về thị trường VN (ĐÃ ĐO)
1. **Ở VN không có "đảo chiều ngắn hạn", mà ngược lại: mã vừa giảm mạnh thường giảm tiếp.** Nhóm 20% mã giảm mạnh nhất 20 phiên: 20 phiên sau lãi TB −0,17%, các nhóm khác ~+1% (đo hằng tháng 2012–2026, chưa trừ phí). Mỹ và nhiều thị trường mới nổi thì ngược lại. Đây là lý do "Gần đỉnh 52 tuần" thắng: nó né đúng nhóm yếu.
2. **Đà tăng 12 tháng kiểu cổ điển không chạy ở VN (−1,7%/năm), nhưng "gần đỉnh 52 tuần" chạy rất tốt** — đúng như George & Hwang 2004. Chia 5 nhóm theo điểm: gần đỉnh nhất +2,14%/20 phiên, xa đỉnh nhất −0,14%, tăng đều qua từng nhóm. Cùng engine, 2012–2026 phí 0,3% cả vòng: 20,7%/năm, cao hơn xa mức tốt nhất 5% ngẫu nhiên (7,6%).
3. **Mua sau phiên trần: lãi gộp +2,3%/năm (H1, chưa phí) nhưng phí ăn hết còn −11,0%/năm trên tổng vốn**, vì phải mua bán gần như mỗi ngày (31.000 lệnh). Mua bắt đáy sau phiên sàn: lỗ cả trước phí.
4. **Vì sao mọi hệ thống thua năm 2023–2026: do độ rộng thị trường, không hẳn do tín hiệu hỏng.** Chọn ngẫu nhiên 20 mã, chưa phí: 2012–2022 lãi 7,5%/năm (VN-Index 10,1%), 2023–2026 chỉ 5,1%/năm (VN-Index 13,2%). Cổ phiếu "trung bình" tụt sau VN-Index ~8 điểm %/năm từ 2023, vì chỉ số bị vài mã lớn kéo. "Gần đỉnh 52 tuần" 2023–2026: 13,3%/năm chưa phí, 10,8% sau phí (VN-Index 13,2%).

## 6. Thăm dò (KHÔNG phải ứng viên)
Ghép 50/50 "rủi ro thấp" + "52 tuần" (2012–2026, phí 0,3% cả vòng): 15,9%/năm, sụt max −31,6%, tỷ lệ lãi/dao động 1,03 — so với 52 tuần đơn lẻ 20,7%, −36,7%, 1,06. Giảm sụt vốn 5 điểm % nhưng mất ~5 điểm % lãi/năm. Bộ lọc MA40 anh đang dùng giảm sụt vốn rẻ hơn (handoff chiều: −30,1% mà vẫn 17,0%/năm, giai đoạn 2016–2026, engine khác nên không so trực tiếp được). → Không đáng thêm.

## 7. Độ tin cậy và giới hạn
- Engine mới (numpy) khớp engine cũ er3 khi chạy cùng danh sách mã mục tiêu (52 tuần, xét cuối tuần, phí 0,15%/chiều), đo lại ở lần chạy này: 2016–2026 lãi 16,3% vs 16,5%/năm, tương quan lãi ngày 0,9993 (`out/chk_engine.txt`). Con số "15,9% vs 16,1%" ở bản 1 em ghi từ kết quả không còn xem lại được; bản này thay bằng số đo lại.
- Số lần thử: trước ~49 + phiên này 22 + 1 thăm dò = ~72 biến thể. Kết quả "tốt nhất" phải trừ kỳ vọng.
- Thiên lệch sống sót (thiếu mã hủy niêm yết trước 2022) vẫn còn → số trước 2022 có thể đẹp hơn thật. Biên độ trần/sàn trước 2013/2016 là giả định (HOSE 5%, HNX 7%, UPCoM 10%); sàn lấy theo sàn hiện tại của mã.
- Chọn ngẫu nhiên mỗi tháng thay gần hết 20 mã nên tốn phí hơn chiến lược (~3,4 điểm %/năm ở phí 0,3% cả vòng). Vì vậy báo thêm bản không phí để không thổi phồng họ B.
- VN-Index dùng làm đối chứng chưa cộng cổ tức; B và các họ khác cũng chưa cộng cổ tức (giá điều chỉnh có thể đã gồm một phần).
- Lần chạy đầu họ B chọn cả ETF (E1VFVN30 có mặt 111 tháng) → đã loại ETF; bản cũ ở `out/ket_qua_wf_co_ETF.txt`.

## 8. Đề xuất (Ý KIẾN, chưa kiểm)
1. Giữ nguyên chiến lược chuẩn Gần đỉnh 52 tuần + MA40 cho paper trade 04/12. Không thêm gì từ phiên này.
2. Câu hỏi đáng đo tiếp (chốt luật trước khi chạy): chia một phần vốn cố định vào ETF VN30 có bù được giai đoạn thị trường hẹp như 2023–2026 mà không làm hỏng các năm khác không.
3. Nếu anh vẫn muốn một "lá chắn" rẻ: họ B đáng theo dõi như mốc so sánh, không phải để thay chiến lược chính.
