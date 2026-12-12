# RÀ LẠI: tách lệnh thắng / thua của lệnh dao động mạnh (11/12/2026, 06:25)
Lệnh dao động mạnh = biến động ngày TB 60 phiên trước khi mua cao (S0+A ≥ 3,0%, Bản 4 ≥ 2,5%): ~20% số lệnh, S0+A 293 lệnh, Bản 4 277 lệnh (bỏ 2021). Nhóm này có lệnh thua lớn nhiều gấp ≥ 3 lần nhưng lệnh thắng lớn không ít hơn, lãi ròng vẫn dương.

## 1. Đã thử — tất cả TRƯỢT
**Đặc điểm lúc mua (giá, khối lượng, cơ bản), 09–10/12:** độ dốc EMA, tuổi cắt EMA, Bollinger (%B, độ rộng, thắt, vượt dải), RS so với VN-Index, phiên yếu nhất so với VN-Index, khoảng cách EMA10/EMA200, vị trí so với đỉnh 52 tuần, số phiên từ đỉnh, mức tăng từ đáy, khối lượng phiên giảm, cơ bản (LNST quý tăng + 4 quý lãi). Không đặc điểm nào tách được lệnh thắng/thua bền ở cả 2 giai đoạn và cả 2 chiến lược.
**Giảm vốn / chặn cả nhóm, 10/12:** 50% vốn cho lệnh dao động mạnh; chặn "dao động mạnh + vừa lập đỉnh mới". Lãi giảm, vì nhóm có lãi ròng dương.
**Luật bán sau khi mua, 11/12 (thư mục này):**
| Luật bán | Kết quả |
|---|---|
| RSI < 50 / < 40 | Bằng hoặc kém hơn |
| EMA5/20, EMA9/21 cắt xuống + RSI giảm (bán ngay / chờ 3 phiên không hồi) | S0+A kém; Bản 4 +0,1–0,3%/lệnh, t ≤ 1,9 |
| Nến đỏ mạnh (đối xứng nến Bản 4; thân dài full) | Kém rõ |
| Mã kém VN-Index 5% / 10% từ lúc mua | S0+A kém; Bản 4 nhích, t ≤ 0,9 |
| Cắt lỗ theo MAE (ngưỡng chọn 2013–19, thử 2020–26) | S0+A 2,82 → 1,29; Bản 4 −0,02 → 0,49 (t 1,0) |

## 2. Rút ra
1. Lúc mua, lệnh thắng lớn và thua lớn trông giống nhau trên mọi chỉ báo giá/khối lượng đã thử.
2. Sau khi mua chúng khác nhau rất nhanh: lệnh thua lớn đi gần như thẳng xuống (mức lên cao nhất lúc giữ, tức MFE, chỉ +1 đến +3%); lệnh thắng ít khi âm sâu (mức âm sâu nhất lúc giữ, tức MAE, trung vị −3%).
3. Mọi luật bán đều thất bại cùng một kiểu: tín hiệu xấu bắt được lệnh thua lớn nhưng cũng bắt nhiều lệnh sau đó hồi lại. Lãi phần còn lại sau tín hiệu (từ lúc tín hiệu đến ngày bán cũ) trung bình ≈ 0 đến dương, nên bán lúc đó là bán ở chỗ trũng.
4. Lỗ lớn do chính mã: VN-Index cùng kỳ chỉ −1 đến −4% trong khi mã mất 17–21%. Vì vậy thông tin để tách lệnh có lẽ nằm ngoài giá của mã.

## 3. Chưa thử, có cơ sở
**① Mua 2 lần (giảm thiệt hại lệnh thua, không lọc).** Mua nửa vốn lúc có tín hiệu; nửa còn lại chỉ mua khi lệnh đã lên +X% (chốt X trước, ví dụ +5%). Không bán sớm nên tránh được lỗi bán ở chỗ trũng. Lệnh thua lớn thường không lên quá +3% nên chỉ mất nửa vốn; lệnh thắng vẫn được đủ vốn, phần sau mua giá cao hơn.
- Nguồn: kinh nghiệm thực hành (nhồi lệnh theo đà). Em chưa thấy nghiên cứu học thuật kiểm chứng.
- Rủi ro: lệnh lên +5% rồi gãy phải chịu cả phần mua sau ở giá cao hơn. Vì cách này dùng ít vốn hơn, phải so trên khung tài khoản chứ không chỉ trên danh sách lệnh.

**② Thông tin sự kiện (không phải giá).** Dùng thông báo bán của người nội bộ/cổ đông lớn trong 30 ngày trước ngày mua để chặn hoặc giảm vốn.
- Dữ liệu: data/giao_dich_noi_bo.csv có từ 2004, mỗi năm ~2.000 thông báo bán.
- Số lệnh dính (mới đếm, chưa xem lãi): S0+A 85/293 (2013–19 54, 2020–26 31); Bản 4 54/277 (25 / 29). Đủ mẫu.
- Lý thuyết: ở Mỹ, lệnh bán của nội bộ gần như không dự báo được giá (Lakonishok & Lee 2001); ở VN chưa ai kiểm. Dữ liệu chỉ có thông báo đăng ký, không có kết quả bán thật.
- Phương án phụ: mã có phát hành thêm / quyền mua / niêm yết bổ sung trong 60 ngày trước khi mua. Ít mẫu: S0+A 42 lệnh, Bản 4 41 lệnh; 2013–19 chỉ 19 và 9.

**③ Dao động phía giảm so với phía tăng (giả thuyết RSI của anh).** Lấy độ lớn TB phiên giảm chia độ lớn TB phiên tăng trong 60 phiên trước khi mua.
- Lý thuyết nghiêng NGƯỢC chiều giả thuyết: Bollerslev, Li & Zhao (2020) thấy mã có nhiều "dao động tốt" (phía tăng) hơn "dao động xấu" thì lãi sau đó THẤP hơn.
- Ang, Chen & Xing (2006) (tin 05:27 em nêu như cơ sở cho giả thuyết) thật ra cho thấy mã rủi ro phía giảm cao có lãi CAO hơn, vì được bù rủi ro.
- Nếu thử thì luật không định chiều trước: đạt khi khác biệt cùng chiều ở 2 giai đoạn và 2 chiến lược.

**④ Chỉ cho Bản 4: bán khi VN-Index gãy xu hướng lúc đang giữ.** 75% lệnh thua lớn của Bản 4 trùng lúc thị trường giảm, còn lệnh thắng lớn chỉ 9%. Chỉ số thị trường ít nhiễu hơn giá từng mã. Với S0+A không áp dụng được: lúc S0+A thua lớn, VN-Index chỉ −0,9%. Ý này xuất phát từ số mô tả hôm nay nên dễ là quy luật giả; nếu thử phải chốt luật trước và tách giai đoạn.

## 4. Đã cân nhắc, không đề xuất
- Bán khi "N phiên chưa lên": vẫn là luật bán, cùng lỗi bán ở chỗ trũng.
- Chốt lời một phần: lệnh thua lớn hầu như không lên (MFE +1–3%) nên không đỡ được; chỉ cắt bớt lệnh thắng.
- Đặt mua thấp hơn giá tín hiệu (chờ điều chỉnh): sẽ khớp gần hết lệnh thua lớn (đều giảm sâu), nhưng khoảng một nửa lệnh thắng không giảm quá −3% nên trượt mất. Tức là chọn ngược.
- Gộp nhiều đặc điểm bằng mô hình (máy học): ~300 lệnh, từng đặc điểm đều yếu → dễ overfit nhất.
- Giới hạn số mã cùng ngành/tập đoàn: mã cùng ngành vừa cùng sập vừa cùng tăng. Khả năng cao giống giảm vốn dao động (cắt cả phần lãi). Em chưa kiểm.
- Khối ngoại (chỉ từ 08/2018), nến phút (6 ngày), danh sách cắt margin (chỉ HNX từ 2016, HOSE không có), ngày hết hạn khóa cổ phiếu (chỉ 3 dòng): không đủ quá khứ → chỉ chạy giấy được.

## 5. Overfit
Đến nay khoảng 40 phép thử trên cùng dữ liệu 2013–2026 (33 trước 11/12, cộng 6 hôm nay). Mỗi ý trên nếu chạy: chốt luật trước, một lần, tách 2013–19 / 2020–26, so placebo khi lên khung tài khoản.
