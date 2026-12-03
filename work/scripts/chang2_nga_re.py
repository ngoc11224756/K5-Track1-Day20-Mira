"""Chặng 2 · Lọc tài khoản, 5 ngã rẽ, giá trị các metric (phần của Diệp).

Chạy từ thư mục gốc repo:  python work/scripts/chang2_nga_re.py
Chỉ đọc data/, chỉ in số tổng hợp (không in chữ người học, không in mã người học).

Luật đã chốt (phương án CHỌN); các phương án khác chỉ để so sánh:
- N1  Bỏ nhóm `dev` và `labcoach-k3`. Giữ `(không ghi)`.
- N2  "Người hoạt động" = có ≥1 dòng ở 02, 04, 05 hoặc 08 trong khoảng 06/10–30/11
      (06/10 là ngày muộn nhất mà 02, 04, 05 cùng đã bắt đầu ghi). Không tính 06
      (lời bạn học AI tự hiện ra) vì đó là hệ thống nói, không phải người học làm.
- N3  Một lượt xem = một cặp người × video. "Xem hết" = hợp các đoạn trong
      `cac_doan_da_xem` (đoạn trùng chỉ tính 1 lần) ≥ 80% `do_dai_giay`.
      Bỏ 6 video không có độ dài khỏi cả tử và mẫu.
- N4  Người dùng Sổ hiểu bài = viết ≥1 ý (có dòng ở 07). Mẫu số = người hoạt động
      từ 17/11 (ngày Sổ ra mắt).
- N5  Quay lại = tuần sau có ≥1 NGÀY có hành vi học (xem hết video / tin tự viết cho AI /
      viết Sổ), không đếm số phiên.
Tin bấm nút = câu bắt đầu "giải thích giúp mình đoạn này trong bài giảng" hoặc
chứa "Vì sao mình chọn sai câu này?".
"""
from pathlib import Path

import warnings

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore", category=DeprecationWarning)
DATA = Path(__file__).resolve().parents[2] / "data"
START = pd.Timestamp("2026-10-06")
NB_LAUNCH = pd.Timestamp("2026-11-17")
END = pd.Timestamp("2026-12-01")  # hết ngày 30/11

L = pd.read_csv(DATA / "01_learners.csv")
S = pd.read_csv(DATA / "02_app_sessions.csv", parse_dates=["thoi_diem_vn"])
VID = pd.read_csv(DATA / "03_videos.csv")
V = pd.read_csv(DATA / "04_video_events.csv", parse_dates=["thoi_diem_vn"])
C = pd.read_csv(DATA / "05_tutor_chat.csv", parse_dates=["thoi_diem_vn"])
NE = pd.read_csv(DATA / "07_notebook_entries.csv", parse_dates=["tao_luc_vn"])
NB = pd.read_csv(DATA / "08_notebook_events.csv", parse_dates=["thoi_diem_vn"])

txt = C.cau_hoc_vien_viet.fillna("").str.strip().str.lower()
C["bam_nut"] = txt.str.startswith("giải thích giúp mình đoạn này trong bài giảng") | txt.str.contains(
    "vì sao mình chọn sai câu này", regex=False)

GROUPS = {
    "khong_loc": set(),
    "CHON_bo_dev_labcoach": set(L[L.nhom_lop.isin(["dev", "labcoach-k3"])].ma_hv),
    "bo_them_khong_ghi": set(L[L.nhom_lop.isin(["dev", "labcoach-k3", "(không ghi)"])].ma_hv),
}
EXCL = GROUPS["CHON_bo_dev_labcoach"]


def pct(a, b):
    return f"{a}/{b} = {a / b:.1%}" if b else f"{a}/0"


def section(t):
    print("\n" + "=" * 10, t)


# ---------- dấu vết theo ngày ----------
def traces(excl, start=START, files=("02", "04", "05", "08")):
    parts = []
    src = {"02": S, "04": V, "05": C, "08": NB}
    for f in files:
        d = src[f]
        d = d[~d.ma_hv.isin(excl) & (d.thoi_diem_vn >= start) & (d.thoi_diem_vn < END)]
        parts.append(d[["ma_hv", "thoi_diem_vn"]].assign(f=f))
    t = pd.concat(parts)
    t["ngay"] = t.thoi_diem_vn.dt.normalize()
    return t


# ---------- video: hợp đoạn ----------
def parse(seg):
    out = []
    if isinstance(seg, str):
        for p in seg.split(";"):
            if "-" in p:
                a, b = p.split("-", 1)
                a, b = float(a), float(b)
                if b > a:
                    out.append((a, b))
    return out


def union_len(iv):
    tot, cur = 0.0, None
    for a, b in sorted(iv):
        if cur is None or a > cur[1]:
            if cur:
                tot += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur:
        tot += cur[1] - cur[0]
    return tot


dur = VID.set_index("video").do_dai_giay
Vs = V.sort_values(["ma_hv", "video", "thoi_diem_vn"]).copy()
Vs["open_id"] = (Vs.su_kien == "video_opened").groupby([Vs.ma_hv, Vs.video]).cumsum()
Vs["iv"] = Vs.cac_doan_da_xem.map(parse)
Vs["dur"] = Vs.video.map(dur)


def pair_table(v, by):
    """Mỗi nhóm `by`: phủ hợp đoạn, tổng thô, có video_ended, thời điểm đạt 80%."""
    rows = []
    for key, g in v.groupby(by):
        d = g.dur.iloc[0]
        ivs, t80 = [], pd.NaT
        for _, r in g.iterrows():
            if r.iv:
                ivs.extend(r.iv)
                if pd.isna(t80) and d and union_len(ivs) >= 0.8 * d:
                    t80 = r.thoi_diem_vn
        raw = sum(b - a for a, b in ivs)
        rows.append((*key, d, union_len(ivs) / d if d else np.nan, raw / d if d else np.nan,
                     (g.su_kien == "video_ended").any(), (g.su_kien == "video_opened").any(), t80))
    return pd.DataFrame(rows, columns=[*by, "dur", "phu", "tho", "ended", "opened", "t80"])


section("N1 · Lọc tài khoản: nhóm, số tài khoản, số có dấu vết")
act_all = traces(set(), start=pd.Timestamp("2026-09-01"), files=("02", "04", "05", "08"))
g = L.assign(co=L.ma_hv.isin(act_all.ma_hv)).groupby("nhom_lop").agg(tk=("ma_hv", "size"), co_dau_vet=("co", "sum"))
print(g.to_string())
print("tin chat theo nhóm:", C.merge(L, on="ma_hv").groupby("nhom_lop").size().to_dict())

PT = pair_table(Vs[Vs.dur.notna()], ["ma_hv", "video"])

for name, ex in GROUPS.items():
    t = traces(ex)
    act = t.ma_hv.nunique()
    pt = PT[~PT.ma_hv.isin(ex) & PT.opened]
    cc = C[~C.ma_hv.isin(ex) & (C.thoi_diem_vn >= START)]
    ai = cc[~cc.bam_nut].ma_hv.nunique()
    top = cc.groupby("ma_hv").size().max()
    print(f"[{name}] người hoạt động={act} | cặp xem hết={pct(int((pt.phu >= .8).sum()), len(pt))}"
          f" | dùng AI tự viết={pct(ai, act)} | tin chat={len(cc)} | nhiều tin nhất 1 người={top}")

section("N2 · Ai là người hoạt động, khoảng thời gian nào")
for lab, st, files in [("CHON 06/10–30/11, file 02/04/05/08", START, ("02", "04", "05", "08")),
                       ("toàn bộ data (từ 16/09), file 02/04/05/08", pd.Timestamp("2026-09-01"), ("02", "04", "05", "08")),
                       ("06/10–30/11, chỉ file 02 (có phiên)", START, ("02",)),
                       ("06/10–30/11, thêm cả file 06", START, None)]:
    if files is None:
        t = traces(EXCL)
        six = pd.read_csv(DATA / "06_ai_classmate_messages.csv", parse_dates=["thoi_diem_vn"])
        six = six[~six.ma_hv.isin(EXCL) & (six.thoi_diem_vn >= START)]
        n = len(set(t.ma_hv) | set(six.ma_hv))
    else:
        n = traces(EXCL, st, files).ma_hv.nunique()
    print(f"{lab}: {n} người")
t = traces(EXCL)
chat_only = set(t[t.f == "05"].ma_hv) - set(t[t.f == "02"].ma_hv)
print("có chat nhưng không có phiên ở 02:", len(chat_only))
nosess = set(t.ma_hv) - set(t[t.f == "02"].ma_hv)
print("hoạt động nhưng không có dòng nào ở 02:", len(nosess))
ACT = set(t.ma_hv)
ACT_NB = set(traces(EXCL, NB_LAUNCH).ma_hv)
print("người hoạt động (chọn):", len(ACT), "| hoạt động từ 17/11:", len(ACT_NB))
# Ví dụ tỷ lệ lệch khoảng: dùng AI (05 từ 16/09) chia cho người có phiên (02 từ 25/09)
c_all = C[~C.ma_hv.isin(EXCL) & ~C.bam_nut].ma_hv.nunique()
s_all = S[~S.ma_hv.isin(EXCL)].ma_hv.nunique()
print("tỷ lệ LỆCH khoảng (tự viết AI toàn bộ / có phiên toàn bộ):", pct(c_all, s_all))

section("N3 · Thế nào là xem hết")
pt = PT[~PT.ma_hv.isin(EXCL) & PT.opened]
n = len(pt)
print("số cặp người × video có mở (bỏ 6 video không độ dài):", n)
print("A. CHON phủ hợp đoạn ≥80%:", pct(int((pt.phu >= .8).sum()), n))
print("B. có video_ended:", pct(int(pt.ended.sum()), n))
print("C. cộng thô (đoạn trùng tính lặp) ≥80%:", pct(int((pt.tho >= .8).sum()), n))
for th in (.7, .9, .95):
    print(f"   ngưỡng {th:.0%} (hợp đoạn):", pct(int((pt.phu >= th).sum()), n))
print("cặp có ended nhưng phủ <80%:", int((pt.ended & (pt.phu < .8)).sum()),
      "| trong đó phủ <50%:", int((pt.ended & (pt.phu < .5)).sum()))
print("cặp phủ ≥80% nhưng không có ended:", int((~pt.ended & (pt.phu >= .8)).sum()))
print("cặp cộng thô >100%:", int((pt.tho > 1.0).sum()), "| hợp đoạn >100% (nên =0):", int((pt.phu > 1.001).sum()))
# đơn vị = mỗi lần mở
po = pair_table(Vs[Vs.dur.notna() & ~Vs.ma_hv.isin(EXCL) & (Vs.open_id > 0)], ["ma_hv", "video", "open_id"])
print("D. đơn vị = mỗi lần mở, phủ ≥80% trong lần mở đó:", pct(int((po.phu >= .8).sum()), len(po)))
print("   lần mở có phủ = 0 (mở rồi không phát giây nào):", pct(int((po.phu == 0).sum()), len(po)))
vu = pt.groupby("ma_hv").phu.max()
print("Người: có ≥1 video xem hết / người có mở video:", pct(int((vu >= .8).sum()), len(vu)))
# file kiểm tay cho Ngọc: 10 cặp ngẫu nhiên, chỉ mã + số
sample = pt.sample(10, random_state=20).assign(xem_het_luat=lambda d: d.phu >= .8)
sample[["ma_hv", "video", "dur", "phu", "tho", "ended", "xem_het_luat"]].round(3).to_csv(
    Path(__file__).resolve().parents[1] / "kiem-tay-10-cap.csv", index=False)
print("đã ghi work/kiem-tay-10-cap.csv (seed 20) cho Ngọc kiểm tay")

section("N4 · Ai dùng Sổ hiểu bài, mẫu số")
nb = NB[~NB.ma_hv.isin(EXCL)]
mo = set(nb[nb.su_kien == "so_hieu_bai_opened"].ma_hv)
viet = set(NE[~NE.ma_hv.isin(EXCL)].ma_hv)
nhan = set(nb[nb.su_kien == "so_hieu_bai_reviewed"].ma_hv)
real = set(L.ma_hv) - EXCL
for tu, s in [("mở tab", mo), ("CHON viết ≥1 ý", viet), ("viết + nhờ nhận xét", viet & nhan)]:
    print(f"{tu}: tổng tài khoản {pct(len(s), len(real))} | hoạt động 06/10–30/11 {pct(len(s & ACT), len(ACT))}"
          f" | hoạt động từ 17/11 {pct(len(s & ACT_NB), len(ACT_NB))}")
print("viết lại (so_lan_nho_nhan_xet ≥2) trong người viết:",
      pct(NE[~NE.ma_hv.isin(EXCL) & (NE.so_lan_nho_nhan_xet >= 2)].ma_hv.nunique(), len(viet)))

section("N5 · Thế nào là quay lại")
week = lambda s: s.dt.normalize() - pd.to_timedelta(s.dt.dayofweek, unit="D")
t = traces(EXCL)
t["tuan"] = week(t.thoi_diem_vn)
# ngày học thực chất
pt_done = PT[~PT.ma_hv.isin(EXCL) & PT.t80.notna()][["ma_hv", "t80"]].rename(columns={"t80": "thoi_diem_vn"})
cw = C[~C.ma_hv.isin(EXCL) & ~C.bam_nut][["ma_hv", "thoi_diem_vn"]]
nw = NE[~NE.ma_hv.isin(EXCL)][["ma_hv", "tao_luc_vn"]].rename(columns={"tao_luc_vn": "thoi_diem_vn"})
hoc = pd.concat([pt_done.assign(k="video"), cw.assign(k="ai"), nw.assign(k="so")])
hoc = hoc[(hoc.thoi_diem_vn >= START) & (hoc.thoi_diem_vn < END)]
hoc["tuan"] = week(hoc.thoi_diem_vn)
ses = S[~S.ma_hv.isin(EXCL) & (S.su_kien == "session_started") & (S.thoi_diem_vn >= START)].copy()
ses["tuan"] = week(ses.thoi_diem_vn)
last_full = pd.Timestamp("2026-11-23")  # tuần 23–29/11 là tuần đủ cuối cùng
w0 = t.groupby("ma_hv").tuan.min()
sets = {"CHON ngày có hành vi học": hoc, "bất kỳ dấu vết (02/04/05/08)": t, "có session_started (đếm phiên)": ses}
for k in (1, 2):
    elig = w0[w0 + pd.Timedelta(weeks=k) <= last_full]
    print(f"-- W{k}: cohort đủ thời gian quan sát = {len(elig)} người")
    for lab, d in sets.items():
        back = d.merge(elig.rename("w0"), left_on="ma_hv", right_index=True)
        back = back[back.tuan == back.w0 + pd.Timedelta(weeks=k)].ma_hv.nunique()
        print(f"   {lab}: {pct(back, len(elig))}")
sd = ses.assign(ngay=ses.thoi_diem_vn.dt.normalize())
per = pd.DataFrame({"phien": sd.groupby("ma_hv").size(),
                    "ngay_co_phien": sd.groupby("ma_hv").ngay.nunique()}).dropna()
print("phiên / ngày có phiên: trung vị", per.phien.median(), "| p90", per.phien.quantile(.9),
      "| max", per.phien.max(), "| người có >3 phiên trong 1 ngày:",
      int((sd.groupby(["ma_hv", "ngay"]).size() > 3).groupby(level=0).any().sum()))
vd = t[t.f == "04"][["ma_hv", "ngay"]].drop_duplicates()
m = vd.merge(sd[["ma_hv", "ngay"]].drop_duplicates(), how="left", indicator=True)
print("ngày có xem video mà không có session_started:", pct(int((m._merge == "left_only").sum()), len(m)))

section("Giá trị các metric (bộ metric của Ngọc, theo luật đã chọn)")
first = t.groupby("ma_hv").thoi_diem_vn.min().dt.normalize()
done = pt_done.groupby("ma_hv").thoi_diem_vn.min()
j = pd.DataFrame({"bd": first}).join(done.rename("xh"))
obs = j[j.bd + pd.Timedelta(days=7) <= END]
act7 = ((obs.xh >= obs.bd) & (obs.xh < obs.bd + pd.Timedelta(days=7))).sum()
print("M1 Activation 7 ngày (người có đủ 7 ngày quan sát):", pct(int(act7), len(obs)))
print("M2 Video completion (cặp):", pct(int((pt.phu >= .8).sum()), len(pt)))
ai_users = set(cw[(cw.thoi_diem_vn >= START)].ma_hv)
any_chat = set(C[~C.ma_hv.isin(EXCL) & (C.thoi_diem_vn >= START)].ma_hv)
print("M3 Dùng AI tự viết / người hoạt động:", pct(len(ai_users & ACT), len(ACT)),
      "| tính cả tin bấm nút:", pct(len(any_chat & ACT), len(ACT)))
print("M4 Sổ: viết + nhờ nhận xét / hoạt động từ 17/11:", pct(len(viet & nhan & ACT_NB), len(ACT_NB)))
td = t.drop_duplicates(["ma_hv", "ngay"])
wk = td.groupby(["ma_hv", "tuan"]).size()
feat = pd.concat([t[t.f == "04"][["ma_hv", "tuan"]].assign(k="video"),
                  hoc[hoc.k.isin(["ai", "so"])][["ma_hv", "tuan", "k"]]])
nf = feat.drop_duplicates().groupby(["ma_hv", "tuan"]).k.nunique()
print("M5 ngày hoạt động / tuần có hoạt động: trung vị", wk.median(),
      "| tuần dùng ≥2 tính năng:", pct(int((nf >= 2).sum()), len(wk)))
hv = hoc.copy()
vw = hv[hv.k == "video"].groupby("tuan").ma_hv.apply(set)
aw = hv[hv.k.isin(["ai", "so"])].groupby("tuan").ma_hv.apply(set)
actw = t.groupby("tuan").ma_hv.apply(set)
print("M7 North Star theo tuần (xem hết ≥1 video VÀ có tin tự viết AI hoặc viết Sổ trong cùng tuần):")
for w in actw.index:
    ns = len(vw.get(w, set()) & aw.get(w, set()))
    print(f"   tuần {w:%d/%m}: {pct(ns, len(actw[w]))}")
sk = V[~V.ma_hv.isin(EXCL) & (V.su_kien == "video_seeked")]
print("M8a tua qua câu hỏi / lượt tua:", pct(int((sk.tua_qua_cau_hoi == 1).sum()), len(sk)))
cc = C[~C.ma_hv.isin(EXCL)]
print("M8b độ trễ AI p50 / p95 (giây):", round(cc.do_tre_ms.median() / 1000, 1), "/", round(cc.do_tre_ms.quantile(.95) / 1000, 1),
      "| tin có độ trễ:", cc.do_tre_ms.notna().sum())
lh = cc.lan_hoi_thu_ve_cung_cau.dropna()
print("M8c hỏi lặp cùng câu (≥2) / tin có ghi cột này:", pct(int((lh >= 2).sum()), len(lh)))

section("Các cách tính 'ngây thơ' (để đối chiếu với câu trả lời của AI)")
print("video_ended / video_opened (đếm dòng, không lọc):",
      pct(int((V.su_kien == "video_ended").sum()), int((V.su_kien == "video_opened").sum())))
print("người có ≥1 video_ended / người có video_opened (không lọc):",
      pct(V[V.su_kien == "video_ended"].ma_hv.nunique(), V[V.su_kien == "video_opened"].ma_hv.nunique()))
print("người có chat / 2.115 tài khoản:", pct(C.ma_hv.nunique(), len(L)))
print("người có chat / người có phiên ở 02 (không lọc):", pct(C.ma_hv.nunique(), S.ma_hv.nunique()))
