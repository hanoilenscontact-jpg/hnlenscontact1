# V5 + thông tin cơ bản, sự kiện, khối ngoại. Và 52 tuần với mã hủy niêm yết (03/12/2026)

## 1. Kết luận
- **Không chỉ tiêu nào tách rõ lệnh V5 thắng và lệnh thua.** Em thử 14 chỉ tiêu, không chỉ tiêu nào qua được ngưỡng ngẫu nhiên.
- **Có 2 gợi ý yếu, đáng theo dõi tiếp:**
  - Mã có giá rẻ so với sổ sách (B/P cao, tức P/B thấp) thắng nhiều hơn.
  - Mã vừa có người nội bộ đăng ký mua thì thắng **ít** hơn.
  - Cả hai đều cùng chiều ở 3 giai đoạn. Nhưng vì đã thử 14 chỉ tiêu, nên tìm được 1–2 chỉ tiêu "đẹp" do may là chuyện bình thường.
- **52 tuần:** các lần chạy trước đã có cả mã hủy niêm yết. Repo hiện chỉ có mã hủy từ 2022 trở đi, chưa có mã nào hủy trước 2022. Chạy lại thì kết quả không đổi.

## 2. Cách đo
- **Lệnh:** 1.715 lệnh V5, giai đoạn 2013–2026. Lệnh thắng là lệnh giữ 15 phiên, lời sau khi trừ phí.
- **Chống nhìn trước tương lai:** mỗi thông tin chỉ được dùng nếu đã công bố trước hoặc trong ngày tín hiệu. Ngày công bố báo cáo tài chính lấy theo `ngay_tao`, vì ngày này sát thực tế hơn.
- **Nhóm A (nội bộ, phát hành, cổ tức):** có dữ liệu từ 2004, nên chia 3 giai đoạn 2013–18, 2019–22, 2023–26.
- **Nhóm B (báo cáo tài chính, khối ngoại):** chỉ có từ 2018, nên chỉ xét 1.290 lệnh từ 2019, chia 3 giai đoạn 2019–21, 2022–24, 2025–26.
- **Tiêu chí đạt:**
  - Chỉ tiêu có 2 mức (có/không): so tỷ lệ thắng giữa 2 mức.
  - Chỉ tiêu dạng số: chia các lệnh thành 5 nhóm bằng nhau theo giá trị, so nhóm cao nhất với nhóm thấp nhất.
  - Đạt khi mức chênh cùng chiều ở cả 3 giai đoạn **và** lớn hơn mức mà dữ liệu xáo trộn ngẫu nhiên tạo ra.

## 3. Kết quả: chênh tỷ lệ thắng (điểm %) theo 3 giai đoạn
| Chỉ tiêu | Giai đoạn 1 | Giai đoạn 2 | Giai đoạn 3 | Cùng chiều? |
|---|---|---|---|---|
| Nội bộ đăng ký MUA trong 30 ngày trước (17% số lệnh) | −2,6 | −6,0 | −13,8 | Có |
| Nội bộ đăng ký BÁN trong 30 ngày trước (23%) | −4,2 | −6,8 | +4,1 | Không |
| Có tin phát hành thêm trong 60 ngày trước (10%) | +3,1 | +1,9 | +3,2 | Có, nhưng rất nhỏ |
| Ngày chốt cổ tức tiền rơi vào lúc đang giữ (3%) | +31,6 | −2,5 | +2,2 | Không |
| Ngày chốt cổ tức cổ phiếu rơi vào lúc đang giữ (0,5%) | −0,8 | +19,7 | −14,6 | Không |
| E/P cao (P/E thấp) | +5,4 | +5,9 | +16,0 | Có |
| B/P cao (P/B thấp) | +4,5 | +6,6 | +11,8 | Có |
| Lợi nhuận quý tăng so với cùng kỳ | +4,9 | −11,6 | +13,2 | Không |
| Quý gần nhất bị lỗ (5%) | −10,9 | +6,3 | −29,2 | Không |
| Báo cáo tài chính vừa ra trong 20 ngày trước (20%) | +2,1 | +11,2 | −5,3 | Không |
| Nợ / vốn chủ cao | +6,9 | −4,1 | +10,5 | Không |
| Khối ngoại mua ròng 20 phiên | −9,4 | −6,4 | +6,0 | Không |
| Khối ngoại mua ròng ngày tín hiệu (60%) | −1,3 | −1,1 | +10,6 | Không |
| Room ngoại còn nhiều | +14,5 | −2,1 | −7,5 | Không |

**Kiểm riêng 3 chỉ tiêu cùng chiều.** "Xác suất do may" là xác suất dữ liệu xáo trộn ngẫu nhiên cũng cho kết quả cùng chiều và lớn bằng vậy.

| Chỉ tiêu | Xác suất do may | Chi tiết |
|---|---|---|
| B/P (P/B thấp) | 4,8% | Nhóm rẻ nhất và nhóm rẻ thứ hai: thắng 53–61%, lời +2,8% đến +4,7% mỗi lệnh. Nhóm đắt nhất: thắng 45%, lỗ 0,3% mỗi lệnh. |
| E/P (P/E thấp) | 3,5% | Nhóm rẻ nhất: thắng 59%, lời +2,8% mỗi lệnh. Nhóm đắt nhất: thắng 50%, lời +2,1% mỗi lệnh. |
| Nội bộ đăng ký mua | 6,6% | Có tin mua: thắng 45%, lời +0,1% mỗi lệnh. Không có tin: thắng 53%, lời +2,1% mỗi lệnh. |

Đã thử 14 chỉ tiêu, nên với ngưỡng 5% thì việc có khoảng 1 chỉ tiêu trông "đạt" chỉ do may là bình thường. Ba chỉ tiêu trên vì vậy chỉ được coi là **gợi ý yếu**.

## 4. Ý KIẾN (chưa kiểm)
- **P/B và P/E thấp:** khớp với hiệu ứng giá trị trong nghiên cứu (Fama–French). Lý thuyết này nói cổ phiếu rẻ so với sổ sách thường lời hơn về lâu dài. Có lý thuyết đứng sau nên đáng tin hơn các chỉ tiêu khác một chút, nhưng vẫn chưa đủ để thêm vào luật.
- **Nội bộ đăng ký mua mà lệnh lại kém:** ngược với điều thường nghĩ. Có thể do các đợt đăng ký mua hay đi kèm giai đoạn giá đã chạy hoặc đang được hỗ trợ giá. Đây chỉ là phỏng đoán, chưa kiểm.
- **Bước tiếp theo hợp lý:** chọn trước 1 luật duy nhất, ví dụ "ưu tiên mã P/B thấp khi có nhiều tín hiệu V5 cùng ngày", rồi kiểm bằng dữ liệu tương lai. Không chỉnh thêm trên dữ liệu cũ.

## 5. Chiến lược 52 tuần và mã hủy niêm yết
- **Dữ liệu:** `stocks_long` có 1.426 mã, gồm cả mã đã hủy. Các mã hủy có phiên cuối rơi vào: 2022 (1 mã), 2023 (4 mã), 2024 (39 mã), 2025 (18 mã). Không có mã nào hủy trước 2022.
- **Hệ quả:** các lần chạy 52 tuần trước đây (phiên 27–28/11) đã dùng chính bộ này. Chạy lại cho ra đúng con số cũ.
- **Giai đoạn 2024–2026, khi dữ liệu mã hủy đã đầy đủ:** chiến lược lời 10,2%/năm, VN-Index 13,5%/năm (lấy từ báo cáo độ tin cậy trên repo). Tức là ở giai đoạn dữ liệu sạch nhất, chiến lược chưa thắng VN-Index.
- **Muốn xóa thiên lệch ở giai đoạn 2013–2021:** cần thêm giá lịch sử của các mã hủy niêm yết trước 2022.

Code: `test11_v5_coban.py`. Kết quả đầy đủ: `t11_ket_qua.csv`.
