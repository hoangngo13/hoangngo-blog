---
title: "Dùng Claude Code: Tiêu \"effort\" sao cho đúng"
original_title: "Using Claude Code: Spending your effort"
author: "Thariq Shihipar"
category: engineering
date: 2026-09-25 10:00:00 +0700
original_read_time: "8 phút"
source_url: "https://claude.dev/blog/spending-your-effort/"
summary: "Effort điều khiển mức kiểm chứng, test edge case và phán đoán độc lập của Claude. Effort cao giúp nhiều nhất với phần cứng, code review và bảo mật."
---

Effort là cách tốt để điều khiển **mức kiểm chứng, test edge case và phán đoán độc lập** mà Claude bỏ vào một task. Nó giúp nhiều nhất ở phần cứng, code review và bảo mật.

Workflow của tác giả cho công việc phần mềm thông thường: **để Claude phỏng vấn bạn → implement ở effort low → review kết quả → verify ở effort high.**

## Effort là gì?

Effort là ước lượng lượng compute bỏ vào một task, liên quan tới độ khó của nó. Hãy so sánh việc 12 tiếng với việc 1 tiếng: effort cao hơn nghĩa là nhiều phán đoán độc lập và kiểm chứng hơn, nhưng ở mức nào Claude cũng cố làm task một cách hợp lý.

Trên Terminal-Bench 3.0, cả Fable 5.1 và Opus 5.5 đều tăng điểm và tăng token ở mỗi mức effort.

## Build với các mức effort

| Loại task | Low | Max |
|---|---|---|
| Thiếu spec ("làm app theo dõi tập luyện") | 1,5 phút: log và một biểu đồ đơn giản | 67 phút: có cả heat chart |
| Thiết kế có ít spec (làm lại menu `/config`) | 1 phút: bản phác | 28 phút: mockup bóng bẩy kèm walkthrough |
| Spec chi tiết (từ một buổi phỏng vấn) | 16 phút | 79 phút, kết quả các mức gần nhau hơn |

Rút ra: effort thấp cho điểm xuất phát nhanh và **ít giả định thay bạn**; effort cao làm nhiều hơn nhưng **tự giả định nhiều hơn**. Vòng lặp khuyên dùng: spec → phỏng vấn → implement effort thấp → review → lặp → verify effort cao. Tác giả thích low để lặp nhanh trên ý tưởng của Claude.

## Effort cao giúp khi có nhiều edge case

Ví dụ `html-js-filter` (bộ lọc HTML chống XSS): Fable 5.1 từ 1/5 ở low lên 5/5 ở xhigh. Ở low, mất ~2 phút và test một trang tự viết. Ở high, mất ~33 phút: review đối kháng, đọc mã nguồn parser, nhiều test case sạch, một bộ XSS chuẩn và một fuzzer sinh tài liệu ngẫu nhiên.

Trên 370 lần chạy mỗi mức, low pass 140 (trung vị 73K token), max pass 214 (trung vị 222K token). **Effort cao giảm lỗi do sót edge case, nhưng không sửa được lỗi do chọn sai hướng.**

## Lĩnh vực mà effort giúp nhiều

Fable 5.1, pass rate effort low → effort cao nhất:

| Lĩnh vực | Low | Cao nhất |
|---|---|---|
| Bảo mật | 64% | 87% |
| Phần cứng | 34% | 75% |
| ML | 54% | 73% |
| Khoa học | 41% | 61% |
| Phần mềm | 43% | 56% |
| Media | 18% | 30% |
| Vận hành | 12% | 22% |

Ví dụ Opus 5.5: `mvcc-lsm-compaction` từ 0/5 (low) lên 4/5 (xhigh); ở mức cao nó tái hiện crash trước rồi viết test ngẫu nhiên so với bản tham chiếu. `cli-2ph-simplex` 0/5 → 5/5: test với bộ giải brute-force và đo thời gian bài lớn.

## Khi nào dùng mức nào

| Mức | Dùng cho |
|---|---|
| **Low** | Việc nhanh, có người trong vòng lặp: brainstorm, phác thảo, sửa dễ |
| **Medium** | Phần lớn công việc kỹ thuật thường ngày, như làm tính năng mới |
| **High** | Việc nặng kiểm chứng hoặc nhiều edge case, như sửa bug trong codebase cũ |
| **Max** | Việc tự động hoàn toàn trên bài khó: build và verify app end-to-end, tìm lỗ hổng bảo mật |

Trong Claude Code dùng `/effort`, đổi được theo từng task hoặc giữa hội thoại.

## Checklist thực hành

- [ ] Thử vòng: phỏng vấn → `/effort low` để implement → review → `/effort high` để verify.
- [ ] Dùng `high`/`max` cho bảo mật, phần cứng, sanitizer, parser.
- [ ] Nếu kết quả sai hướng, sửa spec chứ đừng chỉ tăng effort.
