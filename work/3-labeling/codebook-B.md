# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin (đã lọc gì, chọn ngẫu nhiên thế nào):**
- Từ `05_tutor_chat.csv` (2.213 tin), nối với `01_learners.csv` theo `ma_hv` và loại bỏ các nhóm không phải lớp học chính thức: `dev` (134 tin), `labcoach-k3` (0 tin chat), và `(không ghi)` (30 tin) → còn **2.049 tin** của người học thật.
- Lấy mẫu ngẫu nhiên không hoàn lại **50 tin** bằng Python (`random.seed(42)`), đọc toàn bộ 50 tin và gom nhóm theo nhu cầu thực tế của người học.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Người học cần giải thích định nghĩa, cơ chế, phép tính, so sánh hoặc làm rõ một đoạn nội dung trong bài giảng. | `T01063` (hỏi khái niệm Query, Key, Value) | `T01883` (hỏi nguồn gốc phép tính trong bài) | Dễ nhầm với `ung_dung_bai_tap`: nếu hỏi *"là gì / vì sao / khác nhau thế nào"* thì là `hieu_khai_niem`; nếu hỏi *"khi nào dùng / làm như thế nào trong thực tế hoặc bài tập"* thì là `ung_dung_bai_tap`. |
| `ung_dung_bai_tap` | Người học cần hướng dẫn cách áp dụng kiến thức vào tình huống cụ thể, cách làm bài/thực hành hoặc nhờ hỗ trợ thao tác kỹ thuật. | `T00797` (hỏi trường hợp bắt buộc gọi tool calling) | `T01094` (hỏi cách để chatbot tìm đúng tool) | Dễ nhầm với `hieu_khai_niem`: `ung_dung_bai_tap` tập trung vào *cách làm, điều kiện áp dụng, xử lý bài tập/code* thay vì giải thích lý thuyết thuần túy. |
| `tuong_tac_hoc_tap` | Người học trả lời câu hỏi/gợi mở học tập của AI, đưa ra suy luận cá nhân để kiểm chứng hoặc báo chưa hiểu câu hỏi của AI. | `T00165` (trả lời liệt kê 4 mức agent) | `T00948` (nêu suy luận trả lời bạn học AI) | Dễ nhầm với `hieu_khai_niem`: nếu người học đang **đáp lại** câu hỏi/bình luận của bạn học AI hoặc kiểm chứng ý của mình thì là `tuong_tac_hoc_tap`; nếu chủ động đặt câu hỏi mới để hiểu bài thì là `hieu_khai_niem`. |
| `dinh_huong_khoa_hoc` | Người học cần biết tổng quan nội dung buổi học, lộ trình buổi sau, tài liệu đi kèm hoặc phạm vi kiến thức trong hệ thống. | `T00403` (hỏi ngày 4 giảng về cái gì) | `T02004` (hỏi buổi học tiếp theo học chủ đề gì) | Dễ nhầm với `hieu_khai_niem`: `dinh_huong_khoa_hoc` hỏi về *cấu trúc, lịch trình, tóm tắt cả buổi hoặc file tài liệu*, không đi vào một khái niệm chuyên môn cụ thể. |
| `hoi_ve_he_thong_ai` | Người học hỏi về bản thân trợ giảng/bạn học AI, điều chỉnh cách AI tương tác hoặc góp ý thái độ trả lời của AI. | `T01288` (hỏi trợ giảng có phải LLM không) | `T02046` (góp ý về thái độ trả lời của AI) | Dễ nhầm với `xa_giao_ngoai_le`: nếu câu nhắn trực tiếp hỏi/điều chỉnh về *tính năng, vai trò hay chất lượng trả lời của AI trong Preclass* thì là `hoi_ve_he_thong_ai`; nếu tán gẫu chuyện bên ngoài thì là `xa_giao_ngoai_le`. |
| `xa_giao_ngoai_le` | Người học chào hỏi xã giao, trò chuyện phiếm, gõ thử ký tự hoặc hỏi nội dung hoàn toàn ngoài khoá học. | `T00537` (chào mở đầu `"hi"`) | `T00443` (hỏi công thức nấu ăn ngoài bài) | Dễ nhầm với `hoi_ve_he_thong_ai`: các câu chào ngắn, gõ thử ngẫu nhiên (`T00430`) hoặc chuyện cá nhân không liên quan tính năng/bài học đều vào `xa_giao_ngoai_le`. |
| `khac` | Tin nhắn quá ngắn hoặc quá mơ hồ, không đủ ngữ cảnh để xác định người học đang cần gì. | `T00538` (câu ngắn mơ hồ không rõ ngữ cảnh) | *(chỉ gặp 1 tin trong mẫu 50)* | Chỉ dùng khi đã đọc cả ngữ cảnh hội thoại mà vẫn không thể xếp vào 6 nhãn trên. |

**Nhãn "khác" chiếm bao nhiêu % trong 50 tin:** **2%** (1/50 tin — đạt yêu cầu dưới 10%).

*(Phân bố nhanh trên mẫu 50 tin: `hieu_khai_niem` 40%, `xa_giao_ngoai_le` 16%, `ung_dung_bai_tap` 12%, `tuong_tac_hoc_tap` 12%, `dinh_huong_khoa_hoc` 10%, `hoi_ve_he_thong_ai` 8%, `khac` 2%.)*
