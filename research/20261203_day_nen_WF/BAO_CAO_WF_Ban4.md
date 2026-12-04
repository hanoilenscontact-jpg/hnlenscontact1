# BÁO CÁO: Walk-forward cho Bản 4 (03/12/2026)
Luật chốt trước khi chạy: `LUAT_CHOT_TRUOC_WF_ban4.md`. Code: `test13_wf_ban4.py`. Dùng đúng code V5/Bản 4 trên repo (`test1_rr.py`, `test8_full.py`). Chạy lại khớp số cũ: Bản 4 có 1.707 lệnh, lãi +15,75%/năm.

## 1. Kết luận ngắn
- **Có overfit, nhưng ở mức vừa phải.**
- **Walk-forward:** mỗi năm chọn ngưỡng chỉ bằng dữ liệu các năm trước. Kết quả 2016–2026 là **+13,5%/năm**, so với Bản 4 cố định +16,2%, V5 gốc +12,2%, VN-Index +9,9%.
- **Khoảng 2,7 điểm %/năm của Bản 4 là nhờ "nhìn trước".** Kỳ vọng thực tế khi chạy thật nên lấy khoảng **13–14%/năm**, không phải 16%.
- **Phần chênh dồn vào 2016–2020.** Trong các năm đó, walk-forward chưa "biết" 88% / 1,0 là tốt nhất, nên chọn 85% / 1,15 hoặc không lọc. Từ 2021 trở đi, walk-forward tự chọn đúng 88% / 1,0 mọi năm.
- **Lọc gần đỉnh có ích thật:** ở 2013–18 (giai đoạn ngoài thiết kế), mọi ngưỡng 75–88% đều hơn V5 gốc 1–2,7 điểm %/năm.
- **Bản 4 không phải một đỉnh nhọn:** các ô lân cận (85–90%, VR 1,0–1,15) đều cho 14–16%/năm. Nhưng 88% / 1,0 là ô tốt nhất ở chính giai đoạn 2019–26 dùng để chọn nó. Ở 2013–18 nó chỉ đứng thứ 3–4.
- **Lưu ý:** walk-forward này chỉ kiểm 2 ngưỡng mà Bản 4 thêm vào. Các điều kiện gốc của V5 (biên nến 65–85%, điểm ≥ 2, MA5 > MA20) cũng được thiết kế trên 2019–26 và không được kiểm lại ở đây. Vì vậy 13,5% vẫn có thể hơi lạc quan.

## 2. Cách làm
- **Lưới 21 tổ hợp:**
  - Ngưỡng gần đỉnh: không lọc, 75%, 80%, 85%, 88%, 90%, 95%.
  - Ngưỡng VR: 1,0; 1,15; 1,3.
  - Mọi điều kiện V5 khác giữ nguyên.
- **Mỗi năm từ 2016 đến 2026:** chọn tổ hợp có lãi tài khoản gộp cao nhất từ 2013 đến năm trước, rồi dùng tổ hợp đó cho năm đó. Cửa sổ dữ liệu mở rộng dần.
- **Quy ước như cũ:** mua ATO phiên sau, giữ 15 phiên, phí 0,3%, tài khoản 10% vốn mỗi lệnh, tối đa 10 lệnh.

## 3. Walk-forward từng năm
| Năm | Tổ hợp được chọn (gần đỉnh / VR) | Walk-forward | Bản 4 cố định | V5 gốc | VN-Index |
|---|---|---|---|---|---|
| 2016 | không lọc / 1,15 | +5,1% | +14,2% | +1,1% | +14,8% |
| 2017 | 85% / 1,15 | +33,2% | +33,7% | +33,2% | +48,0% |
| 2018 | 85% / 1,15 | -2,2% | +4,0% | -8,0% | -9,3% |
| 2019 | 85% / 1,0 | +3,8% | +6,0% | +6,4% | +7,7% |
| 2020 | 85% / 1,15 | +43,0% | +55,4% | +39,2% | +14,9% |
| 2021 | 88% / 1,0 | +81,3% | +81,3% | +94,0% | +35,7% |
| 2022 | 90% / 1,0 | -4,3% | -4,1% | -11,6% | -32,8% |
| 2023 | 88% / 1,0 | +0,3% | +0,3% | +11,9% | +12,2% |
| 2024 | 88% / 1,0 | +2,8% | +2,8% | +4,2% | +12,1% |
| 2025 | 88% / 1,0 | +13,4% | +13,4% | +4,3% | +40,9% |
| 2026 | 88% / 1,0 | -1,9% | -1,9% | -7,0% | -8,7% |
| **TB/năm 2016–2026** | | **+13,5%** | **+16,2%** | **+12,2%** | **+9,9%** |

Walk-forward thua Bản 4 chủ yếu ở 3 năm: 2020 (−12 điểm %), 2016 (−9) và 2018 (−6). Từ 2021, hai bên trùng nhau.

**Nếu chọn theo hơn rổ TB mỗi lệnh thay vì lãi tài khoản** (tiêu chí phụ): hầu như năm nào cũng chọn 88% / 1,3. Kết quả chỉ được +11,1%/năm, kém hơn chọn theo tài khoản. Nguyên nhân là ngưỡng VR 1,3 cho ít lệnh hơn, nên vốn nằm không nhiều.

## 4. Độ nhạy: lãi TK/năm của 21 tổ hợp
### 2013–2018 (ngoài giai đoạn thiết kế)
| Ngưỡng gần đỉnh | VR ≥ 1,0 | VR ≥ 1,15 | VR ≥ 1,3 |
|---|---|---|---|
| không lọc | 13,0% | 13,3% | 11,1% |
| 75% | 15,0% | 14,3% | 13,0% |
| 80% | 14,3% | 13,5% | 12,5% |
| 85% | 15,7% | 15,6% | 12,7% |
| 88% | 15,1% | 15,1% | 13,1% |
| 90% | 13,7% | 13,2% | 11,4% |
| 95% | 12,0% | 10,4% | 9,4% |

### 2019–2026 (giai đoạn đã dùng để chọn Bản 4)
| Ngưỡng gần đỉnh | VR ≥ 1,0 | VR ≥ 1,15 | VR ≥ 1,3 |
|---|---|---|---|
| không lọc | 13,7% | 14,3% | 14,1% |
| 75% | 14,3% | 11,1% | 10,7% |
| 80% | 14,9% | 11,6% | 12,4% |
| 85% | 14,0% | 12,0% | 12,9% |
| 88% | 16,0% | 14,0% | 14,5% |
| 90% | 16,0% | 13,7% | 12,8% |
| 95% | 13,7% | 9,8% | 8,9% |

Đọc bảng:
- VR 1,0 gần như luôn tốt hơn VR 1,3, ở cả 2 giai đoạn.
- Ngưỡng 85–90% với VR 1,0 đều cho 14–16%/năm.
- Ngưỡng 95% thì kém rõ, vì quá ít lệnh.

## 5. Nghĩa là gì cho việc chạy giấy
- **Giữ Bản 4 như đã chốt.** Không có tổ hợp nào tốt hơn rõ rệt và bền ở cả 2 giai đoạn. Đổi sang 85% chỉ là chọn lại trên cùng dữ liệu.
- **Đặt kỳ vọng khoảng 13–14%/năm, sụt vốn khoảng −22%.** Nếu chạy giấy 6–12 tháng ra thấp hơn VN-Index thì không có gì bất ngờ. Giai đoạn 2023–2026 Bản 4 cũng chỉ lãi khoảng 3,6%/năm, trong khi VN-Index lãi 13,2%/năm.
