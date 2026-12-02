# Luật dừng chạy giấy — chiến lược chuẩn S0 "Gần đỉnh 52 tuần" (anh duyệt 02/12/2026 10:47)

Chốt TRƯỚC khi chạy giấy (bắt đầu 04/12/2026). Không sửa giữa chừng; muốn đổi phải ghi ngày + lý do vào cuối file này.
S0 = High52 (giá đóng cửa / đỉnh 52 tuần) + đứng ngoài khi VN-Index dưới MA40 tuần + mỗi tuần xả 2 mã yếu nhất, tối đa 20 mã (xem `research/handoff/HANDOFF_30112026_phien_3.md`).

## Nguyên tắc
Thị trường thay đổi nên có năm thua là bình thường. Nhưng "thị trường thay đổi" giải thích được mọi khoản lỗ, nên phải có luật dừng đo được, chốt trước.
Thước đo chính là **chiến lược còn chọn mã giỏi hơn ngẫu nhiên không**, không phải lãi/lỗ của một năm.

## Thước đo (Hermes tính, báo cùng báo cáo tuần)
1. **IC 12 tháng**: tương quan thứ hạng (Spearman) giữa điểm High52 cuối mỗi tháng và lãi 20 phiên sau đó, rổ GTGD TB20 ≥ 1 tỷ; trung bình 12 tháng gần nhất. Tính lại mỗi cuối tháng.
2. **So với ngẫu nhiên cùng vòng quay**: mỗi lần S0 đổi mã, bốc ngẫu nhiên cùng số mã từ rổ đủ điều kiện (cùng thanh khoản, cùng ngày, cùng MA40), 200 lần; ghi S0 đứng ở phân vị bao nhiêu (lũy kế từ 04/12/2026).
3. **Sụt vốn lớn nhất** của tài khoản giấy, tính theo giá trị tài khoản mỗi ngày (gồm lỗ tạm thời của mã đang giữ).
4. Ghi kèm (để tham khảo, KHÔNG dùng để dừng): lãi lũy kế tài khoản giấy vs VN-Index vs ETF E1VFVN30 cùng kỳ; % vốn đang dùng; lãi trên vốn thực dùng.

## Luật
| Tình huống | Hành động |
|---|---|
| IC 12 tháng > 0 và S0 ở phân vị > 50% so với ngẫu nhiên | **Giữ**, kể cả khi đang lỗ hoặc thua VN-Index |
| IC 12 tháng ≤ 0 ở **2 lần đo cuối tháng liên tiếp** | **Dừng**: coi như tín hiệu đã hết. Báo anh, không tự đổi tham số để cứu |
| Sụt vốn tài khoản giấy vượt **−35%** | **Dừng ngay**, báo anh, xem lại trước khi chạy tiếp |
| Lệch giữa lệnh giấy và backtest (trượt giá, lệnh không khớp do trần, phí thật) trong 4–8 tuần đầu | Ghi lại; nếu chi phí thực tế > 0,5% mỗi chiều thì báo anh |

Không có luật "dừng vì thua VN-Index" — thua VN-Index khi tiền dồn vào vài mã lớn là điều đã biết trước (2023–2026), không chứng minh chiến lược hỏng.

## Lịch sử thay đổi
- 02/12/2026: lập file (phiên đội nghiên cứu, Claude).
