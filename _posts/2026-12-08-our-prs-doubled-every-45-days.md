---
title: "Số PR tăng gấp đôi mỗi 45 ngày: code review đã theo kịp thế nào"
original_title: "Our PRs doubled every 45 days. Here's how code review kept up."
author: "Mohamed Hegazy"
category: engineering
date: 2026-12-08 10:00:00 +0700
original_read_time: "13 phút"
source_url: "https://claude.dev/blog/our-prs-doubled-every-45-days/"
summary: "Từ tháng 6 đến tháng 10/2026, ở Claude Code CLI và các app Claude, tỉ lệ revert giảm khoảng 2/3 trong khi số thay đổi được merge tăng hơn 7 lần."
---

## Vấn đề đầu năm

Số thay đổi được merge mỗi tuần tăng **hơn 12 lần trong 23 tuần** (từ 3.099 lên 38.876). Các team rơi vào một trong hai kiểu: hoặc "đóng dấu" PR cho nhau qua các kênh Slack chuyên để approve cho nhanh, hoặc giữ review nghiêm ngặt và để backlog chất đống.

Một nghiên cứu của Harvard trên 655 công ty cho thấy coding agent làm tăng số PR nhưng thời gian chờ duyệt cũng tăng, và 79% các công ty đó đã dùng AI code review. Với tốc độ PR gấp đôi mỗi ~45 ngày, mọi cách làm dựa vào việc người đọc hết mọi thứ đều sẽ không theo kịp.

## Biến việc duyệt PR thành thứ "điều chỉnh được"

**Claude Approvals** (beta) là hệ thống **tất định**: chạy check trên mọi thay đổi và xác định ai phải duyệt (một người, code review, hoặc tín hiệu khác).

- Policy rất chi tiết: dùng classifier cho từng *loại* thay đổi, thay vì gắn nhãn "nhạy cảm" cho cả file.
- Phát hiện khi ý định hoặc hình dạng của PR thay đổi đủ nhiều để cần duyệt lại.
- Người duyệt có thể để comment mô tả thay đổi họ muốn; các lần push sau nằm trong phạm vi comment đó không cần review lại.

## Xác định thay đổi an toàn bằng kết quả thực tế

Comment review **không** được dùng làm "sự thật" vì chủ quan và thiếu nhất quán. Thay vào đó, bộ eval được xây từ **kết quả** trong 12 tháng: sự cố ảnh hưởng người dùng, issue GitHub công khai đang nổi, toàn bộ revert, các bản fix-forward, và những lần canary promotion thất bại.

## Đưa Code Review tới mức "xanh là có ý nghĩa"

Code Review được tối ưu trên dữ liệu này và trên benchmark công khai. Cuối tháng 9, nó bắt được **gần 80% sự cố thật** trong eval. Thay đổi đi theo hai chiều: chuẩn code rõ hơn để Claude viết đúng ngay lần đầu, và reviewer được tinh chỉnh để comment ít hơn nhưng hữu ích hơn.

Hành vi của reviewer:

- Mặc định bỏ qua PR nháp (draft).
- Comment theo **pattern** thay vì từng chỗ một.
- Ưu tiên vấn đề quan trọng, không sa vào nit hay lỗi có sẵn từ trước.
- Ở các vòng sau chỉ review phần mới thay đổi, không mở lại finding đã đóng.

## Quyết định cái gì cần người review

Cây quyết định đa chiều đầu tiên có recall tốt nhưng precision kém (gắn cờ quá nhiều thay đổi an toàn). Cách đơn giản hơn lại hiệu quả hơn: **mô tả sản phẩm, rủi ro của nó và chỗ nào sửa sai tốn kém**, rồi để classifier hỏi model xem thay đổi này có cần người không. Classifier được tinh chỉnh và kiểm thử trên dữ liệu lịch sử với tập held-out trước khi lên production.

- Thay đổi rủi ro thấp: 1 người (thường chính là người đã nhờ Claude làm).
- Rủi ro cao: 2 người.
- Billing, dữ liệu người dùng, bảo mật, đăng nhập, credentials, và các đường dẫn bắt buộc theo compliance: luôn có người review.
- Thay đổi rủi ro thấp có thể đi tiếp với một **monitor** kích hoạt khi chỉ số mục tiêu xấu đi.

Ví dụ: đường khởi động CLI được thiết kế lại để chỉ load thành phần tối thiểu, cô lập rủi ro. Lòng tin được xây dần: đầu tháng 11, **96% thay đổi có ≤ 1 người review**, và khoảng 1/3 không cần người ở những nơi policy cho phép.

## Vòng ngoài: kiểm tra chất lượng có giữ được không

Vòng trong quản từng thay đổi. Vòng ngoài chạy **hằng ngày**: xem kết quả (sự cố, bug, revert, độ tin cậy, canary bị chặn), so baseline eval, và cập nhật classifier khi trượt baseline.

| Chỉ số | Tháng 6 | Tháng 10 |
|---|---|---|
| Revert / 1.000 thay đổi merge | 4,9 (13.362 merge) | 1,6 (100.788 merge) |
| Availability chat API | 99,76% | 99,988% |
| Availability Claude Code API | 99,82% | 99,985% |

## Để team tự viết policy

Một policy chung cho mọi thứ đã thất bại vì CLI, desktop app, API và backend khác nhau. Giờ có **policy mặc định**, và team ghi đè theo thư mục hoặc sản phẩm. Các loại classifier tuỳ chỉnh: rủi ro, bất biến kiến trúc, quyết định cần người, và *break-glass* (nới quy tắc khi xử lý sự cố). File policy lồng nhau cho phép phân quyền; team bảo mật dùng một biến thể để fast-track các bản vá lỗ hổng.

## Từ duyệt đến merge

**PR Steward** (beta) sửa merge conflict và test fail, và khi main bị hỏng thì chờ bản sửa rồi cập nhật branch. Nó **không** duyệt và không merge.

## Trải nghiệm developer là bài toán thực nghiệm

Thời gian trung vị trên claude.ai web (khoảng 3 tháng trước so với đầu tháng 11):

| Giai đoạn | Trước | Giờ |
|---|---|---|
| Chờ duyệt | 5 giờ | 2 giờ |
| Từ land tới production | 11 giờ | 4 giờ |
| Từ push đầu tiên tới production | 21 giờ | 8 giờ |

Cách làm: kiểm thử từng thành phần bằng eval và dữ liệu lịch sử, và có guard cho mọi phần để luôn quan sát được hướng đi của cả hệ thống.

## Checklist thực hành

- [ ] Xây eval cho reviewer từ **kết quả thật** (revert, sự cố, fix-forward), không từ comment review.
- [ ] Viết mô tả sản phẩm + rủi ro + chỗ sửa sai tốn kém, dùng nó để phân loại PR nào cần người.
- [ ] Giữ billing, auth, dữ liệu người dùng, credentials luôn có người review.
- [ ] Đo revert / 1.000 merge và thời gian chờ duyệt hằng tuần.
- [ ] Cấu hình reviewer: bỏ qua draft, comment theo pattern, vòng sau chỉ xem diff mới.
