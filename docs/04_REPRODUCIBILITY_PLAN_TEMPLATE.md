# 04. Kế hoạch đảm bảo tính tái lập (Reproducibility Plan)

## 1. Quản lý kho lưu trữ và phiên bản
| Hạng mục | Quy ước |
|---|---|
| Nhánh | `main` được bảo vệ, không push trực tiếp. Nhánh tính năng đặt tên `<loai>/<mo-ta-ngan>`, ví dụ `analysis/kruskal-patient-level`, `docs/sap`, `fix/cigsmok-coding` |
| Commit | Dạng `<loai>: <mô tả>` với loại ∈ {`data`, `analysis`, `docs`, `fix`, `refactor`}, ví dụ `fix: đính chính mã hoá cigsmok trong từ điển dữ liệu` |
| Pull Request | Mọi thay đổi qua PR, có ít nhất 1 thành viên khác review. PR gắn với Issue (`Closes #12`) |
| Issues và Milestones | Mỗi đầu việc là một Issue. Có 4 milestone: M1 Câu hỏi + Kiểm toán (docs 01–03), M2 SAP + Phân tích (docs 04–05, notebook 01–04), M3 Đánh giá + Đạo đức (docs 06–07, notebook 05), M4 Release v1.0.0 |
| Bảng Kanban | GitHub Projects với 4 cột: To Do / In Progress / Review / Done |
| Phát hành | Thẻ `v1.0.0` (bản nộp cuối kỳ) gắn mã nguồn đóng băng, kèm tệp zip trong `releases/` |

## 2. Môi trường
- Python 3.13 (đã kiểm tra; 3.11 trở lên đều chạy được). Phiên bản thư viện được ghim cố định trong `requirements.txt`.
- Tạo môi trường ảo bằng `python -m venv .venv`, rồi cài thư viện bằng `pip install -r requirements.txt`.
- Hạt giống ngẫu nhiên: `RANDOM_SEED = 42` ở đầu mọi notebook. Mọi bootstrap và kiểm định chéo đều lấy ngẫu nhiên từ `np.random.default_rng(42)` hoặc từ `random_state = 42 + r`.

## 3. Siêu dữ liệu và từ điển dữ liệu
Từ điển đầy đủ nằm ở [`data/DATA_DICTIONARY.md`](../data/DATA_DICTIONARY.md), gồm 5 cột: Tên biến | Mô tả ý nghĩa y sinh | Kiểu dữ liệu | Đơn vị | Khoảng giá trị hợp lệ. Notebook 01 (mục 6) **tự kiểm tra** rằng mọi cột trong `data/processed/*.csv` đều có trong từ điển, và dừng với lỗi nếu thiếu.

## 4. Quy trình thực thi (Execution Pipeline)
```
data/raw/Tong_hop_dataset_1_Table.xlsx
   └─ 01_cleaning.ipynb    → data/processed/patient_level.csv, lesion_level.csv; bảng 01_*
       ├─ 02_eda.ipynb     → Bảng 1, Bảng 2, kiểm tra giả định, Hình 1
       ├─ 03_inference.ipynb → Kruskal-Wallis, Dunn–Holm, Spearman, lực kiểm định
       ├─ 04_models.ipynb  → logistic thứ bậc, mô hình hỗn hợp, GEE, trung gian
       └─ 05_evaluation.ipynb → AUROC/AUPRC + KTC 95%, hiệu chuẩn, ngưỡng, phân nhóm, Hình 2
```
Chạy toàn bộ bằng **một lệnh**: `bash run_all.sh`. Thời gian chạy khoảng 3–5 phút trên máy tính xách tay. Kết quả được ghi vào `reports/tables/` và `reports/figures/`.

## 5. Kiểm tra tái lập
- Đã xoá toàn bộ `data/processed/`, `reports/tables/`, `reports/figures/`, rồi chạy lại `run_all.sh` trong môi trường ảo mới. Kết quả tạo ra đầy đủ và khớp với các số trong báo cáo.
- Script `.py` cũ (thư mục `phan-tich-kruskal/`) **không** chạy lại được, vì chúng ghi tệp vào `/tmp/work` và phụ thuộc một tệp đã mất. Các script này đã được thay thế hoàn toàn bằng 5 notebook. Đây là một bài học ghi trong `docs/08`.
