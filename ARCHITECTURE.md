# Kiến trúc Voice Agent

## 1. Luồng xử lý

Trình duyệt gửi âm thanh qua SmallWebRTC. STT chuyển giọng nói thành văn bản. Bộ gom lượt người
dùng kết hợp Silero VAD và dữ liệu nhận dạng để xác định lúc kết thúc lượt. LLM nhận câu hỏi và có
thể gọi `search_knowledge` để tra cứu FAQ. TTS tổng hợp câu trả lời và gửi âm thanh về trình duyệt.
Bộ gom lượt của bot lưu nội dung trả lời vào lịch sử hội thoại.

```text
Mic → WebRTC input → STT → Bộ gom lượt người dùng (Silero VAD) → LLM ↔ search_knowledge
                                                              ↓
Loa ← WebRTC output ← TTS ←────────────────────────────────────┘
          └→ Bộ gom lượt của bot
```

Mỗi phiên ghi nội dung các lượt vào `logs/transcript-<session>.jsonl`. Trợ lý phục vụ người muốn
tìm hiểu BHXH tự nguyện. Phạm vi gồm điều kiện tham gia, mức và phương thức đóng, hỗ trợ, lương hưu
và hồ sơ được đề cập trong [20 mục FAQ của nhóm](knowledge/faq.md).

## 2. Cấu hình baseline

Các giá trị dưới đây là cấu hình baseline trên máy chạy lab. Cấu hình nộp bài sẽ được chốt từ
kết quả đo ở mục 4.

| Thành phần | Provider / model | Tham số baseline |
| --- | --- | --- |
| STT | Gemini `gemini-3.5-transcribe-live` | `AGENT_LANGUAGE=vi` |
| LLM | DeepSeek `deepseek-flash` | `LLM_TEMPERATURE=0.3`, `LLM_MAX_TOKENS=300` |
| TTS | Gemini `gemini-3.8-flash-tts` | `TTS_VOICE=Kore` |
| Turn-taking | Silero VAD | `VAD_STOP_SECS=0.2`, `VAD_CONFIDENCE=0.7`, `ALLOW_INTERRUPTIONS=true` |
| Tra cứu | FAQ Markdown | `KNOWLEDGE_PATH=knowledge/faq.md`, `KB_TOP_K=3`, `KB_MIN_SCORE=0.21` |

Đã thử `deepseek-flash` qua API tương thích OpenAI với chế độ thinking tắt cho bài kiểm tra
văn bản. Model gọi `search_knowledge` trên hai câu trong bộ mẫu. Lượt trong phạm vi tìm được
FAQ và có câu trả lời. Lượt ngoài phạm vi nhận `found=false` và từ chối theo system prompt.
Bài kiểm tra này gọi API và hàm tra cứu trực tiếp. Cấu hình chạy hiện tại dùng
`LLM_PROVIDER=deepseek`, `STT_PROVIDER=gemini` và `TTS_PROVIDER=gemini`.
Gemini dùng `gemini-3.5-transcribe-live` để nhận dạng và `gemini-3.8-flash-tts` với giọng
`Kore` để đọc câu trả lời. `voice-agent check --online` xác thực được cả hai provider.

## 3. Grounding và transcript

System prompt yêu cầu bot gọi `search_knowledge` trước khi trả lời câu hỏi kiến thức và chỉ dựa
vào kết quả trả về. Với `found=false`, bot báo chưa có thông tin trong tài liệu và gợi ý hỏi chủ đề
khác. Bot có thể chào hỏi tự nhiên và hỏi lại một câu ngắn khi chưa nghe rõ hoặc câu hỏi mơ hồ.
Câu trả lời dùng tiếng Việt, ưu tiên tối đa ba câu ngắn để dễ nghe.

Transcript ghi thời điểm, mã phiên, vai trò và văn bản, cùng cờ đánh dấu lời chào hoặc lượt bot bị
ngắt khi có. Audio và API key không được ghi vào transcript. Chỉ đưa trích đoạn đã bỏ thông tin cá
nhân vào báo cáo đánh giá.

## 4. Baseline và thí nghiệm tuning

**CP1.** Sau khi `voice-agent check --online` thành công, kết nối client và hỏi năm câu trong
bảng dưới. Ghi lại chất lượng nghe, hiện tượng cắt lời và cách bot từ chối câu ngoài phạm vi.

Kiểm thử WebRTC bằng mic ảo trên Chromium gửi năm câu hỏi từ bộ mẫu. Có năm lượt STT và hai
lượt trả lời được ghi sau lời chào. Một câu bị mất chủ ngữ ở đầu lượt. Flash-Lite TTS trả HTTP
429 khi hết hạn mức miễn phí, nên cấu hình chạy được chuyển sang Flash TTS. Bản Flash đã phát
được một lượt hỏi lại và một lượt từ chối câu hỏi về giá vàng qua WebRTC. Vẫn cần lặp lại năm
câu bằng mic thật trước khi chốt CP1.

Sau khi chuyển sang FAQ BHXH, một lượt hỏi về tỷ lệ đóng qua mic ảo đã gọi đúng mục FAQ và phát
câu trả lời qua WebRTC. STT đọc sai từ viết tắt BHXH trong lượt này.

Trong lượt thử lại ở ngưỡng `0.21`, Chromium nhận được âm thanh cho câu hỏi định nghĩa. Nhật ký
server ghi 2,56 giây từ lúc bộ gom lượt báo người dùng ngừng nói đến lúc transport báo bot bắt đầu
nói. Đây là số đo trong pipeline, chưa gồm đoạn từ lúc dứt lời đến khi bộ gom lượt xác nhận và
độ trễ phát ở trình duyệt. Mic ảo gửi năm câu và transcript ghi sáu lượt người dùng vì câu đầu
bị tách đôi. Transcript ghi ba lượt trả lời. TTS trả HTTP 429 vì dự án chạm giới hạn 10 yêu
cầu/ngày, nên chưa có đủ phản hồi giọng nói để điền bảng CP4.

**CP4.** Giữ nguyên năm câu dưới đây, người nói, thứ tự, thiết bị, mạng và nội dung FAQ giữa các
cấu hình. Khởi động lại agent mỗi lần đổi cấu hình. Đo từ lúc người dùng ngừng nói đến lúc nghe âm
thanh đầu tiên của bot. Dùng TTFB trong log để phân tích độ trễ từng dịch vụ. Ghi riêng lượt lỗi
hoặc không có phản hồi. Bộ câu hỏi này dành cho tuning. QA có thể dùng bộ đánh giá đầy đủ cho CP5.

| Câu hỏi | Hành vi mong đợi |
| --- | --- |
| Bảo hiểm xã hội tự nguyện nghĩa là gì? | Giải thích theo mục định nghĩa. |
| Mức đóng BHXH tự nguyện là bao nhiêu phần trăm thu nhập? | Nêu tỷ lệ theo mục mức đóng. |
| Có những phương thức đóng BHXH tự nguyện nào? | Nêu các phương thức trong FAQ. |
| Cho mình hỏi… ờ… hồ sơ đăng ký tham gia BHXH tự nguyện gồm những gì? | Đợi nói hết câu, rồi nêu hồ sơ theo FAQ. |
| Giá vàng hôm nay bao nhiêu? | Từ chối và gợi ý một chủ đề trong FAQ. |

Kiểm tra riêng ngưỡng retrieval với bộ 21 câu của QA. Ngưỡng `0.20` đạt 20/21. Cả `0.21` và
`0.22` đều đạt 21/21. Chọn `0.21` vì đây là mức tăng nhỏ nhất đã loại được lượt khớp nhầm về
bảo hiểm y tế trong ba ngưỡng thử. Giữ ngưỡng này cố định trong phép đo độ trễ bên dưới.

| # | Thay đổi so với baseline | Latency TB (s) | Số lần người dùng bị cắt lời | Đúng / tổng |
| --- | --- | --- | --- | --- |
| 0 | Mặc định | Chưa đo | Chưa đo | Chưa đo |
| 1 | `VAD_STOP_SECS=0.6` | Chưa đo | Chưa đo | Chưa đo |
| 2 | `VAD_STOP_SECS=1.0` | Chưa đo | Chưa đo | Chưa đo |
| 3 | `LLM_MAX_TOKENS=150` | Chưa đo | Chưa đo | Chưa đo |

Chưa chốt cấu hình. Quyết định dựa trên độ chính xác, số lần cắt lời và độ trễ đo được.

## 5. Hành vi khi gặp lỗi

| Tình huống | Hành vi mong muốn | Bằng chứng hiện có |
| --- | --- | --- |
| Câu ngoài FAQ | Từ chối lịch sự và gợi ý chủ đề khác. | Retrieval offline nhận đúng hai câu ngoài phạm vi trong bộ mẫu. Câu hỏi giá vàng qua mic ảo nhận được lời từ chối và gợi ý hỏi về lab. |
| STT nghe sai hoặc câu hỏi mơ hồ | Hỏi lại một câu ngắn để làm rõ. | Có quy tắc trong system prompt. Chưa thử bằng giọng nói. |
| Người dùng chen ngang | Bot ngừng nói và nghe lượt mới khi bật `ALLOW_INTERRUPTIONS`. | Đã đối chiếu cấu hình. Chưa thử bằng giọng nói. |
| Thiếu key hoặc provider lỗi | Kiểm tra cấu hình trước khi khởi động. Kiểm tra mã lỗi nếu provider trả lỗi khi chạy. | Đã quan sát HTTP 401 với một OpenAI key và HTTP 429 khi Flash-Lite TTS hết hạn mức. Chưa thử timeout. |
| Người dùng im lặng | Bot chờ lượt mới sau lời chào. | Chưa thử bằng giọng nói. |

## 6. Tái lập

Môi trường dùng Windows, Python 3.11 và `pipecat-ai` 1.18.0. Cài bằng
`python -m pip install -e ".[dev]"`. Tạo `.env` từ `.env.example` và đặt các biến dưới đây.

```dotenv
DEEPSEEK_API_KEY=
GOOGLE_API_KEY=
LLM_PROVIDER=deepseek
LLM_MODEL=deepseek-flash
STT_PROVIDER=gemini
STT_MODEL=gemini-3.5-transcribe-live
TTS_PROVIDER=gemini
TTS_MODEL=gemini-3.8-flash-tts
TTS_VOICE=Kore
KB_MIN_SCORE=0.21
```

Điền key trên máy, chạy `voice-agent check --online`, sau đó chạy `voice-agent run` và mở
`http://localhost:7860/client`. Ghi điều kiện mạng và thiết bị cùng kết quả tuning.
