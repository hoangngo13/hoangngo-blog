---
title: "Một task tốn bao nhiêu trên Opus 5.5"
original_title: "What a task costs on Opus 5.5"
author: "Addy Osmani"
category: playbooks
date: 2026-09-25 09:00:00 +0700
original_read_time: "21 phút"
source_url: "https://claude.dev/blog/what-a-task-costs-on-opus-5-5/"
summary: "Chi phí một task phụ thuộc vào số lượt, cache, loại token output và model. Tiết kiệm sai chỗ có thể khiến bạn phải chạy lại, và lần chạy lại còn đắt hơn khoản tiết kiệm."
---

Chi phí của một task phụ thuộc vào **số lượt (turn)**, không chỉ giá mỗi token: mỗi lượt gửi lại toàn bộ hội thoại tới thời điểm đó. Những lựa chọn tiết kiệm (effort thấp hơn, model nhỏ hơn, ít context hơn) có thể khiến task không xong, và **một lần chạy lại có thể đắt hơn khoản tiết kiệm**.

## Một task tốn bao nhiêu?

Bốn yếu tố, với giá niêm yết Opus 5.5 ($4/M input, $20/M output, $0,20/M cache read):

- **Số lượt:** 40 lượt với context từ 20K lên 120K tốn ~$1,62 input cache (tỉ lệ hit 90%), so với ~$1,02 cho 25 lượt.
- **Cache read:** ở tỉ lệ hit 96%, 2,8M token input tốn ~$0,99.
- **Token output:** đắt gấp 5 lần input, và **thinking được tính là output**.
- **Model:** quyết định giá của mọi token.

## Opus 5.5 thay đổi gì

Rẻ hơn Opus 5: input/output giảm 20% ($5 → $4, $25 → $20 mỗi M), cache read giảm 60% ($0,50 → $0,20). Ước tính giảm ~40% chi phí mỗi task cho workload điển hình, chủ yếu do dùng ít token hơn ở effort medium mặc định. Ví dụ cùng lượng token: $3,50 trên Opus 5 so với $2,40 trên Opus 5.5. Với 22 ngày làm việc × 10 task/ngày: $770/tháng so với $528.

## Mẹo tối đa giá trị phiên làm việc

### Tăng effort trước khi đổi model

- `low` (việc máy móc), `medium` (mặc định, việc phạm vi rõ), `high` (khi bị chững), `xhigh` (bài khó), `max` (một phiên).
- Lệnh: `/effort medium`, `/effort high`, `/effort status`.
- Opus 5.5 nghĩ nhiều hơn mỗi lượt so với Opus 5 ở cùng mức: đừng mang nguyên setting cũ sang.
- Thêm một bước kiểm chứng (như một test) thường bắt được lỗi rẻ hơn là tăng effort.

### Chọn đúng model

- Opus 5.5 là model chính cho việc có giám sát.
- Fable 5.1 ($10/$50 mỗi M) cho phiên dài không giám sát hoặc bài khó. Đổi nếu `xhigh` thất bại **hai lần** trên cùng vấn đề.
- Sonnet hoặc Haiku cho tra cứu và subagent: `model: haiku` / `model: sonnet` hoặc biến `CLAUDE_CODE_SUBAGENT_MODEL`.
- Agent teams dùng khoảng **7×** token so với một phiên thường.

### Kiểm tra prompt khi migrate

Chạy `/claude-api prompt-audit` để bỏ các chỉ dẫn "nghi thức". Trên benchmark 44 ticket, chuyển Opus 4.8 → Opus 5.5 effort low giảm ~18% chi phí; audit giảm thêm ~9% (tổng ~25%).

### Cache và compact

- Cache write tốn 1,25× input (5 phút) hoặc 2× (1 giờ); cache read chỉ 5% giá input mới.
- Thời gian sống: 1 giờ với gói subscription; 5 phút với API key/cloud.
- Cache miss xảy ra khi: dừng lâu, đổi model, đổi kết nối MCP, lần đầu bật fast mode, compact.
- `/clear` miễn phí khi sang việc không liên quan. `/compact` tốn ~$0,25 ở 150K token; thêm ghi chú: `/compact keep the failing test names and the schema change`.
- `/rewind` quay về prefix đã cache; `/autocompact` đặt ngưỡng; `/mcp` liệt kê server.
- Giữ `CLAUDE.md` **dưới 200 dòng** vì nó load mỗi phiên.
- Fast mode nhanh 2,5× với giá $8/$40 mỗi M. Batch API rẻ một nửa.

## Tự đo

- Chạy `/usage` (hoặc `/cost`) cuối mỗi task: xem tỉ lệ cache, output so với input.
- `claude update` (cần v2.1.280+), chạy cùng một task trên Opus 5 và 5.5 bằng `/model`. Làm 3–4 task trước khi kết luận.
- Trung bình doanh nghiệp: ~$13 mỗi developer mỗi ngày làm việc; 90% người dùng dưới $30.

## Checklist thực hành

- [ ] Dùng `medium` cho việc hằng ngày, kèm cách để model tự kiểm tra.
- [ ] Chững thì lên `high`; `xhigh` fail 2 lần thì đổi model lớn hơn.
- [ ] Đẩy tra cứu sang subagent Haiku/Sonnet.
- [ ] Giữ phiên liên tục để cache còn ấm; `/clear` khi đổi việc.
- [ ] `CLAUDE.md` < 200 dòng; xem `/usage` sau mỗi task.
