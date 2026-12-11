# 06. Đánh giá mô hình (Model Evaluation)

**Mô hình:** hồi quy logistic dự đoán giai đoạn muộn (III–IV) từ log thể tích u lớn nhất, đa tổn thương, hút thuốc, mô học, tuổi và giới. So sánh với mô hình chỉ dùng thể tích. n = 593, tỷ lệ III–IV là 26,5%. Nguồn: `notebooks/05_evaluation.ipynb`, bảng `reports/tables/05_*.csv`, Hình 2.

**Mục đích của mô hình:** đây là mô hình *giải thích/khám phá*, nhằm định lượng mức thông tin về giai đoạn chứa trong đặc trưng hình ảnh. Nó **không** phải công cụ lâm sàng, vì giai đoạn thực tế được xác định bằng TNM, PET-CT và sinh thiết.

## 1. Chỉ số hiệu năng (KTC 95% bootstrap 2.000 lần; dự đoán ngoài mẫu bằng kiểm định chéo 10 lần lặp 20 lần)
| Mô hình | AUROC biểu kiến | AUROC hiệu chỉnh lạc quan | AUROC (CV) [KTC 95%] | AUPRC (CV) [KTC 95%] | AUPRC ngẫu nhiên |
|---|---|---|---|---|---|
| Chỉ thể tích | 0,700 | 0,700 | 0,698 [0,644–0,751] | 0,522 [0,437–0,607] | 0,265 |
| Mô hình đầy đủ | 0,788 | 0,775 | **0,771 [0,723–0,815]** | **0,638 [0,562–0,709]** | 0,265 |

Mức lạc quan (optimism) chỉ là 0,013, nên mô hình ít quá khớp. Hai KTC của AUROC gần như không chồng lấp, cho thấy đa tổn thương và mô học bổ sung thông tin đáng kể ngoài thể tích.

**Tại ngưỡng quyết định (mô hình đầy đủ, dự đoán CV):**
| Ngưỡng | Độ nhạy | Độ đặc hiệu | PPV | NPV | F1 | FN (bỏ sót) | FP |
|---|---|---|---|---|---|---|---|
| Youden (p ≥ 0,27) | 0,66 [0,58–0,73] | 0,78 [0,75–0,82] | 0,52 [0,45–0,59] | 0,86 [0,83–0,90] | 0,58 | 54/157 | 94/436 |
| Ưu tiên độ nhạy ≥ 0,90 (p ≥ 0,10) | 0,90 [0,86–0,95] | 0,30 [0,26–0,34] | 0,32 [0,28–0,36] | 0,90 [0,84–0,94] | 0,47 | 15/157 | 306/436 |

## 2. Độ bất định và hiệu chuẩn
| Mô hình | Brier | Brier mô hình rỗng | Hệ số chặn hiệu chuẩn | Độ dốc hiệu chuẩn [KTC 95%] |
|---|---|---|---|---|
| Chỉ thể tích | 0,170 | 0,195 | 0,00 | 0,97 [0,72–1,27] |
| Mô hình đầy đủ | 0,147 | 0,195 | 0,00 | 0,92 [0,76–1,10] |

- Đường cong hiệu chuẩn (Hình 2B) bám sát đường chéo ở vùng xác suất 0,05–0,40, nơi tập trung phần lớn bệnh nhân.
- Ở nhóm xác suất 0,45–0,50, mô hình dự đoán hơi cao hơn thực tế. Mô hình chỉ thể tích dự đoán thấp hơn thực tế ở nhóm xác suất cao nhất.
- Độ dốc 0,92 (KTC chứa 1) cho thấy dự đoán chỉ hơi quá cực đoan. Mô hình được hiệu chuẩn tốt **trong quần thể NLST**; chưa có kiểm định ngoài.

## 3. Đánh giá rủi ro và giới hạn lâm sàng
| Loại sai số | Hậu quả lâm sàng | Nhận định |
|---|---|---|
| **Âm tính giả** (bệnh III–IV bị dự đoán là sớm) | Đánh giá giai đoạn không đầy đủ, có thể phẫu thuật không cần thiết hoặc trì hoãn điều trị toàn thân. **Nghiêm trọng hơn.** | Ở ngưỡng Youden, mô hình bỏ sót 34% ca muộn (54/157), **không chấp nhận được** nếu dùng làm công cụ loại trừ. Ở ngưỡng độ nhạy 0,90, vẫn bỏ sót 15 ca |
| **Dương tính giả** (bệnh sớm bị dự đoán là muộn) | Làm thêm PET-CT, sinh thiết hạch: tốn kém, gây lo âu, có rủi ro thủ thuật | Ở ngưỡng độ nhạy 0,90, 70% ca sớm bị gắn cờ, nên công cụ không còn giá trị phân loại |

**Kết luận lâm sàng:** AUROC 0,77 cho thấy thể tích 3D và số tổn thương mang thông tin thật về giai đoạn. Tuy nhiên, mô hình **không thay thế** quy trình đánh giá TNM chuẩn. Vai trò hợp lý duy nhất là *cờ ưu tiên* trong hệ thống hỗ trợ quyết định (CDSS): bệnh nhân có xác suất cao, đặc biệt khi có đa tổn thương, nên được đánh giá giai đoạn sớm hơn.

**Giới hạn:**
- Không có kiểm định ngoài.
- Dữ liệu năm 2002–2004 (AJCC 7, một phần AJCC 6).
- Thiếu N và M, trong khi đây là hai thành phần quyết định giai đoạn III–IV.
- Thể tích phụ thuộc hãng máy.
- Hiệu năng theo phân nhóm xem `docs/07`.
