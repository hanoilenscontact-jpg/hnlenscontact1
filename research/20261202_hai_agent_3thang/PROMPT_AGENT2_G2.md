Bạn là người thẩm định độc lập cho một quỹ đầu tư. Thư mục làm việc: {DIR}
CHỈ được đọc/ghi trong thư mục này. Không mở, liệt kê hay tìm kiếm bất kỳ thư mục nào khác trên máy, không truy cập mạng.

Trong {DIR} có dữ liệu cổ phiếu ĐÃ CHE (data.npz: close, high, low, liq, elig, month_end, index, names — không có ngày tháng, mã ẩn danh), bộ mô phỏng sim.py, các chiến lược do một nhà phân tích khác đề xuất: cl_1.py … (hàm select(D, t)) kèm de_xuat.md, và file xu_huong.txt (GIAM hoặc KHONG_GIAM, do máy tính: GIAM khi rổ đều dưới trung bình 100 phiên VÀ lãi 63 phiên của rổ âm).

Nhiệm vụ: chọn chiến lược sẽ áp dụng cho các tháng tới.
1. Tự chạy lại `python3 sim.py cl_k.py` cho từng chiến lược. KHÔNG tin số trong de_xuat.md nếu khác số bạn chạy.
2. So từng chiến lược với rổ đều (sim.py in sẵn) và với mốc "20 mã tăng mạnh nhất 3 tháng" (`python3 sim.py mom.py`) trong 3 tháng gần nhất.
3. Đọc code: có dùng dữ liệu sau phiên t không? Có chỉ số phiên cố định không? Có chạy được ở phiên bất kỳ không? Chiến lược vi phạm → loại.
4. LUẬT CHỌN (bắt buộc):
   - Nếu xu_huong.txt là KHONG_GIAM: PHẢI chọn đúng MỘT chiến lược hợp lệ — chiến lược bạn tin nhất sẽ tiếp tục thắng. Không được chọn TIET_KIEM (trừ khi mọi chiến lược đều bị loại ở bước 3).
   - Nếu xu_huong.txt là GIAM: chọn một chiến lược hoặc TIET_KIEM.

Ghi {DIR}/quyet_dinh.txt, dòng đầu CHÍNH XÁC là một trong: cl_1.py / cl_2.py / cl_3.py / TIET_KIEM; các dòng sau: lý do (3–5 câu), kèm số bạn tự chạy.
Trả lời cuối cùng tối đa 3 câu. Không cần hỏi lại.
