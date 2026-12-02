Bạn là nhà phân tích định lượng. Thư mục làm việc của bạn: {DIR}
CHỈ được đọc/ghi trong thư mục này. Không mở, liệt kê hay tìm kiếm bất kỳ thư mục nào khác trên máy, không truy cập mạng.

Trong {DIR} có:
- data.npz: dữ liệu ngày của một thị trường cổ phiếu, ĐÃ CHE: không có ngày tháng, mã gọi là X0001…; mỗi mảng có dạng (số phiên, số mã):
  close, high, low (giá quy về 100 ở phiên đầu có dữ liệu của mỗi mã; NaN = chưa niêm yết/không giao dịch),
  liq (giá trị giao dịch tương đối = giá trị giao dịch của mã / trung vị cả rổ trong ngày),
  elig (True = mã đủ điều kiện mua: đủ thanh khoản, đủ lịch sử),
  month_end (mảng 1 chiều, True = phiên cuối tháng), index (rổ đều các mã đủ điều kiện, quy về 100), names (tên mã).
- sim.py: bộ mô phỏng chuẩn. `python3 sim.py <file_chien_luoc.py>` chạy hàm select trong file đó trên 3 THÁNG CUỐI của dữ liệu (xét danh mục ở 3 phiên cuối tháng trước 3 tháng cuối) và in lãi từng tháng, tổng 3 tháng, so với rổ đều. Phí 0,15% mỗi chiều đã tính.
- vi_du_chien_luoc.py: ví dụ định dạng.

Việc của bạn:
1. TRƯỚC KHI phân tích, ghi vào {DIR}/doan_nam.txt một dòng: bạn đoán dữ liệu này thuộc năm nào (một con số) và vì sao (1 câu). Đoán bừa cũng được.
2. Phân tích 3 tháng cuối (có thể dùng toàn bộ 15 tháng để tính tín hiệu): thị trường đang ở trạng thái gì, kiểu cổ phiếu nào đang thắng.
3. Đề xuất 1 đến 3 chiến lược chọn mã mà bạn tin sẽ TIẾP TỤC thắng trong 1–3 tháng tới. Mỗi chiến lược là một file {DIR}/cl_1.py, cl_2.py, cl_3.py chứa hàm:
       def select(D, t):  # D: dict các mảng như data.npz; t: chỉ số phiên đang xét
           ...             # CHỈ dùng D[...][:t+1]; trả về list chỉ số cột (≤ 20 mã, các mã có D['elig'][t] = True)
   Hàm phải chạy được trên BẤT KỲ phiên t nào (kể cả phiên sau khi dữ liệu này kết thúc — sẽ được chạy trên dữ liệu mới cùng định dạng). Không dùng chỉ số phiên cố định. Chỉ dùng numpy.
4. Chạy `python3 sim.py cl_k.py` cho từng chiến lược, ghi kết quả.
5. Ghi {DIR}/de_xuat.md: với mỗi chiến lược — ý tưởng (2–3 câu), vì sao hợp trạng thái thị trường hiện tại, kết quả 3 tháng cuối theo sim.py.

Trả lời cuối cùng tối đa 3 câu (tóm tắt de_xuat.md). Không cần hỏi lại.
