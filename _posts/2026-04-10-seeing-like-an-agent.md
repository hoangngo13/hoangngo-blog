---
title: "Nhìn như một agent: cách chúng tôi thiết kế tool trong Claude Code"
original_title: "Seeing like an agent: how we design tools in Claude Code"
author: "Thariq Shihipar"
category: agents
date: 2026-04-10 09:00:00 +0700
original_read_time: "7 phút"
source_url: "https://claude.dev/blog/seeing-like-an-agent/"
summary: "Thiết kế tool là phần khó nhất của một harness. Bài học từ AskUserQuestion, Tasks, công cụ tìm kiếm và Claude Code Guide agent."
---

Xây harness cho agent khó, phần lớn vì **thiết kế tool**. Claude hành động hoàn toàn qua tool calling; tool có thể xây từ primitive như bash, skills, code execution. Câu hỏi trung tâm: đưa cho agent **một tool đa năng** hay **nhiều tool chuyên dụng**?

Cách nghĩ gợi ý: hãy tưởng tượng giải một bài toán khó bằng giấy, máy tính bỏ túi, hay máy tính. Tool phải khớp với khả năng của agent, và bạn hiểu khả năng đó bằng cách **đọc output và thử nghiệm**.

## 1. AskUserQuestion: giúp Claude hỏi người dùng dễ hơn

- **Lần 1, sửa tool ExitPlan:** thêm mảng câu hỏi vào tool plan. Dễ làm nhưng khiến Claude bối rối (câu trả lời mâu thuẫn với kế hoạch thì xử lý sao?). Bỏ.
- **Lần 2, đổi định dạng output:** prompt cho một định dạng markdown câu hỏi để parse thành UI. Claude tuân thủ không ổn định: thêm câu, bỏ lựa chọn, hoặc bỏ luôn định dạng.
- **Lần 3, tool AskUserQuestion (được chọn):** gọi được bất cứ lúc nào, đặc biệt trong plan mode. Hiện một modal và chặn vòng lặp agent tới khi người dùng trả lời. Output có cấu trúc, nhiều lựa chọn, kết hợp được trong Agent SDK và skills, và Claude có vẻ "thích" gọi nó.

Tác giả không cho rằng đây là hình thức cuối cùng: tool phải tiến hoá khi Claude giỏi lên.

## 2. Cập nhật theo năng lực: từ todos sang tasks

Ban đầu Claude cần todo list (TodoWrite) để không lạc hướng, và team chèn system reminder mỗi 5 lượt. Khi model giỏi hơn, todo list thành giới hạn: lời nhắc khiến Claude bám danh sách thay vì sửa nó. Opus 4.5 giỏi dùng subagent hơn, nhưng subagent không phối hợp được trên một todo list chung.

Thay thế: **Task tool**. Todos giữ model đúng hướng; tasks giúp các agent **giao tiếp**. Task hỗ trợ phụ thuộc, cập nhật chung giữa subagent, và model có thể sửa/xoá. Bài học: xem lại các giả định cũ; tool từng giúp có thể bó buộc model mạnh hơn.

## 3. Thiết kế giao diện tìm kiếm

Tool quan trọng nhất là tool giúp Claude **tự tìm context**. Bản nội bộ đầu dùng RAG: vector database index sẵn codebase, harness đưa snippet vào trước mỗi câu trả lời. Nhanh, nhưng cần index và setup, dễ vỡ giữa các môi trường, và *đưa* context cho Claude thay vì để Claude *tìm*. Tool **Grep** cho Claude tự tìm file và tự dựng context.

Agent Skills chính thức hoá **progressive disclosure**: file skill có thể tham chiếu file khác mà Claude đọc đệ quy. Trong một năm, Claude đi từ gần như không biết tự dựng context tới tìm kiếm lồng nhau qua nhiều lớp file.

## 4. Tiết lộ dần: Claude Code Guide agent

Claude Code có khoảng **20 tool**, và ngưỡng để thêm tool mới rất cao vì mỗi tool là thêm một lựa chọn model phải cân nhắc. Ban đầu Claude không trả lời được câu hỏi về chính Claude Code (thêm MCP server thế nào, slash command làm gì). Nhét vào system prompt sẽ gây "context rot" cho một chủ đề ít hỏi; link tới docs thì Claude kéo về cả khối lớn trong khi chỉ cần một câu.

Giải pháp: **Claude Code Guide**, một subagent Claude gọi khi có câu hỏi về Claude Code. Nó tìm docs trong context riêng và chỉ trả về câu trả lời, giữ context chính sạch. Thêm được năng lực mà không thêm tool.

## 5. "Nhìn như một agent là nghệ thuật, không phải khoa học"

Thiết kế tool phụ thuộc vào model, mục tiêu của agent và môi trường. Lời khuyên: thử nghiệm thường xuyên, đọc output, thử cái mới, và cố **nhìn như một agent**.

## Checklist thực hành

- [ ] Với harness của bạn: đọc transcript để xem agent dùng tool thế nào trước khi thêm tool mới.
- [ ] Thay định dạng output "tự parse" bằng một tool có cấu trúc.
- [ ] Để agent tự tìm context (grep, search) thay vì nhồi sẵn snippet.
- [ ] Đưa kiến thức hiếm dùng vào subagent hoặc skill thay vì system prompt.
- [ ] Định kỳ xem lại tool cũ khi đổi model.
