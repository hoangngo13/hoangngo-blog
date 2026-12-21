---
title: "Khai thác tối đa Opus 5.6"
original_title: "Getting the most out of Opus 5.6"
author: "Addy Osmani"
category: playbooks
date: 2026-12-21 09:00:00 +0700
original_read_time: "16 phút"
source_url: "https://claude.dev/blog/getting-the-most-out-of-opus-5-6/"
summary: "Opus 5.6 đọc bản vẽ và ảnh chụp tốt hơn, dùng chuột chính xác hơn và tự kiểm tra nhiều hơn. Cách giao việc lớn, làm việc từ hình ảnh và giữ các phiên dài trong tầm kiểm soát."
---

So với Opus 5.5, Opus 5.6 đọc bản vẽ và ảnh chụp màn hình đáng tin hơn, làm đồ hoạ (3D, animation, game) tốt hơn nhiều và điều khiển chuột chính xác hơn. Đổi lại, nó **tự kiểm tra nhiều hơn, nên task thường chạy lâu hơn**.

**Thử trước:**

1. Giao một việc Opus 5.5 từng không làm được: đưa cả bài toán, kèm cách kiểm tra kết quả.
2. Gửi thẳng bản phác thảo, ảnh hoặc ảnh chụp màn hình.
3. Dự trù thêm một tin nhắn góp ý sau bản đầu.
4. Nói rõ bạn muốn nó test đến mức nào.
5. Nếu dùng gói Pro, bắt đầu bằng task đơn giản, để dành việc kéo dài nhiều giờ cho sau.

## 1. Giao cả bài toán

Hãy đưa **một điểm số, một test đang fail hoặc một con số cần vượt**, còn cách làm thì để mở. Các thử nghiệm trong bài:

| Thử nghiệm | Opus 5.6 | So sánh |
|---|---|---|
| Viết engine cờ vua trong 1 giờ, không internet, effort medium | Thắng 98, hoà 2, thua 0 trước Opus 5.5 | Trước Fable 5.2: thắng 93, hoà 6, thua 1 |
| Phần mềm điều phối cảng container mô phỏng | Dỡ đủ 360 container sau khoảng 4 giờ mô phỏng | Opus 5.5 dỡ được 89 |
| Phân loại ảnh 29 lớp, mỗi lớp 1 ảnh mẫu, tối đa 2 giờ, effort high | Chính xác trung bình 50% | Opus 5.5: 28% |
| Máy tính chạy trong tab trình duyệt, giới hạn 10 phút | Thành công 3/5 lần | Opus 5.5 cả 5 lần đều nói 10 phút không đủ |

Ở bài cờ vua, Opus 5.6 dựng engine cơ bản trong vài phút, cho nó tự đấu rồi huấn luyện một mạng neural nhỏ để đánh giá thế cờ. Lần chạy nào nó cũng tự làm vậy mà không cần ai gợi ý. Ở bài cảng, khác biệt nằm ở chỗ xe tải của Opus 5.6 kiểm tra xe khác sắp ở đâu để đi vòng, còn xe của Opus 5.5 bị kẹt khiến cần cẩu phải chờ.

### Áp dụng cho việc phần mềm hằng ngày

Với thư viện mã nguồn mở Python-Markdown, prompt chỉ cần nêu cái gì chậm, đo thế nào và điều gì phải giữ nguyên:

```prompt
Converting long documents with this library is slow. Find out why. Measure it first, then fix the biggest cause. Keep a change only if it's clearly faster and every test still passes, and show me the times before and after.
```

Nguyên nhân lớn nhất: sau khi chuyển đổi mỗi link, thư viện đọc lại cả đoạn văn. Opus 5.6 tìm ra ở 5/5 lần chạy, Opus 5.5 ở 2/5 lần (ba lần còn lại sửa một chỗ chậm nhỏ hơn ở tính năng footnote). Với đoạn văn 1.000 link, thời gian chuyển đổi còn 0,03 giây ở bản của Opus 5.6, so với 3,96 giây ở bản của Opus 5.5 và khoảng 4 giây ở phiên bản 3.11.4. Opus 5.6 chạy 4–11 phút, Opus 5.5 chạy 2–16 phút. Nhóm bảo trì đã sửa lỗi này, đang chờ phát hành.

## 2. Đưa nó bản vẽ và ảnh chụp

Opus 5.6 đọc được cả bộ bản vẽ, hiểu mỗi tờ thể hiện mặt nào của công trình và phát hiện chỗ mâu thuẫn. Với bộ bản vẽ sửa chữa một nhà hội cũ ở Philadelphia, nó lấy đúng cả 31 khối lượng trong 5/5 lần chạy. Opus 5.5 đọc nhầm gờ mái mặt trước thành 15 feet, trong khi bản vẽ ghi 25.

- **Hỏi về chỗ không khớp.** Thêm câu *"tell me what in the drawings doesn't match up"*. Câu trả lời cho thấy Claude có thật sự đọc tài liệu hay không.
- **Biến phác thảo thành sản phẩm.** Chụp bảng trắng rồi giao luôn:

```prompt
Here's my whiteboard sketch (inputs/sketch.jpg). Turn it into the working product, and let me see the sketch beside it.
```

- **Làm infographic chuyển động.** Trong Claude Motion (gói Team và Enterprise), đính kèm hình đã hoàn thiện và hỏi *"Can you animate this scene?"*

## 3. Đổi yêu cầu giữa chừng

Bài thử là một bảng mạch tròn có đường đồng kiêm luôn cuộn dây động cơ. Giữa chừng, model nhận bản vẽ được đánh dấu bằng bút xanh: lỗ giữa tăng từ 12 lên 22 mm và một lỗ nhỏ đổi chỗ. Ở effort max, Opus 5.6 qua đủ 70 kiểm tra trong 3/5 lần chạy, và 4/5 sau thêm một vòng góp ý. Opus 5.5 không qua lần nào.

Bài gốc ghi rõ hai điểm cần lưu ý: bộ kiểm tra đã được sửa sau khi chạy (theo bản ban đầu, Opus 5.6 qua 2/5, Opus 5.5 vẫn không qua lần nào), và các bảng mạch chỉ được mô phỏng chứ không sản xuất thật.

Khi yêu cầu thay đổi:

- Đánh dấu thẳng lên hình và nói **những gì không đánh dấu thì giữ nguyên**.
- Nhắc lại tiêu chí cũ bằng tham chiếu, ví dụ *"The pass list is the same as in the last request"*, thay vì gõ lại.
- Yêu cầu ghi kết quả vào thư mục mới để so sánh với bản trước.

## 4. Cho nó dùng chuột

Với cùng prompt, công cụ và thời gian, Opus 5.6 ghép đủ 300 mảnh của bộ hình Trái Đất, còn Opus 5.5 đặt được 28 mảnh. Với bộ 144 mảnh không có hình mẫu, Opus 5.6 hoàn thành cả 5 lần trong 13–17 phút. Opus 5.5 không hoàn thành lần nào.

- **Mô tả cách điều khiển ngay trong prompt** (kéo để di chuyển, cuộn để xoay 15 độ...). Nếu không, bạn trả tiền cho các ảnh chụp màn hình trong lúc model mò mẫm.
- **Để task dài chạy tiếp.** Opus 5.6 dành gần 6 phút lập kế hoạch và xoay mảnh trước khi ghép mảnh đầu tiên.
- **Nơi dùng được:** computer use có trong app Claude trên máy tính và Claude Code. Gói Pro, Max và Ultra bật trong cài đặt. Gói Team và Enterprise đang ở bản beta, mở dần, và owner phải bật.

## 5. Làm animation

Opus 5.6 viết code để dựng hình và video, nên bạn có thể đổi một tham số rồi render lại. Với cảnh cốc nước, nó tự viết ray tracer và mô phỏng nước bằng C++, còn Opus 5.5 viết JavaScript vẽ trực tiếp trong trình duyệt.

- **Nói rõ ràng buộc:** *"This has to run at 60 frames a second on a laptop"* sẽ cho cách làm rất khác với *"take as long as you need for each frame"*.
- **Con người phải xem lại.** Không có test tự động nào biết một animation trông đã ổn hay chưa.

## 6. Quyết định mức độ tự kiểm tra

### Muốn chất lượng cao: yêu cầu thêm một vòng

Với công cụ lập kế hoạch vườn cộng đồng, tin nhắn góp ý thứ hai giúp nâng bản đầu lên rõ rệt. Nếu chỉ cần bản nháp nhanh, hãy nói ngay từ đầu.

Với cảnh 3D, Alex Albert dùng prompt sau (bài gốc đã rút gọn), nhờ một subagent mới đóng vai người phê bình khó tính:

```prompt
Get a rough version working end to end. Then spend most of your time looking at what you made and improving it. Render it, zoom in, and fix whatever looks worst. If it's interactive, play with it like I would.

When you think you're done, treat that as your first draft. Have a fresh subagent critique it like a picky expert would, and then take another full pass. At the end, tell me what's still weak or what you couldn't check.
```

Các cảnh này mất 5–13 giờ, hợp để chạy qua đêm. Với trang web hay biểu đồ, hãy đặt giới hạn, ví dụ "two rounds max".

### Muốn nhanh: giới hạn việc test

Opus 5.6 có thể viết bản sửa, thử trên một cluster nhỏ, thấy hỏng rồi viết bản khác. Điều đó đáng giá với migration, nhưng thừa khi chỉ sửa một dòng chữ. Đặt giới hạn trong `CLAUDE.md`:

```markdown
Run the tests for what you changed, once. Run the full suite once at the end.
Don't benchmark, compare old and new, or re-run passing tests unless I ask.
Do what I asked. If you notice other work worth doing, list it at the end and leave it alone.
For a bug that's hard to reproduce, or a risky change like a migration, check as much as you need to.
```

Dòng thứ ba giữ nó bám đúng việc được giao. Bỏ dòng này nếu bạn muốn nó chủ động hơn.

### Các chỉnh sửa khác

- **Đặt thời lượng:** *"Aim for about 60 minutes"* giúp task dài nhanh hơn, nhưng một số lần chạy dừng khi chưa xong. Hợp nhất khi bạn sẽ tự xem lại kết quả.
- **Xin cập nhật tiến độ:**

```prompt
Before you start, tell me in a sentence or two what you plan to do. While you work, give me a short update whenever you start a major new part of the work, change your plan, or launch something slow.
```

- **Khi nhiều agent làm chung,** thêm vào `CLAUDE.md`: *"Do independent thinking. Don't just blindly trust/obey other bots."* Có trường hợp agent của một nhóm xin phép agent khác 61.435 lần trong một ngày. Quy tắc quan trọng nên nằm trong `CLAUDE.md`, đừng trông vào việc agent truyền lời cho nhau.
- **Xoá quy tắc viết đã cũ** như "sacrifice grammar", vì chúng làm câu trả lời khó đọc. Lệnh `/doctor prompt-audit` trong bản Claude Code mới nhất giúp tìm ra chúng.
- **Bắt đầu ở effort medium** (mặc định). Các mức effort không tương đương giữa các model, nên hãy thử lại thiết lập từ thời Opus 5.5. Dùng low cho việc kiểm tra được nhanh.

## 7. Chọn Opus 5.6 hay Fable 5.2

Trong trận robot đá bóng mô phỏng, Opus 5.6 thắng 126/144 trận trước Opus 5.5 và 112/144 trận trước Fable 5.2. Gợi ý chọn model của bài:

| Công việc | Bắt đầu với | Lý do |
|---|---|---|
| Có bản vẽ, ảnh chụp, 3D hoặc dùng chuột | Opus 5.6 | Vượt Opus 5.5 rõ nhất, không kém Fable 5.2 |
| Bài toán mở có điểm số cần vượt | Opus 5.6 | Tự tìm ra cách tiếp cận mới |
| Tính năng thông thường, sửa bug | Opus 5.6 ở medium | Giới hạn test trong `CLAUDE.md` nếu bạn phải ngồi chờ |
| Trao đổi nhanh, bạn đọc từng câu trả lời | Opus 5.6 hoặc Sonnet 5.6 | Thử effort low vì bạn là người kiểm tra |
| Điều phối đội agent lớn, chạy nhiều ngày không giám sát | Fable 5.2 | Vẫn là lựa chọn để dẫn dắt agent khác |
| Prompt đang chạy tốt trên Opus 5.5 | Chạy cả hai | So thời gian và chi phí trên chính việc của bạn |

## 8. Khi việc an toàn bị chặn

Opus 5.6 có các lớp bảo vệ mới, thỉnh thoảng chặn nhầm việc hợp lệ. Claude Code thường tự chuyển sang model khác rồi làm tiếp. Dùng `/feedback` để báo trường hợp chặn nhầm.

## 9. Thiết lập lời gọi API

Claude Code đã lo sẵn phần này. Nếu bạn tự viết harness:

- **`max_tokens`:** đặt 128.000 cho agentic coding và dùng stream. Phần thinking cũng tính vào `max_tokens`, nên giới hạn thấp có thể cắt ngang lượt.
- **Compaction:** chừa ít nhất 16.000 token, hoặc 64.000 ở effort xhigh hay max, vì bản tóm tắt dài hơn của Opus 5.5.
- **Cache:** nếu agent hay dừng quá 5 phút để chờ lệnh hoặc test, cân nhắc cache 1 giờ. Ghi cache đắt hơn, nên hãy so sánh trên các lần chạy của bạn.
- **Hiển thị tiến độ:** tóm tắt thinking chỉ trả về khi xong cả khối. Dùng beta header `thinking-token-count-2026-05-13` để có số token thinking đang chạy.
- **Giữ nguyên lịch sử:** khi gửi lại thinking, đừng sửa tin nhắn trước, tool hay system prompt, nếu không sẽ nhận lỗi 400.
- **Structured output:** kiểm tra `stop_reason` trước khi parse. Nếu là `schema_enforcement_failed`, kết quả có thể thiếu, hãy gửi lại.

Với ứng dụng nghiên cứu, Opus 5.6 có xu hướng đọc nhiều nguồn và output dài hơn cần thiết. System prompt sau giúp giảm chi phí (không dùng cho agent viết code):

```prompt
Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses. The reader sees only your final answer, not your research, so anything you found and left out is lost to them.
```

## Checklist thực hành

- [ ] Chọn một task Opus 5.5 từng không làm xong, giao lại cho Opus 5.6 kèm cách kiểm tra kết quả.
- [ ] Nêu điểm số, test hoặc con số cần vượt, để mở cách làm.
- [ ] Gửi thẳng bản vẽ hoặc ảnh chụp và hỏi chỗ nào không khớp.
- [ ] Khi đổi yêu cầu: đánh dấu lên hình, nói phần còn lại giữ nguyên, ghi kết quả vào thư mục mới.
- [ ] Thêm giới hạn test vào `CLAUDE.md`, chừa ngoại lệ cho migration và bug khó tái hiện.
- [ ] Việc cần chất lượng cao: nhờ subagent mới phê bình và đặt số vòng tối đa.
- [ ] Chạy `/doctor prompt-audit` để dọn quy tắc cũ.
- [ ] Thử lại mức effort, bắt đầu từ medium.
- [ ] Nếu tự viết harness: kiểm tra `max_tokens`, phần chừa cho compaction và `stop_reason`.
