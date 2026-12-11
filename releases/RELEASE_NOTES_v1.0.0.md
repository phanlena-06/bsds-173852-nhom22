# v1.0.0: Bản nộp cuối kỳ (13/12/2026)

- 5 notebook chạy liền bằng `bash run_all.sh` (seed 42).
- Đủ 8 biểu mẫu `docs/01–08`, `AI_USAGE_DECLARATION.md`, `prompts/`, `claims/CLAIM_REGISTER.md` (23 tuyên bố).
- Báo cáo tổng kết `reports/BAO_CAO_TONG_KET.md` và case study `reports/CASE_STUDY.md`.

## Thay đổi so với phân tích thăm dò (07–08/12)
- Đính chính mã `cigsmok` (1 = đang hút, 0 = đã bỏ).
- *Adenosquamous* chuyển từ nhóm vảy sang NSCLC khác. Kết quả: OR hút thuốc trong mô hình thứ bậc đổi từ 1,41 (p = 0,055) thành 1,37 (p = 0,085); OR tế bào nhỏ đổi từ 11,4 thành 12,0.
- Mô hình đa biến dùng phân tích ca đầy đủ (n = 593), thay vì gán 4 ca khuyết mô học vào nhóm "NSCLC khác".
- Bổ sung: kiểm tra giả định, lực kiểm định, KTC 95% cho ε² và AUROC, hiệu chuẩn, chỉ số tại ngưỡng, phân nhóm công bằng, GEE.

Gói mã nguồn đóng băng: `nlstseg-du-an-v1.0.0.zip` (đính kèm trên trang GitHub Releases).
