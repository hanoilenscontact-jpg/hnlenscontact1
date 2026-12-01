# KẾT LUẬN 02/12/2026 — A1: Đón đầu mã được thêm vào VN30 — TRƯỢT SÁT NÚT vòng 1, nhưng có phát hiện đáng giá

Luật chốt trước: `LUAT_CHOT_TRUOC.md` (commit 47ac56c, trước khi chạy). Dữ liệu sự kiện: `data/vn30_thay_doi_ro.csv` (18/21 kỳ 2012–2022 dựng từ báo chí và công bố HOSE, nguồn từng dòng). Giá chỉ đến 31/12/2022. Đề thi 2023–nay chưa mở.
Số lần thử: +1 → tổng 169. Bảng từng lệnh: `out/bang.md`.

## Kết quả chính (giai đoạn có ETF VN30, 2014H2–2022H2; phí 0,3% cả vòng)
Luật: mua mã được THÊM vào VN30 ở giá mở cửa phiên sau ngày HOSE công bố, bán ở giá đóng cửa phiên trước ngày hiệu lực (lúc ETF đã mua xong). Giữ 3–14 phiên.

| Chỉ tiêu | Kết quả | Tiêu chí | Đạt? |
|---|---|---|---|
| Lãi vượt VN-Index TB mỗi lệnh, sau phí | **+1,45%** (28 lệnh, t = 2,10) | > 0, t ≥ 2 | Đạt (sát) |
| Tính theo kỳ (gộp các mã cùng kỳ, vì chúng không độc lập) | +1,34%/kỳ, t = 1,66 | — | Yếu hơn |
| Số kỳ dương | 8/13 (62%) | ≥ 2/3 (67%) | **Trượt** |
| Placebo trước khi có ETF (2012H2–2014H1) | chỉ 2 lệnh dùng được | cần đủ mẫu | Không kết luận được |

→ **Trượt vòng 1** theo tiêu chí chốt trước (thiếu 1 kỳ dương). Không đưa vào danh sách chung kết.

## Hai phát hiện mô tả (KHÔNG phải luật, chưa được dùng để kết luận)
1. **Mã BỊ LOẠI khỏi VN30 giảm rõ** trong cùng khoảng: lãi vượt −2,87%/lệnh (29 lệnh, t = −3,43); tính theo kỳ −3,25%/kỳ (t = −3,61); chỉ 3/13 kỳ dương. Đây là tín hiệu mạnh nhất của phép thử này. Không bán khống được, nhưng dùng được như **luật né**: mã đang giữ bị công bố loại khỏi VN30 → bán ngay phiên sau công bố. Muốn thành luật phải chốt trước rồi thử riêng (ví dụ ghép vào chiến lược 52 tuần).
2. **Sau ngày hiệu lực, mã được thêm bị "trả giá"**: 10 phiên sau hiệu lực lãi vượt −2,45% (t = −2,47). Khớp lý thuyết áp lực mua tạm thời: khi ETF mua xong thì giá trả lại. Gợi ý: nếu đang giữ mã mới vào VN30 thì bán trước ngày hiệu lực.

## Quy mô (để anh hình dung)
Mỗi năm 2 kỳ, ~2 mã thêm/kỳ, mỗi lệnh 10 triệu → lãi vượt kỳ vọng khoảng 0,6 triệu/năm (≈ 0,3%/năm trên tổng vốn 200 triệu; ≈ 1,4% mỗi lệnh trên vốn thực dùng, giữ 1–2 tuần). Nhỏ — đúng với dự báo: lợi thế dòng tiền ETF có thật nhưng ít cơ hội.

## Hạn chế
- Thiếu 2 kỳ (2013H2, 2015H2) và ngày công bố của 3 kỳ (2014H1, 2019H1, 2021H1).
- Thiếu giá 3 mã thêm vào đã hủy niêm yết sau này (FLC 2014H2, HVG 2015H1, ROS 2017H2) → thiên lệch sống sót.
- Kỳ 2012H2 công bố 20/07, hiệu lực 23/07 → không có phiên nào để giao dịch.
- Mới chỉ VN30. Các rổ VNDiamond, VNFIN Lead, FTSE, MVIS có quỹ lớn hơn và đổi rổ thường xuyên hơn → nhiều sự kiện hơn, có thể mạnh hơn. Cần dữ liệu D2 (note Hermes).

## Bước tiếp theo đề xuất
1. Chốt trước luật né "bán mã bị loại khỏi VN30" và thử ghép vào chiến lược 52 tuần (cần xem bao nhiêu lần chiến lược 52 tuần đang giữ mã bị loại).
2. Dựng lịch sử VNDiamond (có từ 2020, quỹ FUEVFVND lớn) để có thêm sự kiện.
