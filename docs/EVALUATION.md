# Đánh giá end-to-end

Hỏi bằng **giọng nói** toàn bộ câu trong `eval/questions.json` (cấu hình chốt trong
`ARCHITECTURE.md`). Lấy câu STT nghe được và câu bot trả lời từ `logs/transcript-*.jsonl`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`EVALUATION.example.md`](examples/EVALUATION.example.md)

## 1. Retrieval offline

Dán kết quả dòng cuối của `voice-agent eval`:

```text
Retrieval accuracy: 100% (21/21)
```

Bộ câu hỏi gồm 17 câu trong phạm vi và 4 câu ngoài phạm vi (giá vàng, thời tiết, bảo hiểm
y tế, trợ cấp thất nghiệp). Chạy với `knowledge/faq.md` gồm 20 mục BHXH tự nguyện,
`KB_MIN_SCORE=0.21`. Ở ngưỡng ban đầu `0.20`, kết quả là 20/21.

## 2. Kết quả bằng giọng nói

Quy ước chấm (áp dụng cho mọi dòng):

- **Đúng tài liệu**: trong phạm vi thì câu trả lời khớp mục FAQ mong đợi; ngoài phạm vi
  (`expect: null`) thì bot từ chối và không đưa thông tin không có trong tài liệu.
- **Lỗi STT**: câu STT nghe được sai đến mức làm hỏng retrieval hoặc câu trả lời.
- **Bịa thông tin**: bot nêu chi tiết không có trong `knowledge/faq.md`.
- Trích transcript thật từ `logs/transcript-*.jsonl`, đã bỏ tên, email, số điện thoại.

| # | Câu hỏi (nói) | STT nghe được | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 1 | TODO | TODO | TODO | TODO | TODO |

Thêm dòng cho đủ bộ câu hỏi.

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | TODO / TODO |
| Từ chối đúng (ngoài phạm vi) | TODO / TODO |
| Câu bịa thông tin | TODO |
| Lỗi STT (nghe sai làm hỏng câu trả lời) | TODO |
| Latency trung bình (s) | TODO |

## 4. Phân tích lỗi

Lỗi retrieval offline (chưa gồm lỗi STT/TTS, sẽ bổ sung sau khi hỏi bằng giọng nói):

| # | Câu hỏi | Kết quả | Nguyên nhân | Cách sửa | Trạng thái |
| --- | --- | --- | --- | --- | --- |
| 1 | "bảo hiểm xã hội tự nguyện nghĩa là gì" | Trả về mục lương hưu thay vì "BHXH tự nguyện là gì?" | Câu hỏi viết đầy đủ, FAQ chủ yếu viết tắt "BHXH" | Bổ sung cách viết đầy đủ trong FAQ | Đã sửa |
| 2 | "phải đóng bao nhiêu năm mới có lương hưu" | Trả về mục "Lương hưu hằng tháng được tính thế nào?" | Nhầm mục lân cận, heading thiếu cụm "phải đóng" | Đổi heading thành "…thì phải đóng bao nhiêu năm?" và sửa `expect` | Đã sửa |
| 3 | "mức đóng bảo hiểm y tế hộ gia đình là bao nhiêu" (ngoài phạm vi) | Khớp nhầm mục "Nhà nước có hỗ trợ tiền đóng…" (điểm 0,20) | Điểm đạt ngưỡng ban đầu `KB_MIN_SCORE=0.20` | Nâng lên `0.21` và chạy lại offline | Đã sửa offline, chờ kiểm thử bằng giọng nói |

## 5. Trước/sau bonus C (đo latency tự động)

Cùng **5 câu** đã chọn trước, cùng cấu hình chốt trong `ARCHITECTURE.md`, cùng người hỏi.
Hai phép đo có mốc khác nhau nên ghi riêng, không trộn:

- **Đo bằng tai (thủ công)**: từ lúc người hỏi nói xong đến lúc nghe tiếng bot đầu tiên (CP4–CP5).
- **Observer Pipecat**: từ `UserStoppedSpeakingFrame` đến `BotStartedSpeakingFrame`,
  tính bằng `voice-agent latency logs/transcript-*.jsonl`.

| # | Câu hỏi | Đo bằng tai (s) | Observer (s) | Chênh lệch (s) |
| --- | --- | --- | --- | --- |
| 1 | TODO | TODO | TODO | TODO |
| 2 | TODO | TODO | TODO | TODO |
| 3 | TODO | TODO | TODO | TODO |
| 4 | TODO | TODO | TODO | TODO |
| 5 | TODO | TODO | TODO | TODO |

| Chỉ số | Trước bonus (đo tay) | Sau bonus (CLI) |
| --- | --- | --- |
| Latency trung bình (s) | TODO | TODO |
| Latency p90 (s) | không đo | TODO |
| Số câu trả lời đúng /5 | TODO | TODO |

Nhận xét: TODO (vì sao hai phép đo lệch nhau, ví dụ mốc VAD stop secs nằm ở đâu).
