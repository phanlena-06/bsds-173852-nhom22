# 07. Đánh giá đạo đức nghiên cứu (Ethical Review)

## 1. Quyền riêng tư và bảo mật (Privacy)
| Kiểm tra | Kết quả |
|---|---|
| Nguồn dữ liệu và đồng thuận | NLST được hội đồng đạo đức (IRB) của từng cơ sở phê duyệt, và người tham gia ký đồng thuận. NLSTseg được công bố công khai theo CC BY 4.0 trên TCIA và Zenodo |
| Định danh trực tiếp (18 định danh PHI theo HIPAA Safe Harbor) | **Không có**: không có tên, địa chỉ, số điện thoại hay ngày sinh. Ngày chụp đã được dời về 02/01 của năm (1999–2001); tuổi nằm trong khoảng 55–74 (không có tuổi > 89) |
| Định danh gián tiếp | `ID` là mã nghiên cứu NLST, chỉ liên kết được qua NCI CDAS khi có thoả thuận sử dụng dữ liệu (DUA). DICOM UID là định danh của ảnh. Nguy cơ tái định danh: rất thấp |
| Ảnh CT | **Không** đưa vào repo. Dự án chỉ dùng bảng thể tích |
| Mã nguồn | Đã rà soát: không có khoá API, mật khẩu hay đường dẫn cá nhân trong notebook. `.gitignore` loại `.env` |
| Phê duyệt đạo đức cho nghiên cứu này | Phân tích thứ cấp dữ liệu công khai đã ẩn danh, nên thường được miễn xét duyệt. Nhóm cần **xác nhận với giảng viên** liệu có cần hội đồng đạo đức của trường xem xét hay không |

## 2. Công bằng và thiên kiến (Fairness & Bias)
**Hiệu năng theo phân nhóm** (mô hình đầy đủ, dự đoán CV, ngưỡng Youden; `reports/tables/05_subgroup_fairness.csv`):

| Phân nhóm | n | Tỷ lệ III–IV | AUROC [KTC 95%] | Độ nhạy | Độ đặc hiệu |
|---|---|---|---|---|---|
| Nam | 346 | 28,6% | 0,75 [0,69–0,81] | 0,68 | 0,73 |
| Nữ | 247 | 23,5% | 0,78 [0,71–0,85] | 0,62 | 0,86 |
| < 65 tuổi | 330 | 26,1% | 0,77 [0,72–0,83] | 0,64 | 0,83 |
| ≥ 65 tuổi | 263 | 27,0% | 0,77 [0,70–0,84] | 0,68 | 0,72 |
| Đang hút | 331 | 29,6% | 0,74 [0,68–0,81] | 0,67 | 0,71 |
| Đã bỏ | 262 | 22,5% | 0,81 [0,73–0,87] | 0,63 | 0,87 |
| Máy GE | 324 | 28,1% | 0,75 [0,69–0,81] | 0,60 | 0,77 |
| Máy Siemens | 186 | 22,0% | 0,79 [0,69–0,88] | 0,71 | 0,83 |
| Máy Philips | 41 | 41,5% | 0,75 [0,58–0,88] | 0,76 | 0,54 |
| Máy Toshiba | 42 | 19,0% | 0,82 [0,63–0,96] | 0,75 | 0,82 |

**Nhận định:**
- KTC 95% của AUROC chồng lấp ở mọi phân nhóm, nên không có bằng chứng mô hình kém hơn rõ rệt ở nhóm nào.
- **Độ nhạy ở nữ thấp hơn nam** (0,62 so với 0,68), và ở người đã bỏ thuốc thấp hơn người đang hút. Nếu dùng một ngưỡng chung, nữ giới bị bỏ sót bệnh muộn nhiều hơn. Cần cân nhắc hiệu chuẩn hoặc chọn ngưỡng theo nhóm nếu phát triển tiếp.
- **Máy Philips**: độ đặc hiệu chỉ 0,54, phù hợp với phát hiện Philips đo thể tích lớn gấp 2,0 lần (notebook 04). Đây là thiên kiến thiết bị.
- **Không đánh giá được** công bằng theo chủng tộc hay sắc tố da: 92,7% mẫu là người da trắng, và các nhóm khác < 25 người. Cũng không có dữ liệu vùng miền hay thu nhập.
- **Thiên kiến chọn mẫu**: mẫu chỉ gồm người hút thuốc nặng, 55–74 tuổi, ở Mỹ, tham gia thử nghiệm, và có ung thư được phân đoạn. Kết quả **không áp dụng** cho người chưa từng hút thuốc (phần lớn ung thư phổi ở nữ giới châu Á), cũng không áp dụng trực tiếp cho dân số Việt Nam.

## 3. An toàn triển khai (Safety & Deployment Risks)
- Mô hình **chỉ là công cụ nghiên cứu**. Nếu phát triển thành CDSS, vai trò hợp lý là *gợi ý ưu tiên đánh giá giai đoạn*, có bác sĩ giám sát (human-in-the-loop). Mô hình **không** tự động xếp giai đoạn và **không** thay thế đánh giá TNM, PET-CT hay sinh thiết.
- Rủi ro lớn nhất là âm tính giả (bỏ sót 34% ca muộn ở ngưỡng Youden; xem `docs/06`). Vì vậy kết quả "nguy cơ thấp" không được dùng để bỏ qua bước đánh giá giai đoạn chuẩn.
- Thể tích phụ thuộc hãng máy và quy trình tái tạo ảnh. Trước khi dùng ở cơ sở khác, cần chuẩn hoá (ví dụ ComBat) và kiểm định ngoài.
- Phát hiện "hút thuốc liên quan với đa tổn thương" là kết quả **thăm dò** từ thiết kế cắt ngang. Không được truyền thông như quan hệ nhân quả, dù thông điệp cai thuốc vẫn đúng dựa trên bằng chứng khác.
