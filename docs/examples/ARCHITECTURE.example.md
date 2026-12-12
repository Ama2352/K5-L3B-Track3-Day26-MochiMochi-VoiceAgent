# Ví dụ · Voice Agent Architecture Record — "Thủ thư ảo"

> 📌 **Đây là bài mẫu** để tham khảo cách trình bày. Domain, số liệu latency và kết quả là
> **minh hoạ**. Bài của bạn phải dùng số đo thật trên máy của bạn.

## 1. System overview

**Domain:** hỏi đáp quy định Thư viện Trường ĐH ABC.
**Người dùng:** sinh viên năm nhất, hỏi nhanh qua điện thoại/laptop khi đang ở thư viện.
**Phạm vi:** giờ mở cửa, thẻ, mượn trả, phí phạt, phòng học nhóm, tiện ích. **Ngoài phạm vi:**
học vụ, điểm, học phí → từ chối và gợi ý liên hệ phòng Đào tạo.

```mermaid
flowchart LR
    U(["🧑 Sinh viên"]) -->|giọng nói| T1["WebRTC"]
    T1 --> VAD["Silero VAD<br/>stop 0.8s"]
    VAD --> STT["OpenAI STT<br/>gpt-4o-transcribe · vi"]
    STT --> LLM["OpenAI LLM<br/>gpt-4.1-mini · temp 0.2"]
    LLM <-->|search_knowledge| KB[("📚 faq.example.md<br/>15 mục")]
    LLM --> TTS["OpenAI TTS<br/>marin · speed 1.0"]
    TTS --> T2["WebRTC"] -->|giọng nói| U
    LLM -.-> LOG[("📝 transcript JSONL")]

    classDef io fill:#e3f2fd,stroke:#1e88e5,color:#0d47a1
    classDef ai fill:#ede7f6,stroke:#5e35b1,color:#311b92
    classDef data fill:#fff8e1,stroke:#f9a825,color:#5d4037
    class T1,T2 io
    class VAD,STT,LLM,TTS ai
    class KB,LOG data
```

## 2. Thành phần và cấu hình chốt

| Thành phần | Provider / model | Tham số chính | Lý do chọn |
| --- | --- | --- | --- |
| 🎙️ STT | OpenAI `gpt-4o-transcribe` | `AGENT_LANGUAGE=vi` | Nghe tốt tên riêng như "LIB-STUDENT" hơn Deepgram trong thử nghiệm #3 |
| 🧠 LLM | OpenAI `gpt-4.1-mini` | `temperature=0.2`, `max_tokens=150` | Token đầu nhanh; temperature thấp để bám tài liệu |
| 🔊 TTS | OpenAI `gpt-realtime-2.1-mini` | `voice=marin`, `speed=1.0` | Giọng tiếng Việt rõ; 1.1 nghe hơi gấp |
| ⏱️ VAD | Silero | `stop_secs=0.8`, `confidence=0.7` | mặc định 0.2 cắt lời khi sinh viên ngập ngừng (xem mục 4) |
| 📚 Knowledge base | 15 mục, từ nội quy thư viện | `KB_TOP_K=2`, `KB_MIN_SCORE=0.2` | Top 2 đủ ngữ cảnh, prompt ngắn hơn |

## 3. Grounding và an toàn

```mermaid
flowchart TD
    Q["Câu hỏi đã nhận dạng"] --> C{"Chào hỏi /<br/>cảm ơn?"}
    C -->|có| R1["Trả lời tự nhiên<br/>không gọi tool"]
    C -->|không| S["search_knowledge(query)"]
    S --> F{"found?"}
    F -->|true| R2["Trả lời ≤ 3 câu<br/>chỉ từ results"]
    F -->|false| R3["'Xin lỗi, mình chưa có<br/>thông tin này' + gợi ý"]

    classDef ok fill:#e8f5e9,stroke:#43a047,color:#1b5e20
    classDef no fill:#ffebee,stroke:#e53935,color:#b71c1c
    classDef gate fill:#fff3e0,stroke:#fb8c00,color:#e65100
    class R1,R2 ok
    class R3 no
    class C,F gate
```

- System prompt (`prompts.py`) bắt buộc gọi tool trước mọi câu hỏi kiến thức, cấm markdown và emoji.
- Thêm vào persona: *"Câu hỏi về học phí, điểm: hướng dẫn liên hệ phòng Đào tạo."*
- Log chỉ ghi text của từng lượt; không ghi audio, không ghi API key.

## 4. Thí nghiệm tuning

Mỗi cấu hình hỏi cùng 6 câu, đo bằng đồng hồ bấm giờ + TTFB trong log (số minh hoạ).

| # | Thay đổi so với baseline | Latency TB (s) | Bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline (`.env.example`) | 2.1 | 2 | 5/6 | Cắt lời khi nói "ờ… cho em hỏi…" |
| 1 | `VAD_STOP_SECS=0.3` | 1.7 | 4 | 4/6 | Nhanh nhưng cắt lời liên tục |
| 2 | `VAD_STOP_SECS=0.8` | 2.3 | 0 | 6/6 | Chậm hơn 0.2s, không còn bị cắt |
| 3 | #2 + `LLM_MAX_TOKENS=150`, `temperature=0.2` | 1.9 | 0 | 6/6 | Câu ngắn hơn → nói xong sớm hơn |

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#7e57c2"}}}}%%
xychart-beta
    title "Latency trung bình theo cấu hình (s, minh hoạ)"
    x-axis ["#0 baseline", "#1 VAD 0.3", "#2 VAD 0.8", "#3 chốt"]
    y-axis "giây" 0 --> 3
    bar [2.1, 1.7, 2.3, 1.9]
```

**Kết luận:** chốt cấu hình #3. Đánh đổi 0.2s so với #1 để không bị cắt lời, vì cắt lời làm
sai câu hỏi (4/6) — tệ hơn chậm một chút.

## 5. Failure policy

| Tình huống | Hành vi mong muốn | Đã kiểm tra? |
| --- | --- | --- |
| ❓ Câu hỏi ngoài tài liệu | Từ chối lịch sự, gợi ý chủ đề khác | ✅ 3/3 câu trong eval |
| 🔇 STT nghe sai / câu mơ hồ | Hỏi lại một câu ngắn | ✅ thử "cái đó bao nhiêu" → bot hỏi lại |
| ✋ Người dùng ngắt lời | Bot dừng ngay, nghe câu mới | ✅ dùng tai nghe; loa ngoài thì tự ngắt → ghi chú trong README |
| 🔑 Provider lỗi 401/429 | `voice-agent check --online` báo trước khi chạy | ✅ thử key sai → báo HTTP 401 |
| 💤 Người dùng im lặng lâu | Bot chờ, không tự nói | ✅ (bài nâng cao D sẽ cải thiện) |

## 6. Reproducibility

- Python 3.12.3 · `pipecat-ai` 1.18.0 · Ubuntu 24.04 · Wi-Fi ~50 Mbps, server chạy local.
- Lệnh: `KNOWLEDGE_PATH=docs/examples/faq.example.md voice-agent run`
- Cấu hình chốt: `.env.example` + `VAD_STOP_SECS=0.8`, `LLM_TEMPERATURE=0.2`,
  `LLM_MAX_TOKENS=150`, `KB_TOP_K=2`.
