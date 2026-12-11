#!/usr/bin/env bash
# Chạy lại toàn bộ phân tích từ dữ liệu thô đến bảng và hình cuối cùng.
# Cách dùng: bash run_all.sh   (chạy từ thư mục gốc của repo)
set -euo pipefail
cd "$(dirname "$0")/notebooks"
for nb in 01_cleaning 02_eda 03_inference 04_models 05_evaluation; do
  echo ">>> Đang chạy $nb.ipynb"
  jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 "$nb.ipynb"
done
echo "Xong. Kết quả ở reports/tables và reports/figures."
