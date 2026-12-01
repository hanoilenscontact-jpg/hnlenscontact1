# LUẬT CHỐT TRƯỚC — 02/12/2026 — A1: Đón đầu mã được thêm vào rổ VN30

Viết và commit TRƯỚC khi chạy. Danh mục: `research/DANH_MUC_CHIEN_LUOC.md` mục A1. Dữ liệu sự kiện: `data/vn30_thay_doi_ro.csv` (dựng từ báo chí/công bố HOSE, nguồn từng dòng). Giá: chỉ đến 31/12/2022 qua `lib/khoa_va_so.doc_gia`.

## Nguồn và cơ chế
- Harris & Gurel (1986, Journal of Finance) và Shleifer (1986, Journal of Finance): giá tăng khi mã được thêm vào chỉ số S&P 500, do quỹ chỉ số buộc phải mua. (* chưa mở bài gốc — xác minh trước khi kết luận cuối.)
- Cơ chế ở VN: các quỹ ETF theo VN30 (VFMVN30 niêm yết 10/2014; sau thêm SSIAM, MAFM, KIM) phải mua mã mới vào rổ trước ngày hiệu lực. Ai mua trước khi quỹ mua thì bán lại cho quỹ.
- Phép thử cơ chế (placebo): trước khi có ETF VN30 (các kỳ 2012H2 → 2014H1) không có người mua bắt buộc → lợi thế phải gần 0. Có lợi thế ở cả giai đoạn không có ETF thì nghi ngờ nguyên nhân khác.

## Luật (một luật duy nhất, không lưới tham số)
- Sự kiện: mọi mã ĐƯỢC THÊM vào VN30 có ngày công bố (cột `do_tin_cay_ngay_cong_bo` = xac_minh hoặc uoc_tinh). Bỏ các kỳ THIEU/THIEU_NGAY khỏi phép thử chính.
- Mua: giá mở cửa phiên đầu tiên SAU ngày công bố.
- Bán: giá đóng cửa phiên cuối cùng TRƯỚC ngày hiệu lực (ngày các ETF hoàn tất mua). Thiếu ngày hiệu lực → thứ Hai tuần thứ 4 của tháng (quy tắc HOSE), ghi nhãn "ước tính".
- Phí 0,3% cả vòng. Lãi vượt = lãi mã − lãi VN-Index cùng khoảng.
- Chia giai đoạn chốt trước: **placebo** = 2012H2–2014H1 (chưa có ETF VN30); **chính** = 2014H2–2022H2.

## Mô tả kèm (không phải luật, không chọn gì từ đây)
- Mã BỊ LOẠI: lãi vượt cùng khoảng (không bán khống được, chỉ để biết có nên né).
- Sau ngày hiệu lực: lãi vượt 10 phiên tiếp theo của mã được thêm (xem giá có bị trả lại không).

## Tiêu chí đạt (vòng 1, đến 2022)
1. Giai đoạn chính: lãi vượt trung bình mỗi lệnh SAU phí > 0, t ≥ 2.
2. Dương ở ≥ 2/3 số kỳ điều chỉnh có sự kiện trong giai đoạn chính.
3. Giai đoạn placebo không có lợi thế rõ (để xác nhận cơ chế; nếu placebo cũng dương rõ → ghi "chưa chứng minh cơ chế").
Báo từng kỳ, từng năm, số lệnh; hiệu quả trên tổng vốn (giả định 10 triệu/lệnh, vốn 200 triệu) và trên vốn thực dùng.

## Số lần thử
1 luật → +1 vào sổ.
