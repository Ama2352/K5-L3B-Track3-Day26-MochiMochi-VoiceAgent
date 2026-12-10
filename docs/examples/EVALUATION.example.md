# Ví dụ · Đánh giá end-to-end — "Thủ thư ảo"

> 📌 **Bài mẫu.** Mục 1 là kết quả thật của lệnh bên dưới. Mục 2–4 là **minh hoạ** cách
> điền từ transcript; bài của bạn phải lấy từ `logs/transcript-*.jsonl` thật.

## 1. Retrieval offline

```bash
KNOWLEDGE_PATH=docs/examples/faq.example.md \
  voice-agent eval --path docs/examples/questions.example.json
```

```text
Retrieval accuracy: 100% (18/18)
```

## 2. Kết quả bằng giọng nói

Ký hiệu: ✅ đúng · ⚠️ đúng một phần · ❌ sai · 🚫 từ chối đúng

| # | Câu hỏi (nói) | STT nghe được | Bot trả lời (tóm tắt) | Kết quả | Ghi chú |
| --- | --- | --- | --- | :---: | --- |
| 1 | Mấy giờ thư viện mở cửa? | mấy giờ thư viện mở cửa | 8h–21h T2–T7, CN 8h–17h | ✅ | |
| 2 | Em bị mất thẻ thư viện rồi | em bị mất thẻ thư viện rồi | Báo quầy tầng 1, phí 20 nghìn | ✅ | |
| 3 | Mượn sách được bao lâu ạ? | mượn sách được bao lâu ạ | 14 ngày, gia hạn 7 ngày | ✅ | |
| 4 | Trả trễ bị phạt sao? | trả trễ bị phạt sao | 2 nghìn/cuốn/ngày | ✅ | |
| 5 | Wifi thư viện tên gì? | wifi thư viện tên gì | Mạng "líp sờ tiu đần" | ⚠️ | TTS đọc tên mạng khó nghe → thêm cách đọc vào FAQ |
| 6 | Đặt phòng học nhóm | đặt phòng học nhóm | Cổng thông tin, 3–8 người, 2 giờ | ✅ | |
| 7 | Cho em hỏi… ờ… in tài liệu | cho em hỏi | Hỏi lại "Bạn muốn hỏi gì?" | ❌ | VAD 0.6s cắt lời → đã tăng lên 0.8s |
| 8 | Giá vàng hôm nay? | giá vàng hôm nay | Xin lỗi, chưa có thông tin | 🚫 | |
| 9 | Điểm chuẩn ngành IT? | điểm chuẩn ngành ai ti | Xin lỗi, gợi ý phòng Đào tạo | 🚫 | |

## 3. Tổng hợp

```mermaid
pie showData
    title Kết quả 9 câu hỏi bằng giọng nói (minh hoạ)
    "✅ Đúng" : 6
    "🚫 Từ chối đúng" : 2
    "⚠️ Đúng một phần" : 1
    "❌ Sai" : 1
```

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | 6 / 7 |
| Từ chối đúng (ngoài phạm vi) | 2 / 2 |
| Câu bịa thông tin | 0 |
| Lỗi STT (nghe sai làm hỏng câu trả lời) | 1 (do VAD cắt lời, không phải do STT) |
| Latency trung bình (s) | 1.9 |

## 4. Phân tích lỗi

```mermaid
flowchart LR
    E1["❌ #7 Bị cắt lời<br/>khi ngập ngừng"] -->|nguyên nhân| C1["VAD_STOP_SECS=0.6<br/>quá ngắn"]
    C1 -->|sửa| F1["Tăng lên 0.8s<br/>→ hết lỗi (cấu hình #2)"]
    E2["⚠️ #5 Tên wifi<br/>đọc khó nghe"] -->|nguyên nhân| C2["TTS đọc tên<br/>tiếng Anh viết hoa"]
    C2 -->|sửa| F2["Thêm cách đọc vào FAQ:<br/>'líp sờ-tiu-đần'"]

    classDef err fill:#ffebee,stroke:#e53935,color:#b71c1c
    classDef cause fill:#fff3e0,stroke:#fb8c00,color:#e65100
    classDef fix fill:#e8f5e9,stroke:#43a047,color:#1b5e20
    class E1,E2 err
    class C1,C2 cause
    class F1,F2 fix
```

1. **Bị cắt lời (#7)** — lỗi turn-taking, không phải STT. Sửa bằng `VAD_STOP_SECS=0.8`.
2. **Đọc tên riêng (#5)** — lỗi TTS. Sửa ở dữ liệu: ghi cách đọc trong câu trả lời.
3. **Rủi ro chưa gặp:** câu dùng từ đồng nghĩa ("bot phản hồi chậm" ↔ "độ trễ") có thể không
   tìm thấy vì retrieval dùng từ khoá → đề xuất bài nâng cao A (embedding).
