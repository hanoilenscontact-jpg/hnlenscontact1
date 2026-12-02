# LUẬT CHỐT TRƯỚC — 02/12/2026 — G2: như G1, nhưng agent 2 BẮT BUỘC chọn chiến lược trừ khi xu hướng chung đang giảm

Viết và commit TRƯỚC khi chạy. Anh chọn "Phép thử mới: agent 2 phải chọn chiến lược" (02/12/2026, sau khi xem 8 quý thử của G1).
Lý do: G1 thử 8 quý → agent 2 chọn gửi tiết kiệm 7/8 quý; nếu cứ thế, lãi cả kỳ ≈ 7%/năm, không thể vượt điều 1 (phải > 7%). G1 DỪNG sau 8 quý thử (kết quả giữ trong `out/bang_thu.md`), vẫn tính 1 lần thử.

## Khác G1 đúng 3 chỗ (mọi thứ khác GIỮ NGUYÊN `LUAT_CHOT_TRUOC.md`: dữ liệu che, sim.py, luật áp dụng tháng 1 lỗ thì dừng, đối chứng, tiêu chí vòng 1 5 điều, năm thử 51 quý)
1. **Cờ xu hướng (máy tính, chốt trước):** tại ngày xét, `GIAM` nếu chỉ số rổ đều < trung bình 100 phiên của nó VÀ lãi 63 phiên của rổ đều < 0; ngược lại `KHONG_GIAM`. Ghi vào file `xu_huong.txt` trong thư mục agent 2.
2. **Agent 2 (prompt `PROMPT_AGENT2_G2.md`):** khi `KHONG_GIAM` phải chọn đúng một chiến lược (không được chọn tiết kiệm); khi `GIAM` được chọn một chiến lược hoặc TIET_KIEM. Mọi chiến lược đều bị code lỗi/nhìn trước dữ liệu → TIET_KIEM.
3. **Agent 1:** prompt giữ nguyên G1, chỉ thêm 1 dòng cuối "Trả lời cuối cùng tối đa 3 câu" (định dạng, không đổi nội dung việc). 8 quý đầu (q00–q07) DÙNG LẠI đề xuất của agent 1 đã chạy trong G1 (agent 1 không đổi, không biết gì về agent 2).

## Số lần thử
G1 (dừng sau thử): +1. G2: +1. Tổng +2 → cộng dồn 182.
- Cách giao prompt (02/12): nội dung prompt nguyên văn được ghi vào HUONG_DAN_1.md / HUONG_DAN_2.md trong thư mục mỗi quý; lời gọi agent chỉ là: "Đọc <thư mục>/HUONG_DAN_k.md và làm đúng từng bước trong đó."
