---
title: "Hướng dẫn thực tế để ship code với Claude Code"
original_title: "A practical guide to shipping with Claude Code"
author: "Addy Osmani"
category: playbooks
date: 2026-11-24 09:00:00 +0700
original_read_time: "16 phút"
source_url: "https://claude.dev/blog/the-work-after-you-open-a-pr/"
summary: "Sau khi mở PR, giao việc lặt vặt (CI fail, comment review, merge conflict) cho Claude Code bằng /ship, và cấu hình repo để bạn luôn giữ được mạch làm việc."
---

## Phần việc sau khi mở PR

Việc theo sau một PR thường nhỏ nhưng làm đứt mạch tập trung. Ở team Claude Code, một agent thường xử lý chúng, nên khi tác giả quay lại thì PR đã được cập nhật. **Claude Ship** gồm 3 agent: Code Review (GA), PR Steward (beta) và Claude Approvals (beta). Lệnh `/ship` dùng được mà không cần admin bật gì.

| Việc | Lệnh | Chạy ở đâu |
|---|---|---|
| Review trước khi push | `/code-review` | Phiên của bạn |
| Mở PR và theo dõi tới khi xong | `/ship` | Phiên của bạn |
| Chăm PR có sẵn | `/steward` | Phiên của bạn |
| Tự động cho cả team | Claude Ship | Cloud của Anthropic, team cấu hình |

## Trên PR của chính bạn

### Bắt đầu với `/code-review`

Chạy trước khi push. Biến thể: `/code-review high 1234`, `/code-review --fix`, `/code-review --comment 1234`, `/code-review ultra`. Effort từ low đến max; mức cao hiện cả những finding Claude ít chắc chắn hơn. Claude nhớ mức bạn dùng lần trước.

- `ultra` chạy trên cloud, cần đăng nhập claude.ai và có thể tính phí riêng.
- **Commit trước khi dùng `--fix`** vì `/rewind` có thể không bắt được các chỉnh sửa của nó.
- Review local đọc `CLAUDE.md` nhưng **không** đọc `REVIEW.md`.

### Dùng `/ship` cho PR tiếp theo

Khi chưa có PR, `/ship` commit thay đổi đang chờ (như `git add -A`, tôn trọng `.gitignore`), push, tạo PR, chạy `/code-review` (sửa finding hợp lệ), rồi theo dõi PR tới **7 ngày**.

- Chạy `git status` trước. `/ship` không commit file giống secret hay file quy tắc (`CLAUDE.md`, `REVIEW.md`, `.claude/`, `.github/`); những file này bạn tự commit. Ở repo public nó không commit gì cả.
- Tuỳ chọn: `/ship high`, `/ship 41`, `/ship +my-lint-bot`, `/ship stop`.
- Việc theo dõi chạy dưới danh nghĩa bạn, trên máy bạn, dùng quota của bạn: giữ phiên mở, máy thức, đã `gh auth login`. Không chạy ở chế độ bypass-permissions.
- Nếu vẫn làm tiếp trên branch đó, dùng một **worktree riêng**.

### Chỉ theo dõi trên repo bạn tin tưởng

Ai land được thay đổi vào base branch đều có thể chạy lệnh trên máy bạn trong lúc theo dõi, vì test chạy bằng credentials của bạn. Claude được dặn không bao giờ merge, lệnh git/gh bị giới hạn, file quy tắc bị loại khỏi commit. Nhưng hook không áp dụng cho commit của chế độ theo dõi, nên check bắt buộc phải nằm ở CI và branch rule. Chạy `/ship terms` trước lần đầu.

### `/steward` cho PR có sẵn

Checkout branch rồi chạy `/steward 41`: chỉ theo dõi và sửa check, conflict, comment, không review trước. Hợp với: check đỏ, vòng lặp conflict. Không hợp với: tranh luận thiết kế. Dừng bằng `/steward stop`. Mỗi phiên một lần theo dõi.

Claude sẽ **chuyển lên bạn** các quyết định lớn: thiết kế lại, đổi phạm vi, vấn đề bảo mật chưa giải quyết. Mỗi vấn đề nó push tối đa 3 lần rồi báo cáo các cách đã thử.

## Trong repo của bạn

Ghi lại các pattern lặp lại vào file mà từng công cụ đọc:

| Nội dung | File | Ai đọc |
|---|---|---|
| Quy ước | `CLAUDE.md` | Claude Code, `/code-review` local, Code Review, PR Steward |
| Quy tắc review | `REVIEW.md` | Code Review, PR Steward (không phải local) |
| Khởi động/kiểm thử app | `.claude/skills/verify/SKILL.md` | Claude khi verify |
| Bảo trì PR | `.claude/skills/steward/SKILL.md` | `/ship`, `/steward`, PR Steward |

- **Comment lặp lại thành quy tắc review.** Ví dụ một check tenant bị yêu cầu hai lần → ghi vào `REVIEW.md`. Quy tắc của team: pattern phải lặp lại trên ít nhất 2 PR, một người duyệt quy tắc, quy tắc cũ thì xoá.
- **Setup lặp lại thành skill verify.** Ví dụ: chạy `npm run dev:stack`, chờ `/healthz` ở port 3000, đăng nhập bằng tài khoản seed, chạy luồng, chụp màn hình, báo cáo các bước đã chạy. Chạy nhiều lần để loại bỏ flaky.
- **Bảo trì PR lặp lại thành steward rule.** Ví dụ: tạo lại lockfile bằng `npm install`, chạy lại `e2e-nightly` (flaky) một lần, chạy `npm test` và `npm run lint` trước khi push, để comment về thiết kế API cho tác giả. Frontmatter `user-invocable: false` và `disable-model-invocation: true` giữ nó khỏi menu `/`. Ai merge được thì sửa được file này, nên review nó như review CI.

## Cho cả team

Các bước nhờ admin: thống nhất ngân sách; bảo vệ default branch (yêu cầu duyệt trên lần push mới nhất); bật Code Review; bật PR Steward ở chế độ Manual (`@claude steward` / `@claude stop`); tạo approval policy ở **chế độ observe**.

```yaml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    advisory: [claude/code_review]
  - purpose: "A change to the review rules takes two people."
    paths: ["**/.claude/**", "**/REVIEW.md", "**/CLAUDE.md", "**/CODEOWNERS", ".github/**"]
    nested: inherit
    verdict: { claude: comments, seats: 2 }
```

- `seats` là số lượt duyệt; tác giả có thể chiếm một. Rule khắt khe nhất khớp sẽ thắng.
- Dòng `advisory` là bắt buộc, nếu không Code Review tự động sẽ dừng.
- Sau 1-2 tuần, so quyết định ở chế độ observe với hành vi reviewer thật. Chú ý nhất trường hợp policy nói "cần 2 người" mà người thật chỉ "duyệt lướt".
- Khi chuyển sang enforce: thêm rule bắt buộc có người cho `src/auth/**`, `src/billing/**`, `.github/**` không có override; bỏ `mode: observe`; comment `@claude approvals rerun` trên PR đang mở; đặt check Claude Approvals là bắt buộc.

## Thử trong tuần này

1. Hôm nay: chạy `/code-review` trên branch của bạn, ghi lại nó sai gì và bỏ sót gì.
2. PR tiếp theo: thử `/ship` ở repo bạn tin tưởng; thử `/steward` trên một PR có sẵn ở checkout riêng.
3. Trước thứ Sáu: mở một PR nhỏ đưa quy tắc bạn hay nhắc nhất vào `CLAUDE.md`, `REVIEW.md` hoặc một skill (tự commit).

Nguyên tắc cuối: **ai gọi agent thì chịu trách nhiệm cho thay đổi của nó**, như thể chính họ gõ ra.

## Checklist thực hành

- [ ] Chạy `/code-review` trước mỗi lần push.
- [ ] Commit trước khi chạy `/code-review --fix`.
- [ ] Dùng `/ship` trong một worktree riêng, chỉ trên repo tin tưởng.
- [ ] Tạo `.claude/skills/verify/SKILL.md` cho cách khởi động và test app.
- [ ] Đưa các comment review lặp lại (≥ 2 PR) vào `REVIEW.md`.
