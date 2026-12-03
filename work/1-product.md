# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| 1. Đăng nhập và mở màn hình Lớp học AI | `02_app_sessions.csv`: `logged_in`, `session_started`, `view_opened` | `ma_hv`, `thoi_diem_vn`, `thiet_bi`, `man_hinh = classroom` | Nói được người học vào app lúc nào, bằng thiết bị gì, mở màn hình nào. Không nói được họ mở tab rồi có thật sự học hay để đó. |
| 2. Mở video, xem ≥ 3 phút, dừng/tua | `04_video_events.csv`: `video_opened`, `video_segments_flushed`, `video_seeked`, `video_ended` | `video`, `ngay_hoc`, `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat`, `tua_qua_cau_hoi` | Nói được các đoạn giây trình phát đã chạy, tốc độ phát, số lần dừng/chuyển tab/tua. **Dễ nói sai:** trình phát chạy vẫn ghi `cac_doan_da_xem` dù người học bật tab khác hoặc đi chỗ khác; đoạn tua lại xem lặp bị ghi nhiều lần nếu cộng thô; `video_ended` vẫn có thể xảy ra nếu người học tua gần tới cuối. |
| 3. Trả lời câu hỏi bật lên giữa video | **Không có file/sự kiện riêng** cho việc chọn đáp án đúng/sai giữa video. Chỉ thấy gián tiếp qua `04_video_events.csv` (`tua_qua_cau_hoi = 1` nếu tua qua) hoặc `05_tutor_chat.csv` (`dang_lam_bai`, câu tự điền `"Vì sao mình chọn sai câu này?"`) | `tua_qua_cau_hoi` (file 04); `dang_lam_bai`, `lan_hoi_thu_ve_cung_cau` (file 05) | Chỉ biết người học có tua qua câu hỏi hay hỏi AI lúc đang làm bài/làm sai hay không. Không đo trực tiếp được tỷ lệ trả lời đúng/sai câu hỏi giữa video. |
| 4. Hỏi trợ giảng Snoop một câu thắc mắc (2 lượt) | `05_tutor_chat.csv`: `kenh = video_question`, `kieu = question` | `ma_tin`, `ngay_hoc`, `vi_tri_trong_video_giay`, `agent_duoc_goi`, `agent_tra_loi`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `do_tre_ms` | Nói được người học hỏi gì, ở giây thứ mấy của bài, AI trả lời gì và mất bao lâu. Không nói được người học đọc câu trả lời xong có thật sự hiểu hay chưa (như ở lượt 1 bên dưới, AI đã trả lời nhưng mình vẫn chưa hiểu rõ Hiệu ứng neo nên phải hỏi tiếp lượt 2). |
| 5. Bạn học AI lên tiếng và mình trả lời lại | `06_ai_classmate_messages.csv` (lời AI hiện ra) và `05_tutor_chat.csv` (`kenh = video_discussion_reply`, `kieu = reply` hoặc `mention`) | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` (file 06); `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi`, `cau_hoc_vien_viet` (file 05) | Nói được bạn học AI nào hiện ra ở mốc nào và người học có phản hồi lại hay không. Không nói được người học có đọc lời bạn học AI khi họ không trả lời; số lượt hiện ở file 06 có thể lặp lại nếu xem lại đoạn đó. |
| 6. Mở Sổ hiểu bài, viết ý chính và nhờ Snoop nhận xét | `08_notebook_events.csv`: `so_hieu_bai_opened`, `so_hieu_bai_reviewed`, `so_hieu_bai_closed`; và `07_notebook_entries.csv` | `module`, `y_chinh`, `che_do`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `so_giay` | Nói được người học mở sổ bao lâu, viết lại ý chính gì, nhờ Snoop nhận xét mấy lần và sửa lại bao nhiêu lần. Không có bản nháp trước khi sửa (chỉ lưu bản cuối cùng) và không ghi các tính năng mới hơn bản xuất data ngày 30/11 (như ghi chú tự do hay chuỗi ngày học). |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp):

![Lượt 1 hỏi Snoop về chi phí chìm và hiệu ứng neo](./img/snoop-1.jpg)
![Lượt 2 hỏi sâu thêm về hiệu ứng neo](./img/snoop-2.jpg)

Câu trả lời đó có giúp bạn hiểu không, vì sao: Lượt đầu Snoop mới tóm tắt định nghĩa ngắn và dẫn lại mốc video (`Phần 1 · 04:44`), chưa chỉ rõ dấu hiệu nhận biết cụ thể nên mình vẫn chưa hiểu hẳn Hiệu ứng neo và phải hỏi tiếp lượt 2. Sang lượt 2, khi Snoop đưa ví dụ cụ thể (*"lúc đầu chốt làm chatbot..."*) và phân biệt trực tiếp với chi phí chìm thì dễ hình dung hơn — nhưng vẫn thiên về giải thích khái niệm chứ chưa đưa checklist/câu hỏi cụ thể để tự kiểm tra.

**Ảnh chụp bổ sung các bước dùng thử (Xem video, Bạn học AI, Sổ hiểu bài):**

- *Xem video bài giảng (`Lớp học AI`, Ngày 2 · `Xác định bài toán cho AI`):*
  ![Giao diện xem video bài giảng](./img/video-player.png)
- *Bạn học AI (`Ducky Hay Hỏi`) lên tiếng trong tab `Trao đổi`:*
  ![Tương tác bạn học AI trong tab Trao đổi](./img/ai-classmate.png)
- *Tab `Sổ hiểu bài` (`1/3`): tự viết ý chính và nhờ Snoop nhận xét (có `Ý đúng`, `Cần sửa`, nút `Nghe lại 02:22` và `Thử một câu tình huống về ý này`):*
  ![Viết ý chính trong Sổ hiểu bài](./img/so-hieu-bai-viet.png)
  ![Nhận xét của Snoop trong Sổ hiểu bài](./img/so-hieu-bai-nhan-xet.png)

## Core Action Card (Bước 2)

**Core job của người học:** Hiểu và nắm vững kiến thức nền của bài học **trước khi lên lớp** để kịp theo tiến độ buổi học và thực hành/thảo luận hiệu quả trên lớp.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | **Người học** hoàn thành phần chuẩn bị của một bài học (xem đủ phần cốt lõi của video bài giảng, kèm tự giải đáp vướng mắc với AI hoặc tự tóm tắt/ôn lại bằng Sổ hiểu bài) trước buổi lớp | Hoàn thành thực chất bài giảng của một `ngay_hoc` (xem phủ ≥ ngưỡng % thời lượng video không tính đoạn trùng) kèm ít nhất một hành vi học chủ động (tự hỏi/đào sâu với AI hoặc viết ý trong Sổ hiểu bài) | Mở app hay đăng nhập chỉ là bước vào cửa (output), không chứng minh người học đã tiếp thu được kiến thức trước buổi lớp. |
| Xem video | **Người học** xem thực chất một video bài giảng đến hết phần nội dung chính (phủ ≥ 80% thời lượng thực tế sau khi gộp đoạn trùng, không tua bỏ qua) | Tỷ lệ phủ thời lượng video từ `cac_doan_da_xem` đạt ngưỡng hoàn thành (ví dụ ≥ 80% `do_dai_giay`) | `video_opened` chỉ là bấm mở (có thể thoát sau vài giây); ngay cả `video_ended` cũng có thể phát sinh do tua tới cuối hoặc để chạy ngầm ở tab khác. |
| Trợ giảng AI | **Người học** tự đặt câu hỏi hoặc trao đổi đào sâu/nêu ý riêng với Snoop hoặc bạn học AI về chỗ đang vướng trong bài cho đến khi gỡ được thắc mắc | Có tin nhắn tự viết có nội dung học tập (loại trừ `bam_nut`, `coc_loc`, `ngoai_bai`), đặc biệt là lượt hỏi đào sâu (`hoi_sau`) hoặc tự nêu ý riêng (`neu_y_rieng`) | "Gửi tin nhắn cho AI" hoặc "AI đã trả lời" chỉ là output; người học có thể chỉ bấm nút gợi ý sẵn, nhắn xã giao, hoặc hỏi nhiều lượt vì AI trả lời chưa trúng ý. |
| Sổ hiểu bài | **Người học** tự diễn đạt lại ý chính của bài bằng lời của mình, nhận phản hồi từ Snoop và chỉnh sửa/ôn lại để chốt hiểu biết | Tạo bản viết ý chính (`07_notebook_entries.csv`) và hoàn tất ít nhất 1 vòng nhận xét từ Snoop (`so_hieu_bai_reviewed`, lý tưởng là có viết lại `so_lan_nho_nhan_xet >= 2` hoặc hoàn thành `on_tap`) | Mở tab `so_hieu_bai_opened` chỉ là xem giao diện; giá trị học tập chỉ xuất hiện khi người học tự tổng hợp bằng lời mình và được kiểm tra lỗ hổng hiểu biết. |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action **chuẩn bị bài trước buổi lớp** thường xảy ra **theo từng đợt gắn với lịch buổi học trong tuần (khoảng 2–3 lần/tuần hoặc theo từng `ngay_hoc`)**, vì **Preclass là sản phẩm học trước buổi lớp theo tiến độ khoá học chứ không phải thói quen hằng ngày độc lập**. Vì vậy nhịp đo hợp là **theo tuần học (WAU / tỷ lệ quay lại theo tuần hoặc theo từng `ngay_hoc`)**, không phải **theo ngày (DAU)**.

**Quan sát từ `02_app_sessions.csv` (và đối chiếu `04_video_events.csv`):**
- Trong `02_app_sessions.csv` (5.560 dòng, 611 người học có dấu vết): hoạt động tập trung rõ vào các ngày trong tuần theo lịch học (cao nhất Thứ 2: 1.175 sự kiện, Thứ 6: 988, Thứ 3: 933; thấp nhất Thứ 7: 427, Chủ nhật: 619) và rơi vào các khung giờ chuẩn bị/học cố định (cao điểm 9h sáng: 956 sự kiện, 14h chiều: 533, 22h tối: 346).
- Lượng người học vào app tăng thành từng đỉnh rõ rệt theo đợt bài mới (ví dụ 09/11 có 177 người, 10/11 có 181 người, 16/11 có 116 người, 27/11 có 115 người). Trung vị số ngày hoạt động mỗi người là **2 ngày** (trung bình 3,28 ngày); trong nhóm quay lại từ 2 ngày trở lên, khoảng cách giữa 2 ngày hoạt động liên tiếp có **trung vị là 2 ngày** (75% ≤ 4 ngày, 86,5% ≤ 7 ngày).
- Đối chiếu thêm `04_video_events.csv`: mỗi `ngay_hoc` được mở dồn vào đúng 1–2 ngày lịch tương ứng với tiến độ lớp (ví dụ `ngay_hoc 5` dồn vào 12/11 với 234 lượt mở; `ngay_hoc 6` vào 13/11 với 263 lượt; `ngay_hoc 8` vào 16/11 với 330 lượt; `ngay_hoc 9` vào 17/11 với 208 lượt). Điều này xác nhận nhịp tự nhiên đi theo lịch buổi học/tuần học, khớp với giả định ban đầu.
