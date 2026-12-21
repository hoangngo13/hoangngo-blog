---
title: "Cách chúng tôi làm claude.ai nhanh gấp 3 trong hai tuần"
original_title: "How we made claude.ai 3x faster in two weeks"
author: "Raymond Wang, Sam Attard, Issac G."
category: engineering
date: 2026-09-23 09:00:00 +0700
original_read_time: "15 phút"
source_url: "https://claude.dev/blog/how-we-made-claude-ai-faster/"
summary: "Một sprint hai tuần trong một kênh Slack, Claude có mặt ở mọi thread, đã làm claude.ai và app desktop nhanh khoảng 3 lần với hơn 3.000 thay đổi và không sự cố nào."
---

Trải nghiệm cốt lõi của claude.ai và app desktop nhanh lên **khoảng 3 lần** trong một sprint hai tuần vào tháng 8. Công việc chạy trong một kênh Slack, Claude có mặt ở mọi thread.

Bốn hành trình chiếm 95% hoạt động người dùng. Ở p75: load claude.ai từ 3,1s xuống 0,55s; tạo phiên Claude Code mới từ 0,8s xuống 0,3s; load phiên Cowork cloud từ 2,6s xuống 0,73s. 13 phép đo cải thiện trung bình 3,1× (trung bình nhân). Claude merge hơn **3.000 thay đổi**, không sự cố với khách hàng, không rollback.

## Bản giao việc

Một kênh Slack được tạo với chỉ dẫn thường trực: Claude theo dõi deploy, đánh giá telemetry, duy trì dashboard, implement bản sửa, đề xuất dự án. Claude dùng Datadog MCP để tìm 4 hành trình có tác động lớn nhất: mở app, bắt đầu hội thoại, load hội thoại, gửi tin nhắn. Thêm instrument để baseline so sánh được giữa web và desktop.

Khoảng 20 dự án được chọn kèm ước tính tác động bằng mili-giây; 12/13 mục tiêu đạt ở ngày thứ ba. Ví dụ: composer tĩnh trong HTML, V8 code cache biên dịch sẵn, giữ composer luôn mount, prefetch khi hover, giảm 90% re-render của sidebar. Sau đó: *"i am open to WACKY ideas."*

## Mọi thứ đều có thể "leo đồi"

Thay vì đo thời gian thực, đo **số lệnh CPU** (Valgrind với `node --predictable` cho đường JS thuần). Mỗi benchmark mới có hai việc: một chỉ số trong lab và một **CI ratchet** chỉ được phép giảm. Benchmark nào không tương quan với độ trễ người dùng thì bỏ.

- Lắp ráp cây tin nhắn: số lệnh −48%, thời gian thực −78% (4,6×). Một phần tư số lệnh là tra cứu dictionary megamorphic giải cùng một message ID ba lần.
- Scanner status line: −31% lệnh, −44% thời gian, nhờ check ký tự đầu rẻ tiền trước regex.

Bài học chính: **"Với Claude, đo được một thứ là làm được nó."**

## Vòng lặp theo từng thread

Mở thread cho một đoạn chậm → trace và dựng benchmark → PR sau flag → theo dõi deploy và đọc dữ liệu thực tế → giữ lại thành quả hoặc tắt flag → tìm chỗ chậm tiếp theo. Ví dụ sidebar giật: CLS chuẩn chấm mỗi lần dịch chuyển ~0,008 (vô hình); Claude dùng Layout Instability API để gắn nhãn theo vùng và giai đoạn, phát hiện 31% lượt tải có thứ gì đó dịch chuyển sau khi đã dùng được. Lúc cao điểm hơn **150 thread** chạy đồng thời.

## Mở rộng theo chiều ngang

Claude tiếp tục làm sau khi yêu cầu gốc đã xong; một thread tạo 50–100 PR, và Claude tự mở thread mới. Một số phát hiện:

- 6.900 hook và 900 store subscription re-render mỗi lần gõ phím.
- Selector `:root:has()` thêm 24ms mỗi lần DOM thay đổi.
- Một `location.reload()` sót lại gây ~nửa triệu lần reload ẩn mỗi ngày.
- Highlight code block làm treo trang ~1s: ký tự ngoài Latin-1 (như dấu gạch dài) ép V8 sang UTF-16 làm regex chậm. Bản sửa 20 dòng copy block sang chuỗi one-byte: chặn từ 1,0s xuống 0,35s.

## Lan can an toàn

- Mọi PR có review tự động và **ít nhất một người duyệt**. Unit test viết trước khi tối ưu. Thay đổi người dùng thấy được dùng flag ngắn hạn.
- ~200 flag được thêm, hơn nửa đã dọn; Claude phân loại từng flag là kill switch hay ramp.
- Composer tĩnh: HTML sinh bằng cách render component React thật trong jsdom; test trên 14 kích thước viewport kiểm tra lệch ≤ 1px; test gõ phím bắt mất/đảo phím.
- Thứ tự rollout: nhân viên → 1% người dùng → tất cả.

## Định hướng

- **Tham vọng:** khuyến khích Claude mạnh dạn hơn: *"please be braver"*, *"the targets are not the stopping point"*.
- **Gu:** mỗi thread có một người chủ quyết định các đánh đổi người dùng thấy được.
- **Hướng đi:** giữ thread hẹp. Một PR 900 dòng để tiết kiệm 2ms mỗi lần gửi đã bị từ chối.

## Ngân sách 8 mili-giây

Mục tiêu streaming 120 fps: mỗi frame có 8,33ms. Claude xác nhận bước frame 120Hz tất định trong headless Chrome. Thay đổi: memo hoá block đã xong, chuyển tokenize code fence sang worker, hiện bảng từng ô. Gần 60 PR; main thread bị chặn giảm từ ~750ms xuống ~200ms mỗi câu trả lời dài; streaming mượt hơn ~4 lần.

## Checklist thực hành

- [ ] Xác định 3–4 hành trình người dùng chính và đo p75.
- [ ] Ưu tiên chỉ số tất định (số lệnh CPU) và thêm CI ratchet chỉ được giảm.
- [ ] Mỗi tối ưu một thread, sau flag, rollout dần.
- [ ] Viết unit test trước khi tối ưu.
- [ ] Mỗi thread có một người chủ quyết định đánh đổi UX.
