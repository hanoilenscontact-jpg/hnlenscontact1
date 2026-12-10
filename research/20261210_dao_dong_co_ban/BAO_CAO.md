# BÁO CÁO — Dao động mạnh × cơ bản tốt/kém (S0+A, Bản 4) (10/12/2026)
Luật: LUAT_CHOT_TRUOC.md. Code: cb.py. Số: out/out_bang.csv. Bỏ 2021.
"Dao động mạnh" = DD60 nhóm 5 (S0+A ≥ 3,0%/ngày; Bản 4 ≥ 2,5%/ngày). "Cơ bản tốt" = LNST quý mới nhất đã công bố > cùng quý năm trước VÀ tổng 4 quý > 0 (định nghĩa chốt 09/12, không đổi).
**Kết luận: KHÔNG. Trong nhóm dao động mạnh, mã cơ bản tốt không có nhiều thắng lớn hơn. Ở Bản 4 còn NGƯỢC: mã cơ bản kém có nhiều thắng lớn hơn (và cũng nhiều thua lớn hơn). Không ô nào có p ≤ 0,01.**

## Nhóm dao động mạnh (nhóm 5)
| | Giai đoạn | Số lệnh tốt / kém | Thắng lớn tốt / kém | p | Thua lớn tốt / kém | p | Lãi TB tốt / kém |
|---|---|---|---|---|---|---|---|
| S0+A | Cả kỳ | 182 / 89 | 8,8% / 6,7% | 0,64 | 9,3% / 13,5% | 0,30 | 2,47 / 3,19 |
| | 2013–19 | 113 / 35 | 8,8% / 5,7% | 0,73 | 8,0% / 20,0% | 0,06 | 2,82 / 1,50 |
| | 2020–26 | 69 / 54 | 8,7% / 7,4% | 1,00 | 11,6% / 9,3% | 0,77 | 1,91 / 4,29 |
| Bản 4 | Cả kỳ | 182 / 86 | 9,3% / 16,3% | 0,11 | 18,1% / 23,3% | 0,33 | 0,14 / 1,20 |
| | 2013–19 | 55 / 25 | 10,9% / 24,0% | 0,18 | 16,4% / 16,0% | 1,00 | 0,22 / 4,83 |
| | 2020–26 | 127 / 61 | 8,7% / 13,1% | 0,44 | 18,9% / 26,2% | 0,26 | 0,11 / −0,28 |
(S0+A thắng lớn ≥ +30%, thua lớn ≤ −15%; Bản 4 ≥ +15% / ≤ −10%. Thiếu dữ liệu cơ bản: S0+A 22 lệnh, Bản 4 9 lệnh.)

## Tham khảo: nhóm ít dao động (nhóm 1–3)
| | Thắng lớn tốt / kém | Thua lớn tốt / kém | Lãi TB tốt / kém |
|---|---|---|---|
| S0+A | 9,2% / 5,7% (p 0,12) | 2,8% / 2,0% | 4,62 / 3,47 |
| Bản 4 | 9,8% / 10,8% | 6,7% / 7,1% | 2,15 / 2,31 |
Nhóm 4+5 (40% dao động mạnh nhất): kết quả tương tự, xem out/out_bang.csv.

## Đọc kết quả
- S0+A: cơ bản tốt nhỉnh hơn chút về thắng lớn (cùng chiều 2 giai đoạn) nhưng chênh rất nhỏ, mẫu nhỏ.
- Bản 4: mã dao động mạnh mà cơ bản kém có CẢ nhiều thắng lớn hơn lẫn nhiều thua lớn hơn — kiểu "vé số" rõ hơn.
- Cùng chiều với phép thử 09/12 (F17): lọc theo lợi nhuận không giúp, 2020–26 còn ngược. Ý KIẾN: ở VN, mã tăng mạnh nhờ kỳ vọng/đầu cơ hay chạy xa hơn mã đã có lợi nhuận tốt (tin tốt đã vào giá).
- Mẫu nhỏ (~270 lệnh dao động mạnh mỗi chiến lược, 20–30 thắng lớn) → "chưa thấy" chứ không chắc "không có". Chỉ 1 định nghĩa cơ bản (LNST), chưa xét định giá, nợ, dòng tiền.
