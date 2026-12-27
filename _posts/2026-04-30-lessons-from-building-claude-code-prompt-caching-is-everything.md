---
title: "Bài học từ việc xây Claude Code: Prompt caching là tất cả"
original_title: "Lessons from building Claude Code: Prompt caching is everything"
author: "Thariq Shihipar"
category: agents
date: 2026-04-30 09:00:00 +0700
original_read_time: "6 phút"
source_url: "https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/"
summary: "Prompt caching khiến agent chạy dài như Claude Code khả thi. Harness của Claude Code được thiết kế xoay quanh nó, và cache hit rate được theo dõi như uptime."
---

Prompt caching làm cho agent chạy dài như Claude Code **khả thi**, bằng cách dùng lại phần tính toán từ các lượt trước, giảm độ trễ và chi phí. Harness của Claude Code được xây quanh nó. Team đặt cảnh báo trên **cache hit rate** và khai báo sự cố (SEV) nếu tỉ lệ này giảm quá thấp.

## 1. Bố trí prompt để cache

Cache là **khớp tiền tố (prefix match)**: API cache mọi thứ từ đầu request tới mỗi breakpoint `cache_control`, nên **thứ tự quan trọng**. Đặt nội dung tĩnh trước, động sau:

1. System prompt tĩnh và tools (cache toàn cục)
2. `CLAUDE.md` (cache trong project)
3. Context phiên (cache trong phiên)
4. Các message hội thoại

Các lần hỏng trước đây: một timestamp chi tiết trong system prompt tĩnh; xáo trộn thứ tự tool không tất định; thay đổi tham số tool (như danh sách agent mà tool Agent gọi được).

- **System prompt, tools** Đổi ở đây thì cả bốn tầng mất cache.
- **`CLAUDE.md`** Đổi ở đây thì mất cache từ tầng này trở xuống.
- **Context phiên** Đổi ở đây thì mất cache từ tầng này trở xuống.
- {:.hl} **Message hội thoại** Thêm message mới vào cuối thì mọi phần phía trước vẫn cache hit.
{: .layers}

Hình 1. Đổi ở tầng nào thì mất cache từ tầng đó trở xuống, nên thông tin mới nên đi vào tầng cuối. Tự vẽ theo quy tắc khớp tiền tố trong bài gốc của Thariq Shihipar.
{: .caption}

## 2. Dùng message để cập nhật

Sửa prompt để phản ánh thông tin mới (giờ, file đã đổi) gây cache miss. Thay vào đó, truyền cập nhật trong message của lượt tiếp theo. Claude Code thêm thẻ `<system-reminder>` vào user message hoặc tool result kế tiếp.

## 3. Đừng đổi model giữa phiên

Cache gắn với từng model. Ở 100K token trong một hội thoại Opus, chuyển sang Haiku cho một câu hỏi dễ lại **đắt hơn** để Opus trả lời, vì phải dựng lại cache cho Haiku. Muốn đổi model, dùng **subagent**: Opus viết một message "bàn giao" cho model kia. Explore agent (dùng Haiku) của Claude Code hoạt động như vậy.

## 4. Không bao giờ thêm/bớt tool giữa phiên

Tool nằm trong prefix được cache, nên thêm hay bớt một tool làm mất cache cả hội thoại.

**Plan Mode được thiết kế quanh cache:** thay vì đổi sang bộ tool chỉ đọc, mọi tool vẫn có mặt trong mọi request. `EnterPlanMode` và `ExitPlanMode` *chính là* tool. Một system message báo agent đang ở Plan Mode: khám phá, không sửa, gọi `ExitPlanMode` khi xong kế hoạch. Model cũng tự vào plan mode khi gặp bài khó mà không phá cache.

**Tool search để hoãn thay vì xoá:** nhiều tool MCP sẽ tốn kém nếu gửi đầy đủ, nhưng xoá thì phá cache. Claude Code gửi stub nhẹ với `defer_loading: true` (chỉ tên tool); schema đầy đủ chỉ load khi model chọn tool qua tool search. Các stub giữ nguyên và cùng thứ tự.

## 5. Compact mà không phá cache

Compact tóm tắt hội thoại khi context đầy rồi tiếp tục với bản tóm tắt. Cách ngây thơ (một call riêng với system prompt riêng, không tool) lệch khỏi prefix từ token đầu tiên, nên cả hội thoại bị tính giá input chưa cache.

Giải pháp, **fork an toàn với cache**: call compact dùng lại *chính xác* system prompt, context user/system và định nghĩa tool của phiên mẹ, đặt message của phiên mẹ lên trước và nối prompt compact như một user message mới. Request khớp prefix nên cache hit; call fork tốn **1/10** và tạo bản tóm tắt ~20K token. Chừa một "vùng đệm compact" trong context cho message compact và token output của bản tóm tắt.

| Phần của request | Cách ngây thơ | Fork an toàn với cache |
|---|---|---|
| System prompt | Riêng, khác phiên mẹ | Y hệt phiên mẹ |
| Định nghĩa tool | Không có | Y hệt phiên mẹ |
| Prompt compact | Nằm trong một call riêng | Nối vào cuối như một user message mới |
| Cache | Lệch từ token đầu tiên, trả giá input chưa cache | Khớp prefix, tốn 1/10 |

Bảng 1. Hai cách gọi compact. Nguồn: bài gốc của Thariq Shihipar trên claude.dev, 30/04/2026.
{: .caption}

## Bài học

1. Cache là khớp tiền tố: thay đổi ở đâu thì mọi thứ phía sau mất hiệu lực. Sắp xếp cả hệ thống quanh điều này.
2. Dùng message thay vì sửa system prompt cho những thứ như plan mode hay ngày giờ.
3. Không đổi tool hoặc model giữa hội thoại; hoãn load thay vì xoá tool.
4. Theo dõi cache hit rate như uptime; vài điểm phần trăm miss có thể thay đổi đáng kể chi phí và độ trễ.
5. Các thao tác fork (compact, tóm tắt, skill) nên dùng chung prefix của phiên mẹ.

## Checklist thực hành

- [ ] Kiểm tra system prompt không có timestamp hay nội dung động.
- [ ] Giữ thứ tự tool cố định và tất định.
- [ ] Truyền thông tin mới qua message, không sửa system prompt.
- [ ] Đổi model bằng subagent + message bàn giao.
- [ ] Theo dõi cache hit rate trong `/usage` hoặc dashboard.
