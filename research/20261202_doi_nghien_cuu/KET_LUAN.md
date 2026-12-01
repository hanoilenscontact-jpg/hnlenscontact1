# KẾT LUẬN phiên 02/12/2026 — Khởi động prompt nghiên cứu

Prompt dùng: `prompt_1_nghien_cuu.txt` (gửi anh trong chat 02/12/2026).

## 1. Đã làm
- Kiểm tra hạ tầng: máy anh đang tắt (không kết nối được); môi trường cloud của em bị chặn truy cập VCI, Vietstock, CafeF, VNDIRECT. Em làm trên dữ liệu đã có trong repo `hnlenscontact1`.
- Kiểm tra dữ liệu (mục 2).
- Dựng khóa đề thi cuối và sổ đếm tự động:
  - `research/lib/khoa_va_so.py`: `doc_gia()` chỉ trả dữ liệu đến 31/12/2022, gọi quá mốc là báo lỗi; `ghi_so()` tự ghi mỗi lần chạy vào `research/SO_DEM.csv` (chỉ thêm, không sửa).
  - `research/lib/mo_de_thi.py`: script duy nhất được mở dữ liệu sau 2022; bắt buộc có lời đồng ý của anh; ghi `research/NHAT_KY_DE_THI.csv`; từ chối mở lần hai cho cùng một luật. Đã thử: chặn đúng cả 3 trường hợp.
  - Sổ đếm bắt đầu bằng 156 biến thể cộng dồn từ các phiên 28–30/11/2026 (theo handoff 30/11).
- Chưa chạy họ ý tưởng nào: lý do ở mục 3.

## 2. Dữ liệu — tình trạng thật
| Hạng mục | Có | Vấn đề |
|---|---|---|
| Giá cổ phiếu dài hạn | 1.426 mã, từ ~2007 đến 26/11/2026 (`stocks_long`) | Giá có dấu hiệu đã điều chỉnh (gap-chart) nhưng không có nhãn từng dòng |
| Mã hủy niêm yết | 226 mã | Ngày cuối giao dịch của các mã này đều từ 2022 trở đi (hoặc trống). **Gần như không có mã nào bị hủy trước 2022** → giai đoạn nghiên cứu 2007–2022 chủ yếu chỉ có mã "sống sót", kết quả có thể đẹp hơn thật |
| VN-Index | 2012–2026 | Không có trước 2012 |
| ETF VN30 (E1VFVN30) | 07/01/2016 → nay | Trước 2016 phải dùng mốc thay thế (ghi nhãn "ước tính") |
| Chỉ số VN30 | Không có | |
| Sự kiện cổ tức/phát hành | 9.998 sự kiện | Chỉ ~50 sự kiện gần nhất mỗi mã, không đầy đủ |
| BCTC + ngày công bố | **Không có** | Chặn họ "phản ứng sau công bố lợi nhuận" và "chất lượng" |
| Dòng tiền khối ngoại | **Không có** | Chặn họ "dòng tiền khối ngoại" |

Số mã có dữ liệu theo năm: 2010: 533, 2013: 634, 2016: 852, 2019: 1.232, 2022: 1.338.

## 3. Hai vấn đề lớn, cần anh quyết
**a) Đề thi cuối 2023–nay đã bị nhìn trước.** Các phiên 28–30/11 đã chạy ~156 biến thể trên toàn bộ dữ liệu 2007–2026, kể cả 2023–2026. Với những họ đã nghiên cứu (gần đỉnh 52 tuần, lọc MA40 VN-Index, độ rộng/Stochastic thị trường, trần/sàn, T+2, ETF cơ cấu), 2023–nay không còn là đề thi sạch. Với họ ý tưởng mới hoàn toàn, nó vẫn dùng được, nhưng người thiết kế đã biết 2026 xấu, nên không sạch tuyệt đối.
→ Đề thi thật sự sạch duy nhất còn lại: **dữ liệu tương lai** (từ hôm nay trở đi), hoặc **thị trường khác** (Thái Lan, Indonesia, Philippines) nếu lấy được dữ liệu.

**b) Họ ưu tiên số 1 "khi nào được chơi" đã làm phần lớn.** MA40 VN-Index đã nằm trong chiến lược S0; lọc độ rộng thị trường và Stochastic thị trường đã thử và bị loại (handoff 30/11). Chạy lại sẽ chỉ tăng sổ đếm mà không thêm hiểu biết.
→ Họ có giá trị nhất còn lại cần **dữ liệu BCTC có ngày công bố** (mở ~99 tín hiệu trong danh mục Chen & Zimmermann theo handoff), và dữ liệu này em không tự lấy được từ cloud.

## 4. Số lần thử
Tổng từ đầu dự án: 156 (không đổi phiên này, vì chưa chạy luật nào).

## 5. Bước tiếp theo đề xuất
1. Nhờ máy anh hoặc Hermes lấy BCTC quý có ngày công bố (2010–nay) + dòng tiền khối ngoại, và danh sách mã hủy niêm yết trước 2022 kèm giá.
2. Trong lúc chờ: họ "biến động thấp" và "thanh khoản (Amihud)" chạy được bằng dữ liệu giá hiện có; em xác minh nguồn và chốt luật trước.
3. Từ 04/12/2026: dữ liệu mới mỗi ngày là đề thi sạch duy nhất — bắt đầu ghi lại để dùng.
