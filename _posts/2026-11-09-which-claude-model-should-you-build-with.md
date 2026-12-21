---
title: "Nên chọn model Claude nào: Fable, Opus, Sonnet hay Haiku?"
original_title: "Which Claude model should you build with? Fable, Opus, Sonnet, or Haiku"
author: "Addy Osmani"
category: playbooks
date: 2026-11-09 09:00:00 +0700
original_read_time: "15 phút"
source_url: "https://claude.dev/blog/which-claude-model-should-you-build-with/"
summary: "Bắt đầu với Opus 5.5 ở mức medium, hạ xuống Sonnet/Haiku cho việc rõ ràng hoặc số lượng lớn, nâng lên Fable 5.2 cho việc khó nhất. Tăng effort trước khi đổi model."
---

Có 4 model GA: **Haiku 5.5, Sonnet 5.5, Opus 5.5 và Fable 5.2**. (Mythos 5.2 dành cho an ninh mạng và khoa học sự sống, qua chương trình xác minh.)

## TL;DR

- Phần lớn công việc: bắt đầu với **Opus 5.5 ở `medium`** (mặc định trong Claude Code).
- Hạ xuống **Sonnet 5.5** cho việc phạm vi rõ ràng, hoặc **Haiku 5.5** cho phân loại, routing, trích xuất số lượng lớn.
- Nâng lên **Fable 5.2** cho coding/tài chính/khoa học khó nhất, phiên dài không người trông, hoặc khi Opus 5.5 ở `high` không đủ.
- **Chỉnh effort trước khi đổi model.** Vượt `high`, thêm một mức effort có thể tốn ngang một model lớn hơn.

## Chọn model theo việc

| Việc | Model | Effort |
|---|---|---|
| Kỹ thuật và debug hằng ngày | Opus 5.5 | `medium` rồi `high` |
| Phân loại, routing, trích xuất lớn | Haiku 5.5 | `medium` |
| Subagent tìm kiếm, đọc log, tóm tắt | Haiku 5.5 / Sonnet 5.5 | mặc định |
| Chat | Sonnet 5.5 | `low` / `medium` |
| Coding phạm vi rõ | Sonnet 5.5 | `medium` rồi `high` |
| Tài liệu, slide, spreadsheet | Sonnet 5.5 (Opus cho mô hình tài chính phức tạp) | `high` |
| Agent task lặp lại | Sonnet 5.5 | `medium` |
| Computer use, vision | Opus 5.5 | `medium` |
| Refactor lớn, migration, kiến trúc | Fable 5.2 | `medium` rồi `high` |
| Nghiên cứu sâu, phân tích khoa học | Fable 5.2 | `medium` rồi `high` |
| Không chắc | Opus 5.5 | `medium` |

## So sánh 4 model

| Model | Tốc độ | Giá input/output (USD / 1M token) | Cache read | Effort mặc định | Fast mode |
|---|---|---|---|---|---|
| Haiku 5.5 | Nhanh nhất | $0,10 / $0,50 (≤100K), $0,50 / $2,50 (>100K) | $0,01 / $0,05 | `medium` | Không |
| Sonnet 5.5 | Nhanh | $2 / $10 | $0,10 | `high` (`medium` trong Claude Code) | Không |
| Opus 5.5 | Vừa | $4 / $20 | $0,20 | `medium` | Có |
| Fable 5.2 | Vừa | $8 / $40 | $0,20 | `high` (`medium` trong Claude Code) | Có |

Tất cả: context 1M token, output tối đa 128K.

## Các đánh đổi

**Năng lực và chi phí mỗi task hoàn thành.** Trên Terminal-Bench 3.0, Opus 5.5 ở `high` đạt 58,9% với một nửa số token của Fable 5.1 ở `max` (58,0%). Trên FrontierCode 2.0, Fable 5.2 `high` đạt 45,3% so với Opus 5.5 `max` 45,5%, với khoảng một nửa chi phí.

**Độ trễ và độ chính xác.** Trên SWE-bench Pro, Opus 5.5 `medium` thấp hơn `high` khoảng 2,5 điểm nhưng chỉ tốn ~70% chi phí; `xhigh` cao hơn ~1,4 điểm với 2,5× chi phí. Thứ tự leo thang: **kiểm chứng bằng test → tăng effort một mức → lên model lớn hơn**. Chạy ở `low` rồi chạy lại các task fail ở `high` đạt ~97% với ~$0,17/task, so với 95,3% và $0,29 nếu chạy toàn bộ ở `high`.

**Context và chi phí.** Cache read của Opus 5.5 là $0,20/M: một lượt ở 150K token tốn ~$0,03 cache read, so với ~$0,004 ở 20K. Giữ context chính gọn, để subagent rẻ hơn đọc tài liệu dài.

## Kết hợp nhiều model

**Đổi model ở điểm ngắt tự nhiên.** Prompt cache thuộc về model đã ghi nó. Dùng `/compact` hoặc một bản tóm tắt khi đổi. Chuyển từ Fable 5.2 sang model khác sẽ mất phần suy luận của nó.

**Đặt subagent lên model nhỏ hơn**, ví dụ `.claude/agents/log-reader.md`:

```markdown
---
name: log-reader
description: Reads test output and logs, and reports each failing case. Use after a test run.
tools: Read, Grep, Glob, Bash
model: haiku
---

Read the logs you're given. For each failure, report the file, the test name and the first error line. Don't edit any files.
```

Giữ model nhỏ cho việc rẻ-để-kiểm-tra, còn sửa code thì để model chính.

**Advisor (beta):** executor rẻ hỏi ý một advisor mạnh hơn khi gặp quyết định khó. Một cặp Opus 5.5 `high` + Fable 5.1 advisor đạt 90,1% ở $2,92/lần, hơn Opus 5.5 một mình 1,7 điểm với ~2,1× chi phí (gần mức nhiễu).

**Uỷ việc khối lượng lớn cho worker rẻ:** một lead Opus 5.5 với tối đa 25 worker Sonnet 5.5 rẻ hơn ~1/3 so với Opus một mình trên bài tìm lỗi 22 triệu token, điểm tương đương. Đừng dùng cho chuỗi việc phụ thuộc nhau hoặc việc vừa một context.

## Kiểm tra tương thích trước khi migrate

- Fable 5.2 trả lỗi 400 nếu nội dung trước một thinking block thay đổi: giữ history **append-only**.
- Opus 5.5 và Fable 5.2 luôn thinking. Sonnet 5.5 hỗ trợ `between_tools`. Haiku 5.5 tắt được thinking ở effort ≤ `high`.
- `tool_choice` là `any` hoặc `tool` trả 400 trên Sonnet 5.5, Opus 5.5, Fable 5.2: dùng `auto` với `strict: true`.
- Computer use cần toolset `computer_toolset_20260801`.
- Haiku 4.5 → 5.5: thay `budget_tokens` bằng effort, bỏ giá trị sampling không mặc định, kết thúc `messages` bằng lượt user.

## Đo trên chính công việc của bạn

1. Lấy mẫu task thật có cách kiểm tra kết quả.
2. Chạy mỗi ứng viên ở 2–3 mức effort trong các phiên riêng; ghi chi phí từ `usage`.
3. Vẽ điểm theo chi phí; chỉ giữ setup nhiều model nếu nó thắng mọi điểm của model đơn.
4. Shadow-test trên traffic thật trước khi chuyển hẳn.

## Checklist thực hành

- [ ] Mặc định dùng Opus 5.5 `medium`; khi kém thì tăng effort trước.
- [ ] Đặt `model: haiku` cho subagent đọc log/tìm kiếm.
- [ ] Đổi model ở điểm ngắt, kèm `/compact` hoặc bản tóm tắt.
- [ ] Kiểm tra `tool_choice`, thinking và computer use trước khi migrate API.
- [ ] Tự đo điểm theo chi phí trên 10–20 task thật.
