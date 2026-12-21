---
title: "Gỡ trói cho agent harness"
original_title: "Unhobbling agent harnesses"
author: "Lance Martin"
category: playbooks
date: 2026-12-08 09:00:00 +0700
original_read_time: "8 phút"
source_url: "https://claude.dev/blog/unhobbling-agent-harnesses/"
summary: "Những anti-pattern phổ biến khi xây harness cho agent: cấu trúc từng giúp model cũ giờ có thể trói tay model mới."
---

Harness phải cân bằng giữa việc **thêm cấu trúc** và **tránh đường cho Claude**. Khi model giỏi lên, những cấu trúc từng có ích có thể trở thành gông. Bài chia anti-pattern thành ba nhóm và kèm hai lệnh audit trong skill `claude-api`.

## 1. Vá một lỗ hổng mà Claude không còn có

**Nghi thức kiểm tra lại.** Model cũ hay tuyên bố xong mà không kiểm tra, nên harness thêm câu "double-check your work". Opus 5 tự kiểm tra mà không cần nhắc. Trong một benchmark helpdesk mô phỏng, nghi thức "tra lại đơn hàng sau mỗi lần hoàn tiền/escalate" làm chi phí tăng ~23% (1,59¢ → 1,95¢) mà **không tăng độ chính xác**.

**Bước review thừa.** Opus 4.5 cần evaluator sau mỗi giai đoạn; Opus 4.6 chuyển thành một lần kiểm tra hoàn thành ở cuối (`/goal` trong Claude Code, hoặc dynamic workflows trong Claude Managed Agents). Reviewer kiểm tra *mọi* tool call làm chi phí tăng ~89% (1,81¢ → 3,42¢), không tăng độ chính xác.

**Giàn giáo suy luận.** Thẻ `<brainstorm>` hay tool "think" riêng cần thiết trước khi có thinking tích hợp. Từ Claude 4, interleaved thinking khiến chúng gần như thừa. Với Opus 5.5, yêu cầu model viết ra suy luận còn có thể khiến request bị từ chối.

## 2. Chỉ cho Claude cách giải bài toán

**Quy trình cố định.** Claude Code đã xoá **hơn 80% system prompt** cho Opus 5 và Fable 5 mà không giảm điểm eval coding. Quy tắc cứng "tránh comment" được thay bằng "khớp mật độ comment, cách đặt tên và phong cách của code xung quanh". Trong dự án hình thức hoá định lý Fermat, nền tảng điều phối chuyên dụng nhường chỗ cho công cụ chung (git và SQL); một bản Fable 5.2 sớm tự chọn cách điều phối, xong nhanh hơn với 1/3 số token output.

**Tool quá hẹp.** Một tool nhắn tin chuyên dụng có thể thành trần giới hạn. Đội Fermat đưa cho agent một database SQL dùng chung, và Claude tự tạo bảng cho thông báo, phân công, ghi chú, subtask, việc đã xong.

**Sub-agent cài đặt sai.** Vai trò chuyên gia định sẵn và bắt buộc uỷ quyền có thể gây hại. Một agent dùng skill thường thắng một đội chuyên gia cố định. Bắt buộc uỷ quyền việc tra cứu làm chi phí tăng ~55% (1,63¢ → 2,52¢) vì chuyên gia chạy lại các tra cứu mà Claude vốn đã hay làm lại.

## 3. Che giấu hoặc bóp méo tín hiệu tài nguyên

**Ngân sách token quá nhỏ.** Với ngân sách 6.000 token kèm đồng hồ đếm ngược cho ca 12 ticket, Claude dừng sớm và viết ghi chú bàn giao không ai đọc: chỉ giải quyết 41% ticket cuối ca (37/90), so với 100% (90/90) khi ngân sách 40.000 token. Ngân sách phải phù hợp model (Opus 5.5 luôn bật thinking).

**Không có cảm giác thời gian.** Không thấy đồng hồ, Claude ước lượng sai thời gian còn lại. Opus 5.5 phản ứng tốt với tín hiệu thời gian đã trôi qua, giúp nó phân bổ công việc và chạy sub-agent song song.

**Từ "kích thích".** IMPORTANT, MUST, CRITICAL giờ là tín hiệu không hiệu chỉnh. "Be extra careful on every ticket" khiến Claude kiểm tra lịch sử hoàn tiền thừa, chi phí tăng ~11%. Hãy dùng tham số **`effort`**.

## Hướng dẫn thêm và bớt cấu trúc

| Mảng | Nên | Tránh |
|---|---|---|
| Kiểm tra | Check theo tiêu chí hoàn thành rõ ràng, gửi lỗi cụ thể về, giới hạn số lần thử | Kiểm tra trùng lặp, review giữa chừng |
| Effort | Dùng `effort`; thấy nông thì tăng effort trước khi thêm chỉ dẫn | Từ kích thích, suy luận theo kịch bản |
| Quy trình | Nêu mục tiêu, lý do, tiêu chí hoàn thành; chỉ định bước khi thứ tự thật sự quan trọng | Quy tắc lỗi thời |
| Tool | Tool chung, giao diện đơn giản (shell, SQL); giữ tool hẹp nếu nó tạo ranh giới | Nhiều tool chuyên dụng chồng chéo |
| Multi-agent | Nói khi nào uỷ quyền đáng làm; để Claude chia theo context | Bắt buộc uỷ quyền, vai trò mô phỏng sơ đồ tổ chức |
| Tài nguyên | Cho thấy thời gian và giới hạn token thật; nói nên xong nhanh hay dùng hết tài nguyên | Giới hạn quá nhỏ (nhưng vẫn giữ hard limit làm lưới an toàn) |

## Áp dụng

```shell
$ claude update
$ claude
> /doctor prompt-audit
```

Với harness tự xây trên Claude Platform, chạy trong thư mục làm việc của agent:

```shell
> /claude-api prompt-audit
> /claude-api harness-audit
```

Trên 8 anti-pattern được cài sẵn, audit giảm chi phí/ticket ~23% (2,23¢ → 1,72¢) và tăng độ chính xác từ 99,1% lên 99,9%. Tác giả nhấn mạnh các pattern là cài sẵn nên số liệu chỉ minh hoạ: hãy đo bằng eval trước và sau khi thay đổi. Với phiên chạy không người trông, hãy cho Claude một tool để **báo cáo vấn đề** (file thiếu, credentials lỗi, tool fail im lặng); `harness-audit` sẽ gợi ý thêm.

## Checklist thực hành

- [ ] Xoá "double-check your work", "think step by step", thẻ `<brainstorm>` khỏi prompt.
- [ ] Thay reviewer từng bước bằng một check hoàn thành ở cuối (`/goal`).
- [ ] Thay IMPORTANT/MUST bằng tham số `effort`.
- [ ] Cho agent thấy thời gian và token còn lại thật; đừng đặt ngân sách quá nhỏ.
- [ ] Ưu tiên tool chung (shell, SQL) thay vì nhiều tool hẹp.
- [ ] Chạy `/doctor prompt-audit` và `/claude-api harness-audit`, đo eval trước/sau.
