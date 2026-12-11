# Từ điển dữ liệu (Data Dictionary)

Tên cột dưới đây khớp chính xác với tệp trong `data/processed/` do `notebooks/01_cleaning.ipynb` tạo ra. Mã hoá theo từ điển dữ liệu NLST (NCI CDAS).

> **Đính chính so với sheet `Tu_dien_du_lieu` trong tệp Excel gốc:** `cigsmok` là **tình trạng hút thuốc hiện tại** (1 = đang hút, 0 = đã bỏ thuốc), không phải "có/không hút thuốc". Mọi người tham gia NLST đều từng hút ít nhất 30 bao-năm; người đã bỏ thuốc là người bỏ trong vòng 15 năm.

## `data/processed/patient_level.csv` (605 dòng, 1 dòng = 1 bệnh nhân)

| Tên biến | Mô tả ý nghĩa y sinh | Kiểu dữ liệu | Đơn vị | Khoảng giá trị hợp lệ |
|---|---|---|---|---|
| ID | Mã bệnh nhân NLST (đã ẩn danh) | Nominal (khoá chính) | – | 100012–218510, duy nhất |
| gender | Giới tính (mã gốc NLST) | Nominal | – | 1 = nam, 2 = nữ |
| female | Biến giả nữ | Nominal (nhị phân) | – | 0, 1 |
| age | Tuổi lúc tham gia NLST | Continuous | năm | 55–74 |
| age10 | Tuổi chia 10 (dùng trong mô hình) | Continuous | 10 năm | 5,5–7,4 |
| race | Chủng tộc (mã NLST) | Nominal | – | 1 trắng, 2 da đen, 3 châu Á, 4 thổ dân Mỹ/Alaska, 5 thổ dân Hawaii/Thái Bình Dương, 6 nhiều chủng tộc, 99 không rõ |
| cigsmok | Tình trạng hút thuốc lúc tham gia (mã gốc) | Nominal (nhị phân) | – | 1 = đang hút, 0 = đã bỏ |
| current_smoker | Bản sao của `cigsmok` với tên rõ nghĩa | Nominal (nhị phân) | – | 0, 1 |
| Stage | Giai đoạn AJCC phiên bản 7 (16 BN theo AJCC 6, không đánh dấu được) | Ordinal | – | Stage IA, IB, IIA, IIB, IIIA, IIIB, IV; "Unknown, cannot be assessed"; "Carcinoid, cannot be assessed" |
| stage4 | Giai đoạn gộp 4 mức | Ordinal | – | I, II, III, IV; trống nếu không xác định (8 BN) |
| stage_ord | Mã số của `stage4` | Ordinal | – | 0–3 |
| advanced | Giai đoạn muộn (III–IV) | Nominal (nhị phân) | – | 0, 1; trống nếu không xác định |
| de_type | Loại mô bệnh học (ICD-O-3, văn bản) | Nominal | – | 28 giá trị; khuyết ở 4 BN |
| histo | Mô học gộp 4 nhóm | Nominal | – | Adeno, Squamous, SCLC, OtherNSCLC; trống nếu `de_type` khuyết |
| manufacturer | Hãng máy CT | Nominal | – | GE, SIEMENS, TOSHIBA, PHILIPS |
| SliceThickness_mm | Độ dày lát cắt | Continuous | mm | 0,62–3,53 |
| kvp | Điện áp ống phát tia | Ordinal | kV | 120, 140 |
| NumTumors | Số tổn thương được phân đoạn | Discrete | tổn thương | 1–7 |
| multi_lesion | Đa tổn thương (≥ 2) | Nominal (nhị phân) | – | 0, 1 |
| MaxTumorVol_cm3 | Thể tích tổn thương lớn nhất | Continuous | cm³ | 0,03–372,21 |
| TotalTumorVol_cm3 | Tổng thể tích các tổn thương | Continuous | cm³ | 0,03–423,28 |
| firstvol | Thể tích tổn thương được đánh số 1 | Continuous | cm³ | 0,03–372,21 |
| log_maxvol | ln(MaxTumorVol_cm3) | Continuous | ln(cm³) | −3,5 đến 5,9 |
| log_totvol | ln(TotalTumorVol_cm3) | Continuous | ln(cm³) | −3,5 đến 6,1 |

## `data/processed/lesion_level.csv` (715 dòng, 1 dòng = 1 tổn thương)

| Tên biến | Mô tả ý nghĩa y sinh | Kiểu dữ liệu | Đơn vị | Khoảng giá trị hợp lệ |
|---|---|---|---|---|
| ID | Mã bệnh nhân (khoá ngoại tới `patient_level.csv`) | Nominal | – | như trên |
| Mark_labels | Số thứ tự tổn thương trong bệnh nhân | Ordinal | – | 1–7 |
| labels_type | Loại nhãn gốc NLSTseg | Nominal | – | 1 = khối u, 2 = nốt |
| nodule | Biến giả nốt | Nominal (nhị phân) | – | 0, 1 |
| Stage, stage4 | Như bảng bệnh nhân | Ordinal | – | như trên |
| Tumor_Vol_cm3 | Thể tích tổn thương từ mặt nạ phân đoạn 3D | Continuous | cm³ | 0,03–372,21 |
| log_vol | ln(Tumor_Vol_cm3) | Continuous | ln(cm³) | −3,5 đến 5,9 |
| Lung_loc | Vị trí giải phẫu | Nominal | – | 12 giá trị (thùy trên phải, …) |
| SliceThickness_mm | Độ dày lát cắt | Continuous | mm | 0,62–3,53 |
| current_smoker, female, age10, histo, manufacturer | Sao chép từ bảng bệnh nhân | – | – | như trên |
