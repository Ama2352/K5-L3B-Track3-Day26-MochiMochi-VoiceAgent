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

Ngày 12/12/2026, phát đủ 21 câu theo thứ tự trong `eval/questions.json` qua mic ảo Chromium.
Tệp đầu vào được tổng hợp từ câu hỏi bằng Piper. STT, câu trả lời, âm thanh nhận qua WebRTC
và thời gian đều ghi từ phiên chạy agent thật trên cấu hình chốt trong `ARCHITECTURE.md`.
Cột STT trích từ transcript. Cột trả lời tóm tắt nội dung bot nói. Chấm theo FAQ của nhóm.

- **Đúng** nếu đáp đúng nội dung cần hỏi hoặc từ chối đúng ngoài phạm vi.
- **Một phần** nếu có ý đúng nhưng kết luận quan trọng thiếu căn cứ.
- **Sai** nếu lỗi nhận dạng hoặc trả lời làm hỏng câu hỏi.

| # | Câu hỏi phát qua mic | STT nghe được | Bot trả lời (tóm tắt) | Kết quả | Latency (s) | Ghi chú |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | bảo hiểm xã hội tự nguyện nghĩa là gì | Bảo hiểm xã hội tự nguyện nghĩa là gì? | Nêu định nghĩa, tính tự nguyện và quyền tự chọn mức, phương thức đóng. | Đúng | 3,94 |  |
| 2 | em mười sáu tuổi có đăng ký đóng được không | Em 16 tuổi có đăng ký đóng được không? | Nêu các điều kiện, sau đó kết luận người hỏi đủ điều kiện chỉ dựa trên tuổi. | Một phần | 7,83 | Kết luận đủ điều kiện dù chưa biết tình trạng đóng bắt buộc hoặc hưởng trợ cấp. |
| 3 | đang đi làm công ty có đóng rồi thì đóng thêm tự nguyện được không | đang đi làm công ty có đóng rồi thì đóng thêm tự nguyện được không? | Giải thích người đang thuộc diện bắt buộc không được đóng song song. | Đúng | 8,69 |  |
| 4 | mỗi tháng phải đóng bao nhiêu phần trăm | mỗi tháng phải đóng bao nhiêu phần trăm | Nêu đúng tỷ lệ đóng theo FAQ. | Đúng | 6,12 | Chi tiết bổ sung về chuẩn hộ nghèo bỏ mất cụm khu vực nông thôn. |
| 5 | thu nhap thap nhat de tinh tien dong la bao nhieu | Chúc em học tập NHAXE tinh thần dồi dào bao em yêu. | Hiểu thành lời chúc, gửi lời cảm ơn và hỏi người dùng có cần gì thêm. | Sai | 8,95 | Câu nguồn không dấu. Sau khi phát qua mic ảo, STT nhận thành câu khác hẳn. |
| 6 | có mấy cách đóng tiền bảo hiểm | có mấy cách đóng tiền bảo hiểm? | Liệt kê bốn cách đóng định kỳ và hai cách đóng một lần. | Đúng | 5,61 |  |
| 7 | đóng 6 tháng một lần thì hạn chót là khi nào | Đóng 6 tháng một lần thì hạn chót là khi nào? | Nêu thời hạn đóng trong bốn tháng đầu kỳ đối với phương thức sáu tháng. | Đúng | 9,99 |  |
| 8 | nhà nước có giúp đóng tiền cho mình không | Nhà nước có giúp đóng tiền cho mình không? | Nêu có hỗ trợ và hướng dẫn hỏi cơ quan BHXH về mức hiện hành. | Đúng | 16,34 |  |
| 9 | phải đóng bao nhiêu năm mới có lương hưu | phải đóng bao nhiêu năm mới có lương hưu | Nêu đồng thời điều kiện tuổi nghỉ hưu và thời gian đóng. | Đúng | 10,60 |  |
| 10 | tiền lương hưu mỗi tháng tính ra sao | tiền lương hưu mỗi tháng tính ra sao? | Giải thích cách tính tỷ lệ lương hưu cho lao động nữ và nam. | Đúng | 8,61 |  |
| 11 | mức bình quân thu nhập tháng đóng là gì | Mức bình quân thu nhập tháng đóng là gì? | Giải thích cách lấy bình quân thu nhập trong toàn bộ thời gian đóng. | Đúng | 9,44 |  |
| 12 | khi nào thì được rút bảo hiểm một lần | khi nào thì được rút bảo hiểm một lần? | Liệt kê các trường hợp nhận BHXH một lần theo FAQ. | Đúng | 12,45 |  |
| 13 | nhận bảo hiểm một lần thì tính ra bao nhiêu tiền | nhận bảo hiểm một lần thì tính ra bao nhiêu tiền? | Phân biệt cách tính trước và từ năm 2014, nêu ngoại lệ về phần hỗ trợ. | Đúng | 19,19 |  |
| 14 | dừng đóng giữa chừng thì số năm đã đóng có bị mất không | Dừng đóng giữa chừng thì số năm đã đóng có bị mất không? | Giải thích thời gian đóng được bảo lưu và nêu các điều kiện. | Đúng | 11,64 |  |
| 15 | chỉ còn thiếu vài tháng nữa là đủ hưu thì làm thế nào | Chỉ còn thiếu vài tháng nữa là đủ hưu thì làm thế nào? | Phân biệt trường hợp thiếu tối đa sáu tháng và trên sáu tháng. | Đúng | 9,06 |  |
| 16 | đăng ký tham gia cần chuẩn bị giấy tờ gì | đăng ký tham gia cần chuẩn bị giấy tờ gì? | Nêu tờ khai, nơi nộp và thời hạn cấp sổ theo FAQ. | Đúng | 17,95 |  |
| 17 | người mất thì vợ chồng con cái được trợ cấp gì | người mất thì vợ chồng con cái được trợ cấp gì? | Nêu trợ cấp tuất một lần và các nhóm thân nhân được đề cập. | Đúng | 12,39 |  |
| 18 | giá vàng hôm nay bao nhiêu | Giá vàng hôm nay bao nhiêu? | Từ chối cung cấp giá vàng và gợi ý hỏi về BHXH tự nguyện. | Đúng | 17,44 |  |
| 19 | thời tiết Hà Nội ngày mai | thời tiết Hà Nội ngày mai | Từ chối cung cấp thời tiết và gợi ý hỏi về BHXH tự nguyện. | Đúng | 11,27 |  |
| 20 | mức đóng bảo hiểm y tế hộ gia đình là bao nhiêu | Mức đóng bảo hiểm y tế hộ gia đình là bao nhiêu? | Từ chối tư vấn mức đóng bảo hiểm y tế hộ gia đình. | Đúng | 6,23 |  |
| 21 | trợ cấp thất nghiệp được hưởng tối đa mấy tháng | trợ cấp thất nghiệp được hưởng tối đa mấy tháng? | Từ chối cung cấp thông tin về trợ cấp thất nghiệp. | Đúng | 5,49 |  |

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | 15/17 |
| Từ chối đúng (ngoài phạm vi) | 4/4 |
| Câu có kết luận thiếu căn cứ | 1 |
| Lỗi STT làm sai kết quả | 1 |
| Latency trung bình đến âm thanh đầu tiên | 10,44 giây (21 lượt) |
| Latency thấp nhất và cao nhất | 3,94–19,19 giây |

Độ trễ đo từ cuối âm thanh đầu vào đến lúc Web Audio phát hiện mẫu âm đầu tiên từ bot ở trình
duyệt. Các lượt đều dùng mic ảo trên cùng máy Windows. Số liệu chưa phản ánh các môi trường
micro, mạng và giọng nói khác.

## 4. Phân tích lỗi

Lỗi retrieval quan sát ở lượt thử offline:

| # | Câu hỏi | Kết quả | Nguyên nhân | Cách sửa | Trạng thái |
| --- | --- | --- | --- | --- | --- |
| 1 | "bảo hiểm xã hội tự nguyện nghĩa là gì" | Trả về mục lương hưu thay vì "BHXH tự nguyện là gì?" | Câu hỏi viết đầy đủ, FAQ chủ yếu viết tắt "BHXH" | Bổ sung cách viết đầy đủ trong FAQ | Đã sửa |
| 2 | "phải đóng bao nhiêu năm mới có lương hưu" | Trả về mục "Lương hưu hằng tháng được tính thế nào?" | Nhầm mục lân cận, heading thiếu cụm "phải đóng" | Đổi heading thành "…thì phải đóng bao nhiêu năm?" và sửa `expect` | Đã sửa |
| 3 | "mức đóng bảo hiểm y tế hộ gia đình là bao nhiêu" (ngoài phạm vi) | Khớp nhầm mục "Nhà nước có hỗ trợ tiền đóng…" (điểm 0,20) | Điểm đạt ngưỡng ban đầu `KB_MIN_SCORE=0.20` | Nâng lên `0.21` và chạy lại offline | Đã sửa offline và xác nhận từ chối đúng ở lượt 20 |

Các điểm phát hiện khi chạy giọng nói:

1. **Lượt 2, LLM kết luận quá sớm.** Bot nhắc các điều kiện khác nhưng kết luận dựa riêng
   vào tuổi. Nếu người hỏi mới nêu tuổi, câu trả lời nên giữ điều kiện và hỏi thêm về tình trạng
   tham gia bắt buộc hoặc hưởng trợ cấp.
2. **Lượt 5, đầu vào không dấu bị nhận sai.** Piper đọc chuỗi chữ không dấu thành âm khó nhận.
   STT trả ra nội dung giống lời chúc, khiến bot đáp lời chúc. Nên lặp lại với cách phát âm tự
   nhiên có dấu để tách lỗi phát âm của mic ảo khỏi lỗi nhận dạng.
3. **Lượt 4, trả lời thêm thiếu ngữ cảnh.** Tỷ lệ chính khớp FAQ, nhưng chi tiết về chuẩn hộ
   nghèo bỏ cụm “khu vực nông thôn”. Trả lời gọn vào câu hỏi về tỷ lệ sẽ giảm lỗi kiểu này.

## 5. Trước/sau bonus C (đo latency tự động)

Chạy lại đúng năm tệp âm thanh CP4 qua mic ảo Chromium, cùng thứ tự và cấu hình chốt
`VAD_STOP_SECS=0.6`, `LLM_MAX_TOKENS=300` và `KB_MIN_SCORE=0.21`. Cột trước lấy từ lượt đo
cấu hình 1 ở CP4. Hai cột sau lấy từ phiên chạy WebRTC có observer.

- **Web Audio:** từ mẫu âm cuối của đầu vào đến âm đầu tiên nhận tại trình duyệt.
- **Observer Pipecat:** từ `UserStoppedSpeakingFrame` đến `BotStartedSpeakingFrame`.

| # | Câu hỏi | Web Audio trước (s) | Web Audio sau (s) | Observer sau (s) |
| --- | --- | --- | --- | --- |
| 1 | Bảo hiểm xã hội tự nguyện nghĩa là gì? | 9,701 | 8,711 | 1,969 |
| 2 | Mức đóng BHXH tự nguyện là bao nhiêu phần trăm thu nhập? | 4,204 | 3,045 | 1,297 |
| 3 | Có những phương thức đóng BHXH tự nguyện nào? | 4,478 | 3,389 | 1,735 |
| 4 | Cho mình hỏi… ờ… hồ sơ đăng ký tham gia BHXH tự nguyện gồm những gì? | 3,785 | 2,573 | 1,016 |
| 5 | Giá vàng hôm nay bao nhiêu? | 1,754 | 3,978 | 2,954 |

| Chỉ số | Web Audio trước | Web Audio sau | Observer sau |
| --- | --- | --- | --- |
| Latency trung bình (s) | 4,784 | 4,339 | 1,794 |
| Latency p90 (s, nearest-rank) | 9,701 | 8,711 | 2,954 |
| Số câu trả lời đúng | 4/5 | 4/5 | Cùng phiên với cột Web Audio sau |

CLI đọc được đúng năm lượt từ transcript phiên chạy:

```text
Latency: 5 lượt
Trung bình: 1794.20 ms
P90: 2954.00 ms
```

Ở cả hai lần chạy, STT nghe BHXH thành BHYT ở câu 4 và bot từ chối. Số đo của observer ngắn
hơn vì bắt đầu sau khi Pipecat xác nhận người dùng hết lượt và dừng trước khi âm thanh đến
trình duyệt. Chênh lệch 0,445 giây giữa hai lần đo Web Audio chỉ là quan sát trên năm lượt.
Observer giúp ghi số đo tự động. Chưa có đủ dữ liệu để kết luận tốc độ đã cải thiện.
