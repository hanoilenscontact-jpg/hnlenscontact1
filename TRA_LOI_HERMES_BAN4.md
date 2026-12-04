# TRẢ LỜI HERMES — cài đặt chạy giấy "Bản 4" (03/12/2026)

## 1. Job đã TẮT (giữ nguyên file log cũ, không xoá)
| Job ID | Tên | Giờ cũ (VN) |
|---|---|---|
| 30630bbd61c5 | Chạy giấy V6 + KHÔNG CHẠM — 6h00 sáng | 06:00 |
| 88eabedeeb9e | Cảnh báo 14:20 — Không chạm + đi lên êm | 14:20 |
| 76d97113dba0 | So khớp 14:20 vs cuối ngày — ghi so_khop_1420.csv | 20:05 |

## 2. Job đang chạy sau khi đổi
| Job ID | Tên | Giờ (VN) | File ra |
|---|---|---|---|
| e511ab693e9d | Update Price DB Daily | 19:30 T2-T6 | price_db parquet |
| fe7a78a2a474 | Paper trade G2-MA40 hằng ngày | 19:45 T2-T6 | repo data/ (giá toàn thị trường) + paper/ |
| 83a52d334167 | Export V6 + BÓNG V6 (Drive) | 19:45 T2-T6 | Drive |
| **53800693692c** | **B4 06:00 — chốt sổ + tín hiệu ATO** | **06:00 T2-T6** | paper_ban4/orders_ATO.csv, tin_hieu_ATO_*, equity.csv, so_khop_1420.csv, messages/ |
| **bc01e3b68bb6** | **B4 14:20 — snapshot + tín hiệu ATC** | **14:20 T2-T6** | paper_ban4/snapshot_1420.csv, orders_ATC.csv, tin_hieu_ATC_*, messages/ |

Không đụng: 15:20 (D10 ghi dữ liệu trong phiên), 19:30, 19:45 (2 job trên).

## 3. Kết quả chạy thử (yêu cầu của anh)
Lệnh:
```
python3 research/lib/ban4.py --data data --date 2025-06-20 --mode eod --log /tmp/l.csv --out /tmp/o.csv
```
Kết quả:
```
2025-06-20 eod: VNI>MA50=True, ung vien=1, chon=['VAB']
```
ĐÚNG như yêu cầu (`ung vien=1, chon=['VAB']`). Đã xoá /tmp/l.csv và /tmp/o.csv.

## 4. Kiểm tra thêm engine kế toán (ban4_paper.py) trên dữ liệu quá khứ
| Ngày chạy | Kết quả |
|---|---|
| 23/06/2025 | tín hiệu ATO VAB (điểm 2, RSI 72.99, VR 1.796, %đỉnh52 0.9866, GTGD20 11.2 tỷ) |
| 24/06/2025 | ✅ MUA VAB 11.500 cp @ 8.679 (đúng 10% NAV = 100 triệu / 8.679 làm tròn lô 100) — bán hạn 14/07/2025 |
| 07/2025 | VAB bị ngừng giao dịch 10/07–21/07 → lệnh bán tự dời sang 22/07 (phiên có giá đầu tiên) |
| 23/07/2025 | 🔴 BÁN VAB @ 9.158, lãi/lỗ ròng **+5.199.196 đ** (khớp tay: 5.506.890 − phí 307.694) |
| equity.csv | 23/06: 997.096.838 đ (trừ phí), 16/07: 902.270.995 đ — đúng logic |

Nhánh 14:20 đã chạy thử thật (bảng giá VCI sống): snapshot 380 mã + VNINDEX, đơn vị đồng/cổ phiếu,
kết quả `VNI>MA50=False, ung vien=0` — đúng như dự kiến (VN-Index đang dưới MA50).

## 5. Hai điểm cần anh biết (không tự sửa quy tắc)
1. **Nến 14:20 dùng giá khớp hiện tại + khối lượng lũy kế đến lúc chạy** — VR sẽ thấp hơn cuối ngày, đúng như note. Tỷ lệ khớp được ghi vào `paper_ban4/so_khop_1420.csv` mỗi sáng hôm sau để đo.
2. **Nguồn giá trong ngày**: dùng API bảng giá VCI trực tiếp (`/api/price/symbols/getList`), đơn vị đồng; VNINDEX lấy từ nến 1 phút mới nhất (endpoint price-board trả 0 cho chỉ số). Nếu API đổi, job sẽ báo lỗi chứ không đoán.
