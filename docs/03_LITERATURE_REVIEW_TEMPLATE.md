# 03. Tổng quan y văn (Literature Review)

## 1. Chiến lược tìm kiếm (Search Strategy)
| Cơ sở dữ liệu | Chuỗi tìm kiếm (Boolean) | Thời gian | Kết quả dùng |
|---|---|---|---|
| PubMed | ("lung cancer" OR "lung neoplasms"[MeSH]) AND ("smoking" OR "current smoker" OR "smoking cessation") AND ("stage" OR "histolog*" OR "prognos*" OR "survival") | 1990–2025 | 13 bài về hút thuốc – mô học – tiên lượng |
| PubMed, Google Scholar | ("NLST" OR "National Lung Screening Trial") AND ("smoking status" OR "current smok*") AND "stage" | 2011–2025 | Zhu và cs. 2024 |
| Google Scholar, Semantic Scholar | "NLSTseg" OR ("NLST" AND "segmentation" AND "dataset") | 2024–2025 | Bài báo dữ liệu gốc (Chen 2025) |
| PubMed, Google Scholar | ("lung cancer") AND ("risk prediction model" OR "machine learning") AND "smok*" | 2017–2025 | 3 bài về mô hình dự đoán |
| Google Scholar, Tạp chí Y học Việt Nam | "ung thư phổi" AND ("hút thuốc" OR "đặc điểm lâm sàng") | 2020–2025 | 1 bài trong nước |
| IEEE Xplore | "lung cancer" AND "box plot" | – | 1 bài về trực quan hoá |

**Tiêu chí chọn:** nghiên cứu trên người, tiếng Anh hoặc tiếng Việt, có toàn văn; ưu tiên phân tích gộp và nghiên cứu đoàn hệ lớn.

## 2. Sử dụng AI có kiểm soát (AI Review)
- Claude (Anthropic) được dùng để đọc và tóm tắt các bản PDF mà nhóm tải về, cùng với tìm bài liên quan đến NLSTseg (chi tiết ở `docs/AI_USAGE_DECLARATION.md`).
- **Quy trình kiểm chứng:** mỗi tài liệu trong bảng dưới đây được đối chiếu tên tác giả, năm, tạp chí, tập/trang và DOI với **trang đầu của bản PDF gốc** lưu trong thư mục dự án. Tài liệu không có PDF được đối chiếu với trang của nhà xuất bản hoặc PubMed Central.
- **Lỗi AI đã phát hiện và sửa:** (1) bản nháp đầu tiên ghi "71 bệnh nhân có hơn hai tổn thương" theo đúng câu chữ của bài báo gốc, nhưng dữ liệu cho thấy 71 bệnh nhân có **≥ 2** tổn thương; (2) bản nháp đầu ghi `cigsmok` là "có/không hút thuốc", sau khi đối chiếu từ điển NLST thì sửa thành "đang hút/đã bỏ".

| # | Tài liệu | DOI / định danh | Đã kiểm chứng với |
|---|---|---|---|
| 1 | Chen KH và cs. Sci Data 2025;12:1475 | 10.1038/s41597-025-05742-x | PDF gốc (`báo.pdf`) |
| 2 | Pesch B và cs. Int J Cancer 2012;131(5):1210–9 | 10.1002/ijc.27339 | PDF gốc |
| 3 | Kenfield SA và cs. Tob Control 2008;17(3):198–204 | 10.1136/tc.2007.022582 | PDF gốc |
| 4 | Jedrychowski W và cs. J Cancer Res Clin Oncol 1992;118:276–82 | (không có DOI trên PDF) | PDF gốc |
| 5 | Boffetta P và cs. Cancer Causes Control 2011;22:73–9 | 10.1007/s10552-010-9676-5 | PDF gốc |
| 6 | Rusmaully J và cs. BMC Cancer 2021;21:711 | 10.1186/s12885-021-08433-z | PDF gốc |
| 7 | Remen T và cs. BMC Cancer 2018;18:1275 | 10.1186/s12885-018-5144-5 | PDF gốc |
| 8 | Gauderman WJ và cs. Genet Epidemiol 1997;14:199–214 | – | PDF gốc |
| 9 | Marugame T và cs. Br J Cancer 2004;90:646–51 | 10.1038/sj.bjc.6601565 | PDF gốc |
| 10 | Coté ML và cs. Eur J Cancer 2012;48(13):1957–68 | 10.1016/j.ejca.2012.01.038 | PDF gốc |
| 11 | Ferketich AK và cs. Cancer 2013;119(4):847–53 | 10.1002/cncr.27824 | PDF gốc (cần điền trang: nhóm kiểm tra lại) |
| 12 | Heiden BT và cs. Ann Surg 2023;277(4):e933–40 | 10.1097/SLA.0000000000005312 | PDF gốc |
| 13 | Vucic EA và cs. BMC Cancer 2014;14:778 | 10.1186/1471-2407-14-778 | PDF gốc |
| 14 | Liang C và cs. J Thorac Dis 2024;16(2):1438–49 | 10.21037/jtd-23-1890 | PDF gốc |
| 15 | Cai L và cs. Oncogene 2019;38:2551–64 | 10.1038/s41388-018-0588-2 | PDF gốc |
| 16 | Thirumalai C và cs. i-PACT 2017, IEEE | – | PDF gốc |
| 17 | Markaki M và cs. EBioMedicine 2018;31:36–46 | 10.1016/j.ebiom.2018.03.027 | PDF gốc |
| 18 | Park B và cs. Transl Lung Cancer Res 2021;10(12):4390 | 10.21037/tlcr-21-566 | PDF gốc (`tlcr-10-12-4390.pdf`) |
| 19 | Flyckt RNH và cs. Sci Rep 2024;14:30630 | 10.1038/s41598-024-82093-4 | PDF gốc (`s41598-024-82093-4.pdf`) |
| 20 | Zhu J, Branstetter S, Lazarus P, Muscat JE. Int J Environ Res Public Health 2024;21(4):400 | 10.3390/ijerph21040400; PMC11050078 | Trang MDPI và PMC. **Nhóm cần tự đối chiếu cỡ mẫu và OR trích dẫn với bản toàn văn** |
| 21 | Hà Thị Thu Hiền, Bùi Thị Minh Phượng. Tạp chí Y học Việt Nam 2025;552(2) | – | PDF gốc (`VMJ.14977.pdf`) |

## 3. Ma trận bằng chứng (Evidence Matrix)
| Tác giả/Năm | Thiết kế nghiên cứu | Cỡ mẫu | Phương pháp thống kê/Mô hình | Kết quả chính | Hạn chế |
|---|---|---|---|---|---|
| Chen 2025 [1] | Mô tả bộ dữ liệu (data descriptor) | 605 BN, 715 tổn thương | Thống kê mô tả; Kruskal-Wallis thể tích theo giai đoạn; U-Net | Bộ dữ liệu tập trung vào tổn thương nhỏ giai đoạn sớm | Kiểm định trên tổn thương (lặp giả); không báo cáo H, p; số liệu bất nhất; U-Net quá khớp |
| Zhu 2024 [20] | Phân tích thứ cấp trong NLST | Người tham gia NLST mắc ung thư phổi | Hồi quy logistic, Cox | Người đang hút thuốc có giai đoạn muộn hơn | Không có dữ liệu hình ảnh, nên không giải thích được cơ chế |
| Pesch 2012 [2] | Phân tích gộp bệnh–chứng (SYNERGY) | 13.169 ca, 16.010 chứng | Hồi quy logistic | Hút thuốc làm tăng nguy cơ mạnh nhất với biểu mô vảy và tế bào nhỏ, yếu nhất với biểu mô tuyến | Sai lệch nhớ lại; phân loại mô học không đồng nhất giữa các trung tâm |
| Kenfield 2008 [3] | Đoàn hệ (Nurses' Health Study, 1976–2002) | 65.560 phụ nữ; 1.062 ca ung thư phổi | Mô hình Cox | Thời gian hút và số điếu đều liên quan, khác nhau theo mô học | Chỉ phụ nữ, chủ yếu người da trắng |
| Remen 2018 [7] | Bệnh–chứng (Montreal, 1996–2000) | 1.203 ca, 1.513 chứng | Logistic; mô hình nhiều chỉ số hút thuốc | Thời gian hút dự báo nguy cơ tốt hơn cường độ hút | Sai lệch nhớ lại |
| Ferketich 2013 [11] | Đoàn hệ bệnh viện (NCCN) | 4.200 BN NSCLC | Mô hình Cox | Người chưa từng hút thuốc sống lâu hơn người đang hút | Không có dữ liệu hình ảnh |
| Vucic 2014 [13], Liang 2024 [14] | Phân tích phân tử | Các đoàn hệ biểu hiện gen | Phân tích biểu hiện vi phân, Cox | Ung thư phổi ở người hút thuốc khác biệt về sinh học phân tử | Thiết kế quan sát; cỡ mẫu nhỏ |
| Markaki 2018 [17] | Đoàn hệ dân số (HUNT2), kiểm định ngoài trên CONOR | 58.343 (đoàn hệ phát triển) | Cox, kiểm định nội | Mô hình nguy cơ cho người hút thuốc ở mọi độ tuổi, có hiệu chuẩn | Dân số Na Uy |
| Park 2021 [18] | Đoàn hệ (Hàn Quốc, khám sức khoẻ quốc gia) | Người từng hút thuốc trong số 6.811.893 người được khám | Cox; AUROC; tỷ số kỳ vọng/quan sát (E/O) | AUROC 0,816, E/O 0,988 ở tập kiểm định | Dữ liệu bảo hiểm, thiếu bao-năm chính xác |
| Flyckt 2024 [19] | Hồi cứu, học máy | 38.944 BN; 9.940 đủ dữ liệu, 2.505 ung thư phổi | XGBoost, SHAP; AUROC | Xét nghiệm máu thường quy và hút thuốc phát hiện ung thư phổi ngang bác sĩ chuyên khoa | Một quốc gia; chưa kiểm định ngoài |
| Hà Thị Thu Hiền 2025 [21] | Mô tả cắt ngang (Việt Nam) | 44 BN | Thống kê mô tả | Tỷ lệ rối loạn điện giải trong hội chứng cận u | Cỡ mẫu nhỏ, một bệnh viện |

> Cỡ mẫu trong bảng được trích từ phần Tóm tắt/Phương pháp của bản PDF gốc. Riêng Zhu 2024, nhóm cần tự đối chiếu với bản toàn văn.

## 4. Khoảng trống dẫn tới câu hỏi nghiên cứu
1. Mối liên quan giữa hút thuốc và giai đoạn đã được ghi nhận (Zhu 2024) nhưng chưa có lời giải thích bằng đặc trưng hình ảnh.
2. Bài báo NLSTseg phân tích sai đơn vị và không có phân tích đa biến.
3. Chưa có nghiên cứu nào đánh giá ảnh hưởng của hãng máy CT lên thể tích đo trong NLSTseg.
