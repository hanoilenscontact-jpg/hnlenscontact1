# LUẬT CHỐT TRƯỚC – Pha thị trường × pha cổ phiếu, và các cú tăng mạnh
Viết 04/12/2026, sửa lần 1 cùng ngày (xem mục 9), **chưa chạy**. Mọi ngưỡng dưới đây chốt trước. Nếu sau này cần thử ngưỡng khác, phải báo cáo đủ mọi bản đã thử, không chỉ bản đẹp.

## 1. Phạm vi chung
- Mã: HOSE, gồm cả mã đã hủy niêm yết (`stocks_long` + `stocks_delisted`).
- Chỉ xét mã có giá trị giao dịch trung bình 20 phiên ≥ 3 tỷ.
- Thời gian: 2013–2026 (năm 2012 chỉ dùng để tính đường trung bình 200 phiên và đỉnh 52 tuần).
- **Chia 2 nửa:** 2013–2019 để tìm, 2020–2026 để kiểm.
- Mọi phân loại tính lúc đóng cửa ngày t, chỉ dùng dữ liệu đến ngày t. Giả định mua ở giá mở cửa ngày t+1.
- Đỉnh/đáy 52 tuần = cao nhất/thấp nhất của 252 phiên **tính đến hôm qua** (không gồm hôm nay).
- Đường trung bình "đi lên" = MA hôm nay cao hơn MA của 20 phiên trước.

## 2. Pha thị trường (VN-Index), xét theo thứ tự ưu tiên
| Pha | Điều kiện |
|---|---|
| **Hồi sau giảm mạnh** | Trong 120 phiên qua, VN-Index từng thấp hơn đỉnh 52 tuần ít nhất 20%, **và** hôm nay đóng cửa trên MA50 |
| **Tăng** | Đóng cửa trên MA200 **và** MA200 đi lên |
| **Giảm** | Đóng cửa dưới MA200 **và** MA200 đi xuống |
| **Đi ngang / lẫn lộn** | Các ngày còn lại (ví dụ: giá trên MA200 nhưng MA200 đang đi xuống) |

## 3. Pha cổ phiếu, xét theo thứ tự ưu tiên
"Biên độ 40 phiên" = (giá đóng cửa cao nhất − thấp nhất) / thấp nhất, tính trong 40 phiên gần nhất.

| Pha | Điều kiện |
|---|---|
| **Đi ngang gần đỉnh** | Giá ≥ 85% đỉnh 52 tuần, biên độ 40 phiên ≤ 20%, MA50 không còn đi lên |
| **Tăng** | Giá trên MA200, MA200 đi lên, giá ≥ 75% đỉnh 52 tuần |
| **Tích lũy** (đi ngang ở vùng thấp) | Biên độ 40 phiên ≤ 20%, giá ≤ 70% đỉnh 52 tuần |
| **Giảm** | Giá dưới MA200 và MA200 đi xuống |
| **Không rõ pha** | Còn lại. Vẫn báo cáo, để biết bao nhiêu mã-ngày không xếp được |

Bảng kết quả có 4 pha thị trường × 5 pha cổ phiếu = 20 ô.

## 4. Ba con số tính cho mỗi ô
**A. Hơn rổ sau 15 phiên.** Lãi từ giá mở cửa t+1 đến giá đóng cửa t+15, trừ lãi trung bình của mọi mã hợp lệ cùng ngày.
- Ví dụ: mã lãi 3%, trung bình cả rổ lãi 1% → hơn rổ +2%.
- Phí mua bán khoảng 0,3%, nên một ô phải hơn rổ khoảng +0,5% trở lên mới đáng dùng.

**B. Tỷ lệ "tăng mạnh".** Một mã-ngày được tính là "tăng mạnh" khi, từ giá mở cửa t+1 đến giá đóng cửa t+60 (khoảng 3 tháng):
- giá tăng ≥ 20%, **và**
- hơn VN-Index cùng khoảng thời gian ≥ 15 điểm %. Ví dụ VN-Index +10% thì mã phải +25% trở lên.
- Chỉ tính giá ở cuối 60 phiên. Nếu giữa chừng có lúc lên 20% rồi rơi lại thì không tính, vì không ai bán đúng đỉnh được.
- Mỗi ô so với **tỷ lệ chung** của mọi mã-ngày cùng nửa giai đoạn.
- Mã bị hủy niêm yết trước khi đủ 60 phiên (hoặc 15 phiên với A): tính theo giá giao dịch cuối cùng.

**C. Lãi tuyệt đối sau 15 phiên, sau phí 0,3%.** So với 0, tức là so với để tiền mặt. Con số này trả lời câu hỏi "ở pha thị trường này nên mua hay để tiền mặt". A chỉ cho biết loại mã nào tốt hơn loại khác: một ô có thể hơn rổ +1% nhưng vẫn lỗ 5% khi cả thị trường giảm.

**Lọc dữ liệu lỗi:** bỏ mã-ngày nếu trong cửa sổ theo dõi có phiên tăng/giảm quá 7,5% (vượt biên độ HOSE ±7%). Thường đó là lỗi điều chỉnh giá sau chia tách/cổ tức, và có thể tạo ra "cú tăng mạnh" giả. Không áp cho 5 phiên đầu tiên sau khi mã lên sàn. Báo cáo số mã-ngày bị bỏ.

## 5. Tránh tự lừa mình
- Các ngày liền nhau gần như trùng lệnh (giữ 15 hoặc 60 phiên). Vì vậy hệ số tin cậy t chỉ tính trên **các ngày cách nhau đủ xa để không chồng nhau**: 15 phiên với A và C, 60 phiên với B. Lặp lại với mọi điểm bắt đầu rồi lấy trung vị của t.
- Mỗi ô ghi thêm **số đợt thị trường riêng biệt** đã đóng góp (ví dụ: có mấy lần "hồi sau giảm mạnh"). Ô nào chỉ dựa vào 1–2 đợt thì không tin.
- 20 ô × 2 con số = 40 phép so sánh, nên chắc chắn có vài ô đẹp do may. Vì thế dùng tiêu chí ở mục 6.

## 6. Tiêu chí một ô "có lợi thế"
**Theo A (hơn rổ):**
- 2013–19: hơn rổ ≥ +0,5% và t ≥ 2.
- 2020–26: cùng chiều và hơn rổ ≥ +0,3%.
- Có ít nhất 3 đợt thị trường riêng biệt.

**Theo C (để trả lời "mua hay để tiền mặt"):** ô có C dương ở cả hai nửa thì mới coi là đáng mua ở pha đó. Ô có A tốt nhưng C âm chỉ nghĩa là "ít tệ hơn", vẫn để tiền mặt.

**Theo B (tăng mạnh):**
- Tỷ lệ tăng mạnh ≥ 1,5 lần tỷ lệ chung ở **cả hai** nửa, và t ≥ 2 ở nửa đầu (tính như mục 5).

Ô được kỳ vọng sẵn là "VN-Index tăng × mã tăng" (đây chính là Bản 4). Đáng chú ý là các ô **khác** ô này.

## 7. Bước 2 – chỉ làm nếu có ô đạt ngoài ô của Bản 4
Thử 4 dấu hiệu chốt sẵn, trong ô đạt và trên toàn bộ mã-ngày, đo bằng B (tăng mạnh) và A:

| Dấu hiệu | Điều kiện |
|---|---|
| a. Mạnh hơn thị trường | Lãi 60 phiên qua trừ lãi VN-Index nằm trong 20% mã cao nhất ngày đó |
| b. Khối lượng cạn rồi bùng | KL trung bình 20 phiên trước đó ≤ 0,7 lần KL trung bình 120 phiên, và hôm nay KL ≥ 2 lần TB 20 phiên |
| c. Nền co hẹp | Biên độ 20 phiên gần nhất ≤ một nửa biên độ 40 phiên trước đó |
| d. Lợi nhuận quý tăng mạnh | Lợi nhuận sau thuế quý vừa công bố ≥ 130% cùng kỳ năm trước (và năm trước phải dương), trong 20 phiên kể từ ngày công bố |

Ngày công bố báo cáo tài chính:
- Từ 2018: dùng cột `ngay_tao`, nếu thiếu thì dùng `ngay_cong_bo`.
- Trước 2018 không có ngày, nên giả định công bố 50 ngày sau cuối quý (riêng quý 4 là 95 ngày), để chắc chắn không dùng thông tin trước khi có.
- Vì giả định này, dấu hiệu d sẽ được báo cáo riêng cho giai đoạn 2018–26.

Dấu hiệu được coi là đạt khi tỷ lệ tăng mạnh ≥ 1,5 lần mức của ô/toàn bộ, đúng chiều ở cả hai nửa, và đúng chiều ở ít nhất 9/14 năm (riêng dấu hiệu d: 6/9 năm 2018–26).

## 8. Báo cáo sẽ có
- Bảng 20 ô cho từng nửa: số mã-ngày, hơn rổ 15 phiên, t, tỷ lệ tăng mạnh và tỷ lệ chung, số đợt thị trường.
- Với ô đạt: mỗi năm một dòng.
- Kiểm độ nhạy (chỉ báo cáo, không dùng để chọn): tính lại đỉnh 52 tuần có gồm hôm nay, để xem kết quả có đổi chiều không.
- Lưu vào `research/20261204_pha_thi_truong/`.

## 9. Sửa lần 1 (04/12/2026, trước khi chạy) và lý do
1. **Thêm C (lãi tuyệt đối so với để tiền mặt).** Bản đầu chỉ có "hơn rổ", nên không trả lời được câu hỏi chính: ở pha xấu nên mua gì hay để tiền mặt.
2. **Tính t trên các ngày không chồng nhau.** Bản đầu tính theo tháng. Nhưng lệnh giữ 60 phiên (3 tháng) thì các tháng liền nhau vẫn trùng nhau, nên t sẽ bị thổi phồng.
3. **Đổi tên "Phân phối" thành "Đi ngang gần đỉnh".** Nền đi ngang gần đỉnh có thể là phân phối (sắp giảm) hoặc là nền trước khi tăng tiếp. Gọi sẵn là "phân phối" là kết luận trước khi đo.
4. **Thêm lọc lỗi giá (phiên vượt ±7,5%) và luật cho mã hủy niêm yết.** Giá trong repo không ghi rõ dòng nào đã điều chỉnh cổ tức/chia tách. Lỗi loại này tạo ra "cú tăng 20%" giả, ảnh hưởng thẳng tới B.
5. **Sửa lỗi đếm năm:** 2013–2026 là 14 năm, không phải 12. Ngưỡng đổi thành 9/14 năm.
6. Thêm kiểm t cho B, vì bản đầu chỉ so tỷ lệ mà không xét may rủi.

Giữ nguyên, dù đã cân nhắc đổi:
- Ngưỡng "mã tăng" là 75% đỉnh 52 tuần, không phải 88% như Bản 4. Đây là bảng mô tả pha, không phải tối ưu Bản 4, nên không chỉnh cho khớp.
- Thanh khoản ≥ 3 tỷ tính theo giá trị danh nghĩa (năm 2013 có ít mã đạt hơn). Giữ để cùng quy ước với các phép thử trước.
