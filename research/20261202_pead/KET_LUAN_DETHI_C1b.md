# KẾT LUẬN ĐỀ THI 02/12/2026 — C1b PEAD (lợi nhuận sau thuế), 2023 → 01/12/2026: TRƯỢT VÒNG 2

Đề thi mở 02/12/2026 09:19 theo lời đồng ý của anh (`research/NHAT_KY_DE_THI.csv`, mã băm luật 89b8ae29f938229d; luật không sửa kể từ commit b935f17). Chạy đúng luật đã chốt, không chỉnh gì. Mở một lần — không được sửa luật C1b rồi thi lại.
Code: `code/dethi_c1b.py`; bảng: `out_dethi_c1b/bang.md`. (Dòng đầu của bảng ghi "≤2022" là nhãn cũ của code, thực tế đếm sự kiện 2018–2026.)

## Kết quả (sau phí 0,3% cả vòng)
| Năm | PEAD (tổng vốn) | vốn dùng TB | TB ngẫu nhiên (100 lần) | VN-Index | ETF VN30 (mua giữ) |
|---|---|---|---|---|---|
| 2023 | 9,9% | 59% | 5,0% | 12,2% | 12,1% |
| 2024 | 13,6% | 78% | 2,7% | 12,1% | 20,8% |
| 2025 | −1,2% | 93% | 1,5% | 40,9% | 53,7% |
| 2026 (đến 01/12) | −6,4% | 92% | −16,1% | −6,1% | −12,7% |

- Cộng dồn 03/01/2023 → 01/12/2026: **PEAD +15,4% vs ETF VN30 +81,8%**.
- So với chọn ngẫu nhiên trong mã công bố cùng tuần: PEAD 3,7%/năm vs −2,3%/năm, z = 1,89, thắng 3/4 năm.
- Mỗi lệnh (274 lệnh): lãi vượt VN-Index −0,50% (2018–2022 là +7,56%).
- Nhóm tin xấu nhất (mô tả): vẫn −6,82%/sự kiện, t theo quý −2,03.

## Đối chiếu tiêu chí vòng 2 (chốt trong prompt nghiên cứu)
| Tiêu chí | Kết quả | |
|---|---|---|
| Tổng giai đoạn vượt ETF VN30 sau phí | 15,4% vs 81,8% | **Trượt** |
| Năm 2026 không thua ETF hoặc đứng ngoài đúng lúc | −6,4% vs −12,7% | Đạt |
→ **TRƯỢT vòng 2.** C1b không chuyển sang prompt vận hành.

## Đọc kết quả (mô tả, không phải kết luận mới)
1. **Lợi thế tương đối có vẻ còn, lợi thế tuyệt đối thì không.** PEAD vẫn hơn chọn ngẫu nhiên 3/4 năm (z 1,89), và nhóm tin xấu vẫn kém rõ. Nhưng PEAD chủ yếu mua mã vừa và nhỏ; 2025 thị trường tăng nhờ vài mã vốn hóa rất lớn (ETF VN30 +53,7%) → PEAD bỏ lỡ hoàn toàn.
2. Lãi vượt mỗi lệnh giảm từ +7,6% (2018–2022) xuống −0,5% (2023–nay): có thể lợi thế đã yếu đi, hoặc 2018–2022 đẹp hơn thật (giai đoạn đó thiếu mã hủy niêm yết).
3. Bài học về mốc so sánh: thắng "ngẫu nhiên" chưa đủ; tiêu chí cuối cùng là thắng thứ anh mua được dễ nhất (ETF VN30). Từ nay báo cả hai ngay từ vòng 1.

## Những gì KHÔNG được làm tiếp với đề thi này
Không chỉnh C1b (ví dụ thêm lọc vốn hóa, ghép ETF, chỉ dùng phía tin xấu) rồi chấm lại trên 2023–nay — đề thi đã dùng. Mọi ý tưởng như vậy là luật mới, chỉ còn kiểm chứng được bằng chạy giấy từ nay.

## Ý tưởng để anh cân nhắc (luật mới, chỉ chạy giấy)
- **Luật né tin xấu:** không mua / bán mã vừa công bố lợi nhuận bất ngờ xấu nhất (nhóm 10%). Hai giai đoạn độc lập cùng cho thấy nhóm này kém rõ (2018–2022: −4,8%/sự kiện; 2023–nay: −6,8%). Gắn được vào bất kỳ chiến lược nào anh đang chạy.
- **ETF VN30 làm lõi + PEAD làm phần nhỏ:** cần chạy giấy, không còn dữ liệu quá khứ sạch.
