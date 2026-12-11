# 08. Tổng kết và bài học kinh nghiệm (Project Reflection)

## 1. Bài học kinh nghiệm (Lessons Learned)
| Thách thức | Điều đã xảy ra | Cách xử lý / bài học |
|---|---|---|
| **Chọn sai đơn vị phân tích** | Ban đầu tái lập Kruskal-Wallis trên 705 tổn thương như bài báo gốc. Sau đó phát hiện 71 bệnh nhân góp nhiều tổn thương, vi phạm giả định độc lập | Chuyển sang mức bệnh nhân. ε² tăng từ 0,09 lên 0,16, và trung vị giai đoạn IV từ 2,6 lên 6,1 cm³. **Bài học:** luôn hỏi "đơn vị độc lập là gì?" trước khi chọn kiểm định |
| **Mã hoá biến sai** | Từ điển Excel ghi `cigsmok` là "có/không hút thuốc"; thực tế là "đang hút/đã bỏ" | Đối chiếu từ điển NLST rồi sửa. **Bài học:** không tin mã hoá trong tệp trung gian; kiểm tra với tài liệu gốc |
| **Phân loại mô học** | Quy tắc gộp ban đầu xếp *adenosquamous* vào biểu mô vảy | Sửa thành NSCLC khác, khiến số liệu thay đổi nhẹ (OR hút thuốc 1,41 → 1,37). **Bài học:** in bảng chéo mọi phép gộp nhãn để kiểm tra bằng mắt |
| **Code không tái lập được** | Script `.py` rời rạc ghi vào `/tmp/work` và phụ thuộc một tệp đã mất; mỗi script dùng seed khác nhau (1, 2) | Viết lại thành 5 notebook đánh số, seed 42, một lệnh `run_all.sh`. **Bài học:** dựng cấu trúc repo ngay từ đầu, không để đến cuối kỳ |
| **SAP viết sau phân tích** | Phân tích thăm dò chạy trước khi có SAP | Ghi rõ trong SAP; tách giả thuyết xác nhận và thăm dò. **Bài học:** viết SAP trước khi mở dữ liệu kết cục |
| **Thiếu tính lực kiểm định** | Kết quả hút thuốc → giai đoạn có p = 0,055 rồi 0,085, dễ bị diễn giải là "không liên quan" | Tính lực kiểm định: chỉ 0,51. **Bài học:** luôn báo cáo lực và KTC, không chỉ p |
| **Dùng AI** | AI hỗ trợ viết code và đọc bài báo nhanh, nhưng lặp lại sai sót của bài báo gốc và từ điển dữ liệu | Kiểm chứng thủ công 100% trích dẫn với PDF; xem `docs/AI_USAGE_DECLARATION.md` |
| **Làm việc nhóm** | Làm việc qua chat và tệp chia sẻ, chưa qua Issues/PR | Chuyển sang quy trình GitHub (`docs/04`) cho các phiên bản sau |

## 2. Hướng phát triển tiếp theo
1. **Thu thập thêm dữ liệu:** xin dữ liệu NLST đầy đủ qua NCI CDAS (bao-năm, thời gian bỏ thuốc, N, M, thời gian sống), để kiểm định trực tiếp giả thuyết "hút thuốc → lan rộng" và xây dựng mô hình Cox tiên lượng.
2. **Phương pháp:** trung gian phản thực tế cho biến trung gian nhị phân; chuẩn hoá thể tích giữa các hãng máy bằng ComBat; nhập liệu bội nếu dữ liệu mở rộng có nhiều giá trị khuyết hơn.
3. **Mô hình mới:** đặc trưng radiomics từ mặt nạ 3D (hình dạng, kết cấu) thay vì chỉ dùng thể tích.
4. **Kiểm định ngoài:** trên LIDC-IDRI hoặc dữ liệu CT của bệnh viện Việt Nam, đặc biệt là người chưa từng hút thuốc.
5. **Chuyển giao:** công bố dạng bài báo ngắn (Tạp chí Y học Việt Nam) và biên soạn Case Study giảng dạy về lỗi lặp giả (`reports/CASE_STUDY.md`).
