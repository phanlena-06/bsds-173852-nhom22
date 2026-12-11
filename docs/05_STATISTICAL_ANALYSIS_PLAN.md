# 05. Kế hoạch phân tích thống kê (SAP)

> **Ghi chú trung thực về thời điểm viết SAP.** Phân tích thăm dò ban đầu (Kruskal-Wallis, mô hình đa biến) được chạy *trước khi* SAP được viết thành văn bản. Vì vậy, SAP này là bản **chính thức hoá sau thăm dò**. Để hạn chế p-hacking: (1) mọi phân tích đã chạy đều được báo cáo, kể cả kết quả không có ý nghĩa; (2) giả thuyết được phân loại rõ thành xác nhận và thăm dò (H2 về đa tổn thương được phát hiện trong quá trình phân tích nên chỉ là **thăm dò**); (3) không có phân tích nào bị loại bỏ vì kết quả không như mong muốn.

## 1. Định nghĩa biến số
| Vai trò | Biến | Ghi chú |
|---|---|---|
| Kết cục (outcome) | Giai đoạn AJCC 7: 7 mức (`Stage`), 4 mức thứ bậc (`stage4`), nhị phân III–IV (`advanced`) | Loại 8 BN không xác định |
| Phơi nhiễm chính | `log_maxvol` (H1); `current_smoker` (H2, H3) | |
| Biến trung gian (thăm dò) | `log_maxvol`, `multi_lesion` | Cho phân tích trung gian H2 |
| Biến gây nhiễu | Mô học 4 nhóm, tuổi (mỗi 10 năm), giới | Chọn dựa trên y văn [2–6], không chọn theo p-value |
| Biến kỹ thuật (mô hình thể tích) | Hãng máy, độ dày lát cắt, loại tổn thương (u/nốt) | |

## 2. Phương pháp và giả định
| Giả thuyết | Phương pháp chính | Giả định | Kiểm tra giả định | Phương án thay thế |
|---|---|---|---|---|
| Mô tả | Trung vị (Q1–Q3); Mann-Whitney U; khi bình phương | Nhóm độc lập; tần số kỳ vọng ≥ 5 | Bảng tần số kỳ vọng | Fisher chính xác |
| H1 | **Kruskal-Wallis** ở mức bệnh nhân (u lớn nhất), hậu kiểm Dunn–Holm, ε² kèm KTC 95% bootstrap | Quan sát độc lập; thang đo thứ bậc | Mỗi BN một giá trị (đã đáp ứng); Shapiro, Levene để quyết định giữa ANOVA và KW | ANOVA trên log thể tích nếu chuẩn và đồng phương sai |
| H1 xu hướng | Spearman ρ (giai đoạn thứ bậc × thể tích) | Quan hệ đơn điệu | Quan sát biểu đồ hộp | Jonckheere-Terpstra |
| H1b, H3 | Logistic thứ bậc (proportional odds) | Tỷ lệ odds đồng nhất; không đa cộng tuyến | OR theo từng ngưỡng cắt; LR với logistic đa thức; VIF | Logistic nhị phân I–II so với III–IV |
| Thể tích theo tổn thương | Mô hình hỗn hợp tuyến tính, hệ số chặn ngẫu nhiên theo BN | Phần dư chuẩn; hiệu ứng ngẫu nhiên chuẩn | Độ lệch và độ nhọn của phần dư; ICC | GEE exchangeable |
| H2 (thăm dò) | Trung gian theo tích hệ số a×b, bootstrap 1.000 lần | Không có nhiễu chưa đo giữa trung gian và kết cục | Không kiểm định được, nên ghi là hạn chế | Trung gian phản thực tế (hướng phát triển) |
| H4 | Logistic; AUROC, AUPRC; hiệu chuẩn | Tuyến tính trên thang logit | – | – |

**Kết quả kiểm tra giả định** (notebook 02, 04):
- Ở thang gốc, cả 7 nhóm đều có Shapiro p < 0,001 và độ lệch 1,8–6,9; Levene p < 0,001 ở cả thang gốc lẫn thang log. Vì vậy ANOVA không phù hợp, và **Kruskal-Wallis được dùng như kế hoạch**. Vì phương sai không đồng nhất, kết quả KW được diễn giải là khác biệt về *phân phối* (stochastic dominance), không chỉ là khác biệt về trung vị.
- Ở thang log, Shapiro p > 0,10 ở cả 7 nhóm, nên log thể tích được dùng trong các mô hình hồi quy.
- Tỷ lệ odds đồng nhất: OR của log thể tích qua 3 ngưỡng là 1,59, 1,63 và 1,61, tức ổn định. OR của hút thuốc là 1,42, 1,35 và 1,22, giảm dần. Kiểm định LR toàn cục cho p = 0,048. Do đó H3 được báo cáo kèm logistic nhị phân.
- Phần dư mô hình hỗn hợp có độ lệch 0,20 và độ nhọn 0,18, tức gần chuẩn. ICC = 0,22. Kết quả GEE trùng với mô hình hỗn hợp.

## 3. Cỡ mẫu và lực kiểm định
Cỡ mẫu cố định (dữ liệu có sẵn, n = 597 có giai đoạn). Mức ý nghĩa α = 0,05 (hai phía), lực mục tiêu 1 − β = 0,80. Kết quả từ notebook 03:

| Giả thuyết | Cỡ ảnh hưởng | Lực đạt được |
|---|---|---|
| H1 (KW 7 nhóm, mô phỏng 2.000 lần) | Dịch 0,2 SD log thể tích | 0,38 |
| | Dịch 0,3 SD | 0,79 |
| | Dịch 0,5 SD (trung bình) | > 0,99 |
| H2 (đa tổn thương: 14,5% so với 8,2%) | Cohen h = 0,20 | 0,69 |
| | Cỡ ảnh hưởng nhỏ nhất phát hiện được với lực 0,80 | h = 0,23 |
| H3 (III–IV: 29,6% so với 22,4%) | Cohen h = 0,16 | 0,51 |

**Diễn giải:** H1 có lực rất cao với cỡ ảnh hưởng thực tế (ε² = 0,16). H2 và H3 **thiếu lực** với cỡ ảnh hưởng quan sát được: để đạt lực 0,80 cho H2 cần khoảng 388 người mỗi nhóm. Do đó, p > 0,05 ở H3 **không** có nghĩa là không có liên quan.

## 4. Phân tích thay thế và độ nhạy
1. Đơn vị phân tích: mức tổn thương (như bài báo gốc) so với mức bệnh nhân.
2. Đại diện thể tích: u lớn nhất (chính), tổng thể tích, tổn thương thứ nhất.
3. Loại 53 nốt (chỉ giữ khối u).
4. Gộp 7 giai đoạn thành 4.
5. Mô hình hỗn hợp so với GEE.
6. Logistic thứ bậc so với logistic nhị phân theo ngưỡng.
7. Đánh giá mô hình: AUROC biểu kiến, AUROC hiệu chỉnh lạc quan bằng bootstrap 300 lần, và AUROC kiểm định chéo 10 lần lặp 20 lần.

## 5. Kiểm soát so sánh bội
- 21 cặp hậu kiểm Dunn được hiệu chỉnh bằng phương pháp Holm.
- H1, H1b, H3, H4 là giả thuyết xác nhận đặt trước. H2 là thăm dò, không hiệu chỉnh, và được diễn giải thận trọng.
- Các phân tích độ nhạy không dùng để chọn kết quả; tất cả đều được báo cáo.

## 6. Dữ liệu khuyết
Phân tích ca đầy đủ (complete-case) cho mô hình đa biến, n = 593. Lý do: khuyết < 2%, và cơ chế khuyết của mô học nhiều khả năng là MCAR (xem `docs/02`).

## 7. Phần mềm
Python 3.13: pandas, SciPy (kruskal, mannwhitneyu, chi2_contingency, shapiro, levene, spearmanr), scikit-posthocs (posthoc_dunn), statsmodels (OrderedModel, MixedLM, GEE, Logit, NormalIndPower), scikit-learn (roc_auc_score, calibration_curve).
