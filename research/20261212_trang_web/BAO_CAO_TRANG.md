# Trang "Phòng thử chiến lược cổ phiếu VN" — bản 2 (12/12/2026)

## Trang làm được gì
- Biểu đồ nến ngày và tuần cho 1.005 mã (gồm mã đã huỷ niêm yết), từ 03/01/2012 đến 26/11/2026. Giá đã điều chỉnh cổ tức.
- Vẽ đường hỗ trợ (trendline) theo đặc tả v2.1, cả nến ngày và nến tuần.
- Chạy thử một chiến lược: tả bằng lời hoặc điền điều kiện. Có khung ngày, khung tuần, hàm TUAN(), các hàm trendline TL_CO(), TL_GAY(), TL().
- Walk-forward: mỗi năm chọn bộ thông số tốt nhất theo các năm trước, rồi lấy kết quả của chính năm đó.
- Đoạn khoá 2025–2026: không dùng khi tìm, chỉ mở khi anh bấm, và việc mở được ghi lại.
- Sổ thử: ghi mọi lần chạy, đếm số cấu hình đã thử.
- Luật đạt/trượt chốt trước khi chạy, so với mua ngẫu nhiên, và Deflated Sharpe (thước đo đã trừ phần có thể do may mắn khi thử nhiều chiến lược).
- Vòng để Claude tự nghĩ chiến lược.

## Đã kiểm
| Việc kiểm | Kết quả |
|---|---|
| Trendline của trang so với code Python tl_v2.py, mọi mã | Trùng 33.272 đoạn nến ngày và 10.181 đoạn nến tuần: điểm neo, ngày xác nhận, ngày gãy, ngày hết hạn, lần chạm |
| Kiểm riêng từng đoạn trendline theo từng luật đặc tả (bộ kiểm viết riêng) | 43.453 đoạn, không đoạn nào sai |
| Xem bằng mắt 12 biểu đồ ngẫu nhiên (6 tuần, 6 ngày) | Không thấy nối sai đáy, xuyên giá hay gãy sai chỗ |
| Bản 4 so với Python, cùng cách tính cũ | Tín hiệu 1.926/1.928 trùng; lệnh 1.144/1.149 trùng. 5 lệnh lệch vì phiên mở cửa giá sàn: Python vẫn bán, trang chờ phiên sau |
| Không nhìn trước: cắt dữ liệu ở 3 mốc rồi tính lại | 6,56 triệu giá trị chỉ báo trùng khớp |
| Luật từng lệnh (giá mở cửa, T+2, không mua giá trần, không bán giá sàn, đúng lý do bán) | 4 chiến lược thử, khoảng 3.250 lệnh: 0 lỗi |
| Walk-forward: tự chọn lại và ghép lại bằng cách tính riêng | Trùng từng năm |
| Deflated Sharpe so với thư viện scipy | Trùng đến 6 chữ số thập phân |
| Xem trên khổ điện thoại 390 điểm ảnh, nền sáng và tối | Không tràn ngang, không lỗi |
| Soát độc lập bằng một tác tử Claude riêng (Opus 5.5, không thấy quá trình làm) | Lượt 1 tìm ra 2 lỗi nặng, 8 lỗi quan trọng, 10 lỗi nhỏ; đã sửa hết. Lượt 2 soát lại: các bản sửa đều đúng, có 1 lỗi mới (một lần mở đoạn khoá bị đếm thành hai) và 4 điểm nhỏ; đã sửa hết |

## Lỗi tác tử soát tìm ra và đã sửa
| Lỗi | Đã sửa thế nào |
|---|---|
| Chuyển lời thành điều kiện có thể đặt phí về 0% mà không báo | Phí chỉ lấy từ lời khi anh nói rõ mức phí, còn lại giữ phí đang điền; ô kết quả ghi rõ phí đã dùng |
| VN-Index chạy tới 10/12 trong khi giá cổ phiếu chỉ tới 26/11, làm đoạn khoá thiệt cho chiến lược | Lịch cắt ở 26/11/2026 |
| Vòng Claude tự nghĩ có thể đổi phí, đổi luật T+2 | Claude chỉ được đặt các ô điều kiện; phí và ngày bắt đầu luôn lấy theo anh điền |
| Mã hết dữ liệu (huỷ niêm yết) bị kẹt trong danh mục mãi | Đóng ở giá cuối cùng; lệnh ghi lý do "Mã hết dữ liệu" và được đếm riêng |
| Đổi luật đạt/trượt rồi chạy lại thì ghi đè lần trước trong sổ | Mỗi lần chạy là một dòng mới; đổi luật sau khi đã xem kết quả thì sổ ghi "đã đổi luật" |
| So mua ngẫu nhiên có thể trộn hai chiến lược nếu bấm chạy giữa chừng | Khoá nút chạy khi đang so; bộ tính giữ đúng lần chạy ban đầu |
| "Giữ tối đa" 1–2 phiên bán trước T+2 | Bắt buộc từ 3 phiên |
| Đặt ngưỡng tăng lúc mở cửa thì tắt luôn chặn giá trần | Luôn chặn giá trần, thêm ngưỡng nếu có |
| So với VN-Index có lợi sẵn cho chiến lược (giá cổ phiếu đã cộng cổ tức, VN-Index thì không) | Mặc định đòi hơn VN-Index 2 điểm/năm. Theo dữ liệu cổ tức trong kho, cổ tức tiền mặt bình quân khoảng 2,4%/năm giai đoạn 2013–2024 |
| Mẫu Bản 4 chưa tính thuế bán 0,1% | Mẫu mặc định: mua 0,15%, bán 0,25% (gồm thuế). Thêm mẫu "như code Python cũ" để đối chiếu |
| Lượt 2: một lần mở đoạn khoá bị đếm hai lần khi chạy lại cùng cấu hình; so ngẫu nhiên còn một đường bị lẫn lần chạy; phí có thể về mặc định khi ô khác đang lỗi; mức hơn VN-Index có thể đặt âm | Đếm lần mở theo cấu hình; gắn kết quả so với đúng lần chạy; chỉ đọc ô phí và ngày; mức hơn VN-Index không được âm |
| 10 lỗi nhỏ: quy mô lệnh, cách bỏ 2021 khi bắt đầu giữa năm 2021, số không nguyên, chèn mã HTML, gộp sổ giữa các máy, nút Dừng, cách chọn theo lãi/sụt, báo lỗi tải, chấm lại Deflated Sharpe khi số lần thử tăng | Đã sửa cả 10 |

## Số liệu
Bản 4 với phí thật (mua 0,15%, bán 0,25%), giai đoạn 2013–2024, chưa mở đoạn khoá:
- Lãi kép 10,2%/năm bỏ 2021; VN-Index cùng kỳ 7,7%/năm.
- Hơn 50/50 lần mua ngẫu nhiên.

## Giới hạn còn lại
- Đường hỗ trợ nến tuần các năm 2013–2017 lệch so với khi tính trên toàn bộ lịch sử ở 199 trên 9.594 đoạn, vì dữ liệu trang bắt đầu từ 2012. Từ 2018 trở đi khớp hoàn toàn.
- Chưa có đường kháng cự / đường giảm, chưa có kiểu xoay vòng tuần của S0+A, chưa có dữ liệu cơ bản, khối ngoại, tin tức.
- Khớp lệnh hơi dễ: đủ khối lượng ở giá mở cửa, không tính trượt giá, không giới hạn quy mô lệnh theo thanh khoản.
- Mã hết dữ liệu được đóng ở giá cuối cùng. Giả định này lạc quan với mã bị huỷ niêm yết bắt buộc, vì sau đó giá trên UPCOM thường thấp hơn nhiều; trang ghi rõ số lệnh như vậy.
- File lịch sử sàn có khoảng 30 mã bị chồng ngày giữa các sàn (ví dụ FLC, HAI), làm nhãn sàn và biên độ giá của các mã đó có thể sai. Cần sửa ở nguồn dữ liệu.
- Ý tưởng do Claude tự nghĩ không hoàn toàn độc lập với đoạn khoá, vì Claude có thể đã biết diễn biến thị trường 2025–2026 từ dữ liệu huấn luyện.
