# KẾT LUẬN 02/12/2026 — C1b PEAD dùng lợi nhuận sau thuế: ĐẠT VÒNG 1 → vào danh sách chung kết

Luật chốt trước: `LUAT_CHOT_TRUOC_C1b.md` (commit b935f17, trước khi chạy; anh duyệt 3 điều kiện 07:57). Dữ liệu ≤ 31/12/2022. Đề thi 2023–nay **chưa mở**. Số lần thử: +1 → **tổng 172**.
Đã loại 24 mã có năm tài chính không kết thúc 31/12 (`data/financials/nam_tai_chinh_khac.csv`).

## Luật (nhắc lại ngắn)
Mã vừa công bố lợi nhuận quý "bất ngờ tốt" nhất (nhóm 10% cao nhất theo SUE: lợi nhuận quý so cùng quý năm trước, chia độ dao động của chênh lệch đó trong 8 quý trước) → mua mở cửa phiên sau ngày công bố, giữ 60 phiên, tối đa 20 mã, chỉ mã thanh khoản ≥ 1 tỷ/phiên, phí 0,3% cả vòng.

## Kết quả 2018–2022
| Năm | PEAD trên tổng vốn | trên vốn thực dùng | vốn dùng TB | TB ngẫu nhiên (100 lần) | VN-Index |
|---|---|---|---|---|---|
| 2018 | 1,8% | 6,1% | 30% | −0,5% | −9,3% |
| 2019 | 3,9% | 6,4% | 61% | −0,1% | 7,7% |
| 2020 | 38,6% | 48,1% | 80% | 22,1% | 14,9% |
| 2021 | 130,8% | 136,0% | 96% | 82,1% | 35,7% |
| 2022 | −36,5% | −44,7% | 82% | −45,2% | −32,8% |
Cả 2018–2022: **16,5%/năm** (TB ngẫu nhiên 3,7%/năm; VN-Index cùng kỳ thấp hơn), **z = 4,36**. Thắng ngẫu nhiên **5/5 năm**.
"Ngẫu nhiên" = chọn ngẫu nhiên trong các mã công bố BCTC cùng tuần, cùng lọc thanh khoản, cùng giữ 60 phiên → so sánh công bằng: khác biệt chỉ nằm ở "mức bất ngờ".

Mỗi lệnh: lãi vượt VN-Index **+7,56%** sau phí (292 lệnh, 169 mã khác nhau; trung vị +2,06%; bỏ 5% lệnh lãi nhất và 5% lỗ nhất vẫn +5,71%; 54% lệnh thắng VN-Index). Mã đóng góp nhiều nhất (DGW) chỉ chiếm khoảng 1/9 tổng lãi vượt → không phụ thuộc vài mã.
Nhóm "tin xấu nhất" (mô tả): −4,80%/sự kiện → hai phía cùng đúng chiều bài gốc.

## Đối chiếu tiêu chí chốt trước
| Tiêu chí | Kết quả | |
|---|---|---|
| (a) lãi vượt > 0 và t ≥ 2 theo quý | 18 quý, TB +6,50%/quý, **t = 2,98**, 13/18 quý dương | Đạt |
| (b) hơn ngẫu nhiên đa số năm | 5/5 | Đạt |
| (c) z ≥ 2 | 4,36 | Đạt |
| Điều kiện 3: riêng 2018–2020 (thông tin MỚI) cùng chiều | 147 lệnh, +5,99%/lệnh, t 2,34, 7/10 quý dương; hơn ngẫu nhiên cả 3 năm | Đạt |
| Điều kiện 2: 2018–2019 (mối nối 2 nguồn) không đẹp bất thường | +1,32%/lệnh — THẤP hơn 2020–2022 (+9,84%) | Không có dấu hiệu lỗi ghép nguồn |

## Phạt số lần thử (172 lần thử từ đầu dự án)
Ngưỡng z khắt khe nhất (Bonferroni, 1 phía 5%, 172 lần) = 3,44. z so với ngẫu nhiên 4,36 → **vượt**. Nhưng t theo quý 2,98 → **chưa vượt** ngưỡng khắt khe nhất. Đỡ cho điểm này: PEAD là giả thuyết có trước từ nghiên cứu (không đào từ dữ liệu), nên mức phạt đầy đủ theo 172 lần thử là quá khắt khe — nhưng ghi lại để anh biết.

## Rủi ro đã biết, CHƯA xử lý
1. Lãi/lỗ bất thường một lần (bán đất, thanh lý) — không tách được.
2. Phát hành thêm / chia cổ tức cổ phiếu làm lợi nhuận "bất ngờ" giả (cái giá của việc bỏ số cổ phiếu).
3. 2018–2020 không có ngân hàng; 62 mã hủy niêm yết không có giá.
4. Lệch 0,8–1,7% giữa 2 nguồn ở ~20% cặp quý.
5. Năm 2022 vẫn lỗ 36,5% (thị trường sập): PEAD **không** biết đứng ngoài — chỉ thua ít hơn ngẫu nhiên. Cần kết hợp một luật "khi nào được chơi" trước khi dùng tiền thật.
6. Vốn dùng TB thấp năm 2018 (30%) → tiền nằm không.

## Bước tiếp theo
- C1b vào danh sách chung kết (`research/DANH_SACH_CHUNG_KET.md`), hạng 1.
- Mở đề thi 2023–nay cho C1b: **cần anh đồng ý** (mở một lần, không sửa luật sau khi mở).
