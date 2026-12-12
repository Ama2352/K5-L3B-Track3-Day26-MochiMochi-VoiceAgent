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
| TTS | Piper chạy trên máy | `TTS_VOICE=vi_VN-vais1000-medium`, `TTS_SPEED=1.0` |
| Turn-taking | Silero VAD | `VAD_STOP_SECS=0.2`, `VAD_CONFIDENCE=0.7`, `ALLOW_INTERRUPTIONS=true` |
| Tra cứu | FAQ Markdown | `KNOWLEDGE_PATH=knowledge/faq.md`, `KB_TOP_K=3`, `KB_MIN_SCORE=0.21` |

Đã thử `deepseek-flash` qua API tương thích OpenAI với chế độ thinking tắt cho bài kiểm tra
văn bản. Model gọi `search_knowledge` trên hai câu trong bộ mẫu. Lượt trong phạm vi tìm được
FAQ và có câu trả lời. Lượt ngoài phạm vi nhận `found=false` và từ chối theo system prompt.
Bài kiểm tra này gọi API và hàm tra cứu trực tiếp. Cấu hình chạy hiện tại dùng
`LLM_PROVIDER=deepseek`, `STT_PROVIDER=gemini` và `TTS_PROVIDER=piper`.
Gemini dùng `gemini-3.5-transcribe-live` để nhận dạng. Piper đọc trên CPU sau khi tải model
tiếng Việt. `voice-agent check --online` xác thực DeepSeek và Gemini cho các phần dùng API.

## 3. Grounding và transcript

System prompt yêu cầu bot gọi `search_knowledge` trước khi trả lời câu hỏi kiến thức và chỉ dựa
vào kết quả trả về. Với `found=false`, bot báo chưa có thông tin trong tài liệu và gợi ý hỏi chủ đề
khác. Bot có thể chào hỏi tự nhiên và hỏi lại một câu ngắn khi chưa nghe rõ hoặc câu hỏi mơ hồ.
Câu trả lời dùng tiếng Việt, ưu tiên tối đa ba câu ngắn để dễ nghe.

Transcript ghi thời điểm, mã phiên, vai trò và văn bản, cùng cờ đánh dấu lời chào hoặc lượt bot bị
ngắt khi có. Audio và API key không được ghi vào transcript. Chỉ đưa trích đoạn đã bỏ thông tin cá
nhân vào báo cáo đánh giá.

**Bonus C.** Observer ghi một dòng `event=latency` cho mỗi lượt có phản hồi. Hai mốc
`user_stopped_ns` và `bot_started_ns` là thời gian nano giây trên đồng hồ Pipecat, lấy lần
lượt từ `UserStoppedSpeakingFrame` và `BotStartedSpeakingFrame`. Trường `latency_ms` là hiệu
hai mốc đổi sang mili giây. Observer bỏ frame truyền lặp, lời bot nói khi chưa có lượt chờ phản
hồi và lượt đã bị hủy.
Phép đo bắt đầu khi Pipecat xác nhận kết thúc lượt và dừng lúc transport phát tín hiệu bot bắt
đầu nói. Phép đo Web Audio ở mục 4 tính cả thời gian xác nhận lượt và đường truyền về trình duyệt.

Chạy `voice-agent latency "logs/transcript-*.jsonl"` để xem số lượt, trung bình và p90. P90
lấy mẫu ở vị trí làm tròn lên của 90% số điểm sau khi sắp xếp tăng dần.

## 4. Baseline và thí nghiệm tuning

**CP1.** Sau khi `voice-agent check --online` thành công, kết nối client và hỏi năm câu trong
bảng dưới. Ghi lại chất lượng nghe, hiện tượng cắt lời và cách bot từ chối câu ngoài phạm vi.

Kiểm thử WebRTC bằng mic ảo trên Chromium gửi năm câu hỏi từ bộ mẫu. Có năm lượt STT và hai
lượt trả lời được ghi sau lời chào. Một câu bị mất chủ ngữ ở đầu lượt. Flash-Lite TTS trả HTTP
429 khi hết hạn mức miễn phí, nên cấu hình chạy được chuyển sang Flash TTS. Bản Flash đã phát
được một lượt hỏi lại và một lượt từ chối câu hỏi về giá vàng qua WebRTC.

Sau khi chuyển sang FAQ BHXH, một lượt hỏi về tỷ lệ đóng qua mic ảo đã gọi đúng mục FAQ và phát
câu trả lời qua WebRTC. STT đọc sai từ viết tắt BHXH trong lượt này.

Trong lượt thử lại ở ngưỡng `0.21`, Chromium nhận được âm thanh cho câu hỏi định nghĩa. Nhật ký
server ghi 2,56 giây từ lúc bộ gom lượt báo người dùng ngừng nói đến lúc transport báo bot bắt đầu
nói. Đây là số đo trong pipeline, chưa gồm đoạn từ lúc dứt lời đến khi bộ gom lượt xác nhận và
độ trễ phát ở trình duyệt. Mic ảo gửi năm câu và transcript ghi sáu lượt người dùng vì câu đầu
bị tách đôi. Transcript ghi ba lượt trả lời trước khi Gemini TTS trả HTTP 429 khi dự án chạm
giới hạn 10 yêu cầu/ngày. Sau lần chạy này, nhóm chuyển TTS sang Piper để đo lại toàn bộ.

Baseline Piper đã phát đủ năm câu trả lời qua WebRTC. Bốn câu đạt kỳ vọng. Câu hỏi về hồ sơ bị
từ chối vì STT nghe từ viết tắt BHXH thành BHYT.

**CP4.** Phát cùng năm tệp âm thanh dưới đây qua mic ảo Chromium theo cùng thứ tự. Mỗi cấu hình
chạy riêng trên cùng máy Windows và cùng kết nối mạng. Đo trong Web Audio từ mẫu âm cuối của
câu hỏi đến lúc phát hiện âm thanh đầu tiên từ luồng WebRTC trả về. Kiểm tra transcript và FAQ
để chấm đúng/sai. Tính câu được trả lời đúng trong cửa sổ 24 giây từ lúc bắt đầu phát đầu vào.
Đếm lượt bot bắt đầu đáp trước khi câu hỏi kết thúc hoặc câu bị tách thành nhiều lượt. Đây là
phép thử tự động có âm thanh. QA có thể dùng bộ đánh giá đầy đủ để kiểm tra bằng mic thật.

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
| 0 | Baseline Piper | 4,89 | 0 | 4/5 |
| 1 | `VAD_STOP_SECS=0.6` | 4,78 | 0 | 4/5 |
| 2 | `VAD_STOP_SECS=1.0` | 6,80 | 0 | 3/5 |
| 3 | `LLM_MAX_TOKENS=150` | 6,18 | 0 | 4/5 |

Chốt cấu hình **1**, với `VAD_STOP_SECS=0.6` và `LLM_MAX_TOKENS=300`. Đây là độ trễ trung bình
thấp nhất quan sát được trong nhóm đạt 4/5, không ghi nhận lượt bị cắt. Chênh lệch với baseline
là 0,11 giây trên năm câu, nên cần thêm lượt để xác nhận độ ổn định. Trong cả bốn cấu hình, STT
nghe BHXH thành BHYT ở câu hồ sơ. Cấu hình 2 còn có một câu trả lời bắt đầu phát ở giây 10,84
nhưng transcript chưa hoàn tất ở mốc chấm 24 giây. Cấu hình 3 giảm giới hạn token và có độ trễ
trung bình cao hơn trong lần đo này.

## 5. Hành vi khi gặp lỗi

| Tình huống | Hành vi mong muốn | Bằng chứng hiện có |
| --- | --- | --- |
| Câu ngoài FAQ | Từ chối lịch sự và gợi ý chủ đề khác. | Retrieval offline nhận đúng hai câu ngoài phạm vi trong bộ mẫu. Câu hỏi giá vàng qua mic ảo nhận được lời từ chối và gợi ý hỏi về lab. |
| STT nghe sai hoặc câu hỏi mơ hồ | Hỏi lại một câu ngắn để làm rõ. | Có quy tắc trong system prompt. Chưa thử bằng giọng nói. |
| Người dùng chen ngang | Bot ngừng nói và nghe lượt mới khi bật `ALLOW_INTERRUPTIONS`. | Đã thử bằng mic ảo trong demo. Transcript đánh dấu lượt bot đang nói là bị ngắt và có câu trả lời cho câu hỏi mới. |
| Thiếu key hoặc provider lỗi | Kiểm tra cấu hình trước khi khởi động. Kiểm tra mã lỗi nếu provider trả lỗi khi chạy. | Đã quan sát HTTP 401 với một OpenAI key và HTTP 429 khi Flash-Lite TTS hết hạn mức. Chưa thử timeout. |
| Người dùng im lặng | Bot chờ lượt mới sau lời chào. | Chưa thử bằng giọng nói. |

## 6. Tái lập

Môi trường dùng Windows, Python 3.11 và `pipecat-ai` 1.18.0. Cài bằng
`python -m pip install -e ".[dev,local-tts]"`. Tạo `.env` từ `.env.example` và đặt các biến
dưới đây.

```dotenv
DEEPSEEK_API_KEY=
GOOGLE_API_KEY=
LLM_PROVIDER=deepseek
LLM_MODEL=deepseek-flash
STT_PROVIDER=gemini
STT_MODEL=gemini-3.5-transcribe-live
TTS_PROVIDER=piper
TTS_MODEL=
TTS_VOICE=vi_VN-vais1000-medium
KB_MIN_SCORE=0.21
VAD_STOP_SECS=0.6
LLM_MAX_TOKENS=300
ALLOW_INTERRUPTIONS=true
```

Điền key trên máy, chạy `voice-agent check --online`, sau đó chạy `voice-agent run` và mở
`http://localhost:7860/client`. Ở phiên đầu, Pipecat tải model Piper vào bộ nhớ đệm nếu chưa có.
Ghi điều kiện mạng và thiết bị cùng kết quả tuning.
