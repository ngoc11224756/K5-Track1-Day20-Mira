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

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | | | | | |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | | | | | |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | | | | | |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | | | | | |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
