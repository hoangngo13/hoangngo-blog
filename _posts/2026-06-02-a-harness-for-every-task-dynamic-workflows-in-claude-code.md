---
title: "Mỗi task một harness: dynamic workflows trong Claude Code"
original_title: "A harness for every task: dynamic workflows in Claude Code"
author: "Thariq Shihipar, Sid Bidasaria"
category: agents
date: 2026-06-02 09:00:00 +0700
original_read_time: "11 phút"
source_url: "https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code/"
summary: "Dynamic workflows cho phép Claude tự viết harness riêng cho từng task trên nền Claude Code: fan-out song song, xác minh đối kháng, tournament, lặp tới khi xong."
---

**Dynamic workflows** cho phép Claude tự viết một harness dành riêng cho task, chạy trên nền Claude Code. Trước đây chỉ có các harness tự xây cho Research, phân tích bảo mật, agent teams, Code Review. Workflow thường tốn nhiều token hơn, nên hợp với task phức tạp, giá trị cao.

Ví dụ prompt:

- Tái hiện một test fail khoảng 1/50 lần chạy, và kiểm tra các giả thuyết race condition cạnh tranh nhau.
- Khai thác 50 phiên gần nhất tìm các lần sửa lặp lại, biến thành quy tắc `CLAUDE.md`.
- Xếp hạng 80 CV và kiểm tra lại top 10.
- Chạy tournament chọn 3 tên hay nhất cho một CLI.
- Đổi tên model User thành Account ở mọi nơi.

## Cách hoạt động

Workflow là một file JavaScript dùng:

- `agent(prompt, opts)`: chạy một subagent.
- `parallel()`: fan out và chờ.
- `pipeline()`: đẩy từng item qua các giai đoạn.

Tuỳ chọn: `schema` (JSON được validate), `model` (opus, sonnet, haiku), `isolation` (worktree hoặc remote), `agentType`. JS chuẩn (JSON, Math, Array) dùng được. Workflow bị gián đoạn sẽ chạy tiếp từ chỗ dừng.

## Vì sao cần

Lập kế hoạch và thực thi trong một context đơn thất bại với task dài, song song, có cấu trúc hoặc đối kháng. Ba kiểu thất bại:

- **Lười kiểu agent:** ví dụ chỉ xử lý 35/50 item.
- **Thiên vị bản thân:** tự chấm bài mình dễ dãi.
- **Trôi mục tiêu** sau khi compact.

Subagent riêng với context window riêng chống lại các vấn đề này. Workflow tĩnh (Agent SDK hay `claude -p`) phải chung chung để phủ mọi edge case; workflow động thì may đo cho đúng câu hỏi.

## Các pattern hữu ích

Bắt đầu bằng cách yêu cầu một workflow, hoặc dùng từ khoá **"ultracode"**.

| Pattern | Ý tưởng |
|---|---|
| Classify-and-act | Phân loại task rồi định tuyến |
| Fan-out-and-synthesize | Chạy song song, rồi tổng hợp tại một điểm chặn |
| Adversarial verification | Agent thứ hai kiểm tra mỗi output theo rubric |
| Generate-and-filter | Sinh ý tưởng, rồi khử trùng và lọc |
| Tournament | Các agent thi đấu, judge so cặp chọn người thắng |
| Loop until done | Lặp tới khi đạt điều kiện dừng, không cố định số vòng |

<figure>
<svg class="viz" viewBox="0 0 360 330" role="img" aria-label="Một task được chia cho ba subagent chạy song song, mỗi output có một verifier kiểm tra riêng, rồi tất cả được tổng hợp tại một điểm chặn">
  <rect class="box" x="110" y="10" width="140" height="50" rx="8"/>
  <text class="b m" x="180" y="40">Chia task</text>
  <path class="line" d="M180 60 V94" marker-end="url(#mui-ten)"/>
  <path class="line" d="M180 76 H62 V94" marker-end="url(#mui-ten)"/>
  <path class="line" d="M180 76 H298 V94" marker-end="url(#mui-ten)"/>
  <rect class="box" x="10" y="96" width="104" height="54" rx="8"/>
  <text class="b m" x="62" y="119">Subagent</text>
  <text class="m" x="62" y="138">phần 1</text>
  <rect class="box" x="128" y="96" width="104" height="54" rx="8"/>
  <text class="b m" x="180" y="119">Subagent</text>
  <text class="m" x="180" y="138">phần 2</text>
  <rect class="box" x="246" y="96" width="104" height="54" rx="8"/>
  <text class="b m" x="298" y="119">Subagent</text>
  <text class="m" x="298" y="138">phần 3</text>
  <path class="line" d="M62 150 V182" marker-end="url(#mui-ten)"/>
  <path class="line" d="M180 150 V182" marker-end="url(#mui-ten)"/>
  <path class="line" d="M298 150 V182" marker-end="url(#mui-ten)"/>
  <rect class="hl" x="10" y="184" width="104" height="54" rx="8"/>
  <text class="b m" x="62" y="207">Verifier</text>
  <text class="m" x="62" y="226">theo rubric</text>
  <rect class="hl" x="128" y="184" width="104" height="54" rx="8"/>
  <text class="b m" x="180" y="207">Verifier</text>
  <text class="m" x="180" y="226">theo rubric</text>
  <rect class="hl" x="246" y="184" width="104" height="54" rx="8"/>
  <text class="b m" x="298" y="207">Verifier</text>
  <text class="m" x="298" y="226">theo rubric</text>
  <path class="line" d="M62 238 V254 H180"/>
  <path class="line" d="M298 238 V254 H180"/>
  <path class="line" d="M180 238 V268" marker-end="url(#mui-ten)"/>
  <rect class="box" x="90" y="270" width="180" height="50" rx="8"/>
  <text class="b m" x="180" y="291">Tổng hợp</text>
  <text class="m" x="180" y="309">chờ đủ mọi phần</text>
</svg>
<figcaption>Hình 1. Ghép hai pattern: fan-out-and-synthesize để chạy song song, adversarial verification để không agent nào tự chấm bài mình. Tự vẽ theo mô tả trong bài gốc của Thariq Shihipar và Sid Bidasaria.</figcaption>
</figure>

## Use case

- **Migration và refactor:** Bun được viết lại từ Zig sang Rust bằng workflow. Mỗi bản sửa một subagent trong worktree, rồi review đối kháng và merge.
- **Nghiên cứu sâu:** skill `/deep-research` fan out tìm kiếm, xác minh tuyên bố và ra báo cáo có trích dẫn.
- **Xác minh sâu:** mỗi tuyên bố một checker.
- **Sắp xếp:** với 1.000+ item, chạy tournament so cặp, mỗi lần so một agent mới.
- **Tuân thủ quy tắc:** mỗi quy tắc một verifier, rồi một "người hoài nghi" lọc false positive.
- **Điều tra nguyên nhân gốc:** agent riêng cho log, file, dữ liệu; mỗi giả thuyết đối mặt với verifier và người phản bác.
- **Triage quy mô lớn:** cách ly input không tin cậy trong agent chỉ đọc; một agent có quyền chỉ hành động dựa trên bản tóm tắt. Kết hợp với `/loop`.
- **Eval:** agent trong worktree tạo output, agent so sánh chấm theo rubric.
- **Định tuyến model:** classifier chọn Sonnet hay Opus theo độ phức tạp.

## Khi nào không nên dùng

Phần lớn coding thường ngày không cần một hội đồng 5 reviewer. Song song hoá và chuyên môn hoá phải đáng với chi phí điều phối.

- **Task của bạn trông thế nào?**
  - Nhỏ, thường ngày: **không cần workflow**
  - Nhiều item độc lập: **fan-out-and-synthesize**
  - Nhiều loại task lẫn nhau: **classify-and-act**
  - Output quan trọng, không thể để agent tự chấm: **adversarial verification**
  - Cần ý tưởng hoặc phương án
    - Lấy một danh sách đã lọc: **generate-and-filter**
    - Chọn ra cái hay nhất: **tournament**
  - Không biết trước cần mấy vòng: **loop until done**
{: .tree}

Hình 2. Chọn pattern theo hình dạng của task. Nhận định của người viết, dựa trên bảng pattern và các use case ở trên.
{: .caption}

## Mẹo

- Prompt chi tiết cho kết quả tốt nhất; với check nhỏ thì yêu cầu "quick workflow".
- Kết hợp `/loop` (chạy định kỳ) và `/goal` (yêu cầu hoàn thành cứng).
- Nêu ngân sách token, ví dụ "use 10k tokens".
- Lưu workflow bằng phím `s` trong menu, vào `~/.claude/workflows`, hoặc đóng gói trong một skill (`~/.claude/skills/deep-verify/` với `SKILL.md` tham chiếu `verify-claims.workflow.js`).

## Checklist thực hành

- [ ] Thử một workflow cho task có nhiều item độc lập (audit 50 file, migration).
- [ ] Dùng adversarial verification cho output quan trọng.
- [ ] Nêu ngân sách token trong prompt.
- [ ] Lưu workflow dùng tốt vào `~/.claude/workflows`.
- [ ] Không dùng workflow cho việc nhỏ thường ngày.
