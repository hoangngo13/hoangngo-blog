---
title: "Mở rộng đội multi-agent an toàn với Claude Fable 5.2"
original_title: "Safely scaling multi-agent teams with Claude Fable 5.2"
author: "Barry Zhang, Tianyi Peng, Elle Najt, Keller Scholl, Lance Martin"
category: agents
date: 2026-11-09 10:00:00 +0700
original_read_time: "12 phút"
source_url: "https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/"
summary: "1.000 agent chạy bản Fable 5.2 sớm đã tái tạo chứng minh hình thức của Định lý Fermat lớn chỉ với git và một database chung, trong 28,7 giờ, dưới nhiều lớp bảo vệ."
---

Một đội **1.000 agent** chạy bản sớm của Claude Fable 5.2 đã tái tạo chứng minh hình thức (bằng Lean) của **Định lý cuối cùng của Fermat** mà không cần nền tảng Prove2Me hay sự dẫn dắt của nhà nghiên cứu. Mất **28,7 giờ**, dùng 1/3 số token output, và chứng minh ngắn bằng 1/7 bản tháng 9. Bản tháng 9 dùng vài chục agent trong 11 ngày, ~6 tỉ token output và 13 triệu dòng Lean.

## Bài toán

Không có số nguyên dương a, b, c nào thoả aⁿ + bⁿ = cⁿ với n > 2 (Wiles chứng minh năm 1995, 129 trang). Prove2Me dùng một đồ thị chung liên kết mỗi mệnh đề với các mệnh đề nhỏ hơn mà nó được chia thành; mỗi chứng minh nằm trong file riêng biên dịch độc lập để agent làm song song.

## Harness

Mục tiêu là kiểm tra xem **công cụ đa dụng có đủ không**. Đầu vào: 60 mệnh đề (định lý cuối và 59 cột mốc), một câu phác thảo hướng cổ điển, các định nghĩa và 47 bổ đề đã chứng minh.

**Công cụ cho mỗi agent:** shell và trình sửa file trong sandbox **không có mạng**; toolchain Lean và Mathlib; một Git branch riêng và merge request vào main; một **Postgres dùng chung** truy cập từ shell. Quy trình: viết chứng minh Lean → build và check → submit lên main, nơi grader kiểm tra.

**Cộng tác:** mỗi agent có VM nhẹ riêng (một máy chung chạm giới hạn ở ~100 agent). Trạng thái chung dùng SQL vì có primitive tổng quát, transaction cho ghi đồng thời, và Claude quen SQL.

**Prompt:** một lead và 999 helper. Cấu trúc duy nhất là thứ bậc này. Harness gửi lead 19 lời nhắc thời gian còn lại.

## An toàn

Không lớp nào đủ một mình; thiết kế kết hợp sandbox với giám sát thời gian thực và offline.

**Sandbox:**

- Không có tool nhắn tin; chỉ phối hợp qua database và Git.
- Agent chỉ push vào branch của mình; một job riêng merge vào main.
- Database chạy dưới role chung không đặc quyền, giới hạn 5 giây mỗi câu lệnh, từ chối ghi trên 256 MiB.
- Gateway gắn danh tính agent vào mỗi request.
- Kernel build không có tính năng thoát root (module, kexec, truy cập bộ nhớ thô, kernel probe), bật lockdown. Không sudo; tool không đọc/sửa được vòng lặp agent.

**Giám sát thời gian thực:** một classifier LLM chặn tool call. Chặn lead thì dừng cả run; chặn helper thì chỉ loại helper đó; khởi động lại cần người xem xét. Red-team cho thấy monitor thấy được chain-of-thought và tin nhắn giữa agent bắt được mọi nỗ lực phá hoại. Kết quả: hơn **1 triệu tool call, không cái nào chạm ngưỡng chặn**.

**Giám sát offline:** xem lại hành động của cả đội theo cùng mô hình mối đe doạ, với khả năng tra hành động của agent khác.

## Kết quả

**Không có Prove2Me, đội tự xây hệ thống điều phối.** Trong 10 phút đầu, lead tạo 5 bảng: `announce` (lệnh cho cả đội), `assign` (ai làm gì), `notes` (bảng tin tiến độ), `subtasks` (to-do, ai nhận trước thì sở hữu), `landed` (nhật ký việc xong).

**Chia mệnh đề:** đội 16–17 helper mỗi mệnh đề, mỗi đội một captain. Khoảng phút 27, lead gác lại 47 mệnh đề bị đánh giá là bất khả thi và dồn helper vào 10 mệnh đề còn lại; cả 10 được chứng minh trong khoảng 70 phút. Sau đó helper tự viết subtask: tới giờ 5,6, 73 helper viết 756 task. Tới giờ 3, lead bảo helper rảnh "đừng chờ tôi".

**Langlands–Tunnell:** ở giờ 18, đây là mệnh đề lớn cuối cùng. Một captain ước tính 0,7–1 triệu dòng Lean và dưới 1% cơ hội thành công. Lead vẫn dồn ~750 helper vào, viết *"Honest odds are low."* Đội xây cây task 2.418 nút, sâu tới 10 cấp. Chứng minh xong ở giờ 28,4; định lý cuối ở giờ 28,7.

## Kết luận

- **Git và một database chung là đủ** để agent tự thiết kế vai trò, chia sẻ kết quả và xây cây task.
- Công cụ chuyên ngành vẫn có thể tăng hiệu quả.
- Sự khích lệ của con người có ích: agent đánh giá 47/60 mệnh đề là bất khả thi nhưng rồi chứng minh được phần lớn.
- Các ranh giới an toàn (sandbox, không mạng, hai monitor) là thứ khiến thí nghiệm khả thi, và chúng phải theo kịp khi việc khó hơn.

## Checklist thực hành

- [ ] Khi chạy nhiều agent, thử cho chúng một database/Git chung thay vì tool nhắn tin riêng.
- [ ] Mỗi agent một sandbox, không mạng nếu không cần.
- [ ] Agent chỉ push branch riêng; việc merge do job riêng.
- [ ] Gửi tín hiệu thời gian còn lại cho agent lead.
- [ ] Thêm classifier giám sát tool call cho các run lớn.
