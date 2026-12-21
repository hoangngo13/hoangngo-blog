---
title: "Xây dựng agent automation hiệu quả"
original_title: "Building effective agent automations"
author: "Lance Martin, CJ Avilla"
category: agents
date: 2026-10-08 09:00:00 +0700
original_read_time: "9 phút"
source_url: "https://claude.dev/blog/building-effective-agent-automations/"
summary: "Đi qua một bản cài đặt mẫu cho agent chạy theo lịch (daily brief) trên Claude Managed Agents, kèm các kiểu thất bại phổ biến và cách tránh."
---

Ở Anthropic có nhiều automation agent đơn giản chạy theo lịch: thu thập context ở nền và gắn cờ những gì quan trọng. Chúng khó làm tốt: có thể **mất quyền truy cập nguồn một cách im lặng** hoặc bỏ qua sở thích người đọc. Bài trình bày một bản mẫu trên Claude Managed Agents (beta): đọc Slack và GitHub theo lịch, theo dõi thay đổi kể từ lần chạy trước, rồi đăng một bản tin (brief) lên Slack.

## Lấy code

Code nằm ở repo `claude-quickstarts` (`managed-agents/daily-brief`). Cần một Slack app (tạo từ manifest) và GitHub token. Trong Claude Code:

```shell
/claude-api managed-agents-onboard https://claude.dev/blog/building-effective-agent-automations/
```

Các file gồm `agent.md`, `deployment.md`, `environment.yaml`, hai file memory store, `vault.yaml`, `claude-lock.json`, `slack/manifest.yaml`. `ant apply` tạo tài nguyên và ghi ID vào `claude-lock.json`.

Agent có 6 thành phần: **Nguồn, Đích, Agent, Lịch, Bộ nhớ, Lan can an toàn**.

## Nguồn

**Credentials có phạm vi.** Secret nằm trong vault ngoài sandbox. GitHub MCP đi qua proxy. Slack dùng curl với placeholder `$SLACK_BOT_TOKEN`, nền tảng thay bằng token thật chỉ trên host được phép (`allowed_hosts: ["slack.com"]`).

**Dùng bookmark, không dùng cửa sổ cố định.** "24 giờ qua" tạo lỗ hổng khi chạy muộn và trùng lặp khi chạy sớm. Agent lưu timestamp cho từng nguồn trong `bookmarks.json`, ví dụ `"slack": "2026-09-14T13:02:11Z"`.

**Đọc lỗi không phải là ngày yên ả.** Nếu MCP server sập, agent có thể báo "không có gì mới". Ba quy tắc: giữ nguyên bookmark; viết brief từ các nguồn còn lại; thêm một dòng nêu rõ nguồn nào **không đọc được**.

## Đích

Một kênh Slack, mỗi lần chạy một bài có ghi ngày. **Xác nhận rồi mới ghi nhận:** kiểm tra tiêu đề hôm nay đã có trong tin nhắn gần đây chưa; chỉ coi là đã gửi khi Slack trả về `"ok": true` và một message ts; chỉ cập nhật ledger và bookmark sau khi xác nhận. Kết quả không rõ thì đánh dấu "có thể đã đăng".

## Agent

Agent là cấu hình có version (model, system prompt, tool). `agent.md` đặt model `claude-sonnet-5-5`, GitHub MCP và toolset; tắt web search/fetch. GitHub dùng `always_allow` vì không ai có mặt để duyệt, và token chỉ đọc.

- **Giữ ngắn:** chỉ đưa vào mục người đọc sẽ hành động *hôm nay*; không chắc thì bỏ. Một con số đếm không phải là một mục. Mục còn mở thì một dòng "vẫn đang chờ, ngày thứ N".
- **Kiểm tra lại trước khi đăng:** check trạng thái thật của từng mục ngay trước khi đăng; bỏ mục đã xong, sửa mục đã đổi, bỏ mục không xác nhận được. Copy link từ field nguồn (như `html_url`), không tự ghép. Nguyên tắc: **"khẳng định được thì nói, không thì bỏ"**.

## Lịch

```yaml
schedule:
  type: cron
  expression: "32 7 * * 1-5"
  timezone: America/New_York
```

```shell
ant apply deployment.md
ant beta:deployments run --deployment-id <id>
```

Agent có thể tính "hôm qua" theo giờ server. Đặt `timezone` để lịch chạy đúng giờ, và nói rõ trong message múi giờ dùng để tính ngày.

## Bộ nhớ

Mỗi lần chạy là sandbox mới, nên bộ nhớ phải tường minh. Hai store dưới `/mnt/memory/`:

- **preferences** (của người đọc, agent chỉ đọc): kênh, repo, loại trừ, độ dài tối đa, đích, điều kiện dừng.
- **state** (của agent, đọc-ghi): bookmark, ledger, nhật ký chạy `runs/<date>.md`, đề xuất thay đổi sở thích, ghi chú nguồn.

**Đọc lại preferences mỗi lần chạy**, đừng nhúng vào prompt. Không đọc được thì **dừng**, đừng chạy với mặc định. `ledger.md` ghi mỗi mục với ngày, nguồn, ID ổn định và trạng thái.

## Lan can an toàn

- **Giới hạn năng lực:** GitHub token và preferences chỉ đọc, mạng theo allowlist. Lệnh bị cài cắm vẫn có thể làm sai brief, nhưng không ghi được vào GitHub hay đổi quy tắc.
- **Giới hạn chi tiêu:** bắt đầu ở 3–5× chi phí một lần chạy bình thường rồi siết dần. Run bị chạm trần sẽ dừng với `budget_reached` chứ không báo lỗi, nên trần quá thấp trông như một brief "yên ả".

## Sáu quy tắc

1. Đọc từ bookmark.
2. Báo nguồn đọc lỗi là không đọc được.
3. Kiểm tra lại mục trước khi đăng.
4. Chỉ coi là đã gửi khi có xác nhận.
5. Đọc lại preferences mỗi lần từ store agent không sửa được.
6. Cấp quyền chỉ đọc khi có thể và đặt trần chi tiêu.

## Checklist thực hành

- [ ] Với mọi job theo lịch, lưu bookmark theo nguồn thay vì "24h qua".
- [ ] Ghi rõ nguồn nào không đọc được trong output.
- [ ] Chỉ ghi nhận "đã đăng" sau khi API xác nhận.
- [ ] Nói rõ múi giờ trong prompt của job.
- [ ] Token chỉ đọc + trần chi tiêu 3–5× lần chạy thường.
