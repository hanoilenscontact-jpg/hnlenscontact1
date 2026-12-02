# LUẬT CHỐT TRƯỚC — 02/12/2026 — G1: "Chiến lược thắng 3 tháng qua → dùng tiếp" do 2 agent mù chọn

Viết và commit TRƯỚC khi chạy. Ý tưởng và quy trình của anh (chat 02/12 12:10–12:31); anh duyệt chạy 12:31.

## Ý tưởng cần kiểm
Chiến lược nào thắng trong 3 tháng gần nhất thì áp dụng tiếp; tháng đầu thua thì dừng (phương án (a), anh chọn 12:15). Câu hỏi: áp quy trình này lên từng quý trong quá khứ (2010–2022) thì tổng cộng có lãi hơn gửi tiết kiệm và ETF VN30 không.

## Quy trình mỗi quý (ngày xét = phiên cuối tháng 3, 6, 9, 12)
1. **Agent 1** (agent mới, không biết gì về dự án): nhận thư mục dữ liệu ĐÃ CHE của 15 tháng gần nhất (≈ 315 phiên) — không có ngày tháng năm, mã gọi là X0001…, giá mỗi mã quy về 100 ở phiên đầu, thanh khoản chỉ cho dạng tương đối (chia trung vị cả rổ trong ngày), chỉ số rổ đều quy về 100. Agent 1 phân tích, **tự đề xuất 1–3 chiến lược**, viết mỗi chiến lược thành hàm Python `select(D, t)` trả về ≤ 20 mã (chỉ dùng dữ liệu đến phiên t), tự chạy trên 3 tháng cuối bằng `sim.py` có sẵn và báo kết quả. Trước khi phân tích, agent 1 phải **đoán năm** của dữ liệu (kiểm tra che có kín không).
2. **Agent 2** (agent mới khác): nhận cùng dữ liệu che + code của agent 1. Tự chạy lại từng chiến lược trên 3 tháng cuối bằng `sim.py`, kiểm xem có đúng thắng không (so với rổ đều và với "20 mã tăng mạnh nhất 3 tháng"), soát code có nhìn trước dữ liệu không. **Agent 2 quyết định** áp dụng chiến lược nào (một), hoặc "gửi tiết kiệm" nếu không chiến lược nào đạt.
3. **Áp dụng** (em chạy, agent không thấy dữ liệu tương lai): chạy code đã chọn cho tháng tiếp theo trên dữ liệu tương lai cùng cách che. Tháng 1 có lãi → giữ chiến lược, xét lại danh mục cuối tháng 1 và 2 bằng cùng hàm; tháng 1 lỗ → gửi tiết kiệm đến hết quý. Code lỗi khi chạy → gửi tiết kiệm (không cho sửa).
4. Đến ngày xét quý sau, làm lại từ đầu với agent mới.

Prompt nguyên văn: `PROMPT_AGENT1.md`, `PROMPT_AGENT2.md`. Bộ chạy: `code/sim.py` (agent dùng), `code/build_blind.py`, `code/apply.py`.

## Mô phỏng (đơn giản, chốt trước, giống nhau cho chiến lược và mọi đối chứng)
- Rổ: mã đủ điều kiện theo engine đợt 1–2 (GTGD TB20 ≥ 1 tỷ, ≥ 250 phiên, bỏ ETF/chứng chỉ quỹ); giá ≤ 31/12/2022.
- Xét danh mục tại giá đóng cửa phiên cuối tháng, chia đều các mã được chọn; lãi theo giá đóng cửa ngày; mã ngừng giao dịch tính lãi 0.
- Phí 0,15% mỗi chiều trên phần giá trị mua/bán (0,3% cả vòng). Gửi tiết kiệm 7%/năm, tính theo ngày.
- Không chặn trần/sàn (đơn giản hoá, ghi rõ; áp như nhau cho mọi đối chứng).

## Năm thử
Ngày xét đầu tiên: 31/03/2010 (cần 15 tháng dữ liệu + mã đủ 250 phiên). Quý cuối: xét 30/09/2022, áp quý 4/2022. ≈ 51 quý.
**Chạy thử trước 8 quý đầu** (xét 03/2010 → 12/2011, áp 04/2010 → 03/2012) để kiểm: agent viết code chạy được, che có kín không. 8 quý này là một phần của kết quả cuối, không chạy lại.
**Điều kiện dừng sau thử:** nếu agent 1 đoán đúng năm (sai số ≤ 1 năm) ở ≥ 5/8 quý → che hỏng, dừng, báo anh. Nếu ≥ 3/8 quý code lỗi → sửa khung (không sửa chiến lược), báo anh trước khi chạy tiếp.

## Đối chứng (cùng mô phỏng, cùng quý)
1. Luật máy: 20 mã tăng mạnh nhất 3 tháng qua, cùng quy tắc "tháng 1 lỗ thì dừng".
2. Rổ đều mọi mã đủ điều kiện, cầm cả quý.
3. Ngẫu nhiên 20 mã mỗi tháng (30 lần).
4. ETF VN30 (`lib/vong1.moc_etf`), gửi tiết kiệm 7%/năm.

## Tiêu chí: luật vòng 1 (nguyên văn prompt_1_nghien_cuu.txt, anh chốt 02/12/2026 11:28)
Đo trên dữ liệu đến 2022, toàn bộ năm thử đã chốt trước, sau phí 0,3% cả vòng, trên TỔNG VỐN (tiền nhàn rỗi lãi 0%), dùng LÃI KÉP bình quân năm. Đạt khi đủ cả 5 điều:
1. Hơn gửi tiết kiệm: lãi kép > 7%/năm.
2. Hơn ETF VN30 cùng kỳ: lãi kép (trên các năm có mốc) > E1VFVN30; trước khi có ETF dùng chỉ số trừ phí quản lý ước tính, ghi nhãn "ước tính".
3. Thắng ETF ở hơn 1/2 số năm có mốc VÀ thắng mốc chọn ngẫu nhiên ở hơn 1/2 số năm thử.
4. Phạt số lần thử: z so với ngẫu nhiên ≥ ngưỡng Bonferroni 5% theo tổng số lần thử cộng dồn trong SO_DEM.csv.
5. Họ nào chọn mã theo thanh khoản thì điều 3–4 phải đạt với CẢ mốc ngẫu nhiên toàn rổ LẪN mốc ngẫu nhiên cùng thanh khoản.
Ghi chú áp dụng: tiền gửi tiết kiệm trong quy trình (khi dừng) được tính lãi 7%/năm vì đó là một lựa chọn của chiến lược, không phải tiền nhàn rỗi. Điều 5 không áp dụng (agent không bị buộc chọn theo thanh khoản).

## Số lần thử
+1 (quy trình 2 agent). Luật máy là đối chứng, không tính.

## Giới hạn biết trước
- Che không kín tuyệt đối: hình dạng đồ thị có thể lộ giai đoạn → đo bằng phép đoán năm.
- Agent có công cụ đọc file; em yêu cầu chỉ đọc thư mục được giao, nhưng không khoá cứng được. Dữ liệu tương lai để ở thư mục riêng ngoài thư mục giao.
- Mô phỏng đơn giản hơn engine (không chặn trần/sàn) → lãi có thể hơi lạc quan cho mọi phương án như nhau.
- Thiếu mã hủy niêm yết trước 2020 (như mọi họ khác).
