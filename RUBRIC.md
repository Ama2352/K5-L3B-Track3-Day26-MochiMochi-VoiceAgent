# Tiêu chí chấm — Day 26 Voice Agent

Thang điểm 100. Bonus tối đa 10 điểm, nhưng **tổng điểm sau khi cộng bonus không quá 100**.

## Phần bắt buộc (100 điểm)

| Tiêu chí | Điểm | Bằng chứng người chấm xem |
| --- | ---: | --- |
| Agent chạy được end-to-end, demo đủ 3 tình huống (trả lời đúng, từ chối, ngắt lời) | 25 | Video có link trong `report/README.md` |
| Grounding: trả lời đúng tài liệu, từ chối ngoài phạm vi, không bịa | 25 | `docs/EVALUATION.md`, `eval/questions.json`, `knowledge/faq.md` |
| Tuning có số liệu: ≥ 3 cấu hình, latency đo thực tế, kết luận có lý do | 20 | `ARCHITECTURE.md` mục 4 |
| `ARCHITECTURE.md` + `EVALUATION.md` đầy đủ, khớp với code | 15 | `ARCHITECTURE.md`, `docs/EVALUATION.md` |
| Chất lượng repo: test/CI xanh, không lộ secret, commit rõ ràng | 15 | Tab Actions trên GitHub, lịch sử commit |

`pytest` và CI xanh là điều kiện tối thiểu, không phải toàn bộ điểm.

## Bonus (tối đa 10 điểm)

Làm ít nhất một bài trong [`docs/advanced/`](docs/advanced/README.md), có code, test mới và số
liệu trước/sau. Làm nhiều bài thì tổng bonus vẫn không quá 10 điểm. Bonus dùng để bù điểm bị mất
ở phần bắt buộc; tổng điểm cuối cùng tối đa là 100.

Bonus là điểm của bài lab, không phải điểm pitching hay phát biểu trên lớp.

## Trừ điểm

| Vi phạm | Mức trừ |
| --- | --- |
| Commit API key hoặc file `.env` | 0 điểm mục Chất lượng repo |
| Số liệu hoặc transcript bịa đặt | 0 điểm các mục dùng số liệu đó |
| Đặt sai tên repo | Trừ 5 điểm |
| Không có link video, hoặc link không mở được | 0 điểm mục demo end-to-end |

Nộp muộn và sao chép: xem [`RULES.md`](RULES.md).
