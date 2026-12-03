# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Tỷ lệ Activation (7 ngày đầu)** | % người học thật hoàn thành thực chất ≥ 1 video (phủ ≥ 80% thời lượng sau khi gộp đoạn trùng) trong vòng 7 ngày kể từ ngày đầu tiên có hoạt động trên app | `01_learners.csv` (`ma_hv`, `nhom_lop`); `02_app_sessions.csv` (`thoi_diem_vn`); `03_videos.csv` (`video`, `do_dai_giay`); `04_video_events.csv` (`ma_hv`, `video`, `cac_doan_da_xem`, `thoi_diem_vn`) | Outcome (proxy giá trị lần đầu) | Nối thẳng với core action của Preclass; dùng ngày hoạt động đầu tiên làm mốc thay vì `ngay_tao_tai_khoan` (vì tạo hàng loạt). Là **chỉ báo sớm** cho retention. |
| 2 | **Tỷ lệ hoàn thành video thực chất (Video Completion Rate)** | % cặp `ma_hv × video` đã mở có tổng độ dài các đoạn đã xem (sau khi gộp đoạn trùng) ≥ 80% `do_dai_giay` | `03_videos.csv` (`video`, `do_dai_giay`); `04_video_events.csv` (`ma_hv`, `video`, `su_kien`, `cac_doan_da_xem`) | Outcome (tính năng Video) | Đo đúng core action của tính năng **Xem video**; tránh bẫy đếm `video_opened` (output) hoặc `video_ended` bị nhiễu do tua. |
| 3 | **Tỷ lệ người học chủ động tương tác AI (Active AI Tutor Rate)** | % người học thật hoạt động có gửi ≥ 1 tin nhắn **tự viết** cho Snoop hoặc trả lời bạn học AI (loại trừ tin tự điền do bấm nút trên slide / nút `"Vì sao mình chọn sai câu này?"`) | `01_learners.csv` (`ma_hv`, `nhom_lop`); `05_tutor_chat.csv` (`ma_hv`, `kenh`, `kieu`, `cau_hoc_vien_viet`, `thoi_diem_vn`) | Output có lọc (nối sang Outcome ở Chặng 3 bằng nhãn `hoi_sau` / `neu_y_rieng`) | Đo mức độ sử dụng thực chất của tính năng **Trợ giảng AI**, tách khỏi thao tác bấm nút bị động. |
| 4 | **Tỷ lệ dùng sâu Sổ hiểu bài (Notebook Meaningful Use Rate)** | % người học thật hoạt động **từ ngày 17/11/2026 trở đi** có viết ít nhất 1 ý chính và hoàn tất ≥ 1 lần nhờ Snoop nhận xét | `01_learners.csv` (`ma_hv`, `nhom_lop`); `02_app_sessions.csv` / `04_video_events.csv` (lọc mẫu số từ 17/11); `07_notebook_entries.csv` (`ma_hv`, `y_chinh`, `so_lan_nho_nhan_xet`); `08_notebook_events.csv` (`ma_hv`, `su_kien = so_hieu_bai_reviewed`, `thoi_diem_vn`) | Outcome (tính năng Sổ hiểu bài) | Đo đúng core action của **Sổ hiểu bài** (viết + nhận xét chứ không chỉ mở tab) với mẫu số công bằng từ ngày tính năng ra mắt. |
| 5 | **Độ rộng & tần suất học theo tuần (Weekly Learning Engagement)** | Trung vị số ngày có hoạt động học thực chất/tuần và % người học hoạt động dùng ≥ 2 tính năng trong cùng tuần (Video + AI hoặc Video + Sổ hiểu bài) | `04_video_events.csv` (`ma_hv`, `thoi_diem_vn`, `cac_doan_da_xem`); `05_tutor_chat.csv` (`ma_hv`, `thoi_diem_vn`); `07_notebook_entries.csv` / `08_notebook_events.csv` (`ma_hv`, `thoi_diem_vn`) | Engagement (tần suất + độ rộng) | Cho biết người học dùng Preclass đều và kết hợp nhiều tính năng hay chỉ xem video đơn lẻ. |
| 6 | **Tỷ lệ quay lại theo tuần học (Weekly Retention – W1, W2)** | % người học thật đã hoạt động ở tuần bắt đầu (W0) có quay lại thực hiện ≥ 1 hành vi học thực chất ở tuần kế tiếp (W1, W2) | `01_learners.csv` (`ma_hv`, `nhom_lop`); `04_video_events.csv`, `05_tutor_chat.csv`, `08_notebook_events.csv` (`ma_hv`, `thoi_diem_vn`) | Outcome (giữ chân theo nhịp tự nhiên) | Khớp với nhịp tự nhiên theo tuần/buổi học ở Chặng 1; đo giá trị bền vững sau lần học đầu. |
| 7 | **Số người học chuẩn bị bài thực chất mỗi tuần (North Star)** | Số lượng (và % trên người hoạt động trong tuần) người học thật xem phủ ≥ 80% ít nhất 1 video **và** có ≥ 1 tương tác học chủ động (gửi tin tự viết cho AI hoặc viết ý trong Sổ hiểu bài) trong tuần | `01_learners.csv` (`ma_hv`, `nhom_lop`); `03_videos.csv` (`video`, `do_dai_giay`); `04_video_events.csv` (`ma_hv`, `video`, `cac_doan_da_xem`, `thoi_diem_vn`); `05_tutor_chat.csv` (`ma_hv`, `cau_hoc_vien_viet`, `thoi_diem_vn`); `07_notebook_entries.csv` (`ma_hv`, `so_lan_nho_nhan_xet`) | **North Star (Outcome)** | Gắn trực tiếp với câu hỏi của sếp: người học có thật sự chuẩn bị bài và dùng AI/Sổ để hiểu sâu hơn không. |
| 8 | **Chỉ số canh chừng: Tỷ lệ tua qua câu hỏi & Độ trễ / hỏi lặp AI** | (a) % lượt `video_seeked` có `tua_qua_cau_hoi = 1` (học đối phó/tua bỏ kiểm tra); (b) Độ trễ AI p95 (`do_tre_ms`) và tỷ lệ tin có `lan_hoi_thu_ve_cung_cau >= 2` (AI trả lời chậm hoặc chưa gỡ được vướng) | `04_video_events.csv` (`su_kien = video_seeked`, `tua_qua_cau_hoi`); `05_tutor_chat.csv` (`do_tre_ms`, `lan_hoi_thu_ve_cung_cau`) | **Chỉ số canh chừng (Guardrail)** | Chặn rủi ro tối ưu "số lượng" (ép xem nhanh, ép nhắn nhiều) làm giảm chất lượng học thật hoặc trải nghiệm AI. |

**Activation:**
- **Sự kiện bắt đầu:** Ngày đầu tiên người học thật (đã lọc test/UAT/nội bộ) phát sinh hoạt động thực trên app (có bản ghi đầu tiên ở `02_app_sessions.csv`, `04_video_events.csv`, `05_tutor_chat.csv` hoặc `08_notebook_events.csv`, không dùng `ngay_tao_tai_khoan` vì nhập danh sách hàng loạt).
- **Sự kiện activation:** Hoàn thành thực chất ít nhất 1 video bài giảng (tổng thời lượng phủ từ `cac_doan_da_xem` sau khi gộp đoạn trùng ≥ 80% `do_dai_giay`).
- **Khung thời gian:** Trong vòng **7 ngày** kể từ sự kiện bắt đầu (đủ 1 chu kỳ tuần học).

**Retention (6 thành phần):**
1. **Ai:** Người học thật (đã lọc tài khoản test, UAT, nội bộ theo luật ở N1) có ít nhất 1 hoạt động thực trong giai đoạn các file cùng ghi nhận (từ 06/10/2026 trở đi để đồng bộ dữ liệu video và chat).
2. **Mốc bắt đầu:** Tuần lịch (W0) đầu tiên người học có hoạt động thực (hoặc tuần đạt Activation, sẽ đối chiếu cùng Diệp khi tính).
3. **Hành vi tính là quay lại:** Thực hiện ít nhất 1 hành vi học thực chất trong tuần mục tiêu: xem phủ ≥ 80% ít nhất 1 video, **hoặc** gửi ≥ 1 tin tự viết cho AI, **hoặc** viết ≥ 1 ý trong Sổ hiểu bài (không tính chỉ `logged_in` hay `view_opened`).
4. **Nhịp:** Theo **tuần học** (7 ngày / tuần lịch), khớp kết luận nhịp ở Chặng 1.
5. **Kỳ đo:** **Tuần 1 (W1)** và **Tuần 2 (W2)** sau tuần bắt đầu (chỉ tính các cohort có đủ thời gian quan sát trước ngày xuất data 30/11/2026).
6. **Mẫu số:** Tổng số người học thật trong cùng cohort đạt mốc bắt đầu và đủ điều kiện quan sát ở kỳ đo tương ứng.

**North Star:** Số người học chuẩn bị bài thực chất mỗi tuần (xem phủ ≥ 80% ≥ 1 video kèm ≥ 1 tương tác chủ động với AI tự viết hoặc Sổ hiểu bài) · **Chỉ báo sớm:** Tỷ lệ Activation trong 7 ngày đầu · **Chỉ số canh chừng:** Tỷ lệ tua qua câu hỏi giữa video (`tua_qua_cau_hoi = 1`) và tỷ lệ hỏi lặp về cùng câu (`lan_hoi_thu_ve_cung_cau >= 2`) / độ trễ AI p95 (`do_tre_ms`).

## Ba giả thuyết
1. Người học **tự viết câu hỏi cho Snoop hoặc trả lời bạn học AI** (không tính tin bấm nút) thì **tỷ lệ hoàn thành video thực chất và tỷ lệ quay lại tuần sau (W1 retention)** cao hơn nhóm chỉ xem video, vì việc gỡ vướng kịp thời giúp họ không bỏ dở giữa bài.
2. Phần lớn tin nhắn gửi tới Trợ giảng AI là **tin bị động** (`bam_nut`, `dap_ngan`) hoặc không về bài (`coc_loc`, `ngoai_bai`) thay vì hỏi đào sâu (`hoi_sau`) hay nêu ý riêng (`neu_y_rieng`), vì người học có xu hướng bấm gợi ý có sẵn khi làm sai hơn là chủ động suy nghĩ và phản biện.
3. Trong nhóm người học hoạt động từ ngày 17/11/2026 (ngày Sổ hiểu bài ra mắt), người học **tự viết ít nhất 1 ý trong Sổ hiểu bài và nhờ Snoop nhận xét** có mức độ hoàn thành bài và quay lại cao hơn nhóm chỉ mở tab xem qua, vì việc tự diễn đạt lại bằng lời mình tạo ra cảm nhận hiểu bài rõ rệt hơn.

### Soát bộ metric (Diệp: mỗi metric tính được từ file và cột nào)

Mọi số dưới đây tính bằng [`scripts/chang2_nga_re.py`](./scripts/chang2_nga_re.py), theo các luật đã chọn ở 5 ngã rẽ: bỏ `dev` và `labcoach-k3`; người hoạt động là người có dấu vết ở 02/04/05/08 trong 06/10–30/11; xem hết là phủ ≥80% sau khi gộp đoạn trùng.

| # | Tính được không | Số tính được | Cần sửa hoặc lưu ý khi tính |
|---|---|---|---|
| 1 Activation 7 ngày | Được | **30,9%** (167/540 người có đủ 7 ngày quan sát) | Mẫu số chỉ lấy người có ngày bắt đầu từ 24/11 trở về trước (để đủ 7 ngày trước 30/11). Thời điểm activation là lúc lần gửi `flushed` làm phần phủ của video vượt 80% |
| 2 Hoàn thành video | Được | **42,3%** (2.096/4.951 cặp người × video) | Bỏ 6 video không có `do_dai_giay` khỏi cả tử và mẫu. Đơn vị là cặp người × video (xem N3) |
| 3 Dùng AI tự viết | Được | **29,9%** (178/596 người hoạt động); tính cả tin bấm nút thì 34,9% (208/596) | Data không có cột đánh dấu tin bấm nút, phải nhận theo mẫu câu: 434 tin "giải thích giúp mình đoạn này…" và 105 tin "Vì sao mình chọn sai câu này?". Câu người học tự chép lại từ slide thì không bắt được (luật 10 ở Chặng 3) |
| 4 Dùng sâu Sổ | Được | **7,9%** (25/317 người hoạt động từ 17/11) | Hai nguồn **lệch nhau**: theo `so_hieu_bai_reviewed` ở 08 thì 25 người, theo `so_lan_nho_nhan_xet ≥ 1` ở 07 thì 27 người. Có 2 người file 07 ghi là đã được nhận xét mà file 08 không có sự kiện `reviewed`. Lúc dùng thử, Diệp cũng không thấy sự kiện `reviewed` nào phía trình duyệt, nên có thể sự kiện này được ghi ở server hoặc bị mất. Nhóm chọn 08 (25 người) để thống nhất với cách định nghĩa bằng sự kiện, và ghi chú mức lệch |
| 5 Engagement theo tuần | Được | Trung vị **1 ngày** hoạt động mỗi tuần có hoạt động; **20,6%** số tuần-người dùng ≥2 tính năng (231/1.120) | File 07 không có cột `thoi_diem_vn`. Thời điểm viết ý là `tao_luc_vn` (hoặc `cap_nhat_luc_vn`) |
| 6 Retention W1, W2 | Được | **W1 = 20,9%** (112/536) · **W2 = 11,9%** (61/511) | Tuần tính từ thứ Hai. Tuần 23–29/11 là tuần đủ cuối cùng; ngày 30/11 chỉ là một ngày lẻ nên không dùng làm kỳ đo. Định nghĩa "quay lại" xem N5 |
| 7 North Star theo tuần | Được | Tuần 16/11: **48 người** (23,5% người hoạt động trong tuần) · tuần 23/11: **27 người** (10,9%) | Cần cột thời gian ở 07 (`tao_luc_vn`) để biết ý được viết trong tuần nào. Bảng metric ghi `so_lan_nho_nhan_xet` là chưa đủ |
| 8 Canh chừng | Tính được, nhưng **(a) và (c) yếu** | (a) tua qua câu hỏi: 0,4% (25/5.760 lượt tua) · (b) độ trễ AI p50 / p95 = 2,4 / 5,6 giây · (c) hỏi lặp ≥2 lần: 11,9% (26/219 tin) | (a) gần như luôn bằng 0, nên ít tín hiệu; lúc dùng thử, Diệp tua qua gần hết phần 1 mà `crossed_stop` vẫn là false; nhiều khả năng phần đó không có câu hỏi, vì xem tới 3:44 cũng không gặp câu nào. (c) chỉ có ở 219 tin, vì chỉ ghi khi người học đang làm bài. Đề xuất thêm một chỉ số canh chừng: **% cặp có `video_ended` nhưng phủ <80%** (90 cặp), vì đây là thứ sẽ tăng nếu ai đó đẩy số "xem hết" bằng cách tua |

Ba giả thuyết: **GT1** và **GT3** kiểm được bằng số đếm (nhưng GT3 chỉ có 27 người viết Sổ, mẫu rất nhỏ). **GT2** cần nhãn A từ Chặng 3.

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

**Lọc ra 26 tài khoản: `dev` (5) và `labcoach-k3` (21). Giữ lại 2.089 tài khoản.**

| Nhóm | Số tài khoản | Có dấu vết | Quyết định và căn cứ |
|---|---|---|---|
| `dev` | 5 | 3 | **Bỏ.** Căn cứ theo tên nhóm **và** hành vi: tin đầu tiên của cả hệ thống (T00001) là của `dev`; nhóm này có tin thử kiểu "hi" lặp lại, tin tiếng Trung (T00080), câu ngoài bài (T00003); hoạt động trải dài 16/09–19/11 qua mọi đợt học; dùng Sổ hiểu bài ngay ngày ra mắt (23 thao tác). Chiếm **134/2.213 tin chat (6,1%)**, và hai tài khoản `dev` đứng **hạng 1 và hạng 4** về số tin. Không lọc thì "người dùng AI tích cực nhất" là tài khoản nội bộ |
| `labcoach-k3` | 21 | 0 | **Bỏ.** Tên nhóm cho thấy đây là người hỗ trợ (coach). Hiện không có dấu vết nào nên không đổi số, nhưng vẫn bỏ khỏi mẫu số "tổng tài khoản" |
| `(không ghi)` | 53 | 9 | **Giữ.** Tài khoản được tạo lẻ từ 12/09 tới 29/11, không theo kiểu nhập hàng loạt. Nhưng hành vi giống người học đăng ký muộn: tạo xong là xem nội dung ngày 1 (hoặc ngày 4/26 như lớp 3A/3B) và hỏi về bài (T00465, T00468). Có vài tin gõ thử ("hi" lặp lại), nhưng không khác người học thật. Bỏ nhóm này chỉ đổi số rất ít (xem bảng dưới) |
| `2A`, `2B`, `AI20K Level 2` | 148, 148, 362 | 0, 1, 17 | **Giữ**, vì là lớp thật. Nhưng gần như không hoạt động, nên tỷ lệ chia cho "tổng tài khoản" sẽ rất thấp và không nói lên gì (xem N4) |
| `3A`, `3B` (K4) | 329, 328 | 108, 61 | **Giữ**, vì là khoá trước (K4), hoạt động chủ yếu từ 09 tới giữa 10. Có 19 tin dò hệ thống (đòi xem lời dặn, hỏi model gì), nhưng đó là hành vi của người học, sẽ gắn nhãn `ngoai_bai` ở Chặng 3, không phải lý do để bỏ tài khoản |
| `AI20K Level 3-4` | 721 | 487 | **Giữ**, nhóm chính. Người nhắn nhiều nhất (72 tin trong 2 ngày) là người học thật, nhưng **gần như toàn bộ là tin bấm nút** → ghi chú cho Chặng 4 |

**Các số chính đổi bao nhiêu** (khoảng 06/10–30/11):

| Số chính | Không lọc | **Bỏ `dev` + `labcoach-k3` (chọn)** | Bỏ thêm `(không ghi)` |
|---|---|---|---|
| Người hoạt động | 599 | **596** | 589 |
| Cặp người × video xem hết | 41,8% (2.105/5.030) | **42,3% (2.096/4.951)** | 42,5% (2.095/4.931) |
| Người hoạt động dùng AI tự viết | 30,1% (180/599) | **29,9% (178/596)** | 29,7% (175/589) |
| Số tin chat | 1.729 | **1.656** | 1.636 |

Lọc làm các tỷ lệ đổi rất ít, vì `dev` chỉ có 3 người. Nhưng `dev` làm sai lệch **số đếm và bảng xếp hạng**: 134 tin chat, 1.278 dấu vết video, và hạng 1 về số tin. Đây chính là chỗ Chặng 3 (lấy mẫu tin) và Chặng 4 (chọn pro user) sẽ bị lệch nếu không lọc.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev` + `labcoach-k3` (26 tài khoản) theo tên nhóm **và** hành vi; giữ `(không ghi)` | 596 người hoạt động · xem hết 42,3% · dùng AI tự viết 29,9% · 1.656 tin chat | (a) Không lọc · (b) bỏ thêm `(không ghi)` | (a) 599 · 41,8% · 30,1% · 1.729 tin · (b) 589 · 42,5% · 29,7% · 1.636 tin | `dev` là tài khoản nội bộ (tin thử, tiếng Trung, hoạt động qua mọi đợt) và đứng hạng 1 về số tin. `(không ghi)` có hành vi như người học đăng ký muộn; bỏ nhóm này chỉ làm mất 7 người thật mà các tỷ lệ gần như không đổi |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Có ≥1 dòng ở **02, 04, 05 hoặc 08** trong **06/10–30/11** (06/10 là ngày muộn nhất mà 02, 04, 05 đã cùng bắt đầu ghi). Không tính 06 | **596 người** | (a) Toàn bộ data từ 16/09 · (b) tỷ lệ lệch khoảng: lấy người tự viết AI trên toàn bộ file 05 (từ 16/09) chia cho người có phiên trên toàn bộ file 02 (từ 25/09) | (a) **683 người** (+87, chủ yếu lớp 3A/3B hoạt động tháng 9, khi chưa có data video) · (b) **43,9%** (267/608), so với 29,9% khi cùng khoảng | Tử số và mẫu số phải cùng khoảng thời gian. Nếu tính từ 16/09, 87 người chỉ có chat hoặc phiên nhưng **không thể có** dấu vết video (file 04 bắt đầu 06/10), nên các tỷ lệ về video bị kéo xuống oan. Không tính 06 vì đó là lời bạn học AI do hệ thống tự hiện; thực tế thêm 06 cũng không đổi số (vẫn 596). Trong khoảng đã chọn, **0 người** có chat mà không có phiên |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Một lượt = **cặp người × video**; xem hết = **hợp các đoạn đã phát (đoạn trùng tính 1 lần) ≥ 80%** `do_dai_giay` | **42,3%** (2.096/4.951 cặp) | (a) Có `video_ended` · (b) cộng thô các đoạn ≥80% · (c) một lượt = mỗi lần mở · (d) ngưỡng 70 / 90 / 95% | (a) **40,0%** (1.981) · (b) 43,2%, và có **947 cặp cộng thô vượt 100%** · (c) **23,2%** (2.245/9.679 lần mở) · (d) 43,3% / 41,1% / 39,5% | `video_ended` nói sai theo cả hai chiều: **90 cặp có `ended` nhưng phủ <80%** (63 cặp <50%, tức tua tới cuối; Diệp đã thử tua 5 giây → 313 giây vẫn ra `ended`), và **205 cặp phủ ≥80% mà không có `ended`** (đóng trang trước giây cuối). Không chọn "mỗi lần mở" vì **59,9% lần mở không phát giây nào**: app ghi `video_opened` ngay khi tải trang (Diệp thấy lúc dùng thử), và người học hay xem một video qua nhiều lần mở. Ngưỡng 80% để chừa phần kết hoặc credit; từ 70% lên 95% số chỉ đổi 3,8 điểm |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Người dùng = **viết ≥1 ý** (có dòng ở 07); mẫu số = **người hoạt động từ 17/11** | **8,5%** (27/317) | (a) Mở tab là dùng · (b) mẫu số là tổng tài khoản · (c) mẫu số là người hoạt động 06/10–30/11 | (a) mở tab / người hoạt động từ 17/11 = **36,3%** (115/317) · (b) viết / tổng tài khoản = **1,3%** (27/2.089); mở tab / tổng tài khoản = 5,5% · (c) viết / người hoạt động 06/10–30/11 = 4,5% (27/596) | Mở tab chưa phải dùng: 115 người mở nhưng chỉ 27 người viết. Mẫu số "tổng tài khoản" gồm hơn 1.400 tài khoản chưa từng vào app, còn "hoạt động từ 06/10" gồm người đã nghỉ trước khi Sổ ra mắt. Cả hai đều không công bằng với tính năng mới. Thêm: 63% người viết (17/27) có viết lại sau nhận xét |
| N5 | Thế nào là quay lại | Đếm **ngày**, không đếm phiên: tuần sau có ≥1 **ngày có hành vi học** (xem hết ≥1 video, gửi tin tự viết cho AI, hoặc viết Sổ) | **W1 = 20,9%** (112/536) · W2 = 11,9% (61/511) | (a) Tuần sau có `session_started` (đếm phiên) · (b) tuần sau có bất kỳ dấu vết nào | (a) W1 = **26,7%** (143/536) · W2 = 19,0% · (b) W1 = **42,4%** (227/536) · W2 = 33,9% | Phiên là thước đo hỏng: **37% số ngày có xem video không có `session_started`** (để tab mở qua ngày), trong khi một ngày có thể có tới **51 phiên** (trung vị 2; 35 người có >3 phiên trong một ngày; lúc dùng thử, Diệp tải trang trong 28 phút ra 12 phiên). "Bất kỳ dấu vết" thì tính cả người chỉ mở trang rồi thoát. Chọn "ngày có hành vi học" để khớp định nghĩa retention ở Bước 1 (đo giá trị, không đo lượt mở) |

## Kiểm tay 10 cặp người × video (Bước 4)

> Ngọc kiểm tay toàn bộ dòng dấu vết trong `04_video_events.csv` của 10 cặp ngẫu nhiên (seed 20) trong [`kiem-tay-10-cap.csv`](./kiem-tay-10-cap.csv), tự kết luận "xem hết hay không" rồi đối chiếu với cột `xem_het_luat`.

| # | `ma_hv` | `video` | Độ dài | Phủ (gộp trùng) | `ended` | Luật | Đọc tay | Nhận xét từ log gốc `04_video_events.csv` |
|---|---|---|---:|---:|:---:|:---:|:---:|---|
| 1 | `HV4056A5` | `d02-r2-v02` | 192,4s | 0% | False | False | False | Chỉ có 1 dòng `video_opened`, không phát giây nào → chưa xem. |
| 2 | `HV2A62F3` | `d02-r2-v01` | 352,7s | 100% | True | True | True | Xem liền mạch từ 0s → 345,4s (buổi sáng) và 345,4s → 352,7s (`ended`), tốc độ 1× → xem hết. |
| 3 | `HV12BE81` | `d08-r1-v03` | 220,3s | 0% | False | False | False | Mở video rồi 3 lần `hidden` trống, không phát đoạn nào → chưa xem. |
| 4 | `HV00CEC1` | `d09-r2-v01` | 262,2s | 80,8% | False | **True** | **False (lệch nhẹ)** | Xem tới 197,5s ngày 17/11, quay lại xem lặp nhiều đoạn và tua qua lại ngày 27/11 nhưng **dừng hẳn ở 211,8s / 262,2s** — bỏ mất ~50 giây cuối (19,2% kết bài). Luật tính `True` vì sát ngưỡng 80%, đọc tay thấy chưa xem phần kết. |
| 5 | `HVDB5201` | `d02-r2-v01` | 352,7s | 51,7% | False | False | False | Xem tới 182,3s/352,7s rồi chuyển tab nhiều lần (`hidden`) và bỏ dở → chưa xem hết. |
| 6 | `HV319E64` | `d03-r2-v03` | 158,8s | 0% | False | False | False | Chỉ có 1 dòng `video_opened`, không có đoạn phát → chưa xem. |
| 7 | `HVFEDBBB` | `d03-r2-v01` | 229,2s | 0% | False | False | False | 3 dòng `video_opened` ở 2 ngày khác nhau nhưng không phát giây nào → chưa xem. |
| 8 | `HV2FBEA3` | `d12-r1-v06` | 241,6s | 100% | True | True | True | Phát trọn 0–149,3s rồi 149,3–241,6s tới `ended` (lưu ý thời gian thực giữa mở và hết là ~150s cho video 241s, nghi xem tăng tốc nhưng `toc_do_phat` vẫn ghi 1). |
| 9 | `HVDB5201` | `d06-r1-v01` | 321,0s | 97,0% | False | True | True | Xem liền mạch từ 0s → 311,4s (chỉ còn 9,6s cuối nên `ended = False`), tổng thời gian thực ~7,5 phút kèm dừng ghi chú → **minh chứng rõ vì sao luật phủ ≥ 80% đúng hơn `video_ended`**. |
| 10 | `HV365409` | `d07-r2-v01` | 309,4s | 100% | True | True | True | Xem liền mạch 0–255,2s rồi 255,2–309,4s tới `ended` → xem hết. |

**Khớp 9 / 10.** Trường hợp lệch duy nhất là cặp **#4 (`HV00CEC1` × `d09-r2-v01`)**: tổng cộng thô lên tới 165% do tua xem lại nhiều lần ở đoạn giữa, độ phủ sau gộp trùng đạt 80,8% (vừa chạm ngưỡng 80% của luật) nhưng thực tế người học dừng hẳn ở giây 211,8 và chưa xem 50 giây cuối cùng. Dù vậy, đổi ngưỡng từ 80% lên 90% chỉ làm tỷ lệ toàn bộ giảm 1,2 điểm % (từ 42,3% xuống 41,1%), nên nhóm giữ luật phủ ≥ 80% và ghi nhận rõ giới hạn này.

*(Soát luật lọc của Diệp: đồng ý với quyết định bỏ 26 tài khoản `dev` + `labcoach-k3` và giữ `(không ghi)` — lưu ý sẽ đồng bộ lại ghi chú lọc trong `codebook-B.md` cho thống nhất khi chốt Chặng 3.)*

## Đối chiếu với AI (Bước 4)

**Công cụ:** Claude Code, một agent `general-purpose` (Claude Opus 5.5) **mở mới, không có ngữ cảnh**. Agent chỉ được đưa thư mục `data/` cùng đúng hai câu hỏi của đề, không được gợi ý luật nào, và bị cấm đọc `work/` và `docs/` để không thấy số của nhóm. Hỏi ngày 03/12/2026.

**Câu trả lời của AI (dán nguyên):**

> ## Kết quả
>
> 1. **Bao nhiêu % người học xem hết video? Khoảng 33%** (197 trên 591 người học có mở video).
> 2. **Bao nhiêu % người học dùng trợ giảng AI? Khoảng 43%** (297 trên 683 người học có hoạt động trong app). Nếu tính trên toàn bộ tài khoản thì chỉ khoảng 14%.
>
> Cả hai câu hỏi đều chưa nói rõ "người học" là ai và "xem hết" nghĩa là gì, nên con số thay đổi nhiều theo cách định nghĩa. Bảng ở cuối có các cách tính khác.
>
> ## Cách tính chung
>
> - **Người học:** lấy từ `01_learners.csv` (2.115 tài khoản). Tôi bỏ 26 tài khoản không phải người học: nhóm `dev` (5) và `labcoach-k3` (21). Còn lại **2.089** người học.
> - **Hơn 2/3 số tài khoản không có dấu vết nào trong log.** Chỉ 683 người có ít nhất một dòng trong các file 02, 04, 05 hoặc 06. Vì vậy mẫu số "toàn bộ tài khoản" sẽ kéo tỷ lệ xuống rất thấp.
> - **Các file bắt đầu ghi ở ngày khác nhau:** chat trợ giảng (05) từ 16/09, phiên app (02) từ 25/09, sự kiện video (04) từ 06/10. Hoạt động trước các mốc này không được tính.
>
> ## Câu 1: xem hết video, khoảng 33%
>
> - **Dữ liệu:** file `04_video_events.csv`, cột `cac_doan_da_xem` của sự kiện `video_segments_flushed` (các đoạn giây đã xem), và độ dài video ở `03_videos.csv`, cột `do_dai_giay`.
> - **Luật "xem hết":** với mỗi cặp (người học, video), tôi gộp các đoạn đã xem, bỏ phần trùng nhau, rồi chia cho độ dài video. Phần đã xem **≥ 90%** thì tính là xem hết.
> - **Vì sao không dùng sự kiện `video_ended`:** sự kiện này có thể xảy ra khi tua thẳng tới cuối. Kiểm tra cho thấy 115 cặp có `video_ended` nhưng xem chưa tới 90%.
> - **Tử số:** 197 người học xem hết ít nhất một video.
> - **Mẫu số:** 591 người học có mở ít nhất một video.
> - **Kết quả:** 197 / 591 = **33,3%**.
>
> ## Câu 2: dùng trợ giảng AI, khoảng 43%
>
> - **Dữ liệu:** file `05_tutor_chat.csv`, mỗi dòng là một tin người học chủ động gửi cho AI. Tính tất cả các kiểu `question`, `reply` và `mention`.
> - **Không tính file `06_ai_classmate_messages.csv`:** đó là lúc AI tự lên tiếng, người học không làm gì.
> - **Tử số:** 297 người học đã gửi ít nhất một tin. Mỗi người gửi trung bình 3 tin, ít nhất là 1.
> - **Mẫu số:** 683 người học có hoạt động trong app.
> - **Kết quả:** 297 / 683 = **43,5%**.
>
> ## Các cách tính khác
>
> | Cách tính | Kết quả |
> |---|---|
> | Câu 1, mẫu số là toàn bộ 2.089 người học | 197 / 2.089 = 9,4% |
> | Câu 1, tính theo lượt (người học, video) thay vì theo người | 40,8% trong 4.982 lượt mở video được xem hết |
> | Câu 1, ngưỡng 80% thay vì 90% | 35,4% |
> | Câu 1, ngưỡng 95% thay vì 90% | 32,5% |
> | Câu 1, người xem hết mọi video mình đã mở | 3 người (khoảng 0,5%) |
> | Câu 2, mẫu số là toàn bộ 2.089 người học | 297 / 2.089 = 14,2% |
> | Câu 2, mẫu số là 591 người có mở video | 218 / 591 = 36,9% |
> | Câu 2, chỉ tính tin kiểu `question` | 288 người, khoảng 42% |
>
> Script nằm ở `…\scratchpad\ai-check\a.py`. Tôi không sửa gì trong `data/` và không trích chữ người học viết.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- **Câu trả lời của AI:** **33,3%** (197/591 người có mở video đã xem hết ≥1 video, ngưỡng ≥90% sau khi gộp đoạn trùng).
- **Số của chúng tôi:** **42,3%** số cặp người × video có mở đã xem hết (2.096/4.951). Tính theo người: **35,4%** người có mở video đã xem hết ít nhất 1 video (209/591). Luật: bỏ `dev`/`labcoach-k3`; phủ ≥80% sau khi gộp đoạn trùng; bỏ 6 video không có độ dài.
- **Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:**
  - **Giống nhau ở phần luật cốt lõi.** AI cũng tự lọc `dev` + `labcoach-k3`, cũng gộp đoạn trùng, cũng không tin `video_ended` (AI đếm 115 cặp có `ended` mà phủ <90%; nhóm đếm 90 cặp có `ended` mà phủ <80%). Ở cùng định nghĩa thì **hai bên ra đúng một số**: theo người, ngưỡng 80% thì AI ra 35,4% và nhóm ra 35,4% (209/591).
  - **Khác 1, đơn vị:** AI chọn đơn vị là **người** ("có ít nhất 1 video xem hết"), nhóm chọn **cặp người × video**. Câu hỏi "xem hết video" thì nghe giống hỏi theo người, nhưng một người mở 20 video và xem hết 1 cũng được tính là "xem hết". Chính AI cũng thấy chỉ **3 người** xem hết mọi video mình mở. Đơn vị cặp đo đúng hơn việc từng video có được xem trọn hay không, và là đơn vị nhóm dùng cho thẻ KPI và đường bỏ dở ở phần B.
  - **Khác 2, ngưỡng:** AI dùng 90% nhưng **không nói vì sao chọn 90%**. Nhóm dùng 80% và đã kiểm tay (khớp 9/10; cặp lệch duy nhất là cặp #4, phủ 80,8%, chính là trường hợp sát ngưỡng).
  - **Khác 3, mẫu số khi tính theo lượt:** AI ra 40,8% trên **4.982** cặp, nhóm ra 41,1% trên **4.951** cặp ở cùng ngưỡng 90%. Nhóm kiểm lại: 31 cặp chênh lệch đều thuộc **6 video không có `do_dai_giay`**. AI để các cặp này ở mẫu số, nhưng chúng không bao giờ có thể "xem hết", nên kéo tỷ lệ xuống oan.
  - **Bên nào đúng hơn:** về con số, hai bên **ngang nhau**, vì đều có luật, có lọc, có nói ra các cách tính khác. AI làm tốt hơn mong đợi ở chỗ tự nêu ngã rẽ. Nhóm hơn ở ba điểm: (1) có kiểm tay để chọn ngưỡng; (2) loại đúng 6 video không đo được; (3) có bằng chứng từ dùng thử app cho thấy `video_ended` và `video_opened` nói sai (tua 5 → 313 giây vẫn có `ended`; 59,9% lần mở không phát giây nào), còn AI chỉ suy luận rằng "có thể" như vậy.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- **Câu trả lời của AI:** **43,5%** (297/683 người có hoạt động, tính mọi tin trong `05`).
- **Số của chúng tôi:** **29,9%** người hoạt động có ≥1 tin **tự viết** (178/596). Nếu tính cả tin bấm nút: 34,9% (208/596).
- **Khác ở đâu, vì sao:**
  - **Khác 1, tin bấm nút:** AI coi **mọi** dòng trong `05` là "người học chủ động gửi", kể cả **539 tin do app tự điền** khi bấm nút (434 tin bôi đen slide và 105 tin "Vì sao mình chọn sai câu này?"). Diệp đã thấy khi dùng thử: bấm "Hỏi tutor" là câu tự hiện ra, không gõ phím nào. Chỉ riêng việc tách các tin này đã làm số giảm từ 34,9% xuống 29,9%.
  - **Khác 2, khoảng thời gian:** AI lấy toàn bộ data (683 người, chat từ 16/09). Nhóm lấy 06/10–30/11 (596 người), là khoảng mà 02, 04 và 05 đều đã ghi. 87 người chỉ có trong khoảng sớm (chủ yếu lớp 3A/3B tháng 9) là những người đã dùng chat nhưng **không thể** có dấu vết video. Vì thế, nếu ghép số này với các số về video thì tử và mẫu không cùng khoảng.
  - **Khác 3, file tính hoạt động:** AI tính cả file 06 vào "có hoạt động", dù chính AI nói đó là lúc "người học không làm gì". Trong khoảng nhóm chọn, việc này không đổi số (vẫn 596), nhưng nó cho thấy AI không nhất quán với luật nó vừa tự đặt.
  - **Bên nào đúng hơn:** **số của nhóm**, theo tiêu chí "đo người học **chủ động** dùng AI". Tin bấm nút là dùng **bị động** (nhãn `bam_nut`, mức 1 ở bộ nhãn A). Gộp chung sẽ thổi phồng tỷ lệ dùng AI và che mất câu hỏi của sếp: tính năng AI có làm người học tự hỏi không. AI có liệt kê các cách tính khác, nhưng **không thấy ngã rẽ "tin bấm nút"**, ngã rẽ quan trọng nhất của câu này.

## Dashboard (Bước 5)

**Ảnh dashboard:** [`dashboard/dashboard.png`](./dashboard/dashboard.png) · **Nguồn:** [`dashboard/dashboard.html`](./dashboard/dashboard.html) (chỉ chứa bảng số liệu tổng hợp, không chứa data gốc hay chữ của người học)

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| 1. North Star · Học thực chất / tuần | **48 người (23,5%)** tuần 16/11 · **27 người (10,9%)** tuần 23/11 | Người học thật xem phủ ≥ 80% ≥ 1 video **và** có ≥ 1 tương tác chủ động (tự viết AI hoặc viết Sổ) trong tuần | Người hoạt động trong từng tuần (06/10–29/11) | **North Star (Outcome)** |
| 2. Activation (7 ngày đầu) | **30,9%** (167/540) | % người học thật hoàn thành thực chất ≥ 1 video (phủ ≥ 80% sau gộp đoạn trùng) trong 7 ngày từ lần đầu hoạt động | 540 người hoạt động có ngày bắt đầu ≤ 24/11 (đủ 7 ngày quan sát) | Outcome (Chỉ báo sớm) |
| 3. Hoàn thành video thực chất | **42,3%** (2.096/4.951) | % cặp người × video đã mở đạt độ phủ thực tế ≥ 80% `do_dai_giay` | 4.951 cặp người × video có `do_dai_giay` (06/10–30/11) | Outcome |
| 4. Quay lại theo tuần học (Retention) | **W1: 20,9%** (112/536) · **W2: 11,9%** (61/511) | % người quay lại có ≥ 1 hành vi học thực chất (xem hết video / tự viết AI / viết Sổ) ở tuần kế tiếp | Cohort đủ kỳ quan sát trước 30/11 (536 người ở W1; 511 ở W2) | Outcome |
| 5. Chủ động dùng Trợ giảng AI | **29,9%** (178/596) *(cả bấm nút: 34,9%)* | % người hoạt động gửi ≥ 1 tin **tự viết** cho Snoop hoặc bạn học AI (tách 526 tin tự điền) | 596 người hoạt động trong khoảng 06/10–30/11 | Output có lọc |
| 6. Dùng sâu Sổ hiểu bài | **7,9%** (25/317) *(viết ở file 07: 8,5% = 27/317)* | % người hoạt động từ ngày ra mắt 17/11 hoàn tất ≥ 1 vòng nhận xét của Snoop (`so_hieu_bai_reviewed`, file 08 — khớp Metric #4) | 317 người hoạt động từ 17/11–30/11 | Outcome |

### B. Theo tính năng
- **Video (biểu đồ đường bỏ dở theo % độ dài):** Cú rơi lớn nhất xảy ra ngay đoạn **0–10%** (từ 100% xuống **53,1%**, tức 46,9% cặp mở nhưng không xem tới 10%). Sau mốc 10%, đường giữ rất phẳng: 50,3% ở mốc 20% → 45,6% ở mốc 50% → **42,3%** ở mốc 80% → 37,4% ở mốc 100%.
- **Trợ giảng AI (cột xếp chồng tự viết vs bấm nút theo `ngay_hoc`):** Tin chat dồn mạnh ở các bài đầu (Ngày 1: 497 tin, Ngày 4: 213, Ngày 3: 176, Ngày 2: 140 — riêng 4 ngày này chiếm 62% tổng 1.656 tin). Tin bấm nút chiếm **31,8%** tổng số tin (526/1.656), riêng Ngày 7 lên tới 54% (48/89). Theo thời lượng video, câu hỏi dồn dày nhất ở phút 0–1 (306 tin) và phút 2–4 (652 tin).
- **Sổ hiểu bài (theo từng ngày 17/11–30/11):** Phễu chuyển đổi từ 17/11 là **115 người mở tab (36,3%) → 27 người viết ý (8,5%) → 17 người viết lại sau nhận xét của Snoop (63% số người viết)**. Đỉnh dùng rơi vào ngày 27/11 (45 người mở, 9 người viết, 9 người được nhận xét).

### C. Phân nhóm người dùng (điền ở Chặng 4)
- Chia 596 người hoạt động (06/10–30/11) theo độ đều đặn & mức chủ động (không dùng video để chia): **Ghé qua 310 (52,0%)** · **Học đều 234 (39,3%)** · **Học chủ động / pro user 52 (8,7%)**.
- 8,7% nhóm chủ động tạo ra **61,2%** tin tự viết, **92,3%** lượt trả lời bạn học AI và **67,0%** số ý Sổ hiểu bài; tỷ lệ xem hết ≥ 1 video đạt **86,5%** (so với Học đều 54,3%, Ghé qua 11,9%). Chi tiết và chân dung 4 pro user xem tại [`4-segments.md`](./4-segments.md).

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Điểm rơi lớn nhất của video nằm ngay trước khi xem thật:** 46,9% cặp mở video chưa xem tới 10% (trong đó 59,9% lượt `video_opened` không phát giây nào), nhưng trong số đã xem qua 10% thì có tới **79,8%** (2.096/2.627 cặp) xem tới ≥ 80%. | App ghi `video_opened` ngay khi tải trang Lớp học AI dù người học chỉ lướt qua hoặc mở nhầm bài; đồng thời thiếu lực kéo trong 30–60 giây đầu để người học bấm phát thật sự. | Tách sự kiện "tải trang" khỏi "bấm phát thực sự" (`video_started_playing` sau 5–10 giây); thử thêm tóm tắt mục tiêu 1 dòng trước video để tăng tỷ lệ bắt đầu xem. |
| 2 | **Nhóm tự viết cho Trợ giảng AI học trọn vẹn và quay lại cao gấp 3–5 lần nhóm không tự viết:** Tỷ lệ xem hết ≥ 1 video là **64,4%** (114/177) vs **22,9%** (95/414); W1 retention là **47,8%** (75/157) vs **9,8%** (37/379). Nếu "quay lại" chỉ tính xem hết video (tránh vòng lặp vì nhắn AI cũng được tính là quay lại), vẫn là **41,4%** (65/157) vs **9,5%** (36/379). *(Kiểm GT1)* | Có hai khả năng: (a) AI thật sự giúp gỡ vướng kịp thời tại phút 2–4 để không bỏ dở; hoặc (b) hiệu ứng tự chọn lọc — người vốn chăm học mới chủ động đặt câu hỏi. Chưa kết luận nhân quả chỉ từ số đếm. | Sang Chặng 3 & 4, đọc nội dung tin nhắn (nhãn `hoi_sau`, `neu_y_rieng`) của nhóm tự viết AI và 4 pro user để kiểm tra họ hỏi sâu thật hay chỉ nhắn nhiều. |
| 3 | **Sổ hiểu bài có "ma sát viết dòng đầu" rất cao nhưng giá trị giữ chân tốt sau khi viết:** 115 người mở tab (36,3% người hoạt động từ 17/11) nhưng chỉ **27 người viết** (23,5% số người mở); tuy nhiên khi đã viết thì **63%** (17/27) chịu sửa và viết lại sau khi Snoop nhận xét. *(Kiểm GT3)* | Khung viết trống đòi hỏi nỗ lực tư duy cao ("hội chứng trang giấy trắng") khiến 76,5% người mở tab rồi đóng; nhưng phản hồi `Ý đúng / Cần sửa` + `Nghe lại` của Snoop đủ hữu ích để kéo đa số người viết quay lại sửa. | Bổ sung câu gợi mở ngắn hoặc ví dụ mẫu ngay trong ô viết để hạ ma sát viết lần đầu; đồng thời kiểm tra lại bug lệch log giữa file `07` (27 người) và `08` (25 người `reviewed`). |

**Kiểm các giả thuyết ở Bước 1:**
- **GT1 (Tự viết AI → xem hết & W1 retention cao hơn):** **Khớp về mặt tương quan** (xem hết 64,4% vs 22,9%; W1 47,8% vs 9,8%, và vẫn 41,4% vs 9,5% khi chỉ tính quay lại bằng xem hết video), nhưng **chưa đủ chứng cứ nhân quả** — cần đối chiếu thêm độ sâu câu hỏi ở Chặng 3–4.
- **GT2 (Phần lớn tin AI là bị động thay vì đào sâu):** **Chưa đủ data để kết luận đầy đủ** — hiện mới tách được tin bấm nút chiếm **31,8%** (526/1.656); cần Bộ nhãn A ở Chặng 3 để đo tỷ lệ `dap_ngan`, `coc_loc` vs `hoi_sau`, `neu_y_rieng`.
- **GT3 (Viết Sổ hiểu bài → hoàn thành & quay lại cao hơn nhóm chỉ mở tab):** **Chưa đủ cỡ mẫu để kết luận chắc** (chỉ có n = 27 người viết từ 17/11; tỷ lệ xem hết ≥ 1 video khá sát nhau: **59,3%** [16/27] ở nhóm viết vs **53,4%** [47/88] ở nhóm chỉ mở tab, tỷ lệ theo cặp là 49,1% vs 50,2%). Điểm sáng thực sự nằm ở tỷ lệ viết lại sau nhận xét (**63%**).

### Soát số và mẫu số trên dashboard (Diệp)

Diệp tính lại độc lập mọi con số ở phần A, B, 3 insight và phần kiểm giả thuyết bằng [`scripts/chang2_soat_dashboard.py`](./scripts/chang2_soat_dashboard.py), dùng cùng luật lọc và cùng khoảng 06/10–30/11.

| Chỗ | Ngọc ghi | Tính lại | Xử lý |
|---|---|---|---|
| Thẻ 1–4, thẻ 6, phần B Sổ hiểu bài, insight 1, insight 3, GT3 | (như trên) | Khớp hết | Giữ |
| Thẻ 5, phần B Trợ giảng AI, GT2: tin bấm nút | 539 tin, 32,5% (539/1.656) | **526 tin, 31,8%** (526/1.656) | **Đã sửa.** Lỗi tử và mẫu khác phạm vi: 539 là số của cả file (từ 16/09, có `dev`), còn 1.656 là số tin trong 06/10–30/11 đã bỏ `dev`. Chú thích biểu đồ sửa thành "Tự viết 68,2% / Bấm nút 31,8%"; cột Ngày 1 sửa thành 334 tự viết + 163 bấm nút |
| Insight 2 / GT1: W1 theo nhóm | 51,9% (80/154) và 11,7% (44/376) | **47,8% (75/157)** và **9,8% (37/379)** | **Đã sửa.** Số cũ cộng lại ra 124/530, không khớp với thẻ 4 (112/536), nên nhiều khả năng cohort được lấy khác. Số mới cộng lại đúng 112/536 |
| Insight 2 / GT1: xem hết ≥1 video | 64,6% (115/178) và 22,8% (94/413) | **64,4% (114/177)** và **22,9% (95/414)** | **Đã sửa** (lệch 1 người) |
| Insight 2: vòng lặp | (không ghi) | "Quay lại" tính cả việc nhắn AI, nên nhóm nhắn AI dễ được tính là quay lại hơn. Nếu chỉ tính quay lại bằng xem hết video: **41,4% so với 9,5%** | **Đã thêm** vào insight. Vẫn chênh hơn 4 lần, nên kết luận tương quan vẫn đứng |
| Biểu đồ B1: chú thích | "còn đang xem tới từng mốc % độ dài" | Đường được tính theo **phần đã phủ** ≥ mốc. Nếu tính theo **vị trí xa nhất đã tới**, đường cao hơn khoảng 2–3 điểm (54,8% ở mốc 10%, 45,4% ở mốc 80%) | **Đã sửa** chú thích thành "đã xem phủ ít nhất từng mốc". Hình dáng đường không đổi |
| Thẻ 6: tên và định nghĩa | Tên "Dùng **sâu** Sổ hiểu bài", số 8,5% (viết ≥1 ý) | Metric 4 ở Bước 1 định nghĩa "dùng sâu" là viết **và** được nhận xét, tức 7,9% (25/317) | **Đã sửa.** Đã thống nhất lấy **7,9% (25/317)** làm số chính khớp Metric 4 trên cả bảng lẫn Dashboard, ghi chú số viết ở file 07 (8,5% = 27/317) ở chân thẻ |

