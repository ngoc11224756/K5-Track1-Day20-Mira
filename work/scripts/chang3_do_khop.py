"""Chặng 3 · Độ khớp model với nhãn chốt, bảng nhầm lẫn, phân bố nhãn.

Chạy từ thư mục gốc repo:
    python work/scripts/chang3_do_khop.py                      # đọc work/3-labeling/labels.csv
    python work/scripts/chang3_do_khop.py duong/dan/labels_v2.csv
Chỉ đọc mã tin và nhãn (không có chữ người học).

- 30 tin trên phiếu tay: so nhan_A của model với nhan_chot.
  Chia hai nửa theo `stt`: tin 1–15 dùng để xem lỗi và sửa prompt, tin 16–30 dùng để đo lại
  (không sửa và chấm trên cùng một nhóm tin).
- Các tin còn lại trong file nhãn (mẫu 300): phân bố nhãn A và nhãn B.
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
A = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]

lab_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "work/3-labeling/labels.csv"
M = pd.read_csv(lab_path)
H = pd.read_csv(ROOT / "work/3-labeling/hand-labels.csv")

j = H.merge(M[["ma_tin", "nhan_A", "nhan_B"]], on="ma_tin", how="left")
assert j.nhan_A.notna().all(), "thiếu nhãn model cho tin trên phiếu tay"
j["dung"] = j.nhan_A == j.nhan_chot
print(f"Model với nhãn chốt (30 tin): {j.dung.sum()}/30 = {j.dung.mean():.1%}")
for ten, part in [("nửa đầu (stt 1–15)", j[j.stt <= 15]), ("nửa sau (stt 16–30)", j[j.stt > 15])]:
    print(f"  {ten}: {part.dung.sum()}/{len(part)}")
hh = (j.nhan_nguoi_1 == j.nhan_nguoi_2).sum()
print(f"Người 1 với người 2: {hh}/30 | Model với người 1: {(j.nhan_A == j.nhan_nguoi_1).sum()}/30"
      f" | Model với người 2: {(j.nhan_A == j.nhan_nguoi_2).sum()}/30")

print("\nBảng nhầm lẫn (hàng = nhãn chốt, cột = nhãn model):")
cm = pd.crosstab(pd.Categorical(j.nhan_chot, A), pd.Categorical(j.nhan_A, A), dropna=False)
print(cm.to_string())

print("\nKhớp theo từng nhãn chốt:")
print(j.groupby("nhan_chot").dung.agg(["sum", "count"]).to_string())

print("\nCác tin model gắn sai (stt · mã tin · nhãn chốt → model):")
for _, r in j[~j.dung].iterrows():
    print(f"  {r.stt:>2} {r.ma_tin} {r.nhan_chot} → {r.nhan_A}")

S = M[~M.ma_tin.isin(H.ma_tin)]
print(f"\nPhân bố trên mẫu {len(S)} tin:")
print("Nhãn A:", S.nhan_A.value_counts().to_dict())
print("Nhãn A (%):", (S.nhan_A.value_counts(normalize=True) * 100).round(1).to_dict())
print("Nhãn B:", S.nhan_B.value_counts().to_dict())
print("Nhãn B (%):", (S.nhan_B.value_counts(normalize=True) * 100).round(1).to_dict())
