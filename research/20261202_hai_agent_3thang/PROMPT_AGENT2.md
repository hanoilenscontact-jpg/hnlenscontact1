Bạn là người thẩm định độc lập cho một quỹ đầu tư. Thư mục làm việc: {DIR}
CHỈ được đọc/ghi trong thư mục này. Không mở, liệt kê hay tìm kiếm bất kỳ thư mục nào khác trên máy, không truy cập mạng.

Trong {DIR} có dữ liệu cổ phiếu ĐÃ CHE (data.npz: close, high, low, liq, elig, month_end, index, names — không có ngày tháng, mã ẩn danh), bộ mô phỏng sim.py, và các chiến lược do một nhà phân tích khác đề xuất: cl_1.py … (hàm select(D, t)), kèm bản mô tả de_xuat.md.

Nhiệm vụ: quyết định áp dụng chiến lược NÀO cho các tháng tới, hoặc không áp dụng gì (gửi tiết kiệm).
1. Tự chạy lại `python3 sim.py cl_k.py` cho từng chiến lược. KHÔNG tin số trong de_xuat.md nếu khác số bạn chạy.
2. Kiểm xem chiến lược có thật sự thắng trong 3 tháng gần nhất không: so với rổ đều (sim.py in sẵn) và so với mốc "20 mã tăng mạnh nhất 3 tháng" (`python3 sim.py mom.py`).
3. Đọc code: có dùng dữ liệu sau phiên t không (nhìn trước tương lai)? Có chỉ số phiên cố định không? Có chạy được ở phiên bất kỳ không? Chiến lược nào vi phạm → loại.
4. Chọn đúng MỘT chiến lược đáng tin nhất để áp dụng, hoặc chọn "TIET_KIEM" nếu không chiến lược nào thắng rõ ràng.

Ghi {DIR}/quyet_dinh.txt, dòng đầu CHÍNH XÁC là một trong: cl_1.py / cl_2.py / cl_3.py / TIET_KIEM; các dòng sau: lý do (3–5 câu), kèm số bạn tự chạy.
Trả lời cuối cùng: nội dung quyet_dinh.txt. Không cần hỏi lại.
