---
title: "Team Claude Code nghĩ gì về việc kiểm chứng (verification)"
original_title: "How the Claude Code team thinks about verification"
author: "Addy Osmani"
category: engineering
date: 2026-11-16 09:00:00 +0700
original_read_time: "10 phút"
source_url: "https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/"
summary: "Test end-to-end, property và differential giúp coding agent chứng minh công việc bằng bằng chứng, và cách team Claude Code giữ cho chính các verifier trung thực."
---

Khoảng **90% code** của team Claude Code do Claude viết và review, nên kiểm chứng là chuyện sống còn. Không có vòng kiểm chứng, bạn chỉ chạy được một hai Claude; có nó, bạn chạy được hàng chục, hàng trăm phiên song song. Một grader riêng chấm theo rubric đã tăng tỉ lệ thành công tới **10 điểm** so với vòng prompt thông thường, tăng nhiều nhất ở bài khó.

Test, benchmark, spec giờ rất rẻ để agent tạo ra. Và hãy đóng vòng lặp: nếu agent liên tục trượt một check (ví dụ lộ dữ liệu người dùng trong log), hãy thêm hook hoặc quy tắc `CLAUDE.md`.

## Ba loại test đáng đầu tư

Test flaky dạy agent chạy lại thay vì sửa; test chậm làm giảm độ bao phủ. Test nặng nên chạy trước commit.

### Test end-to-end

Lựa chọn đầu tiên nên dùng. Chúng mô phỏng luồng người dùng thật (thêm vào giỏ, thanh toán, xác nhận) và khó bị "lừa". So sánh: test unit fail chỉ báo `Error: Timeout after 30 seconds` (như "bắn mò"), còn E2E cho bạn trace từng bước, ảnh chụp và bước lỗi cụ thể: *"nút Place order vẫn disabled vì form thanh toán không load"*.

Hãy cho agent **"tay và mắt"**: khởi động, điều khiển và quan sát app bằng CDP, simulator hoặc API harness, thường thông qua một skill. Một **feature map** (đường dẫn, phím tắt, selector, kết quả mong đợi) có thể làm rubric chấm điểm.

### Test property

Viết một mệnh đề "không thể sai", rồi dùng thư viện (fast-check cho JS/TS, Hypothesis cho Python, proptest cho Rust) sinh hàng nghìn input. Property phổ biến: encode/decode khứ hồi, bất biến ("số dư không bao giờ âm"), idempotency, tương đương giữa code tối ưu và code ngây thơ. Rất hữu ích khi viết lại hệ thống mà spec đã lệch khỏi hành vi production.

### Test differential

Chạy hệ thống cũ và mới trên cùng input rồi so output. Khác biệt nghĩa là bug hoặc một thay đổi phá vỡ chưa được duyệt. Dùng input ngẫu nhiên hoặc traffic production lấy mẫu; chuẩn hoá các khác biệt không quan trọng (khoảng trắng) và giữ danh sách thay đổi đã được duyệt.

## Cách team Claude Code làm

**Kiểm chứng nghĩa là chạy thay đổi.** Chạy app quan trọng hơn test. Claude dùng Chrome extension (web), iOS/Android MCP (mobile), computer use (desktop), hoặc chạy service local (backend). Đóng gói cách khởi động vào skill `verify` trong `.claude/skills/` gần code liên quan; Claude dùng nó trước khi commit. Nhờ Claude tự lặp và stress-test skill này cho nhanh và ổn định.

**Test fail cần người.** Claude cố sửa check fail; sau **3 vòng** vẫn fail thì dừng và gọi người.

**Code owner tự viết check của họ**, tinh chỉnh tới khi check gắn cờ đúng những gì owner sẽ gắn cờ. Check nào kéo reviewer vào phải nói rõ lý do.

**Check độ tin cậy kích hoạt theo diff.** Một checklist 39 mục; mỗi mục có trigger đọc được từ diff, một check, và các sự cố/PR đứng sau nó. Ví dụ: *"--resume load transcript cũ"*: khi storage phiên hoặc kiểu message thay đổi, hỏi xem field mới có load an toàn từ transcript cũ không. Claude chỉ chạy mục khớp, thường 3–10 mục mỗi diff.

**Một reviewer, nhiều vòng.** Tinh chỉnh một reviewer chính thay vì chồng nhiều reviewer đắt tiền. Dùng `REVIEW.md` để chỉ trọng tâm. Các vòng sau xây trên context trước.

**Thay đổi không được sửa check của chính nó.** Code Review đọc `REVIEW.md` từ base/default branch, không bao giờ từ PR. Review gắn với commit: review đạt trên commit cũ là vô nghĩa. Chạy check rẻ trước (test, build, lint) bằng hook khi Claude kết thúc, hoặc `/goal` yêu cầu test suite pass.

**Gate mới bắt đầu ở chế độ observe.** Mỗi commit được đóng dấu cách nó được kiểm chứng (kể cả "none"). Commit gate có 3 chế độ: off, observe, enforce. Observe ghi lại những gì *sẽ* bị chặn để tìm false positive. Ở enforce, commit message có thể giải thích vì sao không kiểm chứng; sau 2 lần chặn trong một phiên, commit tiếp theo được cho qua để Claude không bị kẹt.

**Kiểm thử chính các check trên điều thật sự quan trọng.** Theo dõi thay đổi bị revert, thay đổi bị maintainer từ chối, và một tập đối chứng sạch cùng kích thước. Eval của Code Review dùng sự cố và revert cũ, dựng lại repo ở thời điểm review, mỗi bug có đáp án một câu. Tập tuning tách biệt tập test cố định. Đo recall riêng ở từng giai đoạn để thấy bug bị rơi ở đâu. Finding được gắn nhãn Important, Nit hoặc Pre-existing.

**Biến bỏ sót thành quy tắc.**

- Cách 1: khai thác comment review và revert để tìm pattern. Pattern cần ≥ 2 PR và phát hiện được từ diff; 3 agent cố bác bỏ nó; một người duyệt qua PR.
- Cách 2: cho 3 bug finder chạy lại trên PR gắn với sự cố đã biết. Nếu ≥ 2 tìm ra thì bug phát hiện được; nếu diff nhỏ mà vẫn sót, thêm quy tắc vào `REVIEW.md`.
- Test flaky: Claude **không được** skip, thêm sleep hay retry. Không rõ nguyên nhân thì xoá test và ghi lý do.
- Thường xuyên dọn quy tắc, test suite và file markdown để chúng không phình mãi.

## Test tốt, kết quả tốt

Hãy đối xử với lớp kiểm chứng như một hệ thống: giữ nó ngoài tầm với của thay đổi mà nó chấm, chấm nó bằng bug thật, ghi lại bài học từ bỏ sót, và tỉa bớt. Vai trò developer chuyển từ đọc từng diff sang **định nghĩa "xong"** và **xem bằng chứng**.

## Checklist thực hành

- [ ] Viết ít nhất một test E2E cho luồng quan trọng nhất.
- [ ] Thêm property test cho bất biến cốt lõi (fast-check / Hypothesis / proptest).
- [ ] Tạo skill `verify` trong `.claude/skills/` để Claude tự chạy app.
- [ ] Quy định: fail 3 vòng thì dừng và gọi người.
- [ ] Cấm Claude skip/sleep/retry test flaky.
- [ ] Gate mới luôn chạy ở chế độ observe trước khi enforce.
