---
title: "Nghĩ lại về best practice khi dùng Claude Code"
original_title: "Rethinking Claude Code best practices"
author: "Lydia Hallie"
category: playbooks
date: 2026-12-16 09:00:00 +0700
original_read_time: "38 phút"
source_url: "https://claude.dev/blog/rethinking-claude-code-best-practices/"
summary: "Best practice đã chuyển từ cách viết prompt sang cách bạn thiết lập môi trường, để các phiên chạy dài vẫn an toàn, đúng hướng và tạo ra code vượt qua được các bài kiểm tra của chính bạn."
---

Trước đây, "best practice" với Claude Code chủ yếu là chuyện viết prompt. Bây giờ model có thể tự chạy hàng giờ liền, nhiều phiên song song, có phiên chạy trên cloud, có phiên điều phối các phiên khác. Vì thế best practice đã chuyển sang **thiết lập (setup)**.

Ý chính: mỗi chỗ bạn rời khỏi vòng lặp (không còn nhắc, không còn duyệt từng lệnh) thì phải có thứ khác che chắn: **model**, **harness** (Claude Code), hoặc **môi trường**. Bài viết trả lời hai câu hỏi: làm sao giữ chất lượng code cao, và làm sao giữ cho các phiên không ai trông vẫn an toàn. Bài chia làm 4 phần: **định hướng, duyệt lệnh, kiểm tra, điều phối**.

## Phần 1: Định hướng, bỏ các chỉ dẫn thừa

Các thói quen cũ trong `CLAUDE.md` như `IMPORTANT:` hay `NEVER DO THIS` có thể **phản tác dụng** với model mới, vì model áp dụng quy tắc quá đà. Ví dụ `IMPORTANT: always use the auth helper` khiến model dùng helper cả ở chỗ không phù hợp.

- Chạy `/doctor prompt-audit` để tìm chỉ dẫn lỗi thời. Lệnh này không sửa gì cho đến khi bạn đồng ý. Chạy lại mỗi khi đổi model.
- **Nên xoá:** mô tả code và cấu trúc thư mục, câu "think hard" (dùng setting effort thay thế), chữ in hoa IMPORTANT/MUST, quy trình từng bước (chuyển sang skill), các bản vá cho lỗi cũ của model, và mọi thứ linter hoặc hook có thể tự cưỡng chế.
- **Nên giữ:** những gì Claude không tự thấy được trong code, ví dụ đúng lệnh chạy test.
- Giải thích **lý do** đằng sau mỗi quy tắc.
- Quy tắc cứng thì biến thành **deny rule, hook hoặc CI check**, đừng để dưới dạng lời dặn.
- Dùng `/context` để xem `CLAUDE.md` chiếm bao nhiêu context.

## Phần 2: Để auto mode duyệt lệnh

Từ tháng 8, **auto mode** là chế độ quyền mặc định. Một classifier (một model thứ hai) xem xét mọi hành động, trừ thao tác đọc và sửa file trong project. Nó cho phép lệnh an toàn (chạy test, cài dependency theo lock file) và chặn lệnh nguy hiểm như force push hay `git reset --hard` nếu bạn không yêu cầu. Sau 3 lần chặn liên tiếp hoặc 20 lần tổng cộng, nó sẽ hỏi bạn.

Trong một nghiên cứu với 1.053 người, chỉ khoảng 14% người phát hiện được một lệnh nguy hiểm được cài sẵn, trong khi auto mode chặn được 89%. Auto mode giảm rủi ro nhưng không xoá hết rủi ro, nên thay đổi hạ tầng production vẫn cần người duyệt.

### Xoá các allow rule cũ

Các lần bấm "Yes, and don't ask again" đã tạo ra allow rule. Kiểm tra bằng `/permissions` hoặc trong `.claude/settings.local.json`. Rule quá rộng như `Bash(*)` bị auto mode bỏ qua, nhưng rule cụ thể như `Bash(git push *)` lại có thể khớp cả `git push --force` mà classifier không được xem.

### Nói cho auto mode biết bạn tin gì

```json
{
  "autoMode": {
    "environment": ["$defaults", "Source control: the acme org on GitHub and every repo under it"],
    "allow": ["$defaults", "Deploying acme/web to staging is fine, it resets nightly"],
    "soft_deny": ["$defaults", "Deploying acme/web to production needs an explicit request"],
    "hard_deny": ["$defaults", "Never send our code to third-party review services"]
  }
}
```

- Luôn giữ `"$defaults"`, nếu không danh sách của bạn sẽ thay thế toàn bộ mặc định của Anthropic.
- Đặt trong `~/.claude/settings.json` để áp dụng cho mọi project.
- `/auto-mode-setup` giúp soạn rule; `claude auto-mode critique` tìm rule mơ hồ hoặc trùng lặp; `claude auto-mode defaults` xem rule có sẵn.
- Muốn tự duyệt mỗi lần push: thêm `Bash(git push *)` vào `permissions.ask`.
- `autoMode.classifyAllShell: true` gửi mọi lệnh shell qua classifier.

## Đặt deny rule cho những gì không thể hoàn tác

Deny rule được kiểm tra **trước** classifier: lệnh khớp sẽ bị chặn luôn. Dặn Claude "đừng push trước khi tôi xem" yếu hơn nhiều, vì lời dặn nằm trong hội thoại và có thể mất sau khi compact.

Câu hỏi then chốt: **"Nếu Claude làm sai một lần, bạn có lấy lại được không?"** Sai lầm hoàn tác được thì để model lo; sai lầm không hoàn tác được thì cần rule. Chọn rule theo **khả năng hoàn tác**, không theo vẻ "nguy hiểm" của lệnh.

Rule cho cả team đặt trong `.claude/settings.json` của repo:

```json
{
  "permissions": {
    "deny": [
      "Read(/.env)",
      "Read(/.env.local)",
      "Bash(git * --hard*)",
      "Bash(git checkout -- *)",
      "Bash(git stash drop *)",
      "Bash(git clean *)",
      "Bash(git restore *)",
      "Bash(gh pr merge *)",
      "Bash(gh api *merge*)"
    ]
  }
}
```

Lưu ý:

- Phải chạy Claude Code từ thư mục gốc repo thì file này mới có hiệu lực.
- Bash rule chỉ khớp **chữ** của lệnh: `git checkout -- .` bị chặn nhưng `git checkout .` thì không.
- Liệt kê file bí mật bị ignore: `git ls-files --others --ignored --exclude-standard --directory`, rồi thêm Read rule tương ứng. Thêm rule cho `~/.ssh/**` và `~/.aws/**` trong user settings. Kiểm tra lại bằng `/permissions`.
- Lỗ hổng đã biết: `grep -r`, script, hay `source .env` vẫn có thể vượt qua Read rule.

## Chạy lệnh trong sandbox

Deny rule chỉ nhìn chữ của lệnh. `npm test` có thể chạy một dependency đọc `.env` rồi gửi đi. `/sandbox` áp giới hạn file và mạng ở **mức hệ điều hành** cho mọi tiến trình mà lệnh sinh ra:

- Chặn ghi ra ngoài project (trừ thư mục tạm) và chặn đọc SSH key theo mặc định.
- Chặn host mạng chưa được cho phép.
- **Không** chặn việc đọc token đã export trong shell cho đến khi bạn thêm rule.

Sandbox không phải ranh giới bảo mật tuyệt đối: mặc định nó vẫn đọc được phần lớn máy, và settings của repo có thể nới lỏng nó.

```json
{
  "sandbox": {
    "enabled": true,
    "autoAllowBashIfSandboxed": false,
    "allowUnsandboxedCommands": false,
    "failIfUnavailable": true,
    "credentials": {
      "envVars": [{ "name": "YOUR_TOKEN_NAME", "mode": "deny" }]
    }
  }
}
```

- Thử một phiên: `claude --settings '{"sandbox": {"enabled": true, "allowUnsandboxedCommands": false}}'`, rồi bảo Claude chạy `touch ../hello.txt`; lệnh phải thất bại.
- Git qua SSH sẽ không chạy trong sandbox: tự push hoặc dùng token giới hạn theo repo.
- Linux/WSL2 cần cài `bubblewrap` và `socat`. Windows native chưa có sandbox.
- Dùng `sandbox.network.allowedDomains` cho host cần thiết, `strictAllowlist` để chặn cả host mà classifier cho phép thêm.
- Đừng đưa test runner vào `sandbox.excludedCommands`.

## Chạy phiên dài trên cloud

Sandbox chỉ bao Bash; file tool, MCP server và hook vẫn chạy ngoài sandbox trên máy bạn. Một **cloud session** nhận bản clone mới của repo, không có `.env`, SSH key hay GitHub token trên máy bạn, và vẫn chạy khi bạn gập laptop. GitHub token chỉ được gắn sau khi request đã rời khỏi máy. Mạng mặc định chỉ tới package registry và GitHub.

Bốn thiết lập môi trường quan trọng:

| Thiết lập | Ý nghĩa |
|---|---|
| Network access | None, Limited (mặc định) hoặc Full |
| Setup script | Cài công cụ trước khi Claude chạy, kết quả được cache |
| Environment variables | Chỉ cho cấu hình test, vì Claude đọc được |
| Network secrets | API key được gắn sau khi request rời máy |

- Bắt đầu từ trình duyệt (chọn environment, repo, branch, mode **Auto**) hoặc terminal: chạy `/remote-env` một lần, rồi `claude --cloud "Fix the failing test in src/auth/auth.test.ts"`.
- **Push branch trước**, nếu không phiên cloud sẽ chạy thiếu hook và rule của branch đó.
- Dùng key với phạm vi nhỏ nhất; bảo vệ default branch; với code private thì tắt package manager và chỉ liệt kê domain cần thiết.
- `~/.claude/settings.json` không theo lên cloud, nên hãy nói rõ trong prompt Claude được push gì, được truy cập gì.

## Phần 3: Kiểm tra, thêm các check Claude phải vượt qua

Khi bạn không còn xem từng thay đổi, cùng một prompt có thể kết thúc ở nhiều trạng thái sai khác nhau. Cần các check **đạt hoặc trượt** rõ ràng: test, build, ảnh chụp màn hình.

### Viết test trước

Cho Claude viết **acceptance test** trước khi sửa code, rồi bạn review test (ngắn hơn nhiều so với cả diff). Ba loại test đáng đầu tư:

- **End-to-end:** chạy một luồng thật.
- **Property:** sinh input để phá các bất biến.
- **Differential:** so sánh hành vi cũ và mới, hữu ích khi migrate.

```prompt
We're going to [the change]. Before we change any code, write the tests that tell us when it's done...
```

Commit test, rồi thêm `Edit(/tests/acceptance/**)` vào deny để Claude không thể sửa test cho "qua".

### Cho Claude chạy app

Một skill `verify` chỉ cho Claude cách khởi động app và click thử. Chạy `/verify` để thử mà không cần thiết lập.

## Chạy check trong hook

Dặn Claude chạy check thì không đảm bảo, và lời dặn có thể mất sau compact. Hook thì chạy **tất định**. (Một lựa chọn khác là `/goal`, nơi một model kiểm tra mỗi lượt.) Stop hook chạy script mỗi khi Claude định kết thúc:

```json
{
  "hooks": {
    "Stop": [{
      "hooks": [{
        "type": "command",
        "command": "bash",
        "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/on-stop.sh"]
      }]
    }]
  }
}
```

Mã thoát:

| Exit code | Ý nghĩa |
|---|---|
| `0` | Check đạt, Claude được dừng |
| `2` | Check trượt, Claude đọc stderr và làm tiếp |
| `1` hoặc khác | Bị coi là hook hỏng, Claude vẫn kết thúc |

Bẫy cần tránh: test fail thường trả về exit 1, nên script **phải đổi thành exit 2**:

```bash
#!/bin/bash
cd "$CLAUDE_PROJECT_DIR" || exit 2
npm test >&2 || { echo "Tests failed"; exit 2; }
```

- Chỉ chạy trên cloud: thêm `[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0` rồi chạy `scripts/check.sh` (vì hook chạy ngoài sandbox).
- Giới hạn **3 lần thử lại** để check bất khả thi không treo phiên. Chạy lại check trước khi merge.
- `/hooks` để xác nhận hook đã load, `claude --debug` để đọc log.
- Hook bị huỷ sau 10 phút: đặt `timeout` cạnh `args` hoặc chuyển check chậm sang CI.

## Chạy cùng một CI cho mọi PR

Phiên nào rồi cũng mở PR, nên CI phải chạy cùng các check bất kể PR được tạo thế nào. Auto-fix cho phép Claude xử lý check fail và comment review.

Bảo vệ chính các check bằng `CODEOWNERS`:

```text
/.github/            @your-org/your-team
/.claude/            @your-org/your-team
/scripts/check.sh    @your-org/your-team
/tests/acceptance/   @your-org/your-team
/package.json        @your-org/your-team
/tsconfig.json       @your-org/your-team
```

- CODEOWNERS chỉ chặn merge nếu branch rule yêu cầu review.
- Deploy key nên nằm trong một GitHub environment mà chỉ default branch dùng được.
- Các bước: cho Claude viết workflow (không có deploy secret, không có điều kiện ở mức job) và CODEOWNERS; bắt buộc CI job và review trên default branch (kể cả admin); kiểm chứng bằng một PR cố tình fail; bật auto-fix cho từng PR.

## Cho Claude review mọi PR trước

Reviewer là một phiên riêng với context mới, và một nhóm agent khác kiểm tra lại từng bug.

| Lớp | Công cụ |
|---|---|
| Trước PR | check, chạy app, `/code-review` |
| Trên PR | Code Review hoặc GitHub Action |
| Bảo mật | `/security-review` hoặc Action |
| Sửa finding | auto-fix hoặc `/ship`, cộng branch rule |
| Duyệt | 0, 1 hoặc 2 người tuỳ rủi ro |

Viết `REVIEW.md` để nói cho reviewer biết điều gì quan trọng:

```markdown
# Review instructions

Failure in this repo means [the worst thing a bug can cause here,
like "someone sees another user's data"]. That's always Important.

- A claim about behavior needs a file and a line as evidence.
- If a bug is part of a pattern, say so, so every case gets fixed.
- When [this part] changes, check [what broke there last time].
- Skip lockfiles, generated code, and anything CI already checks.
- Style and naming are a Nit. Report five of those at most.
```

Giới hạn số nit để tránh vòng review vô tận (từng có PR chạy hơn 50 vòng qua đêm).

Mức review của người theo rủi ro: docs/copy thì không cần người khi review tự động và bảo mật đã xanh; thay đổi sản phẩm thông thường cần 1 người (có thể là người ra prompt); thay đổi rủi ro nhất cần 2 người. Đưa đường dẫn rủi ro vào CODEOWNERS để tác giả không chọn được đường nhẹ hơn.

`/ship` mở PR, chạy `/code-review` và xử lý check fail, conflict, comment, chạy trong phiên của bạn (máy phải thức). Claude Ship là bản cho team (Code Review, PR Steward beta, Claude Approvals beta). Hãy bắt đầu Approvals ở chế độ observe và đặt hạn mức chi tiêu.

## Phần 4: Điều phối, để một phiên khởi động các phiên khác

Một phiên chính làm **coordinator**: chia việc thành task, mở một thread cho mỗi task, rồi báo cáo lại. Bạn chỉ nói chuyện với một phiên thay vì tám. Không có Projects (đang beta) thì dùng `claude --cloud` cho từng task. Prompt project nên nêu mục tiêu, điều kiện hoàn thành và những gì không được đụng vào.

| | Máy local | Cloud session | Project thread |
|---|---|---|---|
| CLAUDE.md | Có | Có | Có |
| Deny rule và hook | Có | Có | Không |
| Skills | Có | Có | Thường có |
| CI trên PR | Có | Có | Có |

Thread không đọc deny rule và hook của repo, nên **CI phải bắt được** những gì chúng lẽ ra chặn. Instructions của project chỉ là prompt, không phải cơ chế cưỡng chế.

Scheduled task (routine) có thể khởi động phiên theo lịch hoặc sự kiện (ví dụ nightly build fail). Thiết lập bằng `/schedule`.

## Tổng kết: giao cho Claude việc lớn hơn

| Trước đây bạn làm | Giờ do ai lo |
|---|---|
| Định hướng | Model |
| Duyệt lệnh | Auto mode |
| Nói "không" | Deny rule và môi trường |
| Kiểm tra | Test, hook, CI và reviewer mới |
| Khởi động phiên | Bạn, hoặc một phiên chính |

Lời khuyên cuối: giao việc lớn, đảm bảo không gì được merge trước khi check đạt, và giới hạn môi trường ở đúng những gì task cần. Bài gốc có kèm một prompt thiết lập dài để Claude tự audit repo, vá các lỗ hổng trên branch mới và kiểm chứng stop hook; nên mở bài gốc để copy nguyên prompt đó.

## Checklist thực hành

- [ ] Chạy `/doctor prompt-audit`, xoá IMPORTANT/MUST, "think hard", mô tả cấu trúc thư mục khỏi `CLAUDE.md`.
- [ ] Xem lại allow rule cũ bằng `/permissions`, xoá rule kiểu `Bash(git push *)`.
- [ ] Cấu hình `autoMode` trong `~/.claude/settings.json`, nhớ giữ `"$defaults"`.
- [ ] Thêm deny rule cho `.env`, `git reset --hard`, `git clean`, `gh pr merge` vào `.claude/settings.json`.
- [ ] Bật `/sandbox`, thử `touch ../hello.txt` để chắc nó bị chặn.
- [ ] Viết acceptance test trước khi cho Claude code, rồi deny `Edit` trên thư mục test đó.
- [ ] Thêm Stop hook chạy test, trả **exit 2** khi fail, giới hạn 3 lần.
- [ ] Thêm `CODEOWNERS` cho `.github/`, `.claude/`, script check; bật branch protection.
- [ ] Viết `REVIEW.md` với "thất bại tồi tệ nhất" và giới hạn 5 nit.
