# Kết quả 2 phép thử từ video (03/12/2026)

Dữ liệu: repo GitHub (commit d92451f), 1.416 mã gồm cả mã đã hủy niêm yết, sàn HOSE, giá trị giao dịch trung bình 20 phiên từ 3 tỷ. Giai đoạn 2013 đến 26/11/2026, **không dùng 3 năm khóa 2016, 2018, 2024**. Phí 0,3% cho mỗi lần mua rồi bán. Quy tắc được ghi vào đầu file code trước khi chạy và không chỉnh sau khi xem kết quả.

Khớp lệnh như thật: mua ở giá mở cửa phiên sau. Do T+2, sớm nhất phiên thứ 3 mới bán được. Nếu giá đã thủng điểm cắt lỗ trước khi được bán thì bán ở giá mở cửa của phiên đầu tiên được bán. Mã nằm sàn thì không bán được, thử lại phiên sau. Phiên nào chạm cả cắt lỗ lẫn chốt lời thì tính là cắt lỗ.

Giải thích các chữ viết tắt:
- **R** = giá mua trừ giá cắt lỗ, tức số tiền chịu mất trên mỗi cổ phiếu. Ví dụ mua 10.000, cắt lỗ 9.500 thì R = 500. "Chốt 2R" nghĩa là bán ở 11.000.
- **PF** = tổng tiền lời của các lệnh thắng chia cho tổng tiền lỗ của các lệnh thua. Dưới 1 là thua lỗ.
- **Sharpe** = lời trên mỗi đơn vị rủi ro, càng cao càng tốt.

## Phép thử 1: R:R thay cho giữ 15 phiên, trên lệnh V5

V5 ở đây là V5-A2 dựng lại theo công thức các phiên trước, chưa có bộ lọc "êm" của V6. Có 1.379 lệnh. Kiểm tra lại: giai đoạn 2019–10/2025, tính với phí 0,6% như cũ, cho lời 1,97% mỗi lệnh và PF 1,54. Số cũ là 1,86% và 1,52, nên bản dựng lại khớp.

"Đáy swing" là giá thấp nhất trong 5 phiên liên tiếp (2 phiên trước, 2 phiên sau), lấy đáy gần nhất nằm dưới giá mua.

**Danh mục** (10 vị thế, mỗi lệnh 10% vốn, tiền mặt không có lãi):

| Cách thoát | Lời/năm | Sharpe | Sụt lớn nhất |
|---|---|---|---|
| A. Giữ 15 phiên (hiện tại) | **13,2%** | **0,97** | **−25%** |
| B. Cắt lỗ dưới đáy swing, tối đa 15 phiên | 10,0% | 0,80 | −30% |
| C. Cắt lỗ dưới đáy swing, chốt lời 2R | 10,3% | 0,74 | −32% |
| D. Cắt lỗ dưới đáy swing, chốt lời 3R | 12,6% | 0,84 | −35% |
| E. Đúng video: chốt ở kháng cự gần nhất, chỉ vào khi R:R ≥ 2 | 7,2% | 0,76 | −29% |

**Từng lệnh**: lời chia cho mỗi phiên giữ lệnh, đơn vị % (cách này so được các cách thoát có thời gian giữ khác nhau):

| Cách | 2013–17 | 2019–22 | 2023–26 | Tỷ lệ thắng | Số phiên giữ TB |
|---|---|---|---|---|---|
| A | 0,18 | 0,19 | 0,05 | 53% | 16 |
| B | 0,17 | 0,19 | 0,02 | 49% | 14 |
| C | 0,14 | 0,12 | 0,01 | 45% | 35 |
| D | 0,13 | 0,16 | 0,02 | 40% | 44 |
| E | 0,18 | 0,18 | 0,03 | 40% | 17 |

Đọc kết quả:
- Giữ 15 phiên tốt nhất hoặc ngang bằng ở **cả 3 giai đoạn**. Không có cách R:R nào thắng ở giai đoạn nào.
- Riêng cắt lỗ (B) đã làm giảm lời: 382/1.379 lệnh bị cắt lỗ, nhiều lệnh trong số đó lẽ ra sẽ hồi lại.
- Chốt 3R (D) cho lời mỗi lệnh cao nhất (4,5%), nhưng phải giữ trung bình 44 phiên, vốn bị chôn lâu hơn, nên tính cả năm lại thua giữ 15 phiên và sụt sâu hơn (−35%). Năm 2022 sụt −28% so với −7%.
- Cách đúng như video (E) phải **bỏ 867/1.379 lệnh (63%)** vì kháng cự quá gần, R:R chưa tới 2. V5 mua cổ phiếu đang chạy lên nên thường sát đỉnh cũ. Bỏ bớt lệnh làm lời/năm còn 7,2%.

## Phép thử 2: tín hiệu mua "phá kháng cự rồi test lại" (video 1)

Quy tắc: giá đóng cửa vượt đỉnh swing gần nhất (đỉnh cao nhất trong 11 phiên) và MA20 > MA50. Trong 2–20 phiên sau đó, giá quay về cách mức này không quá 2% nhưng đóng cửa không thủng quá 3%. Sau đó có nến tăng đóng cửa ở nửa trên thì mua ở giá mở cửa phiên sau. Tổng cộng có 3.415 tín hiệu.

**Bước 1, tín hiệu có lợi thế không** (giữ 15 phiên, so với "nền" = mua mọi mã trong rổ cùng ngày):

| Giai đoạn | Lệnh | Lời/lệnh | Nền | Hơn nền | Hệ số t |
|---|---|---|---|---|---|
| 2013–17 | 573 | +0,52% | −0,01% | +0,52% | 1,8 |
| 2019–22 | 1.601 | +0,39% | +0,94% | −0,55% | −2,0 |
| 2023–26 | 1.241 | −0,46% | +0,36% | −0,77% | −0,7 |
| Tất cả | 3.415 | +0,10% | +0,57% | **−0,45%** | −0,4 |

Hệ số t cho biết kết quả là thật hay do may rủi, phải khoảng 2 trở lên mới đáng tin. Ở đây tín hiệu **thua** việc mua tràn lan ở 2 trên 3 giai đoạn. Thêm cổng VN-Index > MA50 cũng vẫn thua nền (−0,28%).

**Thoát theo đúng video** (cắt lỗ ở đáy nhịp test, chốt ở kháng cự kế tiếp, R:R ≥ 2): bỏ 1.760 lệnh vì R:R dưới 2. Còn lại 1.630 lệnh, lời 0,51% mỗi lệnh, PF 1,17, chỉ 29% số lệnh thắng. Riêng 2023–26 lỗ 0,83% mỗi lệnh. Điểm cắt lỗ thường chỉ cách giá mua 1–3%, nên dễ bị chạm trong vài phiên.

So với V5 giữ 15 phiên (lời 2,23% mỗi lệnh, PF 1,67), tín hiệu này kém xa.

## Kết luận

ĐÃ ĐO:
- Đổi giữ 15 phiên sang R:R theo cấu trúc giá **không giúp V5**, ở cả 5 cách thử và cả 3 giai đoạn. Kết quả này khớp với 3 lần thử trước (cắt lỗ cố định, cắt lỗ dời theo giá, 1,5×ATR).
- "Phá kháng cự rồi test lại" **không có lợi thế** trên cổ phiếu HOSE. Vì vậy em không mở 3 năm khóa.

Ý KIẾN (chưa kiểm chứng riêng):
- R:R đẹp trong video đến từ việc chọn ví dụ thắng để minh họa. Tỷ lệ R:R cao luôn đi kèm tỷ lệ thắng thấp (ở đây 29–40%), và cái thực sự quyết định là kỳ vọng trên mỗi lệnh.
- Với cổ phiếu VN, T+2 và biên độ sàn khiến điểm cắt lỗ hẹp kém hiệu quả hơn trên forex.

Hạn chế:
- Chỉ có HOSE. V5 dựng lại chưa có bộ lọc "êm" của V6.
- Quy tắc nhận diện đỉnh/đáy, nến xác nhận và vùng ±2% là cách em diễn giải video, vì video không cho con số cụ thể.
- Dữ liệu mã hủy niêm yết trước 2022 chưa đầy đủ.
- Đã thử khoảng 9 biến thể trong phiên này, đều được báo cáo đủ.

Code: `test1_rr.py`, `test2_retest.py`, `rep1b.py`, `rep2.py` (chạy `prep.py` trước để dựng bảng giá từ repo).

## Phép thử 3: "Trendline Pullback" (video 2), chỉ chiều mua

Quy tắc ghi trước khi chạy:
- Có xu hướng tăng: 2 đỉnh swing gần nhất đi lên và 2 đáy swing gần nhất đi lên. Đỉnh/đáy swing là điểm cao/thấp nhất trong 7 phiên.
- Trendline nối 2 đáy swing gần nhất.
- Giá phải chạy xa trendline ít nhất 5%, rồi quay về chạm trendline (cách không quá 1%).
- Khung tuần ủng hộ: giá còn trên trendline tuần của chính mã đó.
- Có nến tăng xác nhận thì mua ở giá mở cửa phiên sau.
- Thoát như video: cắt lỗ dưới đáy, chốt ở kháng cự kế tiếp, bỏ lệnh nếu R:R < 2, không có kháng cự thì dời cắt lỗ theo giá.

**Sửa sau khi kiểm tra tay** (ví dụ HAH ngày 16/12/2020). Code bản đầu có 2 lỗi:
1. Điều kiện "chạy xa 5%" được tính ngay trên chính nến chạm trendline, nên chưa phải nhịp pullback thật.
2. Cắt lỗ đặt ở đáy nến tín hiệu, thay vì dưới đáy swing gần nhất như video.

Báo cáo cả 2 bản:

| Bản | Tín hiệu | Lời/lệnh (giữ 15 phiên) | Hơn nền | Hệ số t |
|---|---|---|---|---|
| Bản đầu | 1.341 | +0,15% | −0,50% | −0,1 |
| Bản đã sửa | 982 | −0,02% | −0,54% | 0,7 |

"Nền" là mua mọi mã trong rổ cùng ngày, giữ 15 phiên. Hệ số t phải khoảng 2 trở lên mới coi là lợi thế thật.

Bản đã sửa theo từng giai đoạn, tính phần hơn nền: 2013–17 là +0,82%, 2019–22 là −1,01%, 2023–26 là −0,30%. Thêm cổng VN-Index > MA50 cũng không cứu được: −0,68%.

**Thoát theo đúng video** (bản đã sửa): bỏ 699 lệnh vì R:R dưới 2. Còn 283 lệnh, lời +0,07% mỗi lệnh, PF 1,01, thắng 35%. Gần như hòa vốn.

**Kết luận đã đo:** Trendline Pullback không có lợi thế trên cổ phiếu HOSE. Kết quả giống kết luận cũ về công thức "pullback trong xu hướng tăng" (lỗ 0,31% mỗi lệnh). Vì vậy em không mở 3 năm khóa.

Code: `test3_tlpb.py` (bản đầu), `test3b_tlpb.py` (bản đã sửa), `rep3.py`, `rep3b.py`.

## Phép thử 4: chỉ tiêu nào trong 20 phiên trước lệnh tách được lệnh thắng và lệnh thua?

**Cách làm (ghi trước khi chạy).** Lệnh thắng là lệnh giữ 15 phiên có lời sau phí. Em xét 12 chỉ tiêu, tất cả chỉ dùng dữ liệu đến hết ngày tín hiệu:
- mức tăng giá 20 phiên và 60 phiên;
- độ biến động 20 phiên;
- khối lượng ngày tín hiệu, và khối lượng 5 phiên so với trung bình 20 phiên;
- thanh khoản;
- giá so với đỉnh 52 tuần;
- RSI;
- giá so với MA50;
- số phiên tăng trong 20 phiên;
- khoảng cách từ giá đến điểm cắt lỗ;
- mức tăng 20 phiên của VN-Index.

Mỗi chỉ tiêu được chia 5 nhóm bằng nhau. Chỉ tiêu "đạt" khi chênh lệch tỷ lệ thắng giữa nhóm cao nhất và nhóm thấp nhất cùng chiều ở cả 3 giai đoạn, và lớn hơn mức mà việc xáo trộn ngẫu nhiên nhãn thắng/thua (500 lần) có thể tạo ra.

**Phá kháng cự rồi test lại** (3.359 lệnh, thắng 47%). Có 2 chỉ tiêu đạt, và hai chỉ tiêu này gần như là một:
- Độ biến động 20 phiên thấp → thắng nhiều hơn.
- Khoảng cách cắt lỗ hẹp → thắng nhiều hơn.

Nhưng đây phần lớn là hiện tượng chung của thị trường: mã ít biến động thì cả rổ cũng tốt hơn. So với chính nhóm 20% mã ít biến động nhất của cả rổ cùng ngày:

| Giai đoạn | Lệnh | Thắng | Lời/lệnh | Nhóm ít biến động của cả rổ | Hơn |
|---|---|---|---|---|---|
| 2013–17 | 78 | 58% | +0,84% | +0,26% | +0,58% |
| 2019–22 | 278 | 56% | +1,72% | +1,31% | +0,41% |
| 2023–26 | 165 | 50% | +1,08% | +0,50% | +0,58% |
| Tất cả | 521 | 55% | +1,38% | +0,89% | +0,49% |

Hệ số t của phần hơn là **1,4**, chưa tới 2. Phần này lại được tìm ra sau khi em đã thử 12 chỉ tiêu, nên nhiều khả năng là may. Mức tin: **yếu**. Kể cả đúng là thật thì lời 1,38% mỗi lệnh vẫn thấp hơn V5 (2,23%).

**Trendline Pullback** (956 lệnh): không chỉ tiêu nào đạt. Mức chênh do xáo trộn ngẫu nhiên đã tới 12,7 điểm %, vì số lệnh ít. Nhóm ít biến động nhất chỉ có 54 lệnh, quá ít để kết luận.

**Đường giá và khối lượng 20 phiên trước lệnh.** Em so trung vị (giá trị ở giữa) của nhóm thắng và nhóm thua. Hai nhóm gần như trùng nhau. Ví dụ với "phá kháng cự rồi test lại": 20 phiên trước ngày tín hiệu, giá ở mức 0,911 (thắng) so với 0,909 (thua), lấy giá ngày tín hiệu làm 1. Khối lượng ở mức 0,81 so với 0,84 trung bình. Với trendline cũng tương tự. **Không thấy khác biệt.**

**Thanh khoản.** Mọi lệnh đều là mã HOSE có giá trị giao dịch trung bình 20 phiên từ 3 tỷ trở lên, tính tại thời điểm có tín hiệu. Trung vị khoảng 20 tỷ, 10% thấp nhất khoảng 4,5 tỷ. Thanh khoản không tách được lệnh thắng và thua, vì chiều thay đổi theo giai đoạn: 2013–17 mã thanh khoản cao thắng nhiều hơn, còn 2019–22 thì ngược lại.

**Kết luận đã đo.** Giống kết quả phân tích lưới ghép khung chỉ số ngày 16/11: với dữ liệu giá và khối lượng, gần như không đoán trước được lệnh nào thắng, lệnh nào thua.

Code: `test4_features.py`, `test4b.py`.

## Phép thử 5: chờ thêm 1–2 nến xác nhận rồi mới vào lệnh

Nến xác nhận thêm là nến tăng (đóng cửa cao hơn mở cửa) và đóng cửa cao hơn phiên trước. Có 3 cách vào lệnh:
- **W0:** vào như cũ.
- **W1:** phiên tiếp theo phải là nến xác nhận thì mới mua.
- **W2:** 2 phiên tiếp theo đều phải là nến xác nhận thì mới mua.

Không đạt điều kiện thì bỏ lệnh. Giữ 15 phiên, rồi so với "nền" là mua mọi mã trong rổ cùng ngày.

| Bộ lệnh | Cách | Lệnh | Lời/lệnh | Hơn nền | Hệ số t | Nếu vẫn mua ngày cũ (không làm được) |
|---|---|---|---|---|---|---|
| Phá kháng cự rồi test lại | W0 | 3.400 | +0,12% | −0,45% | −0,4 | |
| | W1 | 1.158 | +1,19% | +0,07% | 0,2 | +3,33% |
| | W2 | 414 | +1,81% | +0,53% | 0,7 | +6,04% |
| Trendline Pullback | W0 | 974 | +0,03% | −0,54% | 0,7 | |
| | W1 | 343 | +0,98% | +0,41% | 1,2 | +3,58% |
| | W2 | 124 | +0,06% | −0,69% | −0,1 | +5,22% |

Đọc kết quả:
- Lời mỗi lệnh tăng khi chờ thêm nến. Nhưng phần lớn là vì các lệnh còn lại rơi vào lúc cả thị trường đang lên: nền cũng cao hơn. Phần **hơn nền** chỉ còn từ −0,7% đến +0,5%, hệ số t đều dưới 1,3. Không có lợi thế thật.
- Cột cuối cho biết cùng những lệnh đó nhưng mua ở ngày cũ thì lời bao nhiêu. Cách này **không làm được trong thực tế**, vì ngày đó chưa biết 1–2 nến sau có tăng hay không. Khoảng chênh với cột lời mỗi lệnh (khoảng 2–4%) chính là phần tăng mà việc chờ đã bỏ lỡ.
- Chiều kết quả không ổn định giữa các giai đoạn. Ví dụ Trendline W1 thua ở 2013–17 nhưng thắng ở 2023–26.
- Thoát lệnh theo đúng video cũng không khá hơn. Phá kháng cự W1: lời 0,66% mỗi lệnh, PF 1,18. Trendline W1: lỗ 1,88% mỗi lệnh.

**Kết luận đã đo:** chờ thêm nến xác nhận làm số lệnh giảm mạnh (còn 1/3 đến 1/8), đổi lại mua giá cao hơn. Không tạo ra lợi thế so với mua tràn lan.

Code: `test5_wait.py`.
