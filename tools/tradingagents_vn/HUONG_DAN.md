# TradingAgents cho chứng khoán Việt Nam — bản chuyển đổi (01/12/2026)

## Dùng bản nào
Repo TauricResearch/TradingAgents có 2 bản:
- `main` (1.0.x, TypeScript): một chương trình riêng, dữ liệu chủ yếu qua dịch vụ trả phí Tauric + Yahoo, không cho cắm nguồn dữ liệu riêng dễ dàng.
- **`0.7.x` (Python) — em dùng bản này.** Đúng mô hình chia vai trong bài báo: 4 nhà phân tích (kỹ thuật, cơ bản, tin tức, tâm lý) → tranh luận phe mua/phe bán → quản lý nghiên cứu → trader → 3 người tranh luận rủi ro (táo bạo / thận trọng / trung lập) → quản lý danh mục ra quyết định 5 mức (Mua / Tăng tỷ trọng / Giữ / Giảm tỷ trọng / Bán). Có sẵn công cụ chấm điểm quyết định trên nhiều mã × nhiều ngày (`backtest.py`). Chạy được bằng model Claude.

## Em đã làm
- `vn_local.py`: nguồn dữ liệu Việt Nam, cắm vào bộ định tuyến dữ liệu (`router_vn_local.patch`).
  - Giá ngày + chỉ báo kỹ thuật (RSI, MACD, SMA50/200, Bollinger, ATR…) từ `data/stocks_long` và `data/VNINDEX.csv` (repo hnlenscontact1).
  - BCTC, báo cáo phân tích CTCK, tin tức: đọc từ thư mục `VN_REPORTS/<MÃ>/YYYY-MM-DD_<loại>_<tên>.md`, loại = `bctc` / `ptcb` / `tin` / `khac`; tin vĩ mô ở `VN_REPORTS/_THI_TRUONG/`. Ngày trong tên file = **ngày công bố**.
  - **Chống nhìn trước:** chỉ đưa cho agent tài liệu có ngày công bố ≤ ngày phân tích. Đã thử: tài liệu công bố 20/11 không lọt vào phân tích ngày 01/11.
- Đã chạy thử lớp dữ liệu với FPT: giá, RSI, BCTC, tin vĩ mô trả đúng.

## Chưa chạy được ở phiên đám mây
- Các agent cần khóa API của một nhà cung cấp model (Anthropic/OpenAI/Google…). Phiên này không có khóa → chưa chạy trọn chuỗi agent.
- Chưa có kho tài liệu VN có ngày công bố (BCTC, tin, báo cáo CTCK). Đây là phần quyết định agent phân tích "cơ bản" và "tin tức" có thực chất hay không.

## Cài trên máy anh (khi có khóa)
```
git clone -b 0.7.x https://github.com/TauricResearch/TradingAgents.git
cd TradingAgents && pip install -e .
copy vn_local.py tradingagents\dataflows\vendors\
git apply router_vn_local.patch
set ANTHROPIC_API_KEY=...   (khóa của anh, không đưa lên repo)
set VN_DATA=C:\...\hnlenscontact1\data
set VN_REPORTS=C:\...\vn_reports
```
Cấu hình: `data_vendors` = `vn_local` cho core_stock_apis, technical_indicators, fundamental_data, news_data; `llm_provider` = anthropic.

## Phép thử "phân tích có tốt không" (đề xuất — sẽ chốt thành LUAT_CHOT_TRUOC trước khi chạy)
- Chỉ thi trên ngày **sau ngày kết thúc dữ liệu huấn luyện của model** (Claude: sau 06/2026 → 07–11/2026), vì model có thể đã "biết" giá các năm trước.
- Đối tượng: các tín hiệu của chiến lược chuẩn trong giai đoạn đó. Agent chấm từng (mã, ngày) chỉ với dữ liệu đến ngày đó.
- Thước đo: lãi 15 phiên sau trừ VN-Index, phí 0,3% cả vòng. So 3 nhóm: agent nói Mua / agent nói né / lấy hết tín hiệu (đối chứng).
- Đối chứng thứ hai: **một Claude đơn lẻ** cùng dữ liệu, cùng câu hỏi → trả lời đúng câu anh hỏi: chia vai có hơn làm một mình không.
- Đạt khi nhóm "Mua" hơn "lấy hết tín hiệu" và hơn "Claude đơn lẻ", với khoảng tin cậy không chứa 0. Cần khoảng ≥ 100 quyết định mới có ý nghĩa; báo theo tháng.
