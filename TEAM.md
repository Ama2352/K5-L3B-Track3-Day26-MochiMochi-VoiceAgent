# Thông tin nhóm

Chỉ điền file này nếu **làm nhóm (2–3 người)**. Làm cá nhân thì không cần điền.

Tên nhóm: MochiMochi
Lớp (L3A / L3B): L3B

## Thành viên

| STT | Họ tên | MSSV | Vai trò | Phần việc chính |
| --- | --- | --- | --- | --- |
| 1 | Hồ Nguyễn Minh Sang | 2A202603905 | Trưởng nhóm | Baseline, tuning, kiến trúc, tích hợp và code bonus C |
| 2 | Nguyễn Thảo Quyên | 2A202603895 | Thành viên | FAQ, cấu hình nhận diện agent, demo và báo cáo nộp |
| 3 | Vũ Ngọc Quỳnh Anh | 2A202603875 | Thành viên | Bộ câu hỏi, đánh giá giọng nói và số liệu trước/sau bonus |

## Phần cá nhân

Mỗi thành viên tạo một mục riêng, đổi tiêu đề `HoVaTen-MSSV` thành họ tên không dấu và MSSV của
mình, rồi tự viết.

## HoNguyenMinhSang-2A202603905

- Phần việc đã làm: tích hợp FAQ và bộ 21 câu của QA, cấu hình DeepSeek, Gemini và Piper, kiểm tra
  WebRTC với đầu vào mic ảo, so sánh ba ngưỡng retrieval và bốn cấu hình tuning. Bổ sung observer
  đo latency, lệnh tổng hợp và test cho Bonus C.
- Commit / file chính: `b104cb9`, `ARCHITECTURE.md`, `src/voice_agent/config.py`,
  `src/voice_agent/services.py`, `src/voice_agent/latency_observer.py`, `src/voice_agent/cli.py`.
- Ghi chú kỹ thuật: ngưỡng 0,21 loại được lượt khớp nhầm về bảo hiểm y tế trong bộ eval offline.

## NguyenThaoQuyen-2A202603895

- Phần việc đã làm: chọn domain Bảo hiểm xã hội tự nguyện (Luật BHXH 2024); soạn `knowledge/faq.md` gồm 20 mục, mỗi mục ghi căn cứ điều luật; đề xuất tên agent, lời chào và persona; kiểm tra tìm kiếm FAQ bằng các câu diễn đạt khác heading; điền `report/README.md` (domain, cấu hình agent, khai báo AI).
- Commit / file chính: `knowledge/faq.md`, `report/README.md`; commit `088556d` và `0f5a9c1` (PR #1 của fork đã merge).
- Điều học được: mỗi câu trả lời cần gắn với một điều luật cụ thể, và tiêu đề FAQ quyết định khả năng tìm kiếm. Một tiêu đề dài với nhiều từ có thể kéo các câu hỏi ngắn sang mục khác.

## VuNgocQuynhAnh-2A202603875

- Phần việc đã làm: QA. Lập bộ 21 câu đánh giá trong `eval/questions.json` (17 câu trong phạm vi, 4 câu ngoài phạm vi); soạn quy ước chấm và bảng so sánh latency trong `docs/EVALUATION.md`; chạy đánh giá retrieval offline (20/21 ở ngưỡng 0,20) và phân tích 3 lỗi.
- Commit / file chính: `eval/questions.json`, `docs/EVALUATION.md`; commit `9d70876` và `cdf9eec` (PR #2 đã merge).
- Điều học được: tìm kiếm theo từ khóa phụ thuộc vào cách đặt tiêu đề FAQ; câu ngoài phạm vi nhưng gần domain (bảo hiểm y tế) vẫn có thể khớp nhầm khi ngưỡng điểm thấp.
