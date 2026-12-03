"""Chặng 2 · Diệp soát số và mẫu số trên dashboard (phần A, B, 3 insight, kiểm giả thuyết).

Chạy từ thư mục gốc repo:  python work/scripts/chang2_soat_dashboard.py
Dùng lại đúng luật của chang2_nga_re.py (bỏ dev/labcoach, khoảng 06/10–30/11, phủ ≥80%).
Chỉ in số tổng hợp.
"""
import io
import runpy
import sys
from pathlib import Path

import pandas as pd

here = Path(__file__).resolve().parent
_stdout = sys.stdout
sys.stdout = io.StringIO()
G = runpy.run_path(str(here / "chang2_nga_re.py"))  # nạp các bảng đã tính, tắt phần in
sys.stdout = _stdout

PT, C, V, NE, NB, EXCL = G["PT"], G["C"], G["V"], G["NE"], G["NB"], G["EXCL"]
START, NB_LAUNCH, END, pct = G["START"], G["NB_LAUNCH"], G["END"], G["pct"]
ACT, ACT_NB, hoc, t, ses, w0 = G["ACT"], G["ACT_NB"], G["hoc"], G["t"], G["ses"], G["w0"]


def section(s):
    print("\n" + "=" * 10, s)


pt = PT[~PT.ma_hv.isin(EXCL) & PT.opened].copy()
n = len(pt)

section("B1 · Video: đường bỏ dở")
# vị trí xa nhất đã phát (khác với phần đã phủ)
Vf = G["Vs"]
far = Vf[Vf.iv.map(len) > 0].assign(mx=lambda d: d.iv.map(lambda iv: max(b for _, b in iv)))
far = far.groupby(["ma_hv", "video"]).mx.max()
pt = pt.join(far.rename("xa"), on=["ma_hv", "video"])
pt["xa"] = (pt.xa.fillna(0) / pt.dur).clip(upper=1)
for m in (.1, .2, .5, .8, .99):
    print(f"mốc {m:.0%}: phủ ≥ mốc {pct(int((pt.phu >= m).sum()), n)} | vị trí xa nhất ≥ mốc {pct(int((pt.xa >= m).sum()), n)}")

section("B2 · Trợ giảng AI")
cw = C[~C.ma_hv.isin(EXCL) & (C.thoi_diem_vn >= START) & (C.thoi_diem_vn < END)]
print("tổng tin trong khoảng:", len(cw), "| bấm nút:", pct(int(cw.bam_nut.sum()), len(cw)),
      "| bấm nút cả file (có dev, từ 16/09):", int(C.bam_nut.sum()))
by = cw.groupby("ngay_hoc").agg(tin=("ma_tin", "size"), bn=("bam_nut", "sum")).sort_values("tin", ascending=False)
print(by.head(8).to_string())
print("top 4 ngày học / tổng:", pct(int(by.tin.head(4).sum()), len(cw)))
pos = cw.vi_tri_trong_video_giay
print("theo vị trí: 0–60s", int(((pos >= 0) & (pos < 60)).sum()), "| 60–120s", int(((pos >= 60) & (pos < 120)).sum()),
      "| 120–240s", int(((pos >= 120) & (pos < 240)).sum()), "| 120–300s", int(((pos >= 120) & (pos < 300)).sum()),
      "| không có vị trí", int(pos.isna().sum()))

section("B3 · Sổ hiểu bài theo ngày")
nb = NB[~NB.ma_hv.isin(EXCL)].assign(ngay=lambda d: d.thoi_diem_vn.dt.normalize())
ne = NE[~NE.ma_hv.isin(EXCL)].assign(ngay=lambda d: d.tao_luc_vn.dt.normalize())
day = pd.DataFrame({
    "mo": nb[nb.su_kien == "so_hieu_bai_opened"].groupby("ngay").ma_hv.nunique(),
    "viet_07": ne.groupby("ngay").ma_hv.nunique(),
    "nhan_xet_08": nb[nb.su_kien == "so_hieu_bai_reviewed"].groupby("ngay").ma_hv.nunique()}).fillna(0).astype(int)
print(day.to_string())
viet = set(ne.ma_hv)
mo = set(nb[nb.su_kien == "so_hieu_bai_opened"].ma_hv)
print("viết / mở:", pct(len(viet & mo), len(mo)), "| người viết mà không có sự kiện mở:", len(viet - mo))

section("Insight 1")
q10 = pt[pt.phu >= .1]
print("trong số cặp phủ ≥10%: phủ ≥80% =", pct(int((q10.phu >= .8).sum()), len(q10)))

section("Insight 2 / GT1 · nhóm tự viết AI vs không")
ai = set(hoc[hoc.k == "ai"].ma_hv)
vu = pt.groupby("ma_hv").phu.max()
a, b = vu[vu.index.isin(ai)], vu[~vu.index.isin(ai)]
print("xem hết ≥1 video: tự viết", pct(int((a >= .8).sum()), len(a)), "| không", pct(int((b >= .8).sum()), len(b)))
elig = w0[w0 + pd.Timedelta(weeks=1) <= pd.Timestamp("2026-11-23")]


def w1(d, who):
    e = elig[elig.index.isin(who)]
    back = d.merge(e.rename("w0"), left_on="ma_hv", right_index=True)
    return int(back[back.tuan == back.w0 + pd.Timedelta(weeks=1)].ma_hv.nunique()), len(e)


non = set(elig.index) - ai
print("W1 (hành vi học, có tính tin AI): tự viết", pct(*w1(hoc, ai)), "| không", pct(*w1(hoc, non)))
hv = hoc[hoc.k == "video"]
print("W1 (CHỈ tính xem hết video, tránh vòng lặp): tự viết", pct(*w1(hv, ai)), "| không", pct(*w1(hv, non)))
print("W1 (bất kỳ dấu vết): tự viết", pct(*w1(t, ai)), "| không", pct(*w1(t, non)))

section("GT3 · viết Sổ vs chỉ mở tab")
only = mo - viet
print("xem hết ≥1 video: viết", pct(int((vu[vu.index.isin(viet)] >= .8).sum()), int(vu.index.isin(viet).sum())),
      "| chỉ mở", pct(int((vu[vu.index.isin(only)] >= .8).sum()), int(vu.index.isin(only).sum())))
