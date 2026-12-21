---
title: "Dùng Claude Code: Sức mạnh bất ngờ của HTML"
original_title: "Using Claude Code: The unreasonable effectiveness of HTML"
author: "Thariq Shihipar"
category: playbooks
date: 2026-05-20 09:00:00 +0700
original_read_time: "9 phút"
source_url: "https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/"
summary: "Markdown trở nên chật chội khi agent làm việc lớn hơn. Tác giả chuyển sang để Claude xuất HTML cho spec, review, prototype, báo cáo và các trình sửa dùng một lần."
---

Markdown là định dạng chủ đạo để agent giao tiếp với người, nhưng nó trở nên **chật chội** khi agent đảm nhận việc lớn hơn. Tác giả thấy file markdown dài hơn ~100 dòng khó đọc, muốn hình ảnh phong phú hơn, và muốn output dễ chia sẻ hơn. Vì chủ yếu để Claude sửa file chứ không tự sửa, lợi thế chính của markdown (dễ sửa tay) ít quan trọng với anh. Giờ anh chuộng **HTML**. (Đây là quan điểm cá nhân của tác giả.)

## Vì sao dùng HTML?

- **Mật độ thông tin:** HTML chứa được bảng, thiết kế CSS, minh hoạ SVG, code, phần tử tương tác, bố cục không gian, ảnh. Không có HTML, Claude phải dùng sơ đồ ASCII và ước lượng màu bằng ký tự Unicode.
- **Rõ ràng, dễ đọc:** một spec markdown 240 dòng khó nuốt; cùng nội dung bằng HTML có thể dùng tab, callout, biểu đồ, bố cục responsive.
- **Dễ chia sẻ:** upload HTML là có link.
- **Tương tác hai chiều:** thêm slider, núm vặn, và nút "copy as prompt" để đưa thay đổi ngược lại Claude Code.
- **Lấy dữ liệu:** Claude Code đọc được file local, nguồn MCP (Slack, Linear), Claude in Chrome và lịch sử git.

## Bắt đầu

Chỉ cần yêu cầu "an HTML file" hoặc "an HTML artifact". Quan trọng là biết artifact phải làm gì và sẽ được dùng thế nào. Skill dùng lại có thể làm sau.

## Use case

**Spec, lập kế hoạch, khám phá.** Làm việc qua một chuỗi file HTML liên kết: brainstorm phương án → mở rộng một phương án → mockup → kế hoạch implement. Rồi mở phiên mới và đưa các file đó vào.

```prompt
Generate 6 distinctly different approaches... lay them out as a single HTML file in a grid... Label each with the tradeoff it's making.
```

**Code review và hiểu code.** Render diff với ghi chú bên lề gắn mức độ (blocking, nit, nice).

**Thiết kế và prototype.** Phác thiết kế bằng HTML trước khi làm bằng React/Swift. Prototype animation với slider tinh chỉnh, kèm nút copy tham số.

**Báo cáo, nghiên cứu, học.** Tổng hợp nhiều nguồn thành bản giải thích, báo cáo tình hình, báo cáo sự cố. Ví dụ yêu cầu sơ đồ token-bucket, 3–4 đoạn code chú thích và mục "gotchas".

**Trình sửa tuỳ biến dùng một lần.** Một editor single-file cho một tập dữ liệu. Luôn có nút export ("copy as JSON", "copy as prompt", "copy diff"). Ví dụ: sắp xếp 30 ticket Linear vào cột Now/Next/Later/Cut; form sửa feature flag; editor prompt song song với bộ đếm token.

## Hỏi đáp

- **"Không tốn hơn sao?"** HTML tốn nhiều token hơn, nhưng sự rõ ràng và khả năng bạn *thực sự đọc* output cho kết quả tốt hơn.
- **"Khi nào còn dùng markdown?"** Tác giả gần như đã bỏ, tự nhận là "HTML maximalist".
- **"Đây là cách thay thế việc lập kế hoạch?"** Anh dùng nhiều file HTML cho các giai đoạn (kế hoạch, khám phá UI, danh mục component) và giữ chúng làm tham chiếu và để kiểm chứng.

## Giữ mình trong vòng lặp

Lý do chính: khi Claude làm nhiều việc hơn, tác giả thấy mình đọc kế hoạch kém kỹ đi. HTML giúp anh **thấy mình tham gia** nhiều hơn trước.

## Checklist thực hành

- [ ] Lần tới cần plan/spec dài, yêu cầu "an HTML file" thay vì markdown.
- [ ] Brainstorm: yêu cầu 6 phương án trong một grid HTML, mỗi cái ghi rõ đánh đổi.
- [ ] Mọi editor HTML tự làm phải có nút "copy as prompt" hoặc "copy as JSON".
- [ ] Dùng HTML để giải thích module trước khi sửa nó.
