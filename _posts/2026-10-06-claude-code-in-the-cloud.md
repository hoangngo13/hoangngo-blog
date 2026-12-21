---
title: "Claude Code trên cloud: cẩm nang thực địa về cloud session"
original_title: "Claude Code in the cloud: a field guide to cloud sessions"
author: "Addy Osmani"
category: playbooks
date: 2026-10-06 09:00:00 +0700
original_read_time: "18 phút"
source_url: "https://claude.dev/blog/claude-code-in-the-cloud/"
summary: "Mỗi cloud session có một VM mới với repo được clone sang branch mới, chạy tiếp khi bạn gập laptop. Bài chỉ khi nào nên dùng, cách kết nối GitHub và 7 workflow phù hợp."
---

Phiên Claude Code local phụ thuộc vào laptop: dùng chung working tree, dùng credentials của bạn, và dừng khi máy ngủ hay mất Wi-Fi. Một **cloud session** có VM mới, repo được clone vào branch mới. Có thể khởi động từ claude.ai/code, app mobile, Desktop, terminal hoặc Slack. Có sẵn trong gói Pro, Max, Team, Enterprise (dùng chung hạn mức).

## Ba task, một repo, ba máy

Tác giả khởi động 3 phiên trong 16 giây; tất cả xong trong 61–87 giây: sửa test flaky (một race trong `TtlCache.get`, kiểm chứng bằng 40 lần chạy 0 lỗi), viết lại docs (sửa 5 lỗi), thêm JSON logger (5 test mới). Phiên logger còn phát hiện test fail của nó cũng do race đó và báo rằng test suite chưa sạch.

```shell
claude --cloud "npm test fails maybe one run in four. Find the flaky test, fix the root cause in the code (not the test), and prove it by running the suite at least 30 times in a row."
```

## Bên trong một cloud session

- Mỗi task một VM. GitHub token nằm ngoài VM sau một proxy; phiên nhận credential ngắn hạn chỉ cho branch của nó.
- `CLAUDE.md`, rules, skills, agents, commands đi theo repo. **`~/.claude` cá nhân thì không.**
- VM rảnh sẽ bị thu hồi: hãy commit thứ bạn cần giữ.

## Local hay cloud?

Ở local khi task cần database local, VPN, GPU, phần cứng, hoặc vòng lặp giao diện chặt. Zero Data Retention sẽ tắt cloud session. Remote control và self-hosted environment (beta) nằm giữa hai lựa chọn.

## Bảy workflow hợp với cloud

1. **Dọn backlog song song:** mỗi task nhỏ một phiên. Push commit local trước.
2. **Để nó chứng minh bản sửa:** yêu cầu kiểm chứng kỹ (chạy test nhiều lần, curl vào server). Lệnh foreground timeout sau 2 phút (tối đa 10), có thể chạy nền thêm 30 phút; chỉnh bằng `BASH_DEFAULT_TIMEOUT_MS`, `BASH_MAX_TIMEOUT_MS`.
3. **Lên kế hoạch local, build trên cloud, hoàn thiện ở terminal:**

   ```shell
   claude --permission-mode plan
   claude --cloud "Execute the migration plan in docs/migration-plan.md"
   claude --teleport <session-id>
   ```

4. **Kiểm tra từ điện thoại.**
5. **Giao CI fail và comment review cho Claude:** Auto-fix, `/autofix-pr`, hoặc dán URL PR. Claude không thấy merge conflict, nên bảo nó rebase.
6. **Bắt đầu việc mà không cần tự bắt đầu:** Routines (research preview) chạy theo lịch, HTTP call hoặc sự kiện GitHub.

   ```shell
   claude -p "The integration tier is green now; rebase on main and push" --cloud <session-id>
   ```

7. **Chạy code bạn chưa tin hẳn:** đặt network None hoặc Trusted.

## Kết nối GitHub không bị kẹt

- Đăng nhập GitHub đủ cho repo public. Repo private cần cài **Claude GitHub App** trên tài khoản/tổ chức sở hữu.
- Cách A (khuyên dùng): kết nối ở claude.ai/connect-github và cài App.
- Cách B: chạy `/web-setup` trong terminal để dùng token của `gh`.
- Cách C: repo không có remote GitHub thì `claude --cloud` upload một bundle, nhưng phiên không push ngược được.

## Cho phiên những gì nó cần để tự kiểm tra

- Bắt đầu với Default environment (network Trusted, không setup script).
- Setup script chạy bằng root trước Claude Code, phải exit 0, nên xong trong ~5 phút để được cache.
- Đặt setup của project trong một **SessionStart hook** ở `.claude/settings.json`; dùng `CLAUDE_CODE_REMOTE` để chỉ chạy trên cloud.
- Khởi động service theo phiên, ví dụ `service postgresql start`.
- Network ở mức hẹp nhất còn chạy được; đừng để secret trong biến dùng chung.
- Ghi lệnh test vào `CLAUDE.md`.

## Thói quen đáng giữ

- Một task mỗi phiên.
- Nêu **lệnh chứng minh**, đọc bản tóm tắt trước khi đọc diff.
- Push trước khi `claude --cloud`; commit thường xuyên.
- Commit có trailer `Claude-Session` để truy vết.
- Phiên song song tiêu hạn mức song song.

## Hỏi nhanh

- VM: khoảng 4 vCPU, 16 GB RAM, 30 GB disk.
- Xung đột giữa phiên song song: merge một branch trước, rồi `claude -p "rebase on main and fix any conflicts" --cloud <session-id>`.
- GitLab/Bitbucket: upload bundle được, nhưng không push ngược.

## Checklist thực hành

- [ ] Mở claude.ai/code, kết nối GitHub, chọn repo và Default environment.
- [ ] Giao một task kèm lệnh chứng minh (ví dụ "chạy test 30 lần liên tiếp").
- [ ] Thêm SessionStart hook với `CLAUDE_CODE_REMOTE` cho setup trên cloud.
- [ ] Ghi lệnh test vào `CLAUDE.md`.
- [ ] Gập máy, quay lại review PR.
