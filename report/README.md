# Báo cáo nộp bài

## Người nộp

- Tên nhóm: MochiMochi
- Lớp (L3A / L3B): L3B
- Domain đã chọn: Bảo hiểm xã hội tự nguyện, theo Luật Bảo hiểm xã hội số 41/2024/QH15 (toàn văn trên xaydungchinhsach.chinhphu.vn)

## Video demo

Dài 1–2 phút, có đủ: một câu trả lời đúng, một câu ngoài phạm vi bị từ chối, một lần ngắt lời bot.
Đặt quyền *Bất kỳ ai có đường liên kết đều xem được*.

Link video: [MochiMochi Day 26 — demo Voice Agent](https://drive.google.com/file/d/1LHp-Y_iuQUOaveU9pmz81eO2vdasCmDc/view?usp=sharing)

Bản quay dài 1 phút 15 giây. Câu hỏi được phát qua mic ảo, còn câu trả lời và thao tác ngắt lời
được ghi trực tiếp từ phiên WebRTC.

## Khai báo sử dụng AI

| Công cụ | Dùng cho phần nào |
| --- | --- |
| Claude Code (Claude) | Soạn `knowledge/faq.md` từ chính văn Luật BHXH 2024 (đối chiếu từng điều được ghi trong mỗi mục); đề xuất tên agent, persona và lời chào trong `.env.example`; viết script kiểm tra tìm kiếm FAQ |
| Codex (OpenAI) | Tích hợp các nhánh, cấu hình và kiểm tra DeepSeek/Gemini/Piper, chạy retrieval và kiểm thử WebRTC với đầu vào tổng hợp qua mic ảo, đối chiếu transcript, cập nhật tài liệu, quay demo từ web client, viết observer và test cho Bonus C |

Không dùng AI thì ghi "Không sử dụng".

## Cấu hình agent đề xuất

Các giá trị dưới đây đặt vào `.env` (không commit file `.env`):

- `AGENT_NAME=Trợ lý BHXH tự nguyện`
- `AGENT_GREETING=Xin chào, mình là trợ lý tư vấn bảo hiểm xã hội tự nguyện. Bạn muốn hỏi về mức đóng, phương thức đóng hay lương hưu?`
- `AGENT_PERSONA=Bạn lịch sự, nói ngắn gọn, dễ hiểu; chỉ trả lời theo Luật Bảo hiểm xã hội 2024 và nhắc người dùng liên hệ cơ quan bảo hiểm xã hội khi cần xử lý hồ sơ cụ thể.`
