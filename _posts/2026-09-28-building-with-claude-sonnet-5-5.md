---
title: "Xây dựng với Claude Sonnet 5.5"
original_title: "Building with Claude Sonnet 5.5"
author: "Addy Osmani"
category: playbooks
date: 2026-09-28 09:00:00 +0700
original_read_time: "9 phút"
source_url: "https://claude.dev/blog/building-with-claude-sonnet-5-5/"
summary: "Sonnet 5.5 thông minh hơn, nhanh hơn 30% so với Sonnet 5, giá per-token không đổi. Bài hướng dẫn khi nào chọn nó, cách migrate và tinh chỉnh."
---

Sonnet 5.5 là model thứ hai trong họ Claude 5.5 (sau Opus 5.5): thông minh hơn, hiệu quả hơn và **nhanh hơn 30%** so với Sonnet 5. Giá per-token không đổi; vì thường cần ít token hơn nên tốn tới **ít hơn 30%** cho phần lớn công việc.

```python
response = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=4096,
    messages=[...],
    output_config={"effort": "medium"},
)
for block in response.content:
    if block.type == "text":
        print(block.text)
```

Lưu ý: `content[0].text` sẽ lỗi vì response có thể bắt đầu bằng block `thinking`. Hãy duyệt qua các block và đọc theo `type`.

## Chọn Sonnet 5.5 hay Opus 5.5

- **Sonnet 5.5:** việc hằng ngày có phạm vi rõ: sửa bug, lặp tính năng nhanh, tài liệu, slide, spreadsheet, agent task lặp lại (điều tra, review, soạn thảo). Hợp nhất khi task có spec rõ và cách kiểm tra kết quả.
- **Opus 5.5:** việc cần phán đoán phức tạp, coding agent dài hơi, bài toán khó nhất.

## Giá (USD / 1M token)

| | Sonnet 5.5 | Opus 5.5 |
|---|---|---|
| Input | $2 | $4 |
| Output | $10 | $20 |
| Cache write 5 phút | $2,50 | $5 |
| Cache write 1 giờ | $4 | $8 |
| Cache read | $0,20 | $0,20 |

- Batch và cache giá như Sonnet 5, nên chỉ đổi model ID thì hoá đơn per-token không đổi.
- Inference chỉ ở Mỹ (`inference_geo: "us"`) giá 1,1×.
- Effort mặc định: `high` trên Claude Platform, `medium` trong Claude Code.
- Ảnh dùng tier độ phân giải cao (tới 2576 px cạnh dài): ảnh 2000×1500 tốn ~2,5× token so với Sonnet 4.6. Hãy thu nhỏ nếu không cần chi tiết.

## Thông số

Model ID `claude-sonnet-5-5`; context 1M; output tối đa 128K (300K trên Batches với beta header); knowledge cutoff 6/2026; thinking bật mặc định (adaptive); effort: low, medium, high, xhigh, max; prompt tối thiểu để cache: 512 token.

## Migrate từ Sonnet 5

1. **Tắt thinking ban đầu:** `thinking: {"type": "disabled"}` giờ trả lỗi 400. Dùng `between_tools`:

   ```python
   thinking={"type": "between_tools"},
   output_config={"effort": "high"},
   ```

   Chỉ chạy ở effort low/medium/high, và không đổi effort giữa hội thoại.
2. **Ép chọn tool:** `tool_choice` `any` hoặc `tool` trả 400. Dùng `{"type": "auto"}`, đặt `"strict": True` trên tool và `additionalProperties: False` cho mọi object.
3. **Hội thoại:** Sonnet 5.5 đọc được thinking block của Sonnet 5; không model nào khác đọc được block của Sonnet 5.5.
4. **Computer use:** dùng `{"type": "computer_toolset_20260801"}`, bỏ beta header cũ.
5. **Advisor:** chấp nhận Opus 5.5, Opus 5, Sonnet 5.5.
6. **Text hiển thị UI:** ghi chú giữa các tool call giờ là block `thinking`, rỗng mặc định; đặt `thinking.display` là `"updates"` (beta) hoặc `"summarized"`.

Trong Claude Code có thể tự động: `/claude-api migrate this project to claude-sonnet-5-5`.

## Tinh chỉnh

- **Chạy lại effort sweep:** bắt đầu ở `high`; `medium` cho agent/multi-step; `low`/`medium` cho chat; `xhigh`/`max` chỉ khi eval cho thấy có lợi. Thinking tính vào `max_tokens` (với agent coding gợi ý 128.000 kèm streaming).
- **Bỏ workaround cho Sonnet 5** như lái refusal, retry shim, "do not be lazy", rồi chạy lại eval.
- **Yêu cầu check thật ở effort thấp:** thêm đoạn system prompt yêu cầu chạy test/type-check/build thật trước khi báo xong; check cú pháp không tính.
- **Xem tiến độ bằng `thinking.display`:** `thinking={"type": "adaptive", "display": "summarized"}`. Đừng yêu cầu model viết ra suy luận (dễ bị từ chối kiểu `reasoning_extraction`).
- **Cache nhiều hơn:** cache read bằng 1/10 giá input. Đổi effort ở top-level làm mất cache; effort theo từng message (beta) thì không.

## Refusal và fallback

Từ chối trả HTTP 200 với `stop_reason: "refusal"`; `stop_details` nêu một trong: `cyber`, `bio`, `frontier_llm`, `reasoning_extraction`, `general_harms`. Fallback phía server (`fallbacks: "default"`, beta) chỉ thử lại `cyber` và `frontier_llm`.

## Trong Claude Code

Từ v2.1.284, alias `sonnet` trỏ tới Sonnet 5.5 ở effort `medium`; không tắt được thinking, không có fast mode. Model mặc định vẫn là Opus 5.5; đổi bằng `/model sonnet`.

## Checklist thực hành

- [ ] Sửa code đọc `content[0].text` thành duyệt block theo `type`.
- [ ] Thay `thinking: disabled` bằng `between_tools`.
- [ ] Đổi `tool_choice: any/tool` thành `auto` + `strict: true`.
- [ ] Xoá các workaround cũ ("do not be lazy"…), chạy lại eval.
- [ ] Thử `/model sonnet` cho việc phạm vi rõ trong Claude Code.
