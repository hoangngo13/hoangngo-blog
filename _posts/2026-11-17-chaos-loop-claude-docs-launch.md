---
title: "Dùng \"chaos loop\" để làm cứng hệ thống trước khi ra mắt Claude Docs"
original_title: "Using a \"chaos loop\" to harden the Claude Docs launch: 60 server errors across billions of requests"
author: "Vivek Nair"
category: engineering
date: 2026-11-17 09:00:00 +0700
original_read_time: "9 phút"
source_url: "https://claude.dev/blog/chaos-loop-claude-docs-launch/"
summary: "Một vòng lặp chaos do Claude điều khiển đã làm cứng backend cho đợt ra mắt Claude Docs: 2 tỉ request, chỉ 60 lỗi server, không rollback lần nào."
---

Claude Docs là trình soạn thảo cộng tác, nơi người và các phiên Claude cùng đọc, viết, comment trực tiếp trong một tài liệu. Ba tuần trước ngày ra mắt (16/9/2026), nó vẫn chỉ là bản proof of concept chạy trên **một node** cho vài nghìn người dùng nội bộ.

Kết quả sau ra mắt: hơn **4,6 triệu tài liệu** được tạo tới 22/9; **2 tỉ request chỉ có 60 lỗi server**; không rollback; chạy trên khoảng 50 pod. Hai quyết định tạo nên kết quả này: một **chaos loop ở quy mô ra mắt**, và làm cho dịch vụ **"đọc được" với Claude**.

## Chaos loop

Bắt đầu 4/9, khoảng 2 tuần trước ra mắt, trên cluster staging mô phỏng production với hơn một triệu tài liệu tổng hợp mỗi ngày.

- **Kiến trúc:** một phiên Claude Code làm coordinator chạy vòng lặp: chọn kịch bản → chạy harness → đọc telemetry → đề xuất bản sửa → ship lên staging → lặp lại. Nó uỷ việc cho sub-agent (thường ~11, đỉnh điểm 30).
- **Công cụ:** Datadog MCP để đọc telemetry; kết nối Slack MCP tới một biến thể nội bộ của Claude Tag để học hỏi từ các team hạ tầng khác.
- **Kịch bản "hoang tưởng":** 10 triệu tài liệu mới trong một ngày; 22.000 kết nối live reconnect cùng lúc; một tài liệu "nóng" có hàng trăm người xem, server bị kill giữa lúc tải, database bị treo.
- **Quy tắc duyệt:** thay đổi dễ hoàn tác thì tự ship; thay đổi khó hoàn tác (schema, bố cục key, lưu trữ tài liệu) chuyển cho người, kèm đề xuất.
- **Hai bất biến:** tài liệu mở gần như tức thì kể cả khi lịch sử dài; một khi server đã xác nhận một chỉnh sửa thì nó phải được lưu (có test kiểm chứng).

## Làm dịch vụ "đọc được" với Claude

Dựa trên ý tưởng "altitude": prompt theo **kết quả**, không theo từng task.

### Vòng lặp chẩn đoán

Mỗi vòng, Claude đọc telemetry và bổ sung những gì còn thiếu. Ví dụ: một tài liệu dùng ~3 GB trên một pod. Giả thuyết "thu nhỏ cache" bị bỏ khi phát hiện bộ nhớ nằm trong cache của một dependency. Profiling chi tiết hơn cho thấy mỗi lần gõ phím, tài liệu bị copy vào nhiều cấu trúc; chuyển sang **copy-on-write** đã sửa được. Tài liệu đó giờ đỉnh khoảng 180 MB, và ước tính số pod khi ra mắt giảm từ **hơn 500 xuống khoảng 50**.

### Chọn công nghệ dễ đo

- Viết bằng **Rust**, không có garbage collector, nên bộ nhớ nằm trong các cấu trúc do team định nghĩa.
- Rất ít dependency; thư viện cần thiết được vendor vào để đo được.
- Lý do: model "leo đồi tốt nhất khi có tín hiệu sạch". Claude viết Rust tốt nên lựa chọn này rẻ.

## Tuần ra mắt

Triệu tài liệu đầu tiên trong ~30 giờ. 629 lần rollout production trong tháng 9, không rollback. 7/10 kịch bản đã diễn tập trên staging thật sự xảy ra trên production; bản sửa đã nằm sau **runtime flag**, nên team thường chỉ cần bật flag.

## Vì sao giờ mới làm được

Model cũ quên mục tiêu tối ưu sau 10–20 vòng ("goal drift"), buộc tác giả phải nhắc lại. Model mới giữ được mọi bất biến qua nhiều lần compact mà không cần nhắc. (Turborepo của Vercel nhanh hơn 96% với một vòng lặp agent tương tự.)

## Chi phí

Khoảng **$125.000** tiền inference (giá niêm yết Claude Fable 5.2, tháng 11/2026), từ cuối tháng 8 tới ngày ra mắt. Tác giả ước tính vài năm trước một team cần khoảng 6 tháng. Khoảng một nửa có thể đã tiết kiệm được (token tốn cho việc "mò quy trình").

## Tự thử

Ước tính cho team nhỏ: $3.000–$10.000 theo giá niêm yết cho một đợt 2 tuần (ước tính thô, chưa kiểm chứng). Năm bước:

1. Cho Claude truy cập telemetry qua MCP server của nhà cung cấp observability.
2. Cho Claude viết script tải **10× traffic thật** vào staging, kèm kill instance, treo database, deploy giữa lúc tăng tải.
3. Chọn stack mà Claude đo được dễ dàng.
4. Viết ra các bất biến kỹ thuật quan trọng trước khi bắt đầu.
5. Với thay đổi khó hoàn tác, yêu cầu Claude đưa ra các lựa chọn và một đề xuất.

Nếu sub-agent tốn quá nhiều token, một agent đơn cũng có thể đủ.

## Checklist thực hành

- [ ] Kết nối MCP observability (Datadog hoặc tương đương) cho Claude.
- [ ] Viết ra 2–3 bất biến kỹ thuật không được vi phạm.
- [ ] Cho Claude viết load test 10× kèm sự cố giả lập trên staging.
- [ ] Quy định: dễ hoàn tác thì tự ship, khó hoàn tác thì đề xuất cho người.
- [ ] Đặt mọi bản sửa sau runtime flag.
