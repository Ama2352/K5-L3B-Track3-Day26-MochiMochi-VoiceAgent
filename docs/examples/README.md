# 📚 Bài mẫu: "Thủ thư ảo"

Một bài làm hoàn chỉnh cho domain **Thư viện trường** (dữ liệu giả định), để bạn xem cách
trình bày trước khi làm bài của mình.

| File | Tương ứng với file bạn phải làm | Nội dung |
| --- | --- | --- |
| [`faq.example.md`](faq.example.md) | `knowledge/faq.md` | 15 mục hỏi đáp |
| [`questions.example.json`](questions.example.json) | `eval/questions.json` | 18 câu, 3 câu ngoài phạm vi |
| [`ARCHITECTURE.example.md`](ARCHITECTURE.example.md) | `ARCHITECTURE.md` | Sơ đồ, cấu hình chốt, tuning có biểu đồ |
| [`EVALUATION.example.md`](EVALUATION.example.md) | `docs/EVALUATION.md` | Bảng kết quả, biểu đồ, phân tích lỗi |

## Chạy thử bài mẫu (không cần sửa file nào)

Bash (macOS / Linux):

```bash
# Đánh giá retrieval offline — không cần API key
KNOWLEDGE_PATH=docs/examples/faq.example.md \
  voice-agent eval --path docs/examples/questions.example.json

# Nói chuyện với "Thủ thư ảo"
KNOWLEDGE_PATH=docs/examples/faq.example.md \
AGENT_NAME="Thủ thư ảo" \
AGENT_GREETING="Chào bạn, mình là thủ thư ảo. Bạn cần hỏi gì về thư viện?" \
  voice-agent run
```

PowerShell (Windows): đặt biến bằng `$env:` trước khi chạy lệnh. Biến chỉ có hiệu lực trong cửa sổ PowerShell đó.

```powershell
$env:KNOWLEDGE_PATH = "docs/examples/faq.example.md"
voice-agent eval --path docs/examples/questions.example.json

$env:AGENT_NAME = "Thủ thư ảo"
$env:AGENT_GREETING = "Chào bạn, mình là thủ thư ảo. Bạn cần hỏi gì về thư viện?"
voice-agent run

# Xong thì xoá biến để lần chạy sau dùng lại .env
Remove-Item Env:KNOWLEDGE_PATH, Env:AGENT_NAME, Env:AGENT_GREETING
```

## Cách viết knowledge base để agent tìm đúng

```mermaid
flowchart LR
    subgraph File["knowledge/faq.md"]
        H["## Trả sách muộn bị phạt bao nhiêu?"]
        A["Phí trả muộn là 2 nghìn đồng<br/>mỗi cuốn mỗi ngày..."]
    end
    Q["🗣️ 'trả sách trễ có bị phạt không'"] -->|"khớp từ khoá<br/>(trọng số cao)"| H
    Q -.->|"khớp từ khoá<br/>(trọng số thấp)"| A
    H --> R["✅ found=true · score 0.63"]

    classDef head fill:#ede7f6,stroke:#5e35b1,color:#311b92
    classDef body fill:#f5f5f5,stroke:#9e9e9e,color:#424242
    classDef ok fill:#e8f5e9,stroke:#43a047,color:#1b5e20
    class H head
    class A body
    class R ok
```

| ✅ Nên | ❌ Tránh |
| --- | --- |
| Heading chứa từ người dùng hay **nói**: "Trả sách muộn bị phạt bao nhiêu?" | Heading kiểu mục lục: "Điều 4.2" |
| Mỗi mục **một** ý, trả lời 1–3 câu | Một mục dài cả trang |
| Viết số và tên riêng sao cho **đọc lên nghe rõ** | Bảng, gạch đầu dòng, ký hiệu (TTS đọc rất khó nghe) |
| Câu eval diễn đạt **khác** heading (không dấu, văn nói) | Copy y nguyên heading vào eval |

Kiểm tra một câu bất kỳ: `voice-agent ask "trả sách trễ có bị phạt không"` → xem điểm từng mục.
