# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 28 | 93,3% |
| Model (prompt v1) với nhãn chốt | 24 | 80,0% |
| Model (prompt v2) với nhãn chốt, **chỉ đo trên nửa sau stt 16–30** | 13 / 15 | 86,7% (v1 trên cùng 15 tin: 11/15 = 73,3%) |

Chia đôi phiếu theo `stt` để không sửa prompt và chấm trên cùng một nhóm tin:
- Prompt v1 với nhãn chốt: nửa đầu (stt 1–15) khớp **13/15**, nửa sau (stt 16–30) khớp **11/15**.
- Prompt v2 chỉ được sửa dựa trên lỗi của nửa đầu, rồi đo lại trên nửa sau.
- Để tham khảo: model khớp với người 1 **24/30** và với người 2 **22/30**.
- Số liệu tính bằng `python work/scripts/chang3_do_khop.py`.

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | **2** | 0 | 0 | 0 | 2 | 0 | 0 |
| ngoai_bai | 0 | **3** | 0 | 0 | 1 | 0 | 0 |
| bam_nut | 0 | 0 | **5** | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | **2** | 0 | 1 | 0 |
| tu_hoi | 0 | 0 | 1 | 0 | **8** | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 0 | **2** | 0 |
| neu_y_rieng | 0 | 0 | 0 | 1 | 0 | 0 | **2** |

Đọc bảng:
- `bam_nut` khớp 5/5 và `hoi_sau` khớp 2/2.
- Model hay đẩy tin lên **`tu_hoi`**: 4 trong 6 lỗi (2 tin `coc_loc`, 1 tin `ngoai_bai`) cùng có model gắn `tu_hoi`. Nhãn chốt `coc_loc` chỉ khớp 2/4.
- Các lỗi còn lại nằm ở ranh giới giữa hai mức gần nhau: `dap_ngan` với `neu_y_rieng`, và `dap_ngan` với `hoi_sau`.

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| T01544 | tu_hoi | bam_nut | **Thiếu ngữ cảnh.** Model không thấy slide nên đoán tin là câu chép từ gợi ý trên slide (luật 10). Người gắn tay đọc thấy người học tự gõ câu hỏi. Luật 10 bảo "chép nguyên câu gợi ý trên slide" nhưng model không có slide để đối chiếu, nên luật này dễ bị áp nhầm. |
| T01301 | coc_loc | tu_hoi | **Thiếu ngữ cảnh.** Tin cụt, chỉ vài chữ, không có tin trước. Model đọc ra một ý hỏi, còn người gắn tay coi là câu không rõ ý (luật 6). Ranh giới "một hai chữ không rõ ý" và "câu hỏi ngắn" (luật 5) chưa rõ. |
| T00911 | neu_y_rieng | dap_ngan | **Định nghĩa mơ hồ.** Tin trả lời câu AI hỏi, có nêu ý nhưng lý do ngắn. Luật 8 tách hai nhãn bằng chữ "vì…" hoặc ví dụ của chính mình, nhưng chưa nói lý do ngắn đến đâu thì vẫn tính. Model xếp là nhắc lại đáp án. |

Ba tin sai khác: T00852 (`coc_loc` → `tu_hoi`), T00975 (`dap_ngan` → `hoi_sau`) và T00421 (`ngoai_bai` → `tu_hoi`).
- Đọc lại theo luật thì ở ba tin này **model có thể đúng, nhãn chốt có thể sai**:
  - T00975: luật 4, tin trả lời bằng cách xin giải thích lại là `hoi_sau`.
  - T00421: luật 9, câu hỏi để học kể cả kiến thức ngoài bài là `tu_hoi`.
  - T00852: luật 3 và luật 5.
- Nhóm **không sửa nhãn chốt sau khi đã xem kết quả model**, để con số 80% không bị đẩy lên giả. Ba tin này được ghi lại để bàn khi viết prompt v2 và codebook.

**Lỗi được dùng để sửa prompt v2:** chỉ T00911 và T00852, vì chỉ hai tin này nằm ở nửa đầu.

## Prompt v2 trên nửa sau (stt 16–30)

Chạy bằng cùng model `claude-sonnet-5-5`, một agent, 15 tin xáo trộn, kèm đúng ngữ cảnh như v1. Nhãn lưu ở `labels_v2_nua_sau.csv`. **Kết quả: 13/15, so với 11/15 của v1.**

| stt | Mã tin | Nhãn chốt | v1 | v2 | Ghi chú |
|---|---|---|---|---|---|
| 20 | T01301 | coc_loc | tu_hoi | **coc_loc** ✓ | Được sửa nhờ luật 5 mới (cụm cụt không có từ hỏi). Đây là lỗi cùng kiểu với T00852 ở nửa đầu, nên sửa có tác dụng ra ngoài tin dùng để sửa. |
| 24 | T01544 | tu_hoi | bam_nut | **tu_hoi** ✓ | v2 không sửa luật 10. Tin này đúng lại có thể do v2 nhấn "câu hỏi rõ ràng", hoặc do model chạy khác giữa hai lần. Không tính đây là công của v2. |
| 23 | T00975 | dap_ngan | hoi_sau | hoi_sau ✗ | Cả hai bản đều gắn theo luật 4 (xin giải thích lại). Khả năng cao nhãn chốt sai, xem phần trên. |
| 29 | T00421 | ngoai_bai | tu_hoi | tu_hoi ✗ | Cả hai bản đều gắn theo luật 9. Khả năng cao nhãn chốt sai, xem phần trên. |

Bảng nhầm lẫn của v2 trên 15 tin: hàng `coc_loc` khớp 2/2, `bam_nut` khớp 3/3, `tu_hoi` khớp 5/5, `hoi_sau` khớp 2/2. Hai lỗi còn lại: 1 tin chốt `ngoai_bai` bị gắn `tu_hoi`, 1 tin chốt `dap_ngan` bị gắn `hoi_sau`.

Đọc kết quả cho đúng:
- **15 tin là quá ít.** 11 lên 13 chỉ là chênh 2 tin, và chỉ có 1 tin (T01301) chắc chắn đúng lại nhờ phần sửa. Mỗi bản mới chạy một lần, nên có thể thay đổi giữa các lần chạy. v1 chạy trong lô khoảng 110 tin, v2 chạy trong lô 15 tin.
- Hai lỗi còn lại không do prompt. Chúng là chỗ nhãn chốt đi ngược luật 4 và luật 9. Muốn lên cao hơn thì phải xem lại codebook hoặc nhãn chốt, không phải sửa thêm prompt.
- v2 **chưa chạy lại trên mẫu 300 tin**. Phân bố bên dưới vẫn là của v1. Luật 5 mới có thể đẩy một phần `tu_hoi` sang `coc_loc`.

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

Mẫu ngẫu nhiên **300 tin**, không gồm 30 tin phiếu tay, do model gắn bằng prompt v1. Cách lấy mẫu xem `prompt.md`.

| Nhãn A | Số tin | % |
|---|---|---|
| tu_hoi | 96 | 32,0% |
| bam_nut | 89 | 29,7% |
| coc_loc | 35 | 11,7% |
| hoi_sau | 24 | 8,0% |
| ngoai_bai | 20 | 6,7% |
| dap_ngan | 19 | 6,3% |
| neu_y_rieng | 17 | 5,7% |

| Nhãn B | Số tin | % |
|---|---|---|
| hieu_khai_niem | 170 | 56,7% |
| tuong_tac_hoc_tap | 35 | 11,7% |
| xa_giao_ngoai_le | 28 | 9,3% |
| dinh_huong_khoa_hoc | 22 | 7,3% |
| hoi_ve_he_thong_ai | 19 | 6,3% |
| khac | 15 | 5,0% |
| ung_dung_bai_tap | 11 | 3,7% |

Ghi chú:
- **Gộp theo mức:**
  - Mức 0 (`coc_loc` + `ngoai_bai`): 18,3%.
  - Mức 1 (`bam_nut` + `dap_ngan`): 36,0%.
  - Mức 2 (`tu_hoi`): 32,0%.
  - Mức 3–4 (`hoi_sau` + `neu_y_rieng`): **13,7%**.

  Như vậy chỉ khoảng 1/7 số tin đi tới mức đào sâu hoặc kiến tạo.
- **Kiểm `bam_nut`:**
  - Trong mẫu có 73 tin đúng mẫu câu nút (bắt đầu bằng "giải thích giúp mình đoạn này…" hoặc chứa "vì sao mình chọn sai câu này"). Model gắn `bam_nut` cho **cả 73 tin**.
  - Model gắn thêm 16 tin `bam_nut` không theo mẫu câu, theo luật 10 (nghi chép câu gợi ý hoặc chép lời AI).
  - Ở phiếu tay, kiểu đoán này đã sai một lần (T01544). Vì vậy tỷ lệ `bam_nut` 29,7% có thể **cao hơn thực tế**. Nếu chỉ tính theo mẫu câu thì tỷ lệ là 73/300 = 24,3%.
- Đây là số trên mẫu, mỗi nhãn có sai số khoảng ±5 điểm % (mẫu 300). Model chỉ khớp 80% với nhãn chốt, nên phân bố này dùng để thấy hình dạng, không dùng làm con số chính xác.
