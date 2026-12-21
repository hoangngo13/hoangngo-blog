---
title: "Bài học từ việc xây Claude Code: Chúng tôi dùng skills thế nào"
original_title: "Lessons from building Claude Code: How we use skills"
author: "Thariq Shihipar"
category: skills
date: 2026-06-03 09:00:00 +0700
original_read_time: "11 phút"
source_url: "https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/"
summary: "Bài học từ hàng trăm skill nội bộ ở Anthropic: các loại skill, mẹo viết skill tốt, cách phân phối, kết hợp và đo lường."
---

Skills rất phổ biến nhưng khó làm cho đúng. Đây là bài học từ **hàng trăm skill nội bộ** ở Anthropic.

## Skill là gì?

Skill là **thư mục** gồm chỉ dẫn, script và tài nguyên, không chỉ là "một file markdown". Skill trong Claude Code còn hỗ trợ tuỳ chọn cấu hình, kể cả đăng ký hook động.

## Các loại skill

Skill nội bộ gom thành 9 nhóm. Skill lấn sang nhiều nhóm thường làm agent bối rối.

| Nhóm | Ví dụ |
|---|---|
| Tham chiếu thư viện/API | `billing-lib` |
| Kiểm chứng sản phẩm | `signup-flow-driver` |
| Lấy và phân tích dữ liệu | `funnel-query` |
| Tự động hoá quy trình | `standup-post` |
| Khung code / template | `new-migration` |
| Chất lượng code / review | `adversarial-review` |
| CI/CD và deploy | `babysit-pr` |
| Runbook | `log-correlator` |
| Vận hành hạ tầng | `<resource>-orphans` |

**Skill kiểm chứng** có tác động đo được lớn nhất tới chất lượng output. Tác giả gợi ý một kỹ sư dành **cả tuần** để làm chúng thật tốt, ví dụ ghi video output và assert trạng thái ở từng bước.

## Mẹo viết skill

- **Đừng nói điều hiển nhiên.** Tập trung vào thông tin đẩy Claude ra khỏi hành vi mặc định.
- **Xây mục "gotchas".** Đây là nội dung giá trị nhất. Ví dụ:
  - "Bảng `subscriptions` chỉ append. Dòng bạn cần là dòng có version cao nhất, không phải `created_at` mới nhất."
  - "Field này tên `@request_id` ở API gateway và `trace_id` ở billing service. Chúng là cùng một giá trị."
  - "Staging trả 200 kể cả khi webhook Stripe không thực sự xử lý. Xem `payment_events` để biết trạng thái thật."
- **Dùng file system và tiết lộ dần.** `SKILL.md` là trung tâm, trỏ tới `references/api.md`; `assets/` chứa template.
- **Đừng "đặt đường ray" cho Claude.** Nêu mục tiêu và ràng buộc, không phải từng bước. Ví dụ: *"Cherry-pick commit lên một branch sạch. Giải quyết conflict giữ nguyên ý định. Nếu không land sạch được, giải thích vì sao."*
- **Nghĩ kỹ về setup.** Lưu cấu hình trong `config.json` trong thư mục skill. Nếu thiếu, skill in ra `NOT_CONFIGURED` và agent hỏi người dùng (kênh Slack, mẫu standup) rồi lưu lại. Dùng `AskUserQuestion` cho câu hỏi trắc nghiệm.
- **Viết description cho model, không cho người.** Description là trigger Claude quét khi bắt đầu phiên. Yếu: *"A comprehensive tool for monitoring pull request status across the development lifecycle."* Mạnh: *"Monitors a PR until it merges. Trigger on 'babysit', 'watch CI', 'make sure this lands'."*
- **Giúp Claude nhớ.** Lưu trạng thái trong log chỉ append (`standups.log`) hoặc JSON/SQLite. Dùng `${CLAUDE_PLUGIN_DATA}` làm thư mục dữ liệu ổn định.
- **Lưu script và để Claude sinh code.** Đưa Claude một thư viện helper nhỏ (ví dụ `lib/signups.py` với `fetch`, `by_referrer`, `by_landing_page`), gotcha ghi trong docstring. Claude sẽ tự viết script một lần cho câu hỏi kiểu "Thứ Ba đã có chuyện gì?".
- **Dùng hook theo yêu cầu.** Hook chỉ bật khi skill được gọi và kéo dài trong phiên: `/careful` chặn `rm -rf`, `DROP TABLE`, force-push, `kubectl delete` qua matcher PreToolUse trên Bash; `/freeze` chặn Edit/Write ngoài một thư mục.

## Phân phối skill

1. Check skill vào repo dưới `./.claude/skills`: hợp team nhỏ, nhưng mỗi skill thêm vào context của model.
2. Xây **plugin marketplace** để cài đặt, có luồng setup và cho team tự chọn: tốt hơn khi quy mô lớn.

Ở Anthropic không có team trung tâm quyết định: tác giả chia sẻ skill trong một thư mục sandbox trên GitHub, quảng bá qua Slack; skill có sức hút thì owner mở PR đưa vào marketplace.

## Kết hợp và đo lường

- Skill có thể phụ thuộc nhau bằng cách tham chiếu tên skill khác (chưa có quản lý phụ thuộc chính thức). Ví dụ skill upload file được skill sinh CSV dùng lại.
- Một hook PreToolUse ghi log việc dùng skill, giúp tìm skill phổ biến và skill **ít được trigger**.

## Bắt đầu

Skill tốt nhất thường bắt đầu chỉ với vài dòng và **một gotcha**, rồi lớn dần khi Claude gặp edge case. Tài liệu: code.claude.com/docs/en/skills; ví dụ: github.com/anthropics/skills.

## Checklist thực hành

- [ ] Viết một skill `verify` cho project chính, dành thời gian làm nó thật ổn.
- [ ] Mỗi skill có mục "Gotchas".
- [ ] Viết description như trigger: "Trigger on '…', '…'".
- [ ] Tách tham chiếu dài ra `references/`, template ra `assets/`.
- [ ] Thêm hook theo yêu cầu kiểu `/careful` cho thao tác nguy hiểm.
