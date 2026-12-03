# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Số liệu chia nhóm, bảng so ba tính năng và phần kiểm tài khoản lấy từ `python work/scripts/chang4_phan_nhom.py`. Script dùng lại đúng luật của Chặng 2:
- Bỏ `dev` và `labcoach-k3`.
- Người hoạt động là người có dấu vết ở file 02, 04, 05 hoặc 08 trong 06/10–30/11. Có **596 người**.
- Xem hết = phủ ≥ 80% độ dài video.
- Tin tự viết = mọi tin trừ 526 tin do bấm nút.

## Định nghĩa nhóm

Nhóm được chia theo hai trục: **độ đều đặn** (số ngày có hoạt động) và **mức chủ động** (tin tự viết cho AI, số lần trả lời bạn học AI, số ý viết trong Sổ). **Video không dùng để chia nhóm.** Nhờ vậy, so sánh video giữa các nhóm là một phép kiểm độc lập, không bị vòng lặp "chia theo X rồi thấy nhóm khác nhau ở X".

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | ≤ 2 ngày có hoạt động trong 06/10–30/11 | 310 | 52,0% |
| Học đều | ≥ 3 ngày có hoạt động, không đạt điều kiện chủ động | 234 | 39,3% |
| Học chủ động (pro user) | ≥ 3 ngày có hoạt động **và** ít nhất một trong ba điều kiện: (a) ≥ 5 tin tự viết rải trên ≥ 2 ngày; (b) ≥ 2 lần trả lời bạn học AI (tự viết); (c) ≥ 3 ý trong Sổ hiểu bài | 52 | 8,7% |
| **Tổng** | | **596** | 100% |

Vì sao đặt ngưỡng như vậy:
- **3 ngày:** trung vị số ngày hoạt động là 2, nên ≤ 2 ngày là "vào vài lần rồi thôi".
- **Ít nhất 5 tin tự viết:** chỉ khoảng 10% người hoạt động đạt mức này (bách phân vị 90 là 6 tin).
- **Rải trên ≥ 2 ngày:** để không tính người dồn nhiều tin trong một buổi. Có 14 người vào ≥ 3 ngày và nhắn ≥ 5 tin nhưng tất cả trong 1 ngày, họ bị loại khỏi nhóm chủ động.
- **Không đếm tin bấm nút:** để người chỉ bấm nút có sẵn nhiều lần không lọt vào nhóm chủ động.

Ai vào nhóm Học chủ động nhờ điều kiện nào (một người có thể đạt nhiều điều kiện):
- 42 người nhờ điều kiện (a) tự viết.
- 20 người nhờ điều kiện (b) trả lời bạn học AI.
- 9 người nhờ điều kiện (c) Sổ hiểu bài; trong đó 4 người chỉ đạt điều kiện này.

Kiểm độ nhạy của ngưỡng (a): đổi thành ≥ 3 tin thì nhóm có 60 người, đổi thành ≥ 10 tin thì còn 37 người. Kết luận bên dưới không đổi chiều.

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ: cách kiểm và kết quả.**
- **Nhóm lớp:** 50/52 người thuộc `AI20K Level 3-4`, 1 người lớp `3A`, 1 người lớp `3B`. Không ai thuộc `dev`, `labcoach-k3` hay `(không ghi)`. Không có nhóm lớp nào chứa chữ test, uat, demo, internal hay dev.
- **Ngày tạo tài khoản:** 50 người tạo ngày 05/11, trùng ngày mở lớp AI20K. 2 người tạo ngày 10/09, đúng như lớp 3A và 3B.
- **Dấu hiệu máy hoặc tài khoản thử:**
  - Không ai có từ 3 tin trở lên cách nhau dưới 10 giây.
  - 1 người có hơn 30% số tin trùng nhau.
  - 7 người có hơn 50% số tin là bấm nút. Họ vẫn được tính vì đã đạt điều kiện tự viết hoặc trả lời AI. Chỗ bấm nút nhiều được ghi lại khi đọc chân dung (người B bên dưới).
- **Nhiễu do lớp:** nhóm chủ động gần như toàn người lớp AI20K L3-4. Vì vậy phép so sánh được kiểm lại riêng trong lớp này (xem bảng dưới).

## So sánh ba tính năng giữa các nhóm

Số là % người trong nhóm, trừ những dòng ghi khác. Sổ hiểu bài ra mắt ngày 17/11, nên phần Sổ chỉ tính người hoạt động từ 17/11: 85 người Ghé qua, 186 người Học đều và 46 người Học chủ động.

| Nhóm | Video | Trợ giảng AI | Sổ hiểu bài |
|---|---|---|---|
| Ghé qua (310) | Có ≥ 1 video xem hết: **11,9%**. Xem hết / số video đã mở: 10,4%. Trung vị số video xem hết: 0 | Có ≥ 1 tin tự viết: **18,4%**. Trung bình 0,7 tin tự viết mỗi người. Có ≥ 1 lần trả lời bạn học AI: 1,0%. Có ≥ 1 lần bấm nút: 5,8% | Mở tab Sổ: 37,6%. Viết ≥ 1 ý: **9,4%**. Được Snoop nhận xét ≥ 1 lần: 8,2% |
| Học đều (234) | Có ≥ 1 video xem hết: **54,3%**. Xem hết / số video đã mở: 48,8%. Trung vị số video xem hết: 1 | Có ≥ 1 tin tự viết: **29,9%**. Trung bình 0,9 tin tự viết mỗi người. Có ≥ 1 lần trả lời bạn học AI: 4,3%. Có ≥ 1 lần bấm nút: 21,8% | Mở tab Sổ: 32,3%. Viết ≥ 1 ý: **4,8%**. Được Snoop nhận xét ≥ 1 lần: 4,3% |
| Học chủ động (52) | Có ≥ 1 video xem hết: **86,5%**. Xem hết / số video đã mở: 61,6%. Trung vị số video xem hết: 6 | Có ≥ 1 tin tự viết: **98,1%**. Trung bình 13,3 tin tự viết mỗi người. Có ≥ 1 lần trả lời bạn học AI: 53,8%. Có ≥ 1 lần bấm nút: 57,7% | Mở tab Sổ: 50,0%. Viết ≥ 1 ý: **21,7%**. Được Snoop nhận xét ≥ 1 lần: 21,7% |
| Tất cả (596) | Có ≥ 1 video xem hết: 35,1%. Xem hết / số video đã mở: 42,3% | Có ≥ 1 tin tự viết: 29,9% | Viết ≥ 1 ý: 8,5% (27/317). Được Snoop nhận xét ≥ 1 lần: 7,9% (25/317) |

Đọc bảng:
1. **Nhóm nhỏ tạo phần lớn tương tác.** 8,7% số người (nhóm chủ động) gửi:
   - 61,2% số tin tự viết (691/1.130);
   - 92,3% số lần trả lời bạn học AI (155/168);
   - 67,0% số ý trong Sổ (69/103);
   - nhưng chỉ 29,7% số video xem hết (623/2.096).

   Vậy video là tính năng của số đông, còn AI và Sổ hiện chỉ có một nhóm nhỏ dùng.
2. **Phần video không bị vòng lặp, vì video không dùng để chia nhóm.** Kể cả khi so cùng mức đều đặn, nhóm chủ động vẫn có tỷ lệ xem hết cao hơn:

   | Số ngày hoạt động | Học đều: có ≥ 1 video xem hết | Học chủ động: có ≥ 1 video xem hết |
   |---|---|---|
   | 3–5 ngày | 41,4% (n = 152) | 78,9% (n = 19) |
   | 6–9 ngày | 71,9% (n = 57) | 85,7% (n = 21) |
   | ≥ 10 ngày | 92,0% (n = 25) | 100% (n = 12) |

   Xét riêng lớp AI20K L3-4, thứ tự vẫn giữ: Ghé qua 12,4%, Học đều 55,9%, Học chủ động 88,0%. Đây là **tương quan, chưa phải nhân quả**. Nhóm 3–5 ngày của Học chủ động chỉ có 19 người.
3. **Sổ hiểu bài chưa giữ chân được người học đều.** Trong số người hoạt động từ 17/11, tỷ lệ viết Sổ của nhóm Học đều (4,8%) còn thấp hơn nhóm Ghé qua (9,4%). Lý do có thể là nhiều người Ghé qua mới vào lần đầu sau 17/11, đúng lúc tab Sổ đang mới.
4. **Bấm nút không phải dấu hiệu của người học thụ động.** 57,7% người chủ động cũng bấm nút; nhóm Học đều gửi 296 tin bấm nút, nhóm Học chủ động 205 tin. Nếu đếm cả tin bấm nút thì nhiều người Học đều sẽ bị xếp nhầm thành pro user.

## Chân dung 4 pro user (mỗi người đọc 2)

Bốn người được chọn từ nhóm Học chủ động, xếp theo tổng (tin tự viết + số lần trả lời AI + số ý Sổ), sao cho mỗi người đại diện một kiểu dùng khác nhau. Cả 4 người đều thuộc lớp AI20K L3-4, tài khoản tạo ngày 05/11; không phải tài khoản test (đã kiểm ở trên).
- `HV2CCF09`: kiểu trả lời bạn học AI. Diệp đọc.
- `HVFE6ABE`: dùng cả ba tính năng. Diệp đọc.
- `HV2F457E`: tự hỏi nhiều nhất. Ngọc đọc.
- `HVE3033F`: trả lời AI nhiều. Ngọc đọc.

Nhãn A của toàn bộ 89 tin của hai người Diệp đọc được gắn bằng **prompt v2** (`claude-sonnet-5-5`), lưu ở `work/4-pro-user-labels.csv`. Sau đó Diệp đọc lại toàn bộ log (05, 04, 07, 08).

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2CCF09 (người A) | 5 ngày trong 10–17/11, mỗi lần học một mạch 40–90 phút, cả buổi sáng lẫn khoảng 22–23h. Xem hết 21 video của các ngày học 3, 5, 6, 8, gần như trọn từng ngày. Không có hoạt động sau 17/11, không dùng Sổ | Gần như không tự hỏi: **30/38 tin là trả lời bạn học AI** (Ducky, Naveen) dưới video ngày 5 và ngày 8. Chủ đề: agent hay workflow, ngưỡng chất lượng, khoá chống chạy lặp. 8 tin còn lại là câu hỏi gửi dưới video, phần lớn để kiểm lại hiểu của mình (T00978, T00983) | 16 dap_ngan · 3 tu_hoi · 1 hoi_sau · **18 neu_y_rieng** · 0 bam_nut | **Sâu thật, nhưng khi bị hỏi vặn.** Mở đầu thường ngắn, không lý do (T01001, T01439, T01440). Bạn học AI hỏi "cụ thể là gì" thì câu sau mới có lý do (T01439 → T01441; T01003 → T01004 → T01005). Đọc lại 18 tin model gắn neu_y_rieng: khoảng 7 tin có "vì…" hoặc so sánh thật (T00994, T01004, T01005, T01422, T01428, T01441, T01000). Các tin còn lại chỉ nêu lập trường, gần dap_ngan hơn | **Để hiểu.** Tự nêu giả thuyết rồi nhờ AI xác nhận (T00978). Có lúc bỏ cuộc (T01420, "mình ko biết") và để Snoop trả lời thay | **4/5 đạt.** T00978 ✓ (sửa đúng chỗ hiểu sai về trí nhớ của agent). T01001 ✓ (Naveen hỏi vặn đúng chỗ). T01420 ✓ (rõ, nhưng đưa luôn đáp án). T01422 ✓ (thừa nhận bài chưa nói tới). **T00980 ✗**: người học trả lời "B" mà Snoop lại nói "chỗ bạn chọn C" | Diệp |
| HVFE6ABE (người B) | **15 ngày trong 09–25/11**, giờ rải khắp ngày (có lúc 01h40, 05h00, 23h). Xem hết 53/57 video đã mở theo đúng thứ tự từ ngày học 1 đến 11. Xem lại các video ngày 1 vào 16/11 và 23/11. Viết 19 ý Sổ cho ngày 1–2, trong hai buổi tối 24/11 và sáng 25/11 | 22 tin tự viết là câu hỏi khái niệm: tại sao, là gì, ví dụ (T00830, T01416, T01488). 29 tin bấm nút gồm "Vì sao mình chọn sai" sau bài tập (T00966, T01706) và câu gợi ý trên slide (T01414, T01705) | **29 bam_nut** · 12 tu_hoi · 6 hoi_sau · 3 neu_y_rieng · 1 dap_ngan | **Ở chat: nhắn nhiều, nhưng hơn nửa là bấm nút.** Phần tự viết có đào sâu: hỏi nối tiếp (T00831, T01431 → T01433) và tự đặt ví von để kiểm hiểu (T01491, T01681). **Ở Sổ thì sâu thật:** 19 ý, nhờ nhận xét 29 lần. Snoop chỉ ra các chỗ hiểu sai thật (knowledge cutoff, "LLM là bộ não") và người học viết lại | **Để hiểu.** Mỗi lần chọn sai đều bấm "vì sao sai" (11 lần) thay vì làm lại để lấy điểm. Sau khi xem giải thích còn hỏi tiếp (T01706 → T01707) | **2/5 đạt.** T00904 ✓ (trả lời đúng phần temperature, nói rõ phần nào không có căn cứ). T01491 ✓ (trả lời đúng ví von về tính tiền). **T00834 ✗ từ chối nhầm**: Snoop nói "chưa có căn cứ" dù chính nó vừa định nghĩa hai khái niệm này ở T00832. **T01877 ✗** trả lời chuyện bài tập sampling thay vì câu hỏi về AI, ML, LLM. **T00972 ✗** bạn học AI Cụt trả lời lạc hẳn ("Chào bạn, Yorn đây!…") | Diệp |
| HV2F457E | | | | | | | Ngọc |
| HVE3033F | | | | | | | Ngọc |

Ghi chú khi đọc:
- Từ khoảng 15/11, Snoop thêm câu "Phần này ngoài bài giảng… không đi sâu được" vào cả những câu đúng nội dung ngày học. Ví dụ T01431 hỏi RAG ngay trong ngày học về RAG. Câu này không chặn câu trả lời, nhưng làm người học hiểu sai phạm vi bài.
- Nhãn neu_y_rieng của model trên tin trả lời ngắn khá rộng tay, như tin số 8 đã nêu trong `3-labeling/agreement.md`. Vì vậy con số 18 của người A nên đọc là "tối đa 18, chắc chắn khoảng 7".

## So với số đông

*(Phần của Diệp, dựa trên 2 người Diệp đọc. Chờ thêm 2 người của Ngọc.)*

- **Trả lời bạn học AI là việc gần như chỉ nhóm chủ động làm.**
  - Trong 06/10–30/11, bạn học AI gửi **16.376 lời** tới 596 người hoạt động. Người học trả lời **168 lần (1,0%)**, trong đó **155 lần** là của nhóm chủ động.
  - Tỷ lệ trả lời trên số lời nhận được: Ghé qua 0,2% (3/1.421), Học đều 0,1% (10/9.866), Học chủ động 3,0% (155/5.089).
  - Người A trả lời 30 trên 139 lời nhận được, tức 21,6%.
- **Độ sâu của pro user vẫn cao hơn số đông nhiều.**
  - Hai người Diệp đọc có 21/89 tin neu_y_rieng (23,6%) và 7 tin hoi_sau (7,9%).
  - Trên mẫu ngẫu nhiên 300 tin (Chặng 3), neu_y_rieng chỉ chiếm 5,7% và hoi_sau 8,0%.
  - Khác biệt nằm ở neu_y_rieng, và gần như toàn bộ neu_y_rieng đến từ **tin trả lời AI**: 16/18 tin của người A, 3/3 tin của người B. Số đông hiếm khi trả lời AI, nên hiếm khi có cơ hội nêu ý riêng.
- **Cái pro user làm mà số đông không làm** là tiếp tục cuộc hội thoại khi AI hỏi lại, thay vì xem tiếp video. Điều này **dạy được bằng thiết kế**: lời hỏi của bạn học AI hiện ở đâu, có gắn với lúc dừng video không, và có nhắc lại khi người học bỏ qua không.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

*(Bản nháp của Diệp, từ 2 người đã đọc. Ngọc kiểm lại xem có lặp ở 2 người của Ngọc không.)*

1. **Độ sâu xuất hiện khi AI hỏi vặn, không phải khi người học tự hỏi.**
   - Cả hai người đều chỉ nêu ý có lý do trong tin trả lời bạn học AI: người A ở T01004, T01005, T01441; người B ở T00902, T00903, T00972.
   - Khi tự hỏi, họ dừng ở mức tu_hoi hoặc hoi_sau: người A ở T00983; người B ở T00830, T01416.
   - Chuỗi hỏi vặn của Ducky và Naveen kéo câu trả lời từ ngắn sang có lý do sau 1–2 lượt: T01439 → T01441, T01003 → T01005.
   - Nhưng chỉ 1% số lời hỏi của bạn học AI có người trả lời.
2. **Snoop trả lời sai câu hỏi khi người học đang ở trong ngữ cảnh bài tập, hoặc từ chối nhầm.**
   - Khi tin gửi lúc có `dang_lam_bai = da_lam`, Snoop hay trả lời đáp án bài tập thay vì câu người học vừa gõ:
     - Người B: T01877 hỏi về AI, ML, LLM nhưng nhận giải thích bài sampling; T01707 hỏi confusion matrix nhưng nhận lại đáp án precision/recall.
     - Người A: T00979 và T00980 hỏi về quy trình nhưng bị đọc thành chọn đáp án, còn đọc sai cả đáp án người học chọn.
   - Ngoài ra Snoop từ chối nhầm ở T00834 (người B), và gắn nhãn "ngoài bài giảng" cho câu đúng bài ở T01431.
   - Với chính những người chủ động nhất, đây là chỗ AI làm họ hụt.

**Đề xuất cho sản phẩm:** *(nháp của Diệp)*
- **Đưa câu hỏi vặn vào ngay sau câu trả lời của Snoop, đúng chỗ người học vừa tự hỏi**, thay vì chỉ để bạn học AI hỏi ở mục thảo luận dưới video. Ví dụ: sau khi trả lời, Snoop hỏi lại một câu "vì sao" ngắn, có nút "bỏ qua".
- **Sửa luồng bài tập:** khi người học gõ câu mới, trả lời câu mới, không mặc định giải thích lại bài tập.
- **Đo bằng:** tỷ lệ tin neu_y_rieng và hoi_sau trên tin tự viết, và tỷ lệ trả lời trên số lời hỏi của AI (hiện 1,0%). Chỉ số canh chừng: tỷ lệ xem hết video không được giảm.

**Sự kiện còn thiếu:**
- **Lời hỏi của bạn học AI có hiện ra trước mắt người học không:** sự kiện `ai_classmate_message_viewed`, gồm vị trí hiển thị, lúc video đang phát hay đã dừng, và người học có mở luồng thảo luận không.
- File 06 chỉ ghi lời đã gửi. Vì vậy chưa biết 99% lời không được trả lời là do người học không thấy hay thấy mà bỏ qua. Hai trường hợp này cần hai cách sửa khác nhau.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ):

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| | | |
| | | |
| | | |

**Một đề xuất cho đội sản phẩm:**

**Một điều tracking còn thiếu:**
