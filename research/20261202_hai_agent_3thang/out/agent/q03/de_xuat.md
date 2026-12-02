# Đề xuất chiến lược — bộ dữ liệu q03 (đã che, 315 phiên ≈ 15 tháng, 531 mã)

Quy ước: "tháng 1…14" = các tháng tính theo phiên cuối tháng trong dữ liệu (tháng 14 là tháng cuối).
"3 tháng cuối" = tháng 12–14 (cửa sổ của sim.py). "Rổ đều" = chỉ số index trong data.npz.
Mọi số đã trừ phí 0,15% mỗi chiều (theo sim.py).

## 1. Trạng thái thị trường
- Rổ đều đi từ 112,8 (cuối tháng 0) xuống 79,1 (cuối tháng 14): xu hướng giảm dài, biến động mạnh.
- 3 tháng cuối (tháng 12–14): −14,4% / −1,5% / +7,5% (tổng −9,3%): một cú sập, một tháng đi ngang, rồi một nhịp hồi.
- Cuối dữ liệu rổ đều 79,1, vẫn thấp hơn trung bình 100 phiên (80,1) khoảng 1,2% → về kỹ thuật vẫn là pha giảm, nhưng sát ngưỡng đảo chiều.
- Kiểu mã thắng ở 3 tháng cuối (chênh lệch lãi nhóm 20% cao nhất − 20% thấp nhất theo từng yếu tố, đo trong mẫu, 9 yếu tố đã quét):
  - Biến động thấp (độ lệch chuẩn lãi ngày 60 phiên thấp): +25,3 / +1,7 / +6,5 điểm % → thắng rõ nhất.
  - Thanh khoản cao: +3,3 / −0,2 / +3,7 → nhỉnh hơn.
  - Đà tăng 6 tháng (bỏ tháng gần nhất): −12,9 / −2,6 / −3,0 → thua.
- Lưu ý quan trọng: trên cả tháng 1–14, "biến động thấp" thắng ở các tháng rổ giảm và THUA ở các tháng rổ tăng (vd tháng 6 rổ +14% thì nhóm biến động thấp kém −13 điểm). Tức là phần lớn cái "thắng" này là do mã ít nhạy với thị trường trong pha giảm, không phải một lợi thế ổn định.

## 2. Các chiến lược (2 đề xuất; đã thử 3, loại 1)

### cl_1.py — Phòng thủ: biến động thấp trong nhóm thanh khoản cao
- Ý tưởng: lấy nửa số mã đủ điều kiện có thanh khoản 20 phiên cao hơn, chọn 20 mã có biến động 60 phiên thấp nhất, chia đều, xét lại mỗi cuối tháng.
- Vì sao hợp lúc này: thị trường đang ở pha giảm, dưới trung bình 100 phiên; trong pha này mã ít biến động mất ít hơn hẳn và vẫn hồi theo khi thị trường bật.
- Kết quả sim.py, 3 tháng cuối (tháng 12–14): −7,88% / −1,84% / +10,17% → tổng −0,38% (rổ đều −9,30%).
- Kiểm tra thêm tháng 4–14 (mô tả, không phải bằng chứng): tổng −12,4% vs rổ đều −8,6%, vs chọn ngẫu nhiên 20 mã cùng nửa thanh khoản (TB 200 lần) −17,7%. Thua rổ ở các tháng tăng mạnh (tháng 6: +5,8% vs +15,8%).
- Rủi ro: nếu thị trường chuyển sang tăng mạnh, chiến lược này sẽ tụt lại sau rổ.

### cl_2.py — Đổi theo trạng thái (khuyến nghị chính)
- Ý tưởng: nếu rổ đều nằm dưới trung bình 100 phiên → dùng đúng luật cl_1 (biến động thấp); nếu nằm trên → chọn 20 mã tăng mạnh nhất 63 phiên (~3 tháng), cũng trong nửa thanh khoản cao. Xét lại mỗi cuối tháng. Tham số (100, 63, 60, nửa thanh khoản, 20 mã) chốt trước khi chạy, không dò.
- Vì sao hợp lúc này: hiện vẫn dưới trung bình 100 phiên nên đang cầm danh mục phòng thủ giống cl_1; nhưng rổ chỉ còn cách ngưỡng ~1,2%, nếu nhịp hồi tiếp diễn nó sẽ tự chuyển sang mã có đà tăng, tránh điểm yếu chính của cl_1.
- Kết quả sim.py, 3 tháng cuối (tháng 12–14): −7,88% / −1,84% / +10,17% → tổng −0,38% (rổ đều −9,30%) — trùng hệt cl_1 vì cả 3 lần xét đều ở pha giảm.
- Kiểm tra thêm tháng 4–14 (TRONG MẪU, chỉ để mô tả): tổng −2,6% vs rổ đều −8,6% vs ngẫu nhiên −17,7%; vs mom.py (20 mã tăng mạnh nhất 63 phiên, không đổi trạng thái) −11,2%.
- Cảnh báo: ý "biến động thấp thắng lúc giảm, đà tăng thắng lúc tăng" tôi rút ra từ chính dữ liệu này, nên con số tháng 4–14 bị lạc quan. Luật đổi trạng thái theo trung bình động hay bị "giật" khi chỉ số quanh ngưỡng — đúng tình huống hiện tại.

### Đã loại: thu_loai_cl3.py (mã có thanh khoản tăng + trên MA50, xếp theo đà 21 phiên)
- 3 tháng cuối (tháng 12–14): −16,39% / −2,80% / +7,84% → tổng −12,36% (rổ đều −9,30%); tháng 4–14 tổng −24,5%. Thua cả rổ lẫn ngẫu nhiên → không đề xuất.

## 3. Mốc đối chứng (3 tháng cuối, sim.py)
| Chiến lược | Th.12 | Th.13 | Th.14 | Tổng |
|---|---|---|---|---|
| cl_1 | −7,88% | −1,84% | +10,17% | −0,38% |
| cl_2 | −7,88% | −1,84% | +10,17% | −0,38% |
| thu_loai_cl3 (loại) | −16,39% | −2,80% | +7,84% | −12,36% |
| mom.py (đà 63 phiên) | −13,80% | −1,40% | +7,18% | −8,91% |
| ví dụ (thanh khoản cao) | −11,58% | −1,24% | +12,62% | −1,65% |
| Rổ đều | −14,41% | −1,46% | +7,53% | −9,30% |

## 4. Độ tin cậy
- 3 tháng là mẫu cực nhỏ; số biến thể đã thử: 3 chiến lược + quét 9 yếu tố. Kết quả 3 tháng cuối của cl_1/cl_2 phần lớn đến từ một tháng sập (tháng 12).
- Chưa có walk-forward nhiều năm (dữ liệu chỉ ~15 tháng) → đây là đề xuất có cơ sở về trạng thái, không phải chiến lược đã kiểm chứng.
