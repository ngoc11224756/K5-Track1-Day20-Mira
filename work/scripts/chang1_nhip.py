"""Chặng 1 · Quan sát nhịp từ data (phần của Diệp).

Chạy từ thư mục gốc repo:  python work/scripts/chang1_nhip.py
Chỉ đọc data/02_app_sessions.csv, data/04_video_events.csv, data/01_learners.csv.
Chỉ in số tổng hợp, không in chữ hay mã người học.

Luật dùng ở đây (tạm cho Chặng 1, Chặng 2 sẽ chốt lại ở ngã rẽ N1, N2, N5):
- Bỏ nhóm `dev` và `labcoach-k3` (tài khoản nội bộ / người hỗ trợ).
- "Ngày hoạt động" = ngày lịch (giờ VN) có ít nhất một dòng ở file 02 hoặc file 04.
- Nhóm chính để đọc nhịp: `AI20K Level 3-4` (chiếm ~83% người có dấu vết ở 02 và 04).
- Lịch của "ngày học N": ngày lịch mà nhiều người lần đầu mở video của ngày học N nhất (mode).
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
WD = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]

L = pd.read_csv(DATA / "01_learners.csv")
S = pd.read_csv(DATA / "02_app_sessions.csv", parse_dates=["thoi_diem_vn"])
V = pd.read_csv(DATA / "04_video_events.csv", parse_dates=["thoi_diem_vn"])

bad = set(L[L.nhom_lop.isin(["dev", "labcoach-k3"])].ma_hv)
S = S[~S.ma_hv.isin(bad)].copy()
V = V[~V.ma_hv.isin(bad)].merge(L[["ma_hv", "nhom_lop"]], on="ma_hv")
for d in (S, V):
    d["ngay"] = d.thoi_diem_vn.dt.normalize()
    d["thu"] = d.thoi_diem_vn.dt.dayofweek
    d["gio"] = d.thoi_diem_vn.dt.hour


def section(t):
    print("\n" + "=" * 8, t)


# 1. Người hoạt động theo ngày lịch (hợp 02 + 04)
section("1. Số người hoạt động mỗi ngày (02 ∪ 04, đã bỏ dev/labcoach)")
A = pd.concat([S[["ma_hv", "ngay"]], V[["ma_hv", "ngay"]]]).drop_duplicates()
dau = A.groupby("ngay").ma_hv.nunique()
for dt, v in dau.items():
    print(dt.strftime("%m-%d %a"), v)

# 2. Theo thứ trong tuần và khung giờ
section("2. Người-ngày theo thứ (file 04)")
ld = V.drop_duplicates(["ma_hv", "ngay"])
print(dict(zip(WD, ld.thu.value_counts().sort_index().tolist())))
section("2b. Người-giờ xem video theo khung giờ (file 04)")
x = V.drop_duplicates(["ma_hv", "ngay", "gio"])
khung = pd.cut(x.gio, [-1, 5, 11, 17, 21, 23], labels=["0-5h", "6-11h", "12-17h", "18-21h", "22-23h"])
print(khung.value_counts(normalize=True).round(2).to_dict())
print("Top (ngày, giờ) đông nhất:")
print(x.groupby(["ngay", "gio"]).size().sort_values(ascending=False).head(5).to_string())

# 3. Nội dung ngày học N được xem vào ngày lịch nào
section("3. Ngày học N được xem lần đầu vào ngày nào (file 04, video_opened + mọi dấu vết)")
V["coh"] = V.nhom_lop.where(V.nhom_lop.str.startswith("AI20K"), "Khac (3A/3B/không ghi)")
for coh, g in V.groupby("coh"):
    first = g.groupby(["ngay_hoc", "ma_hv"]).ngay.min().reset_index()
    rows = []
    for nh, h in first.groupby("ngay_hoc"):
        mode = h.ngay.mode()[0]
        lech = (h.ngay - mode).dt.days
        rows.append([nh, len(h), mode.strftime("%m-%d %a"),
                     round((lech.abs() <= 1).mean() * 100), round((lech > 3).mean() * 100)])
    print(f"\n-- {coh}: {g.ma_hv.nunique()} người")
    print(pd.DataFrame(rows, columns=["ngay_hoc", "so_nguoi", "ngay_dong_nhat",
                                      "%_trong_±1_ngay", "%_tre_hon_3_ngay"]).to_string(index=False))

# 4. Nhịp từng người (AI20K Level 3-4, từ 05/11)
section("4. Nhịp từng người, AI20K Level 3-4, từ 05/11")
ai = set(L[L.nhom_lop == "AI20K Level 3-4"].ma_hv)
Aa = A[A.ma_hv.isin(ai) & (A.ngay >= "2026-11-05")].sort_values(["ma_hv", "ngay"])
nd = Aa.groupby("ma_hv").size()
print("người hoạt động:", len(nd))
print("số ngày hoạt động p25/p50/p75/p90:", nd.quantile([.25, .5, .75, .9]).round(1).tolist())
print("chỉ 1 ngày:", int((nd == 1).sum()), f"({(nd == 1).mean():.0%})")
gaps = Aa.groupby("ma_hv").ngay.diff().dt.days.dropna()
print("khoảng cách giữa 2 ngày hoạt động liền nhau: trung vị", gaps.median(),
      "| tỷ lệ 1/2/3/≥4 ngày:",
      [float(round((gaps == k).mean(), 2)) for k in (1, 2, 3)], float(round((gaps >= 4).mean(), 2)))
Aa = Aa.assign(tuan=Aa.ngay.dt.isocalendar().week)
w = Aa.groupby(["ma_hv", "tuan"]).size()
print("số ngày hoạt động trong một tuần có hoạt động:", w.value_counts(normalize=True).sort_index().round(2).to_dict())
o = V[V.ma_hv.isin(ai) & (V.su_kien == "video_opened")]
per = o.groupby(["ma_hv", "ngay"]).ngay_hoc.nunique()
print("số ngày học khác nhau mở trong 1 ngày lịch (1/2/3/≥4):",
      [float(round((per == k).mean(), 2)) for k in (1, 2, 3)], float(round((per >= 4).mean(), 2)))

# 5. Phiên (02) so với ngày có xem video (04)
section("5. Ngày có xem video nhưng không có session_started (AI20K Level 3-4)")
vd = V[V.ma_hv.isin(ai)][["ma_hv", "ngay"]].drop_duplicates()
sd = S[S.ma_hv.isin(ai) & (S.su_kien == "session_started")][["ma_hv", "ngay"]].drop_duplicates()
m = vd.merge(sd, how="left", indicator=True)
print((m._merge == "left_only").sum(), "/", len(m), f"({(m._merge == 'left_only').mean():.0%})")
