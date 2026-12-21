---
title: "Bắt đầu với Claude Code mods"
original_title: "Getting started with Claude Code mods"
author: "Addy Osmani"
category: tutorials
date: 2026-10-01 09:00:00 +0700
original_read_time: "11 phút"
source_url: "https://claude.dev/blog/getting-started-with-claude-code-mods/"
summary: "Mod là một file JavaScript/TypeScript nhỏ chạy trong phiên Claude Code, có thể theo dõi sự kiện, đổi hành vi hoặc vẽ UI. Bài hướng dẫn xây mod Token Weather từ đầu."
---

Yêu cầu **Claude Code 2.1.287** trở lên; mods bật mặc định. Mod là một file JS/TS nhỏ chạy bên trong phiên Claude Code: theo dõi sự kiện, thay đổi hành vi hoặc vẽ UI. Code hoàn chỉnh ở repo `anthropics/claude-code-playground`.

## Mod hoạt động thế nào

- Mod là một plugin có `.claude-plugin/plugin.json`. `hooks/hooks.json` khai báo một module trong `modules`, module này export `register(on, options)`.
- Hook có dạng `on(event, matcher?, hook)` và tạo thành chuỗi: quan sát, viết lại, hoặc trả lời luôn (trả `{ deny }` mà không gọi `next`).
- Khác với settings hook (chạy một lệnh shell mỗi sự kiện), mod load một lần, **giữ state**, vẽ UI và gọi ngược vào Claude Code.
- Tính năng AGENTS.md và pane `/diff` của Claude Code cũng được xây bằng mod (mã nguồn trong `mods/`).

## Xây mod đầu tiên: Token Weather

Token Weather hiện một dòng "dự báo thời tiết" phía trên ô prompt theo mức dùng context (Clear dưới 25%, cho tới "Compact soon" từ 90%).

- **Đường tắt:** mô tả mod trong một phiên `claude` và cho phép hot reload; Claude sẽ tự viết.
- **Bước 1, tạo thư mục:** kiểm tra `claude --version`; tạo các thư mục plugin, hooks, types, tests.
- **Bước 2, vẽ gì đó:** hook `ui.render` trên component `AbovePrompt`. Chạy `claude --plugin-dir ./token-weather`; lưu file là hot-reload.
- **Bước 3, đọc số thật và giữ trong `$.state`:** đọc `$.session.usage()` ở `session.start` và `turn.complete`. Lưu lịch sử trong `$.state`, **không** dùng biến module, vì hot reload reset module. Khai báo state trong `types/index.d.ts` và thêm `"types"` vào `plugin.json`.
- **Bước 4, vẽ dự báo:** module hoàn chỉnh ~80 dòng. Mẹo: đọc props từ `e.props`; trả `next(e)` khi không có gì để vẽ; dùng ký hiệu một ô (single-width), không dùng emoji.
- **Bước 5, validate và test:**

  ```shell
  claude plugin validate ./token-weather
  claude plugin test ./token-weather
  ```

- **Bước 6, chia sẻ:** đặt plugin trong một thư mục marketplace có `.claude-plugin/marketplace.json`:

  ```shell
  claude plugin marketplace add ./my-mods
  claude plugin install token-weather@my-mods --scope user
  ```

## Chia sẻ mod

Push lên một repo GitHub có file marketplace. Trong Claude Code: `/plugin marketplace add your-org/my-mods`, `/plugin install token-weather@my-mods`, rồi `/reload-plugins`. Mod chạy với quyền của Claude Code và do bên thứ ba viết: **đọc code trước khi cài**.

## Hai mod nữa

- **Blast Radius:** giữ lại các lệnh Bash rủi ro (`rm -rf`, `git reset --hard`, force push, migration) và hiện pane Proceed/Cancel. Là lưới an toàn, không phải hệ thống phân quyền. Dạy cách dùng `$.process.run` để dry-run và nút phím tắt.
- **Replay Theater:** ghi lại các lệnh Edit/Write trong một lượt và cung cấp `/replay` để xem lại diff từng bước. Dạy cách ghép `turn.start` với `turn.complete`, đăng ký slash command bằng `$.command.register`, đọc nội dung file cũ bằng `$.fs.read`.

## Bốn thói quen

1. Dùng type declarations Claude Code ghi vào `.claude-plugin/types/`.
2. Đọc props từ `e.props`.
3. Giữ dữ liệu trong `$.state` để sống sót qua hot reload.
4. Debug bằng `claude --debug`.

Ý tưởng: đồng hồ chi phí, hook quy ước prompt, pane bản đồ truy cập file, toast hẹn giờ tập trung, guard `tool.call` cho `kubectl` production hay `terraform apply`.

## Checklist thực hành

- [ ] Cập nhật Claude Code ≥ 2.1.287.
- [ ] Nhờ Claude viết một mod nhỏ (ví dụ hiện % context) với hot reload.
- [ ] Giữ state trong `$.state`, không trong biến module.
- [ ] Chạy `claude plugin validate` và `claude plugin test` trước khi chia sẻ.
- [ ] Đọc code mod của người khác trước khi cài.
