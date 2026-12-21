---
title: "Luật mới của context engineering cho các model thế hệ Claude 5"
original_title: "The new rules of context engineering for Claude 5 generation models"
author: "Thariq Shihipar"
category: engineering
date: 2026-07-24 09:00:00 +0700
original_read_time: "7 phút"
source_url: "https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/"
summary: "Team Claude Code đã xoá hơn 80% system prompt cho Opus 5 và Fable 5 mà không giảm điểm eval. Sáu quan niệm cũ và thứ thay thế chúng."
---

**Context engineering** là mọi thứ được lắp ráp quanh prompt: system prompt, Skills, `CLAUDE.md`, memory. Context được dùng lại qua nhiều request, nên không thể cụ thể như một prompt. Con số chính: team đã xoá **hơn 80% system prompt** của Claude Code cho Claude Opus 5 và Fable 5, **không giảm** điểm eval coding.

## Gỡ trói cho Claude

Team đã ràng buộc Claude Code quá mức qua system prompt, `CLAUDE.md` và Skills. Transcript cho thấy các chỉ dẫn mâu thuẫn trong cùng một request: "leave documentation as appropriate", "DO NOT add comments", "just make it work like the old one". Những ràng buộc từng ngăn hành vi tệ nhất giờ thường xoá được, để model dùng context và phán đoán. Claude Code giờ có memory, artifact và Skills, không chỉ `CLAUDE.md`.

## Trước và nay: sáu quan niệm

| Trước | Nay |
|---|---|
| Đưa quy tắc cho Claude | Để Claude dùng phán đoán |
| Đưa ví dụ cho Claude | Thiết kế interface |
| Nhồi hết lên đầu | Progressive disclosure (tiết lộ dần) |
| Nhắc đi nhắc lại | Mô tả tool đơn giản |
| Memory trong `CLAUDE.md` | Auto-memory |
| Spec đơn giản | Tài liệu tham chiếu phong phú |

1. **Quy tắc → phán đoán.** Prompt cũ: *"default to writing no comments. Never write multi-paragraph docstrings…"*. Prompt mới: *"Write code that reads like the surrounding code: match its comment density, naming, and idiom."*
2. **Ví dụ → interface.** Ví dụ giờ bó hẹp khả năng khám phá. Mô tả tool TodoWrite co từ ~9.100 ký tự xuống một dòng ("Create and update a task list for the current session") cộng enum trạng thái (pending, in_progress, completed) và một quy tắc: mỗi lúc chỉ một task in_progress.
3. **Nhồi hết lên đầu → tiết lộ dần.** Code review và verification chuyển thành Skill riêng. Một số tool được hoãn load và phải tìm qua ToolSearch, nên có thể có nhiều tool hơn mà không tốn context.
4. **Lặp lại → mô tả tool đơn giản.** Chỉ dẫn cách dùng tool đặt trong mô tả tool, không lặp trong system prompt.
5. **Memory trong CLAUDE.md → auto-memory.** Claude tự lưu ký ức liên quan, thay vì người dùng dùng phím `#` để ghi vào `CLAUDE.md`.
6. **Spec đơn giản → tham chiếu phong phú.** Claude dùng được HTML artifact, test suite, code từ codebase khác và rubric (dùng với dynamic workflows và verifier agent).

## Áp dụng cho context của bạn

Hãy hình dung context window như một chồng: prompt của bạn ở trên, rồi tài liệu tham chiếu, rồi system prompt, `CLAUDE.md`, Skills và memory.

- **System prompt:** gắn với sản phẩm. Người dùng Claude Code hiếm khi đổi; người tự xây harness nên đầu tư nhiều nhất ở đây.
- **`CLAUDE.md`:** giữ nhẹ. Nói repo để làm gì, dành phần lớn token cho **gotcha của codebase** (ví dụ "types nằm trong một file lớn duy nhất, không ở đâu khác"). Đừng nêu những gì Claude tự thấy từ file system. Các bước kiểm chứng chi tiết thì làm thành một Skill verification và tham chiếu từ `CLAUDE.md`.
- **Skills:** coi như hướng dẫn nhẹ; tránh ràng buộc quá mức trừ vùng rủi ro cao. Chia skill dài thành nhiều file. Tốt nhất khi chứa **quan điểm riêng** của team hoặc sản phẩm.
- **Tham chiếu:** @-mention file như spec, mockup, codebase. Ưu tiên file code. Một mockup HTML thường tốt hơn mô tả bằng chữ hay ảnh chụp.

## Thử đơn giản hoá

```shell
/doctor
```

hoặc từ dòng lệnh:

```shell
claude doctor
```

## Checklist thực hành

- [ ] Rà `CLAUDE.md`: xoá mô tả cấu trúc thư mục, giữ lại gotcha.
- [ ] Thay quy tắc cứng bằng nguyên tắc ("khớp với code xung quanh").
- [ ] Tách hướng dẫn dài (verify, review) thành Skill riêng.
- [ ] Dùng mockup HTML hoặc file code làm tham chiếu thay vì mô tả.
- [ ] Chạy `/doctor`.
