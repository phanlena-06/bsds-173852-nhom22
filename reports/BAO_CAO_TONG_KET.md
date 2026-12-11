# Phân tích vai trò của đa tổn thương và thể tích khối u 3D trong mối liên quan giữa hút thuốc và giai đoạn ung thư phổi

**Báo cáo tổng kết cuối kỳ** · Phan Thị Lê Na, Lê Thị Yến Vy · 12/2026

> Mọi số liệu được sinh bởi `notebooks/01–05` (seed 42). Mã `[C-xx]` trỏ tới [`claims/CLAIM_REGISTER.md`](../claims/CLAIM_REGISTER.md).

## Tóm tắt
**Mục tiêu.** Đánh giá thể tích khối u 3D và tình trạng đa tổn thương trong mối liên quan giữa hút thuốc và giai đoạn ung thư phổi, đồng thời đánh giá lại phân tích thể tích theo giai đoạn của bài báo gốc NLSTseg.

**Phương pháp.** Nghiên cứu cắt ngang, phân tích thứ cấp 605 bệnh nhân và 715 tổn thương của NLSTseg. Các phương pháp gồm:
- Kruskal-Wallis ở mức bệnh nhân, kèm hậu kiểm Dunn–Holm và ε² có KTC 95% bootstrap;
- hồi quy logistic thứ bậc;
- mô hình hỗn hợp tuyến tính;
- phân tích trung gian bằng bootstrap;
- mô hình dự đoán, đánh giá bằng AUROC, hiệu chuẩn và kiểm định chéo.

**Kết quả.**
- Tái lập khớp Bảng 4 của bài báo gốc [C-01].
- Ở mức bệnh nhân, thể tích khác biệt theo giai đoạn: H = 98,0; p < 0,001; ε² = 0,16, gần gấp đôi so với cách phân tích của bài báo (0,09) [C-03, C-04].
- Thể tích liên quan độc lập với giai đoạn: OR 1,58 (1,40–1,77) [C-09].
- Người đang hút thuốc không có khối u lớn hơn [C-12], nhưng có tỷ lệ đa tổn thương cao gấp đôi: OR 2,05 (1,18–3,56) [C-13]. Đa tổn thương liên quan với giai đoạn III–IV: OR 3,39 [C-14].
- Mô hình dự đoán giai đoạn muộn đạt AUROC 0,77 (0,72–0,82) và được hiệu chuẩn tốt [C-18, C-19].

**Kết luận.** Thể tích 3D liên quan độc lập với giai đoạn. Mối liên quan giữa hút thuốc và giai đoạn muộn (OR 1,37; chưa có ý nghĩa thống kê, lực 0,51) không đi qua kích thước u mà có thể đi qua đa tổn thương. Phát hiện này mang tính thăm dò.

## 1. Đặt vấn đề
Xem [`docs/01`](../docs/01_CLINICAL_QUESTION_TEMPLATE.md) (bối cảnh, PECO, giả thuyết) và [`docs/03`](../docs/03_LITERATURE_REVIEW_TEMPLATE.md) (tổng quan y văn, ma trận bằng chứng).

## 2. Phương pháp
- Dữ liệu và kiểm toán chất lượng: xem [`docs/02`](../docs/02_DATA_AUDIT_TEMPLATE.md).
- Kế hoạch phân tích (biến số, giả định, lực kiểm định, phân tích độ nhạy): xem [`docs/05`](../docs/05_STATISTICAL_ANALYSIS_PLAN.md).
- Đánh giá mô hình: xem [`docs/06`](../docs/06_MODEL_EVALUATION_TEMPLATE.md).
- Mẫu phân tích theo giai đoạn: 597 bệnh nhân (loại 8 ca không xếp được giai đoạn). Mô hình đa biến: 593 bệnh nhân (loại thêm 4 ca khuyết mô học).

## 3. Kết quả
### 3.1. Đặc điểm mẫu (Bảng 1, `reports/tables/02_table1.csv`)
| Đặc điểm | Đã bỏ thuốc (n = 268) | Đang hút (n = 337) | p |
|---|---|---|---|
| Tuổi, trung vị (Q1–Q3) | 64 (60–68) | 63 (59–68) | 0,044 |
| Nữ, n (%) | 112 (41,8) | 142 (42,1) | 1,00 |
| Biểu mô tuyến / vảy / tế bào nhỏ / NSCLC khác, % | 62,2 / 18,4 / 5,2 / 14,2 | 51,5 / 22,2 / 7,5 / 18,9 | 0,069 |
| Giai đoạn I / II / III / IV, % | 68,4 / 9,1 / 12,2 / 10,3 | 59,3 / 11,1 / 16,8 / 12,9 | 0,14 |
| Đa tổn thương (≥ 2), n (%) | 22 (8,2) | 49 (14,5) | 0,023 |
| Thể tích u lớn nhất, cm³, trung vị (Q1–Q3) | 1,64 (0,68–4,75) | 1,68 (0,61–5,48) | 0,90 |

### 3.2. Thể tích theo giai đoạn (H1)
| Phân tích | n | H | p | ε² [KTC 95%] |
|---|---|---|---|---|
| Mức tổn thương (như bài báo gốc) | 705 | 64,98 | 4,4 × 10⁻¹² | 0,092 [0,061–0,146] |
| Mức tổn thương, loại nốt | 653 | 76,65 | 1,8 × 10⁻¹⁴ | 0,118 [0,084–0,178] |
| **Mức bệnh nhân, u lớn nhất (chính)** | **597** | **98,02** | **6,5 × 10⁻¹⁹** | **0,164 [0,121–0,237]** |
| Mức bệnh nhân, tổng thể tích | 597 | 106,26 | 1,2 × 10⁻²⁰ | 0,178 [0,134–0,249] |
| Mức bệnh nhân, tổn thương thứ nhất | 597 | 78,99 | 5,8 × 10⁻¹⁵ | 0,133 [0,091–0,198] |
| Mức bệnh nhân, gộp 4 giai đoạn | 597 | 62,62 | 1,6 × 10⁻¹³ | 0,105 [0,061–0,166] |

Theo hậu kiểm Dunn–Holm, giai đoạn IA khác với IB, IIA, IIIA, IIIB và IV, nhưng không khác với IIB. Không có cặp nào từ IB trở đi khác biệt có ý nghĩa [C-06]. Tương quan Spearman ρ = 0,39 (0,31–0,46) [C-07].

![Hình 1](figures/hinh1_boxplot_the_tich_theo_giai_doan.png)
*Hình 1. Thể tích theo giai đoạn (thang log). A: mức tổn thương như bài báo gốc; B: mức bệnh nhân.*

### 3.3. Mô hình đa biến (H1b, H3)
| Biến (logistic thứ bậc, n = 593) | OR [KTC 95%] | p |
|---|---|---|
| Log thể tích u lớn nhất | 1,58 [1,40–1,77] | < 0,001 |
| Đang hút thuốc | 1,37 [0,96–1,95] | 0,085 |
| Nữ | 0,83 [0,57–1,20] | 0,32 |
| Tuổi (mỗi 10 năm) | 1,26 [0,91–1,74] | 0,17 |
| Tế bào nhỏ (so với tuyến) | 12,04 [6,11–23,74] | < 0,001 |
| NSCLC khác | 1,98 [1,23–3,18] | 0,005 |
| Biểu mô vảy | 0,89 [0,56–1,41] | 0,62 |

Theo mô hình hỗn hợp ở mức tổn thương (ICC = 0,22), máy Philips đo thể tích lớn gấp 2,01 lần (1,26–3,21) so với máy GE [C-16].

### 3.4. Phân tích trung gian (H2, thăm dò)
| Đường | Ước lượng [KTC 95%] |
|---|---|
| Hút thuốc → log thể tích (β) | −0,04 [−0,29 đến 0,21] |
| Hút thuốc → đa tổn thương (OR) | 2,05 [1,18–3,56] |
| Đa tổn thương → III–IV (OR) | 3,39 [1,89–6,09] |
| Gián tiếp qua thể tích (a×b, log-odds) | −0,02 [−0,15 đến 0,11] |
| Gián tiếp qua đa tổn thương (a×b, log-odds) | 0,88 [0,18–1,99] |

### 3.5. Đánh giá mô hình dự đoán (H4)
- AUROC (kiểm định chéo): mô hình đầy đủ 0,771 [0,723–0,815], mô hình chỉ dùng thể tích 0,698 [0,644–0,751].
- AUPRC của mô hình đầy đủ: 0,64, so với tỷ lệ nền 0,26.
- Độ dốc hiệu chuẩn: 0,92 [0,76–1,10].
- Tại ngưỡng Youden: độ nhạy 0,66, độ đặc hiệu 0,78.

![Hình 2](figures/hinh2_roc_hieu_chuan.png)
*Hình 2. A: đường ROC; B: đường cong hiệu chuẩn (dự đoán ngoài mẫu).*

## 4. Bàn luận
**So sánh với bài báo gốc.**
- Bài báo gốc phân tích trên 715 tổn thương (vi phạm giả định độc lập) và không báo cáo H, p hay cỡ hiệu ứng [C-02].
- Hướng kết luận của bài báo vẫn đúng, nhưng bài báo đánh giá thấp độ lớn của khác biệt [C-04].
- Bài báo cũng mô tả sai xu hướng ở giai đoạn IV: trung vị 2,6 cm³ ở mức tổn thương thành 6,1 cm³ ở mức bệnh nhân [C-08].
- Bài báo còn một số số liệu không khớp với dữ liệu [C-22].

**Diễn giải lâm sàng.**
- Thể tích chỉ phân biệt rõ giai đoạn IA (T1) với các giai đoạn sau. Điều này phù hợp với TNM, vì giai đoạn III–IV chủ yếu do hạch (N) và di căn (M) quyết định.
- Người đang hút thuốc không có u lớn hơn nhưng có nhiều tổn thương hơn. Kết quả này gợi ý hút thuốc thúc đẩy bệnh đa ổ hoặc lan rộng, hơn là làm khối u lớn nhanh, phù hợp với khác biệt sinh học phân tử đã biết [13, 14].
- Mô hình dự đoán không đủ để thay thế đánh giá giai đoạn, vì bỏ sót 34% ca muộn [C-20].

**Hạn chế:** xem README mục 5 và `docs/06`, `docs/07`.

## 5. Kết luận
1. Thể tích u 3D liên quan độc lập với giai đoạn ung thư phổi phát hiện qua sàng lọc.
2. Phân tích đúng đơn vị (bệnh nhân) là bắt buộc với dữ liệu nhiều tổn thương mỗi người.
3. Mối liên quan giữa hút thuốc và giai đoạn có thể đi qua đa tổn thương, không qua kích thước u (thăm dò). Cần kiểm định trên dữ liệu NLST đầy đủ có N, M và thời gian sống.

## Tài liệu tham khảo
Danh mục 21 tài liệu đã kiểm chứng: [`docs/03_LITERATURE_REVIEW_TEMPLATE.md`](../docs/03_LITERATURE_REVIEW_TEMPLATE.md), mục 2.
