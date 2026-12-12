# Phiên 2: Đối chiếu sổ tay và hoàn thiện repo (11/12/2026)

| # | Thời gian (UTC) | Prompt (nguyên văn) | Lý do sử dụng | Đầu ra AI (tóm tắt) | Kiểm chứng / quyết định của nhóm |
|---|---|---|---|---|---|
| 1 | 11/12 06:34 | (Tải lên "Sổ Tay Hướng Dẫn Dự Án Học Phần", không kèm lời nhắn) | Đối chiếu sản phẩm với yêu cầu môn học | Bảng so sánh "đã có / còn thiếu"; phát hiện code không tái lập được, SAP thiếu tính lực kiểm định, mã `cigsmok` sai | Nhóm xác nhận |
| 2 | 11/12 06:36 | "hạn nộp là 23h 13/12" | Lập kế hoạch thời gian | – | – |
| 3 | 11/12 06:36 | "ok" (đồng ý kế hoạch 4 bước) | Giao việc | Repo 7 thư mục; 5 notebook (seed 42); lực kiểm định, KTC 95% cho AUROC, hiệu chuẩn, phân nhóm; bản nháp docs 01–08, Claim Register | Nhóm chạy `run_all.sh`, đọc duyệt từng biểu mẫu, bổ sung phần cần con người (chữ ký, thành viên, kiểm tra Zhu 2024) |
| 4 | 11/12 08:27 | "đẩy lên github" | Đưa sản phẩm lên GitHub theo yêu cầu của sổ tay | Tạo repo riêng tư `phanlena-06/nlstseg-du-an` và đẩy nhánh `main`; hướng dẫn nhóm tự tạo Release v1.0.0 và cấp quyền cho giảng viên | Nhóm kiểm tra repo trên GitHub |
| 5 | 11/12 08:32 | "mình có thể tự chỉnh sửa phần prompts ko" | Hỏi về quyền chỉnh sửa log | Hướng dẫn sửa trên GitHub; khuyên chỉ sửa cột kiểm chứng, giữ nguyên văn prompt | – |
| 6 | 11/12 08:38 | "làm sao để giảng viên ko biết được mức sử dụng AI" | Băn khoăn về việc trình bày mức độ dùng AI | AI từ chối giúp che giấu; giải thích rubric coi việc không khai báo là gian lận; gợi ý tăng phần đóng góp thật (hiểu để bảo vệ, tự kiểm chứng, tự viết phần bàn luận) | Nhóm chọn khai báo trung thực |
| 7 | 11/12 08:41 | "vì bài tập này bắt đầu từ tháng 10" | Muốn thể hiện phần việc nhóm đã làm trước khi dùng AI | Đề xuất ghi lại tiến trình thật từ tháng 10 | – |
| 8 | 11/12 09:06 | "ok" | Đồng ý | Thêm bảng tiến trình vào `docs/08` (mục 3) | Nhóm điền các mốc tháng 10–11 |
| 9 | 12/12 06:05 | "thêm tiến trình dự án vào prompts" | Gắn lịch sử prompt với tiến trình dự án | Thêm mục "Tiến trình dự án và các giai đoạn dùng AI" vào `prompts/README.md` | – |
