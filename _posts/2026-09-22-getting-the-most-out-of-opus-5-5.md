---
title: "Khai thác tối đa Opus 5.5 trong Claude và Claude Code"
original_title: "Getting the most out of Opus 5.5 in Claude and Claude Code"
author: "Addy Osmani"
category: playbooks
date: 2026-09-22 09:00:00 +0700
original_read_time: "9 phút"
source_url: "https://claude.dev/blog/getting-the-most-out-of-opus-5-5/"
summary: "Opus 5.5 tự làm lâu hơn, nói rõ những gì đã làm và luôn suy nghĩ trước khi trả lời. Cách giao việc, điều khiển phiên dài và kiểm tra kết quả."
---

Opus 5.5 làm việc lâu hơn một mình, nói rõ đã làm gì, và **luôn suy nghĩ trước mỗi câu trả lời**.

**Thử trước:** giao cả task và nói "xong" trông như thế nào; xoá các dòng "think carefully"; khi một phiên dài kết thúc, đọc trước phần nó cần gì từ bạn.

## 1. Cách giao việc

**Nói "xong" là gì, rồi để nó chạy.** Giao cả task trong một tin nhắn với vạch đích rõ ràng:

```prompt
Migrate the payment endpoints from the old client to the new one.
Done means: every endpoint uses the new client, the old client is deleted, and the test suite passes.
Stop and ask me only if a test fails for a reason you can't explain.
```

- **Đừng bảo nó "think hard".** Xoá "think carefully", "think step by step" khỏi prompt và chỉ dẫn đã lưu. Câu hỏi đơn giản thì nói "Answer directly."
- **Bổ sung khi đang chạy:** gõ thêm trong lúc nó làm, ví dụ "Also keep the old endpoint names as aliases."
- **Việc thiết kế: nêu tên những style bạn không muốn.** "Tránh vẻ chung chung" chỉ đổi mặc định này lấy mặc định khác. Liệt kê cụ thể: nền màu kem, chữ nghiêng làm điểm nhấn, nhãn "01 / 02 / 03", nhãn monospace, nút hình viên thuốc.

## 2. Điều khiển phiên dài trong Claude Code

**Nói rõ những điểm dừng bạn muốn**, trong `CLAUDE.md`:

```markdown
When a step doesn't need my input, keep going. Put status notes in the same message as your next action.
Stop and ask only when you can't continue without me, or before anything destructive: deleting data, force-pushing, or changing anything outside this repository.
```

Nếu phiên kết thúc bằng "Want me to continue?", trả lời "continue". Giữ permission prompt cho lệnh phá huỷ.

**Chia việc lớn cho subagent** (audit, migration, review), mỗi đơn vị một subagent và kiểm tra từng kết quả:

```prompt
Audit every service in services/ for the retry bug in the linked issue.
Give each service to its own subagent. When a subagent reports back, check its evidence before you accept it.
Finish with one table: service, affected yes or no, and the evidence.
```

**Giữ danh sách việc trong file.** Phiên dài làm đầy context và lượt cũ bị tóm tắt; file thì còn nguyên: *"Keep a checklist in TASKS.md. Tick each item when it's done, and add anything new you find."*

## 3. Kiểm tra kết quả

- **Đọc phần nó cần từ bạn trước.** Có thể đặt định dạng trong `CLAUDE.md`: *"End every run with three headings: Blocked on me, Changed, Found."*
- **Nhờ nó review code:** *"Review the diff on this branch against main. List only problems you'd block the merge for. For each one, give the file and line, why it's wrong, and how to show it fails."*
- **Nhờ nó đánh dấu điều chưa xác nhận được:** *"Mark anything you couldn't confirm, and say where you looked."*

## 4. Trong các app Claude

- **Gửi chính biểu đồ hoặc ảnh chụp** thay vì gõ lại số: nó đọc ảnh chính xác hơn, hiểu cả ý nghĩa vị trí (mũi tên nối hộp nào).
- **Nhờ nó kiểm tra tài liệu dài:** trong thử nghiệm nó bắt được thứ trong tuần sai và biểu đồ không khớp số trong slide.
- **Yêu cầu file hoàn chỉnh**, không phải dàn ý.
- **Trong project, nói khi nào câu trả lời đã chốt** để tránh nó xem lại liên tục (trừ phân tích dài, khi bước sau có thể lộ lỗi bước trước).

## 5. Khi tin nhắn bị gắn cờ

Opus 5.5 là Opus đầu tiên ra mắt với bảo vệ bio và cyber ngang Fable. Tin nhắn bị gắn cờ thường chuyển sang model cũ hơn (phân tích lỗ hổng trong mã nguồn vẫn được phép). Trong app: thông báo bắt đầu bằng "Switched to"; có thể tắt tự chuyển ở Settings → Capabilities. Trong Claude Code: `/model` để đổi lại, Esc hai lần để sửa tin nhắn cuối, `/config` để đổi cài đặt, `/feedback` nếu gắn cờ sai. Đừng yêu cầu nó tái tạo suy luận nội bộ trong câu trả lời; hãy yêu cầu một lời giải thích.

## 6. Tốc độ

Dùng fast mode (`/fast`) cho việc qua lại nhanh: cùng model, text nhanh hơn, giá mỗi token cao hơn.

## Checklist thực hành

- [ ] Mỗi task giao kèm định nghĩa "Done means: …".
- [ ] Xoá "think carefully / step by step" khỏi prompt và `CLAUDE.md`.
- [ ] Thêm quy tắc điểm dừng vào `CLAUDE.md`.
- [ ] Yêu cầu kết thúc bằng: Blocked on me / Changed / Found.
- [ ] Phiên dài: giữ checklist trong `TASKS.md`.
- [ ] Yêu cầu đánh dấu những gì chưa xác nhận được.
