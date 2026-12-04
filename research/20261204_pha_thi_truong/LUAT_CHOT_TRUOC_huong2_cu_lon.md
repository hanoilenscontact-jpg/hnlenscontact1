# LUẬT CHỐT TRƯỚC – Hướng 2: nhận ra trước "cú lớn" của Bản 4 bằng thông tin ngoài biểu đồ (04/12/2026)
Viết trước khi chạy, **chưa chạy**, chờ anh duyệt.

## Mục tiêu
- Không đoán lệnh thắng/thua. Chỉ hỏi: **có dấu hiệu nào làm tăng khả năng một lệnh Bản 4 trở thành cú lớn không?**
- **Cú lớn** = lệnh Bản 4 (giữ 15 phiên, đã trừ phí) lãi ≥ +15%. Khoảng 11% số lệnh (190/1.707) đạt mức này. Đây chỉ là con số mô tả kết quả lệnh, chưa xem nó liên quan gì tới dấu hiệu.

## Ba dấu hiệu, tính tại ngày tín hiệu t, chỉ dùng dữ liệu đến hết ngày t
**F1. Sóng ngành** (2013–2026)
- Ngành = ICB cấp 3 (37 ngành, file `phan_nganh.csv`).
- Xét các mã HOSE **khác** cùng ngành có thanh khoản ≥ 3 tỷ, tính tỷ lệ mã có giá ≥ 88% đỉnh 52 tuần (cùng cách tính với Bản 4).
- Có dấu hiệu khi tỷ lệ này ≥ 2 lần tỷ lệ của toàn HOSE cùng ngày, **và** ngành có ít nhất 4 mã khác hợp lệ.
- **Hạn chế dữ liệu:**
  - Phân ngành là ảnh chụp năm 2026.
  - 126 mã HOSE thiếu ngành, trong đó có NVL, VHM, SAB, VJC, GVR. Số mã này chiếm 357/1.707 lệnh (21%). Danh sách ở file `ma_HOSE_thieu_nganh.csv`.
  - Cách xử lý: chạy trước trên các lệnh có ngành và ghi rõ hạn chế. Chạy lại khi Hermes bổ sung ngành cho các mã thiếu.

**F2. Tin tốt** (2018–2026)
- Lợi nhuận quý vừa công bố **bất ngờ tốt**, tính theo cách của C1b: SUE thuộc 10% cao nhất, điểm cắt lấy theo quý trước.
- Công bố trong 60 phiên gần nhất, tính cả ngày t.
- Đã biết trước: PEAD dùng riêng nhóm này đã thua ETF VN30 ở 2023–2026. Nhưng dùng nó để chọn trong các lệnh Bản 4 thì chưa ai đo.

**F3. Khối ngoại mua ròng** (2019–2026, vì dữ liệu chỉ có từ 30/08/2018)
- Giá trị mua ròng của khối ngoại trong 20 phiên gần nhất ≥ 2% tổng giá trị giao dịch 20 phiên của mã.
- Mã không có dữ liệu khối ngoại thì không đưa vào phép so sánh F3, và ghi số lệnh bị loại.

## Bước 1 – đo từng dấu hiệu, mỗi năm một dòng
- Số lệnh có và không có dấu hiệu.
- Tỷ lệ cú lớn của hai nhóm.
- Lãi/lệnh **trung vị** và trung bình của hai nhóm.
- Hơn rổ của hai nhóm.

**Dấu hiệu "đạt" khi đủ cả 4 điều sau:**
1. Tổng số lệnh có dấu hiệu ≥ 50.
2. Xét các năm có ít nhất 5 lệnh có dấu hiệu: tỷ lệ cú lớn khi có dấu hiệu cao hơn khi không có ở ít nhất 2/3 số năm đó.
3. Ở đa số các năm đó, trung vị lãi khi có dấu hiệu không thấp hơn khi không có. Điều này để tránh chọn kiểu "vé số", tức có thêm vài cú lớn nhưng lệnh điển hình lại tệ đi.
4. Riêng F1: đúng chiều ở cả hai nửa, 2013–2019 và 2020–2026.

Có 3 dấu hiệu nên có thể 1 dấu hiệu đạt do may. Em sẽ ghi rõ điều này.

## Bước 2 – chỉ chạy với dấu hiệu đạt bước 1
- **"Bản 4 ưu tiên":** khi chọn tối đa 3 mã/ngày, xếp mã có dấu hiệu lên trước, sau đó xếp theo điểm, rồi RSI, rồi VR như cũ.
- Không bỏ lệnh nào, không đổi tỷ trọng, nên rủi ro giữ như Bản 4.
- Cách này chỉ có tác dụng ở những ngày có hơn 3 ứng viên. Em báo số ngày như vậy mỗi năm.
- **Đạt khi:** lãi tài khoản ≥ Bản 4 ở ít nhất 60% số năm, và trung vị chênh lệch theo năm > 0.
