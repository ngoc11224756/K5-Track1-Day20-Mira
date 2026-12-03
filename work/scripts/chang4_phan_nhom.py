"""Chặng 4 · Diệp: định nghĩa nhóm, bảng so ba tính năng, kiểm tài khoản pro user.

Chạy từ thư mục gốc repo:  python work/scripts/chang4_phan_nhom.py
Dùng lại đúng luật của chang2_nga_re.py:
  bỏ dev/labcoach-k3; người hoạt động = có dấu vết 02/04/05/08 trong 06/10–30/11 (596 người);
  xem hết = phủ ≥ 80% độ dài; tin tự viết = bỏ 526 tin bấm nút.
Chỉ in số tổng hợp và mã học viên (không in chữ người học).

Định nghĩa nhóm (chia bằng ĐỘ ĐỀU ĐẶN + MỨC CHỦ ĐỘNG, KHÔNG dùng video xem hết,
để video xem hết là chỉ số kết luận độc lập, tránh vòng lặp):
  Ghé qua      : ≤ 2 ngày có hoạt động.
  Học đều      : ≥ 3 ngày có hoạt động, không đạt điều kiện chủ động.
  Học chủ động : ≥ 3 ngày có hoạt động VÀ ít nhất một trong:
                 (a) ≥ 5 tin tự viết cho AI, rải trên ≥ 2 ngày khác nhau;
                 (b) ≥ 2 lần trả lời bạn học AI (kieu = reply, tự viết);
                 (c) viết ≥ 3 ý trong Sổ hiểu bài.
"""
import io
import runpy
import sys
from pathlib import Path

import pandas as pd

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
here = Path(__file__).resolve().parent
_o = sys.stdout
sys.stdout = io.StringIO()
G = runpy.run_path(str(here / "chang2_nga_re.py"))  # nạp bảng đã tính, tắt phần in
sys.stdout = _o

t, C, L, EXCL, PT, NE, NB, S = (G[k] for k in "t C L EXCL PT NE NB S".split())
START, END, NB_LAUNCH, ACT, ACT_NB, w0, hoc, pct = (G[k] for k in "START END NB_LAUNCH ACT ACT_NB w0 hoc pct".split())

# ---------- bảng một dòng mỗi người hoạt động ----------
cw = C[~C.ma_hv.isin(EXCL) & (C.thoi_diem_vn >= START) & (C.thoi_diem_vn < END)]
tv = cw[~cw.bam_nut]
pt = PT[~PT.ma_hv.isin(EXCL) & PT.opened]
ne = NE[~NE.ma_hv.isin(EXCL) & (NE.tao_luc_vn < END)]
nb = NB[~NB.ma_hv.isin(EXCL) & (NB.thoi_diem_vn < END)]

d = pd.DataFrame(index=sorted(ACT))
d["ngay"] = t.groupby("ma_hv").ngay.nunique()
d["tuan"] = t.groupby("ma_hv").tuan.nunique()
d["tu_viet"] = tv.groupby("ma_hv").size()
d["ngay_tu_viet"] = tv.groupby("ma_hv").thoi_diem_vn.apply(lambda s: s.dt.normalize().nunique())
d["tra_loi_ai"] = tv[tv.kieu == "reply"].groupby("ma_hv").size()
d["bam_nut"] = cw[cw.bam_nut].groupby("ma_hv").size()
d["mo_video"] = pt.groupby("ma_hv").size()
d["xem_het"] = pt[pt.phu >= .8].groupby("ma_hv").size()
d["so_y"] = ne.groupby("ma_hv").size()
d["nho_nhan_xet"] = nb[nb.su_kien == "so_hieu_bai_reviewed"].groupby("ma_hv").size()
d["mo_so"] = nb[nb.su_kien == "so_hieu_bai_opened"].groupby("ma_hv").size()
d = d.fillna(0).astype(int)

chu_dong = ((d.tu_viet >= 5) & (d.ngay_tu_viet >= 2)) | (d.tra_loi_ai >= 2) | (d.so_y >= 3)
d["nhom"] = "1 Ghé qua"
d.loc[d.ngay >= 3, "nhom"] = "2 Học đều"
d.loc[(d.ngay >= 3) & chu_dong, "nhom"] = "3 Học chủ động"
d["dk_a"] = (d.tu_viet >= 5) & (d.ngay_tu_viet >= 2)
d["dk_b"] = d.tra_loi_ai >= 2
d["dk_c"] = d.so_y >= 3
d["nb_mo"] = d.index.isin(ACT_NB)
N = len(d)


def section(s):
    print("\n" + "=" * 10, s)


section("Định nghĩa nhóm · số người")
for g, x in d.groupby("nhom"):
    print(f"{g}: {pct(len(x), N)}")
p = d[d.nhom == "3 Học chủ động"]
print("Học chủ động vào nhóm nhờ: (a) tự viết", int(p.dk_a.sum()), "| (b) trả lời bạn học AI", int(p.dk_b.sum()),
      "| (c) Sổ", int(p.dk_c.sum()), "| chỉ nhờ (c)", int((p.dk_c & ~p.dk_a & ~p.dk_b).sum()))
print("Độ nhạy: nếu ngưỡng (a) là ≥ 3 tin thì nhóm chủ động =",
      int(((d.ngay >= 3) & (((d.tu_viet >= 3) & (d.ngay_tu_viet >= 2)) | d.dk_b | d.dk_c)).sum()),
      "| nếu ≥ 10 tin =", int(((d.ngay >= 3) & (((d.tu_viet >= 10) & (d.ngay_tu_viet >= 2)) | d.dk_b | d.dk_c)).sum()))
print("Người ≥ 3 ngày mà nhắn nhiều nhưng tất cả trong 1 ngày (bị loại khỏi (a)):",
      int(((d.ngay >= 3) & (d.tu_viet >= 5) & (d.ngay_tu_viet < 2) & ~d.dk_b & ~d.dk_c).sum()))

section("So ba tính năng giữa các nhóm (trung vị · % người có dùng)")
def row(x):
    n = len(x)
    return pd.Series({
        "n": n,
        "ngày hđ (tv)": x.ngay.median(),
        "tuần hđ (tv)": x.tuan.median(),
        "mở video (tv)": x.mo_video.median(),
        "xem hết (tv)": x.xem_het.median(),
        "% xem hết ≥1": round(100 * (x.xem_het >= 1).mean(), 1),
        "tỷ lệ xem hết/mở (gộp)": round(100 * x.xem_het.sum() / max(x.mo_video.sum(), 1), 1),
        "% tự viết ≥1": round(100 * (x.tu_viet >= 1).mean(), 1),
        "tự viết (tổng)": int(x.tu_viet.sum()),
        "tự viết / người": round(x.tu_viet.mean(), 1),
        "% trả lời AI ≥1": round(100 * (x.tra_loi_ai >= 1).mean(), 1),
        "trả lời AI (tổng)": int(x.tra_loi_ai.sum()),
        "bấm nút (tổng)": int(x.bam_nut.sum()),
        "% bấm nút ≥1": round(100 * (x.bam_nut >= 1).mean(), 1),
        "n từ 17/11": int(x.nb_mo.sum()),
        "% mở Sổ (từ 17/11)": round(100 * ((x.mo_so >= 1) & x.nb_mo).sum() / max(x.nb_mo.sum(), 1), 1),
        "% viết Sổ ≥1 (từ 17/11)": round(100 * ((x.so_y >= 1) & x.nb_mo).sum() / max(x.nb_mo.sum(), 1), 1),
        "% nhận xét ≥1 (từ 17/11)": round(100 * ((x.nho_nhan_xet >= 1) & x.nb_mo).sum() / max(x.nb_mo.sum(), 1), 1),
        "ý Sổ (tổng)": int(x.so_y.sum()),
    })
tab = d.groupby("nhom").apply(row)
tab.loc["Tất cả"] = row(d)
print(tab.T.to_string())
print("Phần của nhóm chủ động trong tổng: tự viết", pct(int(p.tu_viet.sum()), int(d.tu_viet.sum())),
      "| trả lời AI", pct(int(p.tra_loi_ai.sum()), int(d.tra_loi_ai.sum())),
      "| ý Sổ", pct(int(p.so_y.sum()), int(d.so_y.sum())),
      "| video xem hết", pct(int(p.xem_het.sum()), int(d.xem_het.sum())))

section("Kiểm giả thuyết không vòng lặp: Học đều vs Học chủ động, cùng mức đều đặn")
for lo, hi in [(3, 5), (6, 9), (10, 99)]:
    x = d[(d.ngay >= lo) & (d.ngay <= hi) & (d.nhom != "1 Ghé qua")]
    for g, y in x.groupby("nhom"):
        print(f"ngày {lo}–{hi} · {g}: n={len(y)} | % xem hết ≥1 = {100 * (y.xem_het >= 1).mean():.1f}%"
              f" | xem hết/mở = {100 * y.xem_het.sum() / max(y.mo_video.sum(), 1):.1f}%")

section("Kiểm nhóm Học chủ động: có lẫn tài khoản không phải người học?")
pp = p.join(L.set_index("ma_hv")[["nhom_lop", "khoa", "ngay_tao_tai_khoan"]])
print("nhóm lớp:", pp.nhom_lop.value_counts(dropna=False).to_dict())
print("khoá:", pp.khoa.value_counts(dropna=False).to_dict())
print("ngày tạo tài khoản:", pp.ngay_tao_tai_khoan.value_counts().head(5).to_dict())
print("có trong dev/labcoach:", int(p.index.isin(EXCL).sum()))
# dấu hiệu máy/test: nhiều tin trong cùng một phút, tin trùng nhau, bấm nút chiếm phần lớn
tvp = tv[tv.ma_hv.isin(p.index)]
dup = tvp.assign(c=tvp.cau_hoc_vien_viet.str.strip().str.lower()).groupby("ma_hv").c.agg(lambda s: 1 - s.nunique() / len(s))
gap = tvp.sort_values("thoi_diem_vn").groupby("ma_hv").thoi_diem_vn.apply(lambda s: (s.diff().dt.total_seconds() < 10).sum())
pp["ty_le_trung"] = dup.round(2)
pp["tin_cach_<10s"] = gap
pp["bam_nut/tong_tin"] = (pp.bam_nut / (pp.bam_nut + pp.tu_viet)).round(2)
print("người có tỷ lệ tin trùng > 30%:", int((pp.ty_le_trung > .3).sum()),
      "| có ≥ 3 tin cách nhau < 10 giây:", int((pp["tin_cach_<10s"] >= 3).sum()),
      "| bấm nút > 50% số tin:", int((pp["bam_nut/tong_tin"] > .5).sum()))
print("nhóm lớp có từ 'test', 'uat', 'demo', 'internal':",
      int(pp.nhom_lop.fillna("").str.contains("test|uat|demo|internal|dev", case=False).sum()))

section("Ứng viên pro user (Học chủ động, xếp theo tin tự viết + trả lời AI + ý Sổ)")
cols = ["nhom_lop", "ngay", "tuan", "tu_viet", "ngay_tu_viet", "tra_loi_ai", "bam_nut", "xem_het", "so_y",
        "nho_nhan_xet", "ty_le_trung", "tin_cach_<10s"]
pp["diem"] = pp.tu_viet + pp.tra_loi_ai + pp.so_y
print(pp.sort_values("diem", ascending=False)[cols].head(15).to_string())

section("Nhiễu do lớp: 50/52 người Học chủ động thuộc AI20K Level 3-4 · kiểm lại chỉ trong lớp này")
x = d.join(L.set_index("ma_hv").nhom_lop)
print(pd.crosstab(x.nhom_lop.fillna("(không ghi)"), x.nhom, margins=True).to_string())
a = x[x.nhom_lop == "AI20K Level 3-4"]
for g, y in a.groupby("nhom"):
    print(f"AI20K L3-4 · {g}: n={len(y)} | % xem hết ≥1 = {100 * (y.xem_het >= 1).mean():.1f}%")
