# Phiên 1: Lập kế hoạch và phân tích (07–08/12/2026)

Công cụ: Claude (Anthropic), Claude Projects. Dữ liệu đưa vào: `Tong_hop_dataset_1_Table.xlsx`, `báo.pdf` (Chen 2025).

> **Nhóm cần rà lại cột "Kiểm chứng / quyết định của nhóm"** để chắc chắn nó mô tả đúng việc các thành viên đã thực sự làm.

| # | Thời gian (UTC) | Prompt (nguyên văn) | Lý do sử dụng | Đầu ra AI (tóm tắt) | Kiểm chứng / quyết định của nhóm |
|---|---|---|---|---|---|
| 1 | 07/12 16:55 | "Help me work out a plan for a project" (kèm tệp Excel và bài báo) | Cần định hướng ban đầu cho dự án | AI hỏi lại mục tiêu, đầu ra, phạm vi, hạn nộp | – |
| 2 | 07/12 16:55 | "dùng 1 phương pháp thống kê có thể giống hoặc khác bài báo đó thống kê lại dataset đấy" | Xác định yêu cầu cốt lõi của môn học | AI đề xuất 3 phương án; khuyến nghị Kruskal-Wallis vì so sánh trực tiếp được với Bảng 4 | Nhóm chọn Kruskal-Wallis |
| 3 | 07/12 17:03 | "chỉ ra những hạn chế và khoảng trống trong bài báo và kết quả cuối cùng sau khi thống kê so sánh với bài báo đấy" | Yêu cầu phản biện bài báo | Báo cáo Kruskal-Wallis mức tổn thương và mức bệnh nhân; danh sách hạn chế của bài báo | Nhóm đối chiếu Bảng 2 với Bảng 4 bài báo: khớp |
| 4 | 07/12 17:18 | "đề xuất hướng nghiên cứu có tính mới / xây dựng phương pháp phân tích nâng cao / đánh giá khả năng công bố kết quả trên tạp chí khoa học" (kèm 19 bài báo PDF) | Nâng cấp đề tài | Đề xuất hướng hút thuốc – thể tích – giai đoạn; logistic thứ bậc, mô hình hỗn hợp, trung gian, ROC | Nhóm kiểm tra danh mục tài liệu với PDF |
| 5 | 07/12 17:27 | "vẫn đang phân tích trong dataset mình gửi đúng ko" | Kiểm tra nguồn dữ liệu, tránh AI dùng dữ liệu ngoài | AI xác nhận chỉ dùng tệp Excel của nhóm | Đã kiểm tra mã: chỉ đọc tệp Excel |
| 6 | 07/12 17:29 | "sửa lại các lỗi chính tả và văn phong" | Biên tập | Sửa văn phong học thuật | Nhóm đọc duyệt |
| 7 | 07/12 17:35 | Hỏi bài Zhu và cs. (2024) "bài báo này có public dataset ko"; "làm sao đăng kí tài khoản" | Tìm nguồn dữ liệu mở rộng | Hướng dẫn xin dữ liệu NLST qua NCI CDAS | Nhóm bắt đầu đăng ký CDAS (đã hỏi về bước xác thực hai lớp) |
| 8 | 08/12 00:52 | "ko dùng được nhiều phương pháp 1 lúc à" → "có" | Hiểu cách kết hợp phương pháp | Gộp hai tài liệu thành một báo cáo theo tầng mô tả → kiểm định → đa biến | – |
| 9 | 08/12 01:08 | "lý do chọn từng phương pháp" | Biện luận lựa chọn phương pháp (tiêu chí 2 của rubric) | Bảng lý do cho 13 phương pháp, kèm phương án thay thế | Nhóm đối chiếu với giáo trình |
| 10 | 08/12 01:28 | "làm các biểu đồ để so sánh" | Trực quan hoá | 6 biểu đồ so sánh | Nhóm kiểm tra số trên hình |
| 11 | 08/12 02:26–02:34 | "tên chủ đề nên là gì"; "vậy tên chủ đề phân tích mối liên quan giữa tình trạng hút thuốc lá và các loại mô bệnh học ung thư phổi có phù hợp ko"; "đổi tên đề tài phù hợp với phần mới nhất đi"; "sao không phải là phân tích"; "bỏ phần phân tích lại bộ dữ liệu đi" | Đặt tên đề tài | AI giải thích vì sao đề tài mô học không phù hợp (không có nhóm chưa từng hút, p = 0,17); đề xuất tên mới | **Nhóm quyết định tên cuối cùng** |
