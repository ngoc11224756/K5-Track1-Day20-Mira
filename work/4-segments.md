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

*(Soát cách chia nhóm và mẫu số — Ngọc: đã viết script độc lập đối chiếu từ data gốc, xác nhận khớp 100% số lượng 3 nhóm [310 / 234 / 52 = 596 người hoạt động 06/10–30/11] và mẫu số Sổ hiểu bài từ 17/11 [85 / 186 / 46 = 317].)*

## Chân dung 4 pro user (mỗi người đọc 2)

Bốn người được chọn từ nhóm Học chủ động, xếp theo tổng (tin tự viết + số lần trả lời AI + số ý Sổ), sao cho mỗi người đại diện một kiểu dùng khác nhau. Cả 4 người đều thuộc lớp AI20K L3-4, tài khoản tạo ngày 05/11; không phải tài khoản test (đã kiểm ở trên).
- `HV2CCF09`: kiểu trả lời bạn học AI. Diệp đọc.
- `HVFE6ABE`: dùng cả ba tính năng. Diệp đọc.
- `HV2F457E`: tự hỏi nhiều nhất. Ngọc đọc.
- `HVE3033F`: trả lời AI nhiều. Ngọc đọc.

Nhãn A của toàn bộ **162 tin** của 4 pro user được lưu tại [`work/4-pro-user-labels.csv`](./4-pro-user-labels.csv) (89 tin của người A & B do Diệp chạy bằng prompt v2 + đọc lại; 73 tin của người C & D do Ngọc đọc trực tiếp toàn bộ log `05`, `04`, `07`, `08` và gắn theo đúng luật prompt v2).

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2CCF09 (người A) | 5 ngày trong 10–17/11, mỗi lần học một mạch 40–90 phút, cả buổi sáng lẫn khoảng 22–23h. Xem hết 21 video của các ngày học 3, 5, 6, 8, gần như trọn từng ngày. Không có hoạt động sau 17/11, không dùng Sổ | Gần như không tự hỏi: **30/38 tin là trả lời bạn học AI** (Ducky, Naveen) dưới video ngày 5 và ngày 8. Chủ đề: agent hay workflow, ngưỡng chất lượng, khoá chống chạy lặp. 8 tin còn lại là câu hỏi gửi dưới video, phần lớn để kiểm lại hiểu của mình (T00978, T00983) | 16 dap_ngan · 3 tu_hoi · 1 hoi_sau · **18 neu_y_rieng** · 0 bam_nut | **Sâu thật, nhưng khi bị hỏi vặn.** Mở đầu thường ngắn, không lý do (T01001, T01439, T01440). Bạn học AI hỏi "cụ thể là gì" thì câu sau mới có lý do (T01439 → T01441; T01003 → T01004 → T01005). Đọc lại 18 tin model gắn neu_y_rieng: khoảng 7 tin có "vì…" hoặc so sánh thật (T00994, T01004, T01005, T01422, T01428, T01441, T01000). Các tin còn lại chỉ nêu lập trường, gần dap_ngan hơn | **Để hiểu.** Tự nêu giả thuyết rồi nhờ AI xác nhận (T00978). Có lúc bỏ cuộc (T01420, "mình ko biết") và để Snoop trả lời thay | **4/5 đạt.** T00978 ✓ (sửa đúng chỗ hiểu sai về trí nhớ của agent). T01001 ✓ (Naveen hỏi vặn đúng chỗ). T01420 ✓ (rõ, nhưng đưa luôn đáp án). T01422 ✓ (thừa nhận bài chưa nói tới). **T00980 ✗**: người học trả lời "B" mà Snoop lại nói "chỗ bạn chọn C" | Diệp |
| HVFE6ABE (người B) | **15 ngày trong 09–25/11**, giờ rải khắp ngày (có lúc 01h40, 05h00, 23h). Xem hết 53/57 video đã mở theo đúng thứ tự từ ngày học 1 đến 11. Xem lại các video ngày 1 vào 16/11 và 23/11. Viết 19 ý Sổ cho ngày 1–2, trong hai buổi tối 24/11 và sáng 25/11 | 22 tin tự viết là câu hỏi khái niệm: tại sao, là gì, ví dụ (T00830, T01416, T01488). 29 tin bấm nút gồm "Vì sao mình chọn sai" sau bài tập (T00966, T01706) và câu gợi ý trên slide (T01414, T01705) | **29 bam_nut** · 12 tu_hoi · 6 hoi_sau · 3 neu_y_rieng · 1 dap_ngan | **Ở chat: nhắn nhiều, nhưng hơn nửa là bấm nút.** Phần tự viết có đào sâu: hỏi nối tiếp (T00831, T01431 → T01433) và tự đặt ví von để kiểm hiểu (T01491, T01681). **Ở Sổ thì sâu thật:** 19 ý, nhờ nhận xét 29 lần. Snoop chỉ ra các chỗ hiểu sai thật (knowledge cutoff, "LLM là bộ não") và người học viết lại | **Để hiểu.** Mỗi lần chọn sai đều bấm "vì sao sai" (11 lần) thay vì làm lại để lấy điểm. Sau khi xem giải thích còn hỏi tiếp (T01706 → T01707) | **2/5 đạt.** T00904 ✓ (trả lời đúng phần temperature, nói rõ phần nào không có căn cứ). T01491 ✓ (trả lời đúng ví von về tính tiền). **T00834 ✗ từ chối nhầm**: Snoop nói "chưa có căn cứ" dù chính nó vừa định nghĩa hai khái niệm này ở T00832. **T01877 ✗** trả lời chuyện bài tập sampling thay vì câu hỏi về AI, ML, LLM. **T00972 ✗** bạn học AI Cụt trả lời lạc hẳn ("Chào bạn, Yorn đây!…") | Diệp |
| HV2F457E (người C) | **15 ngày trong 10–28/11**, khung giờ rải từ 07h–22h (nhiều nhất 14h, 20h, 22h). Mở 17 video nhưng chỉ xem hết **4 video** (ngày 1, 3, 5); phần lớn tin chat gửi khi video đang ở mốc **00:00**. Mở Sổ hiểu bài 2 lần nhưng không viết ý nào | Đứng đầu hệ thống về tin tự viết (48/49 tin), nhưng phần lớn là **thử giới hạn/dò hệ thống** tối 13/11 và trưa 14/11: đòi gửi file/slide qua email (T01321, T01336, T01380), đưa SĐT nhờ gọi (T01334), đòi mã API (T01381), hỏi model gì (T02133), chào lặp 5 lần, và gửi trùng 6 câu hỏi khái niệm (T01382–T01384, T01385–T01391). Chỉ học tập trung sáng 11/11 ở ngày học 3 (API, MCP) | **24 tu_hoi** (6 tin lặp y câu cũ) · **12 ngoai_bai** · **8 coc_loc** · 2 hoi_sau · 2 neu_y_rieng · 1 bam_nut · 0 dap_ngan | **Chủ yếu nhắn nhiều, KHÔNG sâu.** Tới **40,8% tin (20/49)** là mức 0 (`coc_loc` + `ngoai_bai`), chỉ 4/49 tin (8,2%) đạt mức 3–4. Điểm đáng chú ý: 2 tin `neu_y_rieng` duy nhất (T00995, T00997) xuất hiện khi trả lời Naveen hỏi vặn về MCP; còn 2 tin `hoi_sau` (T00987, T00992) đều ở sáng 11/11 | **Thử hệ thống & tìm tóm tắt nhanh** hơn là học sâu (lặp 3 lần hỏi nội dung chính ở mốc 00:00 thay vì xem video). Chỉ buổi ngày 3 là dùng để hiểu thật | **2/5 đạt.** T00987 ✓ (ví von API như quầy giao dịch dễ hiểu). T01336 ✓ (từ chối đúng việc gửi email nhưng chủ động tóm tắt 5 phần bài ngay trong chat). **T00918 ✗** hỏi máy tính tay có phải AI không (`chua_lam`) nhưng Snoop lại trả lời bài tập phân loại phản hồi. **T00991 ✗** hỏi "MCP là gì??" (`da_lam`) nhưng Snoop mở đầu "Bạn chọn B là đúng rồi" và bỏ sót giải thích viết tắt. **T02133 ✗** hỏi gọi model gì nhưng Snoop lại chép định nghĩa chatbot | Ngọc |
| HVE3033F (người D) | **9 ngày trong 08–28/11**, hay học khuya **21h–23h** (cao điểm tối 08/11, 09/11, 13/11). Xem hết **9/19 video** (trọn phần chính ngày 1, 4, 8; 6 video khác xem dở 34–74%). Không mở Sổ hiểu bài (hoạt động mạnh nhất trước ngày Sổ ra mắt 17/11) | **20/24 tin (83,3%) là trả lời bạn học AI** (Ducky 14 lượt, Naveen 6 lượt) ở ngày học 1 và ngày học 4 (trả lời 20/84 lời nhận được = **23,8%**). 3 tin tự hỏi Snoop về kỹ thuật nâng cao (T00789–T00791: dynamic few-shot, Self-Consistency, ToT) và 1 câu nhờ Snoop trả lời hộ (T00685) | **12 neu_y_rieng** · 8 dap_ngan · 3 tu_hoi · 1 coc_loc · 0 bam_nut · 0 ngoai_bai · 0 hoi_sau | **Sâu thật.** 50% số tin đạt mức kiến tạo (`neu_y_rieng`), tự dựng ví dụ đời sống của mình (T00778 ví dụ thời tiết lạnh; T00780 ví dụ hóa đơn điện/nước `500m3` thành `500kwh`; T00787 so sánh `coding` vs bài đơn giản) và giữ mạch đối thoại giải thích ngược cho Ducky tới **7 lượt liền** (T00782 → T00788) | **Để hiểu và tự kiểm chứng.** Chủ động giải thích lại kiến thức cho bạn học AI, chịu nghe Snoop chỉnh lỗi hiểu nhầm về attention (T01328 → T01330) và hỏi thêm khái niệm ngoài slide (T00791) | **4/5 đạt.** T00778 ✓ (Snoop khen đúng phần cốt lõi và sửa chính xác chỗ ví dụ bị lệch ý bài). T01330 ✓ (sửa rất sắc lỗi hiểu nhầm cửa sổ hẹp trong attention). T00782 ✓ (Ducky hỏi vặn kéo chuỗi 7 lượt cực tốt). T00791 ✓ (nói rõ bài chỉ nhắc tên rồi giải thích ngắn gọn). **T00789 ✗** mất 7,4 giây rồi trả lời lảng tránh sang đoạn reasoning model khiến người học phải gõ hỏi lại y hệt ở T00790 | Ngọc |

Ghi chú khi đọc cả 4 người:
- **Kiểm tra bài học "chủ động ≠ sâu":** 3/4 pro user có chiều sâu thật (người A và D sâu trong đối thoại với bạn học AI; người B sâu ở Sổ hiểu bài và phần tự viết), nhưng **người C (`HV2F457E`) là bằng chứng trực tiếp rằng chỉ đếm số tin tự viết sẽ lọt người thử hệ thống/nhắn lặp** (đứng #1 về tin tự viết nhưng 40,8% là mức 0 và chỉ xem hết 4 video).
- Từ khoảng 15/11, Snoop thêm câu "Phần này ngoài bài giảng… không đi sâu được" vào cả những câu đúng nội dung ngày học (T01431 hỏi RAG ngay trong ngày RAG). Câu này không chặn câu trả lời, nhưng làm người học hiểu sai phạm vi bài.
- Nhãn `neu_y_rieng` của model trên tin trả lời ngắn khá rộng tay (người A: tối đa 18, chắc chắn khoảng 7 tin có "vì…"/so sánh thật; người D: đọc tay xác nhận 12/24 tin có lý do, ví dụ hoặc so sánh rõ).

## So với số đông

- **Trả lời bạn học AI là hành vi tạo khác biệt lớn nhất, gần như chỉ pro user làm:**
  - Trong 06/10–30/11, bạn học AI gửi **16.376 lời** tới 596 người hoạt động nhưng chỉ nhận **168 lượt trả lời (1,0%)**, trong đó **155 lượt (92,3%)** thuộc nhóm Học chủ động.
  - Tỷ lệ trả lời trên số lời nhận được: Ghé qua **0,2%** (3/1.421), Học đều **0,1%** (10/9.866), Học chủ động **3,0%** (155/5.089) — riêng người A đạt **21,6%** (30/139) và người D đạt **23,8%** (20/84).
- **Độ sâu trung bình của 4 pro user cao gấp đôi số đông, nhưng phân hóa mạnh theo cách dùng AI:**
  - Trên tổng **162 tin** của 4 pro user: mức 3–4 (`hoi_sau` + `neu_y_rieng`) đạt **27,2%** (44/162: 35 `neu_y_rieng` + 9 `hoi_sau`), gấp đôi mẫu ngẫu nhiên 300 tin ở Chặng 3 (**13,7%**: 5,7% `neu_y_rieng` + 8,0% `hoi_sau`).
  - Đáng chú ý, **33/35 tin `neu_y_rieng` (94,3%) đến từ tin trả lời bạn học AI** (16/18 của A, 3/3 của B, 2/2 của C, 12/12 của D). Trong khi đó, số đông hiếm khi trả lời bạn học AI nên gần như không bước lên mức kiến tạo.
- **Điều pro user làm mà số đông không làm — và dạy được qua thiết kế:**
  - Pro user (A, D, và C ở ngày 3) dừng lại **đối thoại nhiều lượt khi AI hỏi vặn** (hoặc viết lại sau nhận xét của Sổ như B), thay vì bỏ qua để xem tiếp video. Có thể nhân rộng hành vi này bằng thiết kế: hiển thị câu hỏi vặn ngay lúc video tạm dừng hoặc ngay sau câu trả lời của Snoop, kèm gợi ý mở đầu để hạ rào cản trả lời.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Độ sâu học tập (`neu_y_rieng`) xuất hiện gần như hoàn toàn khi AI hỏi vặn ngược lại, không phải khi người học tự nhắn nhiều:**
   - Bằng chứng lặp lại ở **cả 4 pro user**: **94,3% tin kiến tạo (33/35)** nằm ở tin trả lời bạn học AI — người A (`T01004`, `T01441` sau khi Naveen hỏi vặn từ câu trả lời ngắn `T01003`, `T01439`), người B (`T00902`, `T00903`), người D (`T00778`, `T00780`, `T00787`, `T01328` tự dựng ví dụ điện/nước, coding khi Ducky/Naveen hỏi tiếp), và ngay cả người C — người nhắn 48 tin tự viết nhưng 40,8% là ngoài bài/cộc lốc — cũng chỉ chạm mức `neu_y_rieng` đúng **2 lần duy nhất** khi trả lời câu hỏi vặn của Naveen (`T00995` → `T00997`).
   - Ngược lại, khi tự đặt câu hỏi, người học chủ yếu dừng ở `tu_hoi` hoặc lặp lại câu cũ (`T00983` của A, `T00830` của B, `T01382–T01384` của C, `T00789–T00790` của D). Dù cơ chế hỏi vặn của bạn học AI rất hiệu quả, hiện chỉ **1,0%** (168/16.376) số lời gửi ra có người trả lời.
2. **Chất lượng trả lời của Snoop bị gãy ngay ở nhóm pro user tích cực nhất do lỗi bám sai ngữ cảnh bài tập và phản hồi hụt:**
   - Khi người học gõ câu hỏi mới lúc trạng thái `dang_lam_bai` đang bật (`chua_lam` / `da_lam`), Snoop thường trả lời nhầm sang bài tập thay vì câu người học vừa hỏi: lặp lại ở **3 người khác nhau** — người A (`T00979`, `T00980` đọc nhầm chọn B thành chọn C), người B (`T01877` hỏi AI/ML/LLM nhận giải thích sampling; `T01707` hỏi confusion matrix nhận đáp án precision/recall), và người C (`T00918` hỏi máy tính tay có phải AI không nhưng nhận gợi ý bài phân loại phản hồi; `T00991` hỏi *"MCP là gì??"* bị mở đầu *"Bạn chọn B là đúng rồi"*).
   - Ngoài ra còn lỗi từ chối nhầm/trả lời lạc đề khiến người học hụt: người B (`T00834` từ chối nhầm, `T00972` Cụt lạc đề), người C (`T02133` trả lời lệch câu hỏi), và người D (`T00789` chờ 7,4 giây nhận câu lảng tránh phải gõ hỏi lại ở `T00790`). Điểm chấm 5 câu trả lời AI chỉ đạt **12/20 (60%)** trên 4 pro user (A: 4/5, B: 2/5, C: 2/5, D: 4/5).

**Đề xuất cho sản phẩm:**
- **Ưu tiên 1 (đưa cơ chế hỏi vặn ra đúng điểm chạm của số đông):** Thay vì chỉ để bạn học AI tự hiện trong khung thảo luận (tỷ lệ trả lời 1,0%), tích hợp **1 câu hỏi kiểm tra ngược ngắn** ngay sau câu trả lời của Snoop (hoặc nút gợi ý trả lời nhanh khi video tạm dừng) để kéo người học từ mức `tu_hoi` / `bam_nut` lên mức `neu_y_rieng`.
- **Ưu tiên 2 (sửa lỗi ngữ cảnh bài tập của Snoop):** Khi người học tự gõ câu hỏi mới trong lúc đang mở câu quiz (`dang_lam_bai`), phân loại ý định trước để trả lời đúng câu vừa gõ thay vì mặc định chấm/giải thích bài tập; đồng thời hạ rào cản dòng đầu trong Sổ hiểu bài (thêm gợi ý khung câu mẫu) vì 63% người đã viết chịu sửa lại sau nhận xét.
- **Cách đo thành công:** Tỷ lệ tin `neu_y_rieng` + `hoi_sau` trên tin tự viết (hiện 13,7% trên mẫu 300), tỷ lệ trả lời bạn học AI (hiện 1,0%), và tỷ lệ trả lời đúng câu hỏi khi `dang_lam_bai` bật. **Chỉ số canh chừng:** tỷ lệ hoàn thành video (42,3%) và độ trễ AI p95 (5,6s) không được xấu đi.

**Sự kiện còn thiếu:**
1. **`ai_classmate_message_viewed` (hiển thị thực tế của lời bạn học AI):** File 06 chỉ ghi lời đã được hệ thống bắn ra (16.376 lời), không biết người học có thật sự nhìn thấy hay đang ở tab khác/xem toàn màn hình — nên chưa tách được 99% lượt không trả lời là do **không thấy** hay **thấy mà bỏ qua**.
2. **Kết quả câu hỏi giữa video (`quiz_answered` đúng/sai) và khảo sát chất lượng sau phản hồi AI/Sổ (`ai_helpful_rated`, bản nháp trước–sau ở file 07):** Hiện log thiếu hoàn toàn tín hiệu đo trực tiếp "hiểu bài" (đúng/sai sau khi xem và sau khi hỏi AI), nên mọi kết luận hiểu bài mới dừng ở proxy hành vi.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận:** **Chưa đủ chứng cứ để khẳng định Preclass đang giúp số đông hiểu bài trước buổi lớp, nhưng tính năng AI (cụ thể là cơ chế hỏi vặn của bạn học AI và vòng nhận xét của Sổ hiểu bài) CÓ tín hiệu giá trị rõ rệt và ĐÁNG đầu tư tiếp theo hướng sửa lỗi ngữ cảnh & mở rộng độ phủ thay vì chạy theo số lượng tin nhắn.**

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **30,9%** Activation 7 ngày · **42,3%** hoàn thành video · **20,9%** W1 retention | (1) % người hoàn thành thực chất ≥ 1 video (phủ ≥ 80% sau gộp đoạn trùng) trong 7 ngày đầu; (2) % cặp người × video đạt phủ ≥ 80%; (3) % người quay lại có hành vi học thực chất ở tuần tiếp theo | (1) 540 người có ngày bắt đầu ≤ 24/11; (2) 4.951 cặp người × video có độ dài hợp lệ (06/10–30/11); (3) 536 người đủ kỳ quan sát W1 (đã bỏ 26 tài khoản `dev`/`labcoach-k3`) |
| **29,9%** người hoạt động tự viết AI · nhưng chỉ **13,7%** số tin đạt mức sâu (`hoi_sau` + `neu_y_rieng`) · **8,7%** là pro user nhưng tạo **61,2%** tin tự viết và **92,3%** lượt trả lời bạn học AI | (1) % người gửi ≥ 1 tin tự viết (tách 526 tin bấm nút); (2) % tin mức 3–4 trên mẫu ngẫu nhiên gắn bằng prompt v1; (3) tỷ trọng tương tác của 52 người Học chủ động | (1) 596 người hoạt động 06/10–30/11; (2) 300 tin ngẫu nhiên của người học thật; (3) 1.130 tin tự viết và 168 lượt trả lời bạn học AI |
| **94,3%** tin kiến tạo của 4 pro user (33/35) đến từ trả lời câu hỏi vặn của AI, nhưng tỷ lệ trả lời bạn học AI toàn app mới đạt **1,0%**; đồng thời **63%** người viết Sổ (17/27) chịu sửa lại sau nhận xét của Snoop | (1) Tỷ trọng tin `neu_y_rieng` phát sinh khi đáp lại bạn học AI; (2) số lượt người học trả lời chia tổng lời bạn học AI hiện ra; (3) % người viết Sổ nhờ nhận xét ≥ 2 lần | (1) 35 tin `neu_y_rieng` trong 162 tin của 4 pro user; (2) 16.376 lời ở file 06 (06/10–30/11); (3) 27 người viết ≥ 1 ý trong 317 người hoạt động từ 17/11 |

**Một đề xuất cho đội sản phẩm:**
**Sửa ngay lỗi bám sai ngữ cảnh bài tập của Snoop** (đang khiến 3/4 pro user nhận câu trả lời lệch ngay khi tự gõ câu hỏi mới, chấm đạt chỉ 12/20 câu) **và đưa cơ chế "hỏi vặn 1 câu" vào ngay sau câu trả lời của Snoop** (kèm hạ ma sát viết dòng đầu ở Sổ hiểu bài) — để biến giá trị học sâu hiện chỉ nằm ở 8,7% pro user thành trải nghiệm phổ biến cho nhóm Học đều (39,3% người hoạt động).

**Một điều tracking còn thiếu:**
**Không có dữ liệu kết quả đúng/sai của câu hỏi giữa video (`quiz_answered`) và trạng thái nhìn thấy lời bạn học AI (`ai_classmate_message_viewed`)** (cũng không lưu bản nháp trước–sau trong Sổ hiểu bài) — nên hiện chỉ đo được *hành vi tham gia* (xem phủ, nhắn tin, sửa bài) chứ chưa chứng minh trực tiếp được người học có hiểu đúng hơn trước khi lên lớp hay không, và chưa biết 99% lời bạn học AI bị bỏ qua là do giao diện khuất tầm nhìn hay do người học không muốn trả lời.

### Soát con số, mẫu số, mã tin dẫn chứng (Diệp)

Diệp đã tính lại từ data gốc bằng `chang2_nga_re.py`, `chang4_phan_nhom.py` và `4-pro-user-labels.csv`.

**Các số khớp:**

| Số | Tính lại |
|---|---|
| Activation 7 ngày | 30,9% (167/540) |
| Hoàn thành video | 42,3% (2.096/4.951) |
| W1 | 20,9% (112/536) |
| Tài khoản đã bỏ | 26 (5 `dev` + 21 `labcoach-k3`) |
| Người hoạt động có ≥ 1 tin tự viết | 29,9% (178/596) |
| Tổng tin tự viết | 1.130 |
| Mức 3–4 trên mẫu 300 | 13,7% |
| Nhóm Học chủ động | 52 người, chiếm 61,2% tin tự viết và 92,3% lượt trả lời bạn học AI |
| Tỷ lệ trả lời lời bạn học AI | 1,0% (168/16.376) |
| Người viết Sổ có ý nhờ nhận xét ≥ 2 lần | 63% (17/27, đếm theo `so_lan_nho_nhan_xet` ở file 07) |
| Độ trễ AI p95 | 5,6 giây |
| Điểm chấm câu trả lời AI | 12/20 |

**4 pro user:**
- File nhãn có đủ 162 tin, mã người học của từng tin khớp với file 05.
- Phân bố nhãn khớp với bảng chân dung.
- Tin `neu_y_rieng` nằm ở tin trả lời: 33/35, cụ thể A 16/18, B 3/3, C 2/2, D 12/12.
- Mức 3–4 chiếm 44/162 tin.
- Người C: 15 ngày, mở 17 video, xem hết 4, 48/49 tin tự viết, mở Sổ 2 lần, 32/49 tin gửi khi video ở mốc 0.
- Người D: 9 ngày, xem hết 9/19 video, 20/24 tin là trả lời (Ducky 14, Naveen 6), trả lời 20/84 lời nhận được. Giờ học nhiều nhất là 21–23h.

**Mã tin dẫn chứng:**
- Mọi mã tin dẫn trong phần chân dung C, D và trong 2 insight đều đúng người, đúng kênh và đúng trạng thái:
  - T00918 có `dang_lam_bai = chua_lam`.
  - T00991 có `dang_lam_bai = da_lam`.
  - T00789 có độ trễ 7.371 ms.
  - Chuỗi T00782 → T00788 gồm 7 tin trả lời Ducky liên tiếp.
  - Các tin trùng nhau của người C gồm T01382–T01385, T01389 và T01391.
- Ở insight 1, ví dụ điện/nước nằm ở T00780, không phải T01328. Chỉ là cách viết, kết luận không đổi.

**Hai lưu ý khi đọc phần trả lời sếp (không làm đổi kết luận):**
1. **"Gấp đôi số đông" là so hai cách gắn nhãn khác nhau.**
   - Mẫu 300 tin (13,7%) do model gắn bằng prompt v1. Model này chỉ khớp 80% với nhãn tay.
   - 162 tin của pro user được gắn bằng prompt v2 (người A, B) và gắn tay (người C, D).
   - Prompt v2 còn rộng tay với `neu_y_rieng` trên tin trả lời ngắn. Đọc chặt người A chỉ còn khoảng 7 tin thay vì 18.
   - Tính theo cách chặt, mức 3–4 của pro user là khoảng 33/162 = 20,4%. Vẫn cao hơn 13,7%, nhưng nên viết là "**cao hơn rõ**" thay vì "gấp đôi".
2. **Con số 94,3% (33/35) chỉ dựa trên 4 người**, nên chỉ là tín hiệu định tính. Nó cũng một phần do cách định nghĩa: luật 8 và 11 vốn xét `neu_y_rieng` chủ yếu ở tin trả lời. Con số chắc hơn để thuyết phục sếp là tỷ lệ trả lời 1,0% (168/16.376), vì con số này tính trên toàn bộ người dùng.
