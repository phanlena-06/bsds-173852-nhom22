# Case Study: "Một bệnh nhân, nhiều khối u" và lỗi lặp giả (pseudoreplication)

Tài liệu học tập cho sinh viên các khóa sau, dựa trên dự án này.

## 1. Bối cảnh bài toán
Một bài báo dữ liệu trên *Scientific Data* (NLSTseg, 2025) so sánh thể tích khối u giữa 7 giai đoạn ung thư phổi bằng kiểm định Kruskal-Wallis, tính trên **715 tổn thương**. Tuy nhiên, bộ dữ liệu chỉ có **605 bệnh nhân**, và giai đoạn là đặc điểm của bệnh nhân.

## 2. Bộ dữ liệu mẫu (đã ẩn danh)
`data/processed/patient_level.csv` và `lesion_level.csv` (CC BY 4.0, không chứa PHI). Các cột chính: `ID`, `Stage`, `Tumor_Vol_cm3`, `MaxTumorVol_cm3`, `NumTumors`, `current_smoker`.

## 3. Câu hỏi thảo luận
1. Đơn vị độc lập trong câu hỏi "thể tích có khác nhau theo giai đoạn không?" là gì? Vì sao?
2. Một bệnh nhân giai đoạn IV có 7 tổn thương, gồm 1 khối u lớn và 6 tổn thương phụ nhỏ. Khi tính theo tổn thương, bệnh nhân này ảnh hưởng thế nào đến trung vị của nhóm IV?
3. Hãy đề xuất ba cách chọn "một giá trị cho mỗi bệnh nhân". Ưu và nhược điểm của từng cách là gì?
4. Nếu muốn dùng **toàn bộ** 715 tổn thương mà vẫn tôn trọng cấu trúc lồng nhau, có thể dùng mô hình nào?
5. Vì sao chỉ báo cáo "p < 0,05" là chưa đủ? Cần báo cáo thêm gì?
6. Levene p < 0,001: điều này thay đổi cách diễn giải kết quả Kruskal-Wallis như thế nào?

## 4. Hướng dẫn giải bằng mã nguồn
| Câu | Gợi ý | Notebook |
|---|---|---|
| 1–2 | Đếm `NumTumors`; so sánh trung vị nhóm IV ở hai mức (2,63 và 6,12 cm³) | `02_eda.ipynb`, Bảng 2 |
| 3 | U lớn nhất, tổng thể tích, tổn thương thứ nhất; so sánh ε² | `03_inference.ipynb`, ô Kruskal-Wallis |
| 4 | Mô hình hỗn hợp có hệ số chặn ngẫu nhiên theo bệnh nhân (ICC = 0,22), hoặc GEE | `04_models.ipynb`, mục 2 |
| 5 | H, df, ε² kèm KTC 95%, hậu kiểm Dunn–Holm | `03_inference.ipynb` |
| 6 | Khi phương sai không đồng nhất, Kruskal-Wallis kiểm định khác biệt về *phân phối*, không thuần tuý khác biệt trung vị | `02_eda.ipynb`, mục giả định |

**Đáp số tham khảo:** ε² tăng từ 0,092 (mức tổn thương) lên 0,164 (mức bệnh nhân); trung vị giai đoạn IV từ 2,63 lên 6,12 cm³.
