# Phân tích vai trò của đa tổn thương và thể tích khối u 3D trong mối liên quan giữa hút thuốc và giai đoạn ung thư phổi

Dự án học phần **Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh**. Nhóm: Phan Thị Lê Na, Lê Thị Yến Vy.

## 1. Mục tiêu dự án (Objectives)
Người đang hút thuốc được chẩn đoán ung thư phổi ở giai đoạn muộn hơn (Zhu 2024), nhưng chưa rõ cơ chế. Dự án dùng bộ dữ liệu phân đoạn 3D NLSTseg để trả lời bốn câu hỏi:
1. Thể tích khối u có khác nhau theo giai đoạn không, khi phân tích **đúng đơn vị** (bệnh nhân thay vì tổn thương như bài báo gốc)? (H1)
2. Thể tích có liên quan độc lập với giai đoạn sau khi hiệu chỉnh yếu tố gây nhiễu không? (H1b)
3. Hút thuốc liên quan với giai đoạn muộn qua thể tích u hay qua đa tổn thương? (H2, H3)
4. Thể tích, số tổn thương và đặc điểm lâm sàng phân biệt giai đoạn sớm và muộn tốt đến đâu? (H4)

Chi tiết: [`docs/01_CLINICAL_QUESTION_TEMPLATE.md`](docs/01_CLINICAL_QUESTION_TEMPLATE.md). **Kết quả chính:** [`reports/BAO_CAO_TONG_KET.md`](reports/BAO_CAO_TONG_KET.md) và [`claims/CLAIM_REGISTER.md`](claims/CLAIM_REGISTER.md).

## 2. Mô tả dữ liệu (Dataset Description)
| Mục | Nội dung |
|---|---|
| Nguồn | NLSTseg (Chen và cs., *Sci Data* 2025, doi:10.1038/s41597-025-05742-x), dựa trên ảnh LDCT của National Lung Screening Trial; dữ liệu tại Zenodo doi:10.5281/zenodo.14838349 và TCIA |
| Tệp dùng | `data/raw/Tong_hop_dataset_1_Table.xlsx`: bảng tổng hợp do nhóm trích từ NLSTseg (không gồm ảnh) |
| Cỡ mẫu | 605 bệnh nhân, 715 tổn thương (662 khối u, 53 nốt); 71 BN có ≥ 2 tổn thương |
| Biến chính | Giai đoạn AJCC 7, thể tích tổn thương (cm³), tình trạng hút thuốc (đang hút/đã bỏ), mô học, tuổi, giới, hãng máy CT |
| Giấy phép | CC BY 4.0. Dữ liệu đã được ẩn danh từ nguồn |
| Từ điển dữ liệu | [`data/DATA_DICTIONARY.md`](data/DATA_DICTIONARY.md) |

## 3. Quy trình làm việc (Workflow)
```
data/raw (xlsx) ─► 01_cleaning ─► data/processed (csv) ─┬─► 02_eda        (Bảng 1–2, giả định, Hình 1)
                                                        ├─► 03_inference  (Kruskal-Wallis, Dunn, lực kiểm định)
                                                        ├─► 04_models     (logistic thứ bậc, mô hình hỗn hợp, trung gian)
                                                        └─► 05_evaluation (AUROC/AUPRC + KTC 95%, hiệu chuẩn, phân nhóm, Hình 2)
                                                                     │
                                         reports/tables, reports/figures ─► claims/ ─► reports/BAO_CAO_TONG_KET.md
```
Các biểu mẫu thiết kế nằm trong `docs/` (01–08). Kế hoạch phân tích: [`docs/05_STATISTICAL_ANALYSIS_PLAN.md`](docs/05_STATISTICAL_ANALYSIS_PLAN.md).

## 4. Hướng dẫn cài đặt và thực thi (Setup Instructions)
Yêu cầu: Python 3.11 trở lên (đã kiểm tra trên 3.13), khoảng 1 GB dung lượng trống.
```bash
git clone <URL-repo> && cd <ten-repo>
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
bash run_all.sh                    # Windows không có bash: chạy lần lượt 5 notebook trong Jupyter
```
`run_all.sh` chạy tuần tự 01 → 05 (khoảng 3–5 phút), với hạt giống ngẫu nhiên cố định `RANDOM_SEED = 42`. Mọi bảng được ghi vào `reports/tables/`, hình vào `reports/figures/`. Để xem tương tác: `jupyter lab notebooks/`.

## 5. Giới hạn của nghiên cứu (Limitations)
- **Thiết kế cắt ngang:** không suy luận nhân quả được; phân tích trung gian chỉ gợi ý hướng.
- **Cỡ mẫu:** đủ lực cho H1, nhưng **thiếu lực** cho hút thuốc → giai đoạn (lực 0,51) và hút thuốc → đa tổn thương (lực 0,69). Một số nhóm giai đoạn nhỏ (IIB 18, IIIB 15 BN).
- **Thiên kiến chọn mẫu:** chỉ gồm người hút thuốc nặng, 55–74 tuổi, ở Mỹ, 92,7% da trắng. Không có người chưa từng hút thuốc, nên kết quả không áp dụng trực tiếp cho dân số Việt Nam.
- **Thiếu biến:** không có số bao-năm, N, M hay thời gian sống. 16 BN xếp giai đoạn theo AJCC 6 không tách được.
- **Đo lường:** thể tích phụ thuộc hãng máy (Philips lớn gấp khoảng 2 lần GE).
- **Phạm vi lâm sàng:** mô hình dự đoán (AUROC 0,77) là công cụ nghiên cứu, không dùng để xếp giai đoạn thay cho TNM; chưa có kiểm định ngoài.

## Tiến trình dự án
Dự án bắt đầu từ tháng 10/2026. Bảng tiến trình theo tuần (việc nhóm tự làm và giai đoạn có dùng AI) nằm ở [`docs/08`](docs/08_PROJECT_REFLECTION_TEMPLATE.md), mục 3.

## Cấu trúc thư mục
| Thư mục | Nội dung |
|---|---|
| `docs/` | Biểu mẫu 01–08 và `AI_USAGE_DECLARATION.md` |
| `data/` | `raw/` dữ liệu gốc; `processed/` dữ liệu sạch (sinh tự động); `DATA_DICTIONARY.md` |
| `notebooks/` | 01–05, đánh số theo thứ tự chạy |
| `prompts/` | Lịch sử prompt dùng với AI, kèm lý do |
| `claims/` | Sổ đăng ký tuyên bố khoa học |
| `reports/` | Báo cáo tổng kết, case study, `tables/`, `figures/` |
| `releases/` | Ghi chú phát hành; gói zip v1.0.0 |
| `tools/` | Tiện ích (chuyển `.py` sang `.ipynb`) |

## Trích dẫn dữ liệu
Chen KH, Lin YH, Wu S, et al. NLSTseg: A pixel-level lung cancer dataset based on NLST LDCT images. *Sci Data*. 2025;12:1475.
