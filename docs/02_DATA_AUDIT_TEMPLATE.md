# 02. Kiểm toán dữ liệu (Data Audit)

Mọi số liệu dưới đây được tạo lại bằng `notebooks/01_cleaning.ipynb` (bảng `reports/tables/01_*.csv`).

## 1. Danh mục dữ liệu (Dataset Inventory)
| Tệp | Định dạng | Dung lượng | N (bản ghi) | p (biến) | Ghi chú |
|---|---|---|---|---|---|
| `data/raw/Tong_hop_dataset_1_Table.xlsx` – sheet `Data_BenhNhan` | XLSX | 169 KB (cả tệp) | 605 | 23 | Mức bệnh nhân |
| `data/raw/Tong_hop_dataset_1_Table.xlsx` – sheet `Data_Khoi_u` | XLSX | (cùng tệp) | 715 | 15 | Mức tổn thương (662 khối u, 53 nốt) |
| sheet `Tong_quan`, `Thong_ke`, `Tu_dien_du_lieu`, `Luu_y_chat_luong` | XLSX | (cùng tệp) | – | – | Tài liệu mô tả do nhóm tổng hợp |
| `data/processed/patient_level.csv` | CSV (UTF-8) | ~70 KB | 605 | 24 | Sinh bởi notebook 01 |
| `data/processed/lesion_level.csv` | CSV (UTF-8) | ~80 KB | 715 | 15 | Sinh bởi notebook 01 |

Tệp Excel thô do nhóm tổng hợp từ các bảng `Image`, `Patient`, `Label` của NLSTseg. Ảnh CT DICOM và mặt nạ phân đoạn **không** nằm trong repo; dự án chỉ dùng thông tin dạng bảng.

## 2. Nguồn gốc và cấp phép (Provenance & Licensing)
| Mục | Nội dung |
|---|---|
| Nguồn gốc | Ảnh LDCT của National Lung Screening Trial (NLST, NCI, 2002–2004), lưu tại The Cancer Imaging Archive (TCIA). Nhãn phân đoạn do Chen và cs. (2025) thực hiện thủ công, đối chiếu với báo cáo giải phẫu bệnh. |
| Định danh | Bài báo: doi:10.1038/s41597-025-05742-x. Dữ liệu: Zenodo doi:10.5281/zenodo.14838349 |
| Giấy phép | Creative Commons Attribution 4.0 (CC BY 4.0): được chia sẻ lại và sửa đổi nếu trích dẫn nguồn |
| Ẩn danh hoá | Đã ẩn danh từ nguồn: ID là mã NLST, ngày chụp được dời về 02/01 của năm 1999–2001, không có tên, địa chỉ hay ngày sinh. DICOM UID là định danh của ảnh, không phải của người. |
| Đạo đức gốc | NLST được hội đồng đạo đức của từng cơ sở phê duyệt; người tham gia đã ký đồng thuận (xem `docs/07`) |

## 3. Đánh giá tuân thủ FAIR
| Nguyên tắc | Đánh giá | Mức |
|---|---|---|
| **Findable** | Có DOI cho bài báo và bộ dữ liệu (Zenodo); có trên TCIA | Đạt |
| **Accessible** | Tải tự do qua HTTPS, không cần đăng ký. Dữ liệu lâm sàng đầy đủ của NLST (bao-năm, sống còn) phải xin qua NCI CDAS | Đạt một phần |
| **Interoperable** | Ảnh DICOM (chuẩn mở); nhãn và bảng ở dạng XLSX. Mã hoá biến (gender, cigsmok, race, labels_type) không kèm bảng mã, phải tra từ điển NLST | Đạt một phần |
| **Reusable** | Có giấy phép rõ ràng (CC BY 4.0) và bài báo mô tả. Thiếu: siêu dữ liệu về hệ AJCC 6/7 cho từng ca, định nghĩa `labels_type`, độ đồng thuận giữa người đánh dấu | Đạt một phần |

## 4. Chất lượng và dữ liệu khuyết
### 4.1. Tính toàn vẹn
Đã kiểm tra trong notebook 01 và **đạt tất cả**: ID duy nhất; hai bảng khớp ID 100%; `NumTumors`, `MaxTumorVol_cm3`, `TotalTumorVol_cm3` khớp khi tính lại từ bảng tổn thương; `Stage` khớp giữa hai bảng.

### 4.2. Dữ liệu khuyết
| Biến | n khuyết | Tỷ lệ | Cơ chế khuyết (nhận định) | Xử lý |
|---|---|---|---|---|
| `de_type`, `de_typecode` | 4/605 | 0,66% | Nhiều khả năng **MCAR** (lỗi ghi nhận hành chính; 4 ca không khác biệt về tuổi, giai đoạn, thể tích) | Phân tích ca đầy đủ trong mô hình đa biến; tỷ lệ quá nhỏ để nhập liệu bội |
| `Stage` = "Unknown" hoặc "Carcinoid, cannot be assessed" | 8/605 | 1,3% | **MNAR** có thể xảy ra: không xếp được giai đoạn vì bản chất bệnh (carcinoid) hoặc thiếu thông tin | Loại khỏi phân tích theo giai đoạn (597 còn lại); báo cáo riêng trong Bảng 1 |
| Các biến còn lại | 0 | 0% | – | – |

Cỡ mẫu cho mô hình đa biến: 593 bệnh nhân (loại 12 = 8 không có giai đoạn + 4 khuyết mô học).

### 4.3. Ngoại lai và nhiễu kỹ thuật
| Phát hiện | Giá trị | Nhận định và xử lý |
|---|---|---|
| Thể tích lệch phải rất mạnh | 0,03–372,21 cm³; trung bình gấp 5,6 lần trung vị | Là khối u thật (giai đoạn muộn), không phải lỗi. Giữ nguyên; dùng phương pháp phi tham số và biến đổi log |
| Ngoại lai 1,5×IQR | 86 tổn thương ở thang gốc, chỉ 9 ở thang log | Thang log phù hợp cho mô hình |
| Độ dày lát cắt > 2,5 mm | 3 bệnh nhân | Đưa độ dày lát cắt vào mô hình hỗn hợp làm biến hiệu chỉnh |
| Sai lệch giữa hãng máy | Philips đo thể tích lớn gấp 2,0 lần GE sau hiệu chỉnh (notebook 04) | Nhiễu thiết bị/tái tạo ảnh hoặc khác biệt dân số theo cơ sở; ghi là hạn chế |
| SeriesInstanceUID trùng | 3 cặp | Chưa rõ nguyên nhân; không ảnh hưởng phân tích dạng bảng |
| `Mark_labels = 1` bị lặp | 1 bệnh nhân | Lấy tổn thương đầu tiên theo thứ tự |
| Mã hoá mơ hồ | `cigsmok` bị ghi nhầm trong từ điển Excel gốc là "có/không" | Đã đính chính theo NLST: 1 = đang hút, 0 = đã bỏ |
| Phân loại mô học | 28 nhãn ICD-O-3, cần gộp | Gộp 4 nhóm; *adenosquamous* xếp vào NSCLC khác |
| Hệ xếp giai đoạn trộn lẫn | 16 ca theo AJCC 6 (chỉ in đậm trong bài báo) | Không tách được; ghi là hạn chế |
| Mất cân bằng | Giai đoạn IA chiếm 52,8%; IIB có 18 ca, IIIB có 15 ca | Báo cáo thêm phân tích gộp 4 giai đoạn |
