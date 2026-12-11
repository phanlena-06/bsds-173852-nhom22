# Sổ đăng ký tuyên bố khoa học (Claim Register)

Nguyên tắc: **không có tuyên bố nào đứng một mình**. Mỗi kết luận trong báo cáo (`reports/`) đều có mã `C-xx` ở đây, kèm bằng chứng (notebook, bảng, hình hoặc trích dẫn) và mức độ tin cậy.

Loại tuyên bố: **X** = xác nhận (giả thuyết đặt trước), **T** = thăm dò, **M** = mô tả, **P** = phương pháp/so sánh với bài báo gốc.

| Mã | Tuyên bố | Loại | Bằng chứng | Mức độ tin cậy |
|---|---|---|---|---|
| C-01 | Kết quả tái lập khớp chính xác trung vị thể tích theo giai đoạn trong Bảng 4 của bài báo gốc (mức tổn thương) | P | `02_eda.ipynb` → `reports/tables/02_table2_volume_by_stage.csv`; Chen 2025 [1] Bảng 4 | Khớp 7/7 trung vị (ví dụ IA 0,94; IIIA 3,19; IV 2,63 cm³) |
| C-02 | Bài báo gốc phân tích sai đơn vị: 71/605 bệnh nhân góp 2–7 tổn thương, nên các quan sát không độc lập | P | `01_cleaning.ipynb` mục 1; `04_models.ipynb` (ICC) | ICC = 0,22 (tổn thương cùng BN tương quan) |
| C-03 | Thể tích u lớn nhất khác biệt theo 7 giai đoạn ở mức bệnh nhân | X (H1) | `03_inference.ipynb` → `03_kruskal_wallis.csv` | H = 98,02; df = 6; p = 6,5 × 10⁻¹⁹; ε² = 0,164 [KTC 95%: 0,121–0,237]; lực > 0,99 với hiệu ứng trung bình |
| C-04 | Phân tích đúng đơn vị làm cỡ hiệu ứng tăng gần gấp đôi so với cách của bài báo gốc | P | `03_kruskal_wallis.csv` | ε² 0,092 [0,061–0,146] so với 0,164 [0,121–0,237] |
| C-05 | Kết luận H1 vững qua mọi phân tích độ nhạy (tổng thể tích, tổn thương thứ nhất, loại nốt, gộp 4 giai đoạn) | X | `03_kruskal_wallis.csv` | Tất cả p < 10⁻¹¹; ε² 0,105–0,178 |
| C-06 | Khác biệt chủ yếu nằm giữa giai đoạn IA và các giai đoạn sau; không có cặp nào từ IB trở đi khác biệt có ý nghĩa | X | `03_dunn_holm.csv` | IA–IB p = 5,4 × 10⁻⁸; IA–IIIA p = 1,5 × 10⁻⁸; IA–IV p = 8,1 × 10⁻¹²; IA–IIB p = 0,96; 15 cặp còn lại p (Holm) ≥ 0,33 |
| C-07 | Thể tích tăng đơn điệu theo giai đoạn | X | `03_spearman.csv` | ρ = 0,39 [KTC 95%: 0,31–0,46]; p < 10⁻²¹ |
| C-08 | Ở mức tổn thương, trung vị giai đoạn IV (2,6 cm³) bị kéo xuống bởi các tổn thương phụ; ở mức bệnh nhân là 6,1 cm³, cao nhất trong các nhóm | P | `02_table2_volume_by_stage.csv`; Hình 1 | Mô tả (trung vị) |
| C-09 | Log thể tích liên quan độc lập với giai đoạn sau hiệu chỉnh mô học, tuổi, giới, hút thuốc | X (H1b) | `04_models.ipynb` → `04_ordinal_logit.csv` | OR = 1,58 [1,40–1,77]; p = 4,8 × 10⁻¹⁴; n = 593; giả định PO đạt với biến này (OR 1,59/1,63/1,61) |
| C-10 | Ung thư tế bào nhỏ có odds giai đoạn cao hơn rất nhiều so với biểu mô tuyến | X | `04_ordinal_logit.csv` | OR = 12,0 [6,1–23,7]; p < 10⁻¹²; KTC rộng do chỉ 39 ca |
| C-11 | Người đang hút thuốc có xu hướng ở giai đoạn cao hơn, nhưng **chưa đạt ý nghĩa thống kê** và nghiên cứu **thiếu lực** cho câu hỏi này | X (H3) | `04_ordinal_logit.csv`; `04_mediation.csv` (logistic nhị phân); `03_power_smoking_stage.csv`; Zhu 2024 [20] | OR thứ bậc 1,37 [0,96–1,95], p = 0,085; OR nhị phân III–IV 1,30 [0,86–1,96], p = 0,21; lực = 0,51 |
| C-12 | Người đang hút thuốc **không** có khối u lớn hơn người đã bỏ thuốc | X | `02_table1.csv`; `04_mediation.csv` | Trung vị 1,68 so với 1,64 cm³, Mann-Whitney p = 0,90; β log thể tích = −0,04 [−0,29 đến 0,21] |
| C-13 | Người đang hút thuốc có tỷ lệ đa tổn thương cao gần gấp đôi | T (H2) | `02_table1.csv`; `04_mediation.csv` | 14,5% so với 8,2%, χ² p = 0,023; OR hiệu chỉnh = 2,05 [1,18–3,56], p = 0,011; lực = 0,69 |
| C-14 | Đa tổn thương liên quan mạnh với giai đoạn III–IV, độc lập với thể tích | T | `04_mediation.csv` | OR = 3,39 [1,89–6,09]; p = 4,5 × 10⁻⁵ |
| C-15 | Liên quan giữa hút thuốc và giai đoạn muộn **không** đi qua thể tích u, nhưng **có thể** đi qua đa tổn thương | T | `04_mediation.csv` | a×b qua thể tích = −0,02 [−0,15 đến 0,11]; qua đa tổn thương = 0,88 [0,18–1,99] (bootstrap 1.000, seed 42). Chỉ cho biết hướng; thiết kế cắt ngang, không suy luận nhân quả |
| C-16 | Thể tích đo trên máy Philips lớn gấp khoảng 2 lần máy GE sau hiệu chỉnh giai đoạn, mô học và loại tổn thương | T | `04_models.ipynb` → `04_mixed_model.csv`; GEE cùng notebook | Tỷ số = 2,01 [1,26–3,21]; p = 0,004; n = 41 BN Philips |
| C-17 | Nốt có thể tích bằng khoảng 0,37 lần khối u; biểu mô vảy lớn hơn biểu mô tuyến khoảng 1,5 lần | M | `04_mixed_model.csv` | 0,37 [0,24–0,58]; 1,52 [1,11–2,08] |
| C-18 | Mô hình đầy đủ phân biệt giai đoạn I–II với III–IV ở mức khá, tốt hơn mô hình chỉ dùng thể tích | X (H4) | `05_evaluation.ipynb` → `05_discrimination.csv`; Hình 2A | AUROC (CV) 0,771 [0,723–0,815] so với 0,698 [0,644–0,751]; AUROC hiệu chỉnh lạc quan 0,775 |
| C-19 | Mô hình được hiệu chuẩn tốt trong quần thể NLST | X | `05_calibration.csv`; Hình 2B | Độ dốc 0,92 [0,76–1,10]; hệ số chặn ≈ 0; Brier 0,147 so với 0,195 của mô hình rỗng |
| C-20 | Mô hình **không phù hợp** làm công cụ loại trừ giai đoạn muộn | X | `05_threshold_metrics.csv` | Ngưỡng Youden: độ nhạy 0,66 [0,58–0,73], bỏ sót 54/157 ca; ở độ nhạy 0,90, độ đặc hiệu chỉ còn 0,30 |
| C-21 | Không có bằng chứng mô hình hoạt động kém rõ rệt theo giới, tuổi hay hút thuốc; nhưng độ nhạy ở nữ thấp hơn nam | T | `05_subgroup_fairness.csv` | AUROC nam 0,75 [0,69–0,81], nữ 0,78 [0,71–0,85]; độ nhạy 0,68 so với 0,62 |
| C-22 | Bài báo gốc có số liệu bất nhất với dữ liệu (606 so với 605 BN; "hơn hai tổn thương"; tối đa 5 so với 7 tổn thương/BN) | P | `01_cleaning.ipynb`; Chen 2025 [1] | Đối chiếu trực tiếp; 2 BN có 7 tổn thương |
| C-23 | Ở thang gốc, thể tích không chuẩn và phương sai không đồng nhất; phương pháp phi tham số là phù hợp | M | `02_eda.ipynb` → `02_assumptions_*.csv` | Shapiro p < 0,001 ở cả 7 nhóm; Levene p < 0,001 |
