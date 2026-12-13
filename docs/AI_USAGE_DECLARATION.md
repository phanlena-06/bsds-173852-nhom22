# Khai báo sử dụng AI (AI Usage Declaration)

Nhóm cam kết khai báo đầy đủ và trung thực việc sử dụng công cụ AI trong dự án. Lịch sử prompt chi tiết nằm ở thư mục [`prompts/`](../prompts/).

## 1. Công cụ đã dùng
| Công cụ | Phiên bản / nền tảng | Thời gian |
|---|---|---|
| Claude (Anthropic), giao diện Claude Projects | Claude Opus | 07/10/2026 – 13/12/2026 |

Nhóm không dùng ChatGPT, Gemini hay GitHub Copilot. *(Nếu thành viên nào có dùng thêm công cụ khác, cần bổ sung vào bảng trên trước khi nộp.)*

## 2. Mục đích sử dụng
| Hạng mục | AI đã làm gì | Con người đã làm gì |
|---|---|---|
| Lựa chọn phương pháp | Đề xuất 3 phương án (Kruskal-Wallis, Jonckheere, logistic) kèm lý do | Nhóm chọn Kruskal-Wallis, rồi yêu cầu mở rộng sang phân tích nâng cao |
| Viết mã phân tích | Viết script Python, sau đó chuyển thành 5 notebook | Nhóm chạy lại toàn bộ, đối chiếu số liệu với Bảng 4 của bài báo gốc |
| Đọc tài liệu | Tóm tắt 19 bài báo do nhóm tự tìm và tải về; tìm nghiên cứu Zhu 2024 | Nhóm tự tìm và cung cấp PDF; đối chiếu thủ công thông tin trích dẫn (`docs/03`) |
| Viết báo cáo | Soạn bản nháp báo cáo, sửa chính tả, văn phong; soạn bản nháp các biểu mẫu 01–08 | Nhóm chọn tên đề tài, đọc duyệt, sửa và chịu trách nhiệm toàn bộ nội dung |
| Trực quan hoá | Vẽ biểu đồ hộp, ROC, đường cong hiệu chuẩn | Nhóm kiểm tra hình khớp với bảng số liệu |

## 3. Phương pháp kiểm chứng của con người (Human Verification)
1. **Số liệu:** mọi con số trong báo cáo và `claims/CLAIM_REGISTER.md` được sinh tự động từ notebook và lưu ở `reports/tables/`. Kết quả tái lập khớp Bảng 4 của bài báo gốc (trung vị theo giai đoạn ở mức tổn thương), đây là bằng chứng mã tính đúng.
2. **Trích dẫn:** 20/21 tài liệu được đối chiếu tác giả, năm, tạp chí và DOI với trang đầu PDF gốc. Tài liệu Zhu 2024 được đối chiếu với trang MDPI và PubMed Central.
3. **Mã hoá biến:** đối chiếu `cigsmok`, `gender`, `race` với từ điển dữ liệu NLST.
4. **Phương pháp:** đối chiếu lựa chọn kiểm định với giáo trình môn học và yêu cầu trong sổ tay (Kruskal-Wallis khi dữ liệu lệch nặng).

## 4. Hạn chế và sai sót của AI mà nhóm đã phát hiện
| # | Sai sót | Cách phát hiện | Xử lý |
|---|---|---|---|
| 1 | Bản nháp đầu tiên chạy Kruskal-Wallis ở mức tổn thương, tức lặp lại đúng lỗi lặp giả của bài báo gốc | Kiểm tra số dòng theo bệnh nhân: 71 BN có ≥ 2 tổn thương | Phân tích chính chuyển sang mức bệnh nhân |
| 2 | Từ điển dữ liệu (do AI hỗ trợ tổng hợp) ghi `cigsmok` là "1 = có, 0 = không" | NLST chỉ tuyển người hút thuốc, nên mã này không hợp lý | Đính chính: 1 = đang hút, 0 = đã bỏ |
| 3 | Quy tắc gộp mô học xếp *adenosquamous* vào biểu mô vảy | In bảng chéo nhãn gốc × nhóm gộp | Sửa; OR hút thuốc đổi từ 1,41 thành 1,37 |
| 4 | Script ban đầu ghi tệp vào `/tmp/work` và phụ thuộc tệp không còn tồn tại, nên không tái lập được | Thử chạy lại trên máy khác | Viết lại thành notebook, seed 42 |
| 5 | AI có xu hướng mô tả kết quả thăm dò (đa tổn thương) quá mạnh, ví dụ đưa vào tên đề tài | Thảo luận nhóm | Ghi rõ "thăm dò" trong SAP và Claim Register |
| 6 | Tạp chí và xếp hạng gợi ý để công bố được AI nêu từ trí nhớ, chưa kiểm tra | – | Ghi chú phải kiểm tra lại trên Scimago trước khi nộp bài |

## 5. Cam kết
Nhóm hiểu và chịu trách nhiệm hoàn toàn về nội dung khoa học của dự án. Không có trích dẫn nào được AI tạo ra mà không được kiểm chứng với tài liệu gốc.

*Thành viên ký xác nhận:* Phan Thị Lê Na, Lê Thị Yến Vy — ngày …/12/2026
