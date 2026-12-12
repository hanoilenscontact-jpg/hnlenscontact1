# RÀ SOÁT TOÀN BỘ CÁCH TÍNH (12/12/2026)
Anh yêu cầu (12:14): kiểm tất cả kết quả các phiên trước xem còn chỗ nào sai giống trendline không.
Cách rà: đọc lại code dùng chung của S0+A (20261206_S0_vs_ETF_MA40: s0_missed, s0_upgrade, s0_20w_rs, nen_yen; research/lib) và Bản 4 (f17.py, goc_b4.py), và các công cụ phân tích 10–12/12. Với mỗi khái niệm: code làm gì → so với định nghĩa chuẩn / ý định → kiểm bằng số hoặc hình → kết luận.
Code kiểm: kiem_gia.py, kiem_thanh_khoan.py, dung_lai_gia_that.py, s0a_thanh_khoan_that.py, b4_thanh_khoan_that.py, kiem_khac.py, b4_phi.py. Số: out/.

## A. Lỗi đã xác nhận — làm thay đổi kết quả
### 1. Trendline chỉ nối 2 đáy (anh phát hiện 12/12)
- Đường hỗ trợ (dùng để bán) và đường kháng cự (dùng để mua) đều nối 2 điểm gần nhất, không cần lần chạm thứ 3 xác nhận; theo lý thuyết, điểm thứ 3 mới xác nhận đường có hiệu lực.
- Ảnh hưởng: mọi kết quả S0/S0+A. Phép thử đường 3 điểm (chỉ thay đường hỗ trợ): 20261212_trendline_3_diem.
### 2. Thanh khoản tính sai: giá ĐÃ ĐIỀU CHỈNH × khối lượng THẬT
- Dữ liệu giá (stocks_long) đã điều chỉnh cổ tức/chia tách (giá quá khứ bị hạ xuống), còn khối lượng là số thật. factor_lab.load tính giá trị giao dịch = giá điều chỉnh × KL → giá trị quá khứ bị tính THẤP.
- Kiểm bằng giá thật lấy từ dữ liệu khối ngoại (giá trị/khối lượng khớp), 504 mã, 30/08–28/09/2018: giá thật / giá trong dữ liệu trung vị **1,82 lần** (25% mã > 2,4 lần; HPG 4,2; SSI 4,1; MWG 4,6; VIC 2,25; FLC 1,0).
- Tổng giá trị giao dịch tính ra năm 2018: ~2.500 tỷ/phiên, trong khi số chính thức ~6.600–6.760 tỷ/phiên (cổ phiếu + chứng chỉ quỹ, các sàn). Năm 2013: 485 tỷ/phiên tính ra.
- Hệ quả: bộ lọc thanh khoản (S0+A ≥ 1 tỷ/phiên, Bản 4 ≥ 3 tỷ/phiên) loại oan nhiều mã lớn có trả cổ tức cổ phiếu, nghiêng về mã ít điều chỉnh. Số mã đủ điều kiện S0+A năm 2013: 80 (tính sai) so với 118 (tính đúng); Bản 4: 27 so với 51.
- Cách sửa: dựng lại hệ số "giá thật / giá điều chỉnh" theo từng ngày từ dữ liệu sự kiện (cổ tức tiền, cổ tức cổ phiếu, cổ phiếu thưởng, quyền mua giá 10.000đ). Đối chiếu với giá thật 2018 (độc lập): sai lệch trung vị 0,0%, 90% mã lệch trong ±10%, tương quan 0,98.
- Kết quả khi sửa (cùng mọi luật khác):
| | Bỏ 2021 | 2013–19 | 2020–26 bỏ 2021 | Sụt | Số lệnh |
|---|---|---|---|---|---|
| Bản 4 tính sai | 8,86 | 10,70 | 6,73 | −25,5 | 1.591 |
| Bản 4 tính đúng | **10,28** | 11,19 | **9,21** | **−19,6** | 1.928 |
| S0+A tính sai | 19,16 | 28,69 | 8,79 | −18,2 | — |
| S0+A tính đúng | 19,09 | 29,66 | 7,68 | −21,4 | — |
  S0+A: lãi kép gần như không đổi nhưng khoảng 30% số lượt mã trong danh mục khác đi (2.605/8.794), từng năm lệch nhiều (2013: 39,7 → 61,5; 2021: 92,1 → 136,8; 2022: −7,0 → −12,5; 2024: 23,8 → 17,8).
- Ảnh hưởng: MỌI phép thử từ trước đến nay (cả S0+A lẫn Bản 4), mọi danh sách lệnh (1.625 lệnh S0+A, 1.592 lệnh Bản 4), mọi nhóm "dao động mạnh".
### 3. Em mô tả sai luật bán của S0+A (lỗi giải thích, code không sai)
- 11–12/12 em nói S0+A bán khi "rớt khỏi top 20". Code thật: mỗi tuần bỏ 2 mã có điểm gần đỉnh 52 tuần THẤP NHẤT trong danh mục rồi lấp bằng mã điểm cao nhất (và bỏ mã không còn đủ thanh khoản). Một mã có thể đứng hạng 50 toàn thị trường mà vẫn được giữ.
- Nhãn "rot khoi top" trong 20261212_S0A_cho_tang_manh/out/lenh_*.csv nghĩa đúng là "bị thay trong lần xoay vòng tuần (2 mã yếu nhất) hoặc mất đủ điều kiện".

## B. Giả định cần anh xác nhận — không phải lỗi code nhưng làm số lệch
4. **Phí Bản 4 = 0,15%/chiều (0,3% khứ hồi), chưa có thuế bán 0,1%** (thuế TNCN 0,1% trên giá bán từng lần). Với 0,4% khứ hồi (phí 0,15% × 2 + thuế 0,1%): Bản 4 tính sai thanh khoản 8,86 → 8,15 bỏ 2021 (thấp hơn VN-Index 8,61). S0+A đã dùng 0,2%/chiều = 0,4% khứ hồi. Phí môi giới thực của anh bao nhiêu thì nên dùng đúng số đó.
5. **Tiền nhàn rỗi của S0+A hưởng 4%/năm, Bản 4 thì không.** S0+A để tiền trung bình 41,7% vốn → khoảng 1,7 điểm %/năm trong lãi của S0+A đến từ giả định này. Tài khoản chứng khoán thường không tự có lãi 4% nếu không dùng sản phẩm tích lũy.
6. **So với VN-Index chưa công bằng:** VN-Index là chỉ số GIÁ (không cộng cổ tức), còn giá cổ phiếu đã điều chỉnh tức là ĐÃ GỒM cổ tức → chiến lược được lợi thêm bằng tỷ suất cổ tức của thị trường. Em chưa đo con số này.
7. **Suất "giữ chỗ để tiền":** mã đã vào danh mục 20 suất mà cổng trendline đóng thì không mua, suất đó để tiền đến khi mã bị xoay ra. Trung bình 3,2/20 suất ở trạng thái này (cộng thêm 31,7% số tuần cổng VN-Index MA40 tắt). Nếu ý anh là "luôn lấp đủ 20 mã đang có cổng mở" thì đây là chỗ khác ý.

## C. Lỗi nhỏ — ảnh hưởng không đáng kể
8. Bản 4 bán ở giá mở cửa kể cả khi mở cửa đang nằm sàn (thực tế khó bán): 11/1.591 lệnh.
9. 5 mã có giá < 1.000đ bị hiểu nhầm đơn vị (nhân 1.000 khi tính giá trị): X77, DKC, PXC, VDB, CPH — chưa từng vào danh mục S0+A.
10. Bản 4 dùng tỷ lệ khối lượng (VR) bằng khối lượng thật: sau đợt chia cổ phiếu, khối lượng tăng vì số cổ phiếu tăng → VR dễ ≥ 1 hơn một thời gian. Chưa đo.

## D. Đã kiểm, không thấy lỗi
- Không dùng dữ liệu tương lai: S0+A dùng đóng cửa thứ Sáu, giao dịch mở cửa thứ Hai; đáy/đỉnh chỉ dùng sau khi đủ tuần xác nhận; Bản 4 tín hiệu đóng cửa ngày i, mua mở cửa i+1.
- Không mua khi mở cửa trần; S0+A không bán khi mở cửa sàn (chờ hôm sau).
- Giá điều chỉnh dùng cho lãi/lỗ, MAE, nằm sàn, dao động là đúng (ngày giao dịch không hưởng quyền không tạo cú rơi giả).
- Có mã đã hủy niêm yết (1.600 mã); không lệnh S0+A nào kết thúc vì hủy niêm yết.
- RSI kiểu Wilder, MACD 12/26, EMA, Bollinger 20/2, gần đỉnh 52 tuần = đóng cửa / cao nhất 52 tuần: đúng cách tính thông dụng.
- Cách tính lãi kép bỏ 2021, phí S0+A 0,4% khứ hồi, biên độ theo sàn và lịch sử chuyển sàn.

## E. Phép thử nào bị ảnh hưởng
- Tất cả các phép thử từ đầu đều chạy trên khung có lỗi số 2 (và S0+A có thêm lỗi số 1). So sánh "phương án vs mốc" trong cùng khung vẫn cùng một thước đo, nhưng danh sách lệnh, nhóm lệnh và mốc đều đổi khi sửa → kết luận có thể đổi, nhất là các phép thử sát nút.
- Bằng chứng: phép thử trendline 3 điểm hôm nay cho kết quả khác hẳn giữa 2 khung (vd Bản 1: +1,6 điểm/năm trên khung đúng, −2,9 trên khung cũ).
- Danh mục chiến lược (DANH_MUC_CHIEN_LUOC.md) đã ghi chú: kết quả trước 12/12 là trên khung tính sai thanh khoản.
