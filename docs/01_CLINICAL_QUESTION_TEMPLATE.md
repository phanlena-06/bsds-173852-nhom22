# 01. Câu hỏi lâm sàng (Clinical Question)

**Đề tài:** Vai trò của thể tích khối u 3D và tình trạng đa tổn thương trong mối liên quan giữa hút thuốc và giai đoạn ung thư phổi phát hiện qua sàng lọc LDCT (bộ dữ liệu NLSTseg).

## 1. Bối cảnh (Background)
- Ung thư phổi là nguyên nhân tử vong do ung thư hàng đầu, chủ yếu vì bệnh thường được phát hiện muộn. Sàng lọc bằng CT liều thấp (LDCT) giảm 20% tử vong do ung thư phổi trong thử nghiệm NLST.
- Zhu và cs. (2024) cho thấy, trong NLST, người **đang hút thuốc** được chẩn đoán ở giai đoạn muộn hơn người đã bỏ thuốc. Tuy nhiên, nghiên cứu này không có dữ liệu hình ảnh nên chưa trả lời được **vì sao**: do khối u lớn hơn, hay do bệnh lan rộng hoặc đa ổ sớm hơn.
- NLSTseg (Chen và cs., 2025) cung cấp phân đoạn 3D ở mức pixel cho 605 bệnh nhân và 715 tổn thương, cho phép đo thể tích và đếm số tổn thương. Bài báo gốc chỉ so sánh thể tích theo giai đoạn bằng Kruskal-Wallis trên từng tổn thương. Cách làm này vi phạm giả định độc lập, vì 71 bệnh nhân có ≥ 2 tổn thương. Bài báo cũng không báo cáo H, p hay cỡ hiệu ứng.
- **Khoảng trống tri thức:** chưa có nghiên cứu nào dùng thể tích 3D của NLSTseg để giải thích mối liên quan giữa hút thuốc và giai đoạn bệnh.

## 2. Các bên liên quan (Stakeholders)
| Bên liên quan | Lợi ích / tác động |
|---|---|
| Bác sĩ chẩn đoán hình ảnh | Biết thể tích u 3D có giá trị gợi ý giai đoạn, và cần cảnh giác với bệnh nhân đa tổn thương |
| Bác sĩ hô hấp, ung bướu | Hiểu thêm về nguy cơ giai đoạn muộn ở người đang hút thuốc, từ đó ưu tiên cai thuốc trong chương trình sàng lọc |
| Bệnh nhân trong chương trình sàng lọc | Thông điệp cai thuốc dựa trên bằng chứng |
| Kỹ sư phát triển CAD/AI, kỹ sư thiết bị CT | Biết rằng thể tích đo được khác nhau giữa các hãng máy (Philips so với GE), nên cần chuẩn hoá trước khi huấn luyện mô hình |
| Nhà quản lý chương trình sàng lọc | Có cơ sở để ưu tiên nguồn lực cho nhóm nguy cơ cao |

## 3. Khung PECO
| Thành phần | Nội dung |
|---|---|
| **P** – Population | 605 người tham gia nhánh LDCT của NLST (55–74 tuổi, ≥ 30 bao-năm, Mỹ, 2002–2004), được chẩn đoán ung thư phổi và có phân đoạn khối u trong NLSTseg |
| **E** – Exposure | (1) Đang hút thuốc lúc tham gia; (2) đặc trưng hình ảnh: thể tích tổn thương lớn nhất (cm³, từ mặt nạ phân đoạn 3D) và số tổn thương (đa tổn thương ≥ 2) |
| **C** – Comparator | Người đã bỏ thuốc trong vòng 15 năm; bệnh nhân có 1 tổn thương; thể tích nhỏ hơn |
| **O** – Outcome | Giai đoạn AJCC 7 (7 mức hoặc gộp I < II < III < IV); giai đoạn muộn III–IV (nhị phân) |

## 4. Giả thuyết nghiên cứu
| # | Giả thuyết không (H0) | Giả thuyết đối (Ha) | Loại |
|---|---|---|---|
| H1 | Phân phối thể tích tổn thương lớn nhất giống nhau ở 7 giai đoạn | Ít nhất một giai đoạn có phân phối thể tích khác | Xác nhận (chính) |
| H1b | Sau hiệu chỉnh mô học, tuổi, giới và hút thuốc, log thể tích không liên quan với giai đoạn thứ bậc (OR = 1) | OR ≠ 1 | Xác nhận |
| H2 | Tình trạng hút thuốc không liên quan với thể tích u, cũng không liên quan với đa tổn thương | Có liên quan | Thăm dò |
| H3 | Đang hút thuốc không liên quan với giai đoạn III–IV (OR = 1) | OR ≠ 1 | Xác nhận (tái lập Zhu 2024) |
| H4 | Mô hình gồm thể tích, đa tổn thương và đặc điểm lâm sàng không phân biệt được giai đoạn I–II và III–IV tốt hơn ngẫu nhiên (AUROC = 0,5) | AUROC > 0,5 | Dự đoán |

## 5. Tác động kỳ vọng (Expected Impact)
- **Phương pháp:** chỉ ra và sửa lỗi đơn vị phân tích (lặp giả) trong bài báo dữ liệu gốc. Đây là bài học cho các nghiên cứu dùng dữ liệu nhiều tổn thương trên mỗi bệnh nhân.
- **Lâm sàng:** nếu hút thuốc liên quan với giai đoạn muộn qua cơ chế đa ổ chứ không qua kích thước u, thì bệnh nhân đang hút thuốc có nhiều tổn thương cần được đánh giá giai đoạn kỹ hơn, ví dụ bằng PET-CT.
- **Kỹ thuật:** cảnh báo sai lệch thể tích giữa các hãng máy khi dùng NLSTseg cho radiomics hoặc AI.
