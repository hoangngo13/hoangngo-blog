---
title: "Team Claude Code làm code review như thế nào"
original_title: "How the Claude Code team does code review"
author: "Addy Osmani, Morgan Westlee Lunt, Qing Wang"
category: engineering
date: 2026-10-15 09:00:00 +0700
original_read_time: "14 phút"
source_url: "https://claude.dev/blog/solving-code-review-at-anthropic/"
summary: "Claude viết ~90% code của Claude Code. Số PR merge tăng gấp đôi trong khi tỉ lệ revert giảm hơn 40%, nhờ chuyển phần lớn việc đọc code cho máy và đầu tư vào khả năng hoàn tác nhanh."
---

Từ tháng 6 đến tháng 9, số PR được merge **tăng hơn gấp đôi** trong khi tỉ lệ bị revert **giảm hơn 40%**. Team chuyển phần lớn việc đọc code cho máy và đầu tư vào khả năng hoàn tác nhanh, dễ. Mục tiêu: **thời gian review của người ít nhất có thể** mà không làm tăng revert hay sự cố.

## Nghĩ lại mục đích của code review

Review làm hai việc: tìm và sửa vấn đề trước khi ship, và xây dựng hiểu biết chung trong team. Số thay đổi trong monorepo tăng từ ~2.500/ngày (tháng 5) lên hơn 30.000/ngày (tháng 9). Review giờ chạy liên tục, **"giống spellcheck khi bạn đang viết"**, chứ không phải cổng chặn ở cuối đường.

## Tài nguyên khan hiếm: thời gian và sự chú ý của người

Cắt thời gian review chẳng ích gì nếu thời gian đó quay lại dưới dạng sửa lỗi. Mục tiêu: phần lớn PR merge với **tối đa một người** trong vòng lặp. Chỉ số: số lượt duyệt của người mỗi PR (trung vị và p95), số comment của người, thời gian chờ người. Revert và sự cố là lan can an toàn.

## Vòng đời một thay đổi

Kiểm chứng trước PR → CI bắt buộc → Claude code review → security review → duyệt theo rủi ro → merge queue → flag → release dần → theo dõi, fix forward hoặc rollback.

## Từng lớp một

1. **Kiểm chứng trước khi ai nhìn vào.** Cho Claude check chạy được và yêu cầu nó trình output. Dùng subagent context mới để review. Boris Cherny ước tính kiểm chứng làm kết quả "tốt hơn 2–3 lần". Finding lặp lại thì sửa tận gốc: skill, lint rule, hoặc file chỉ dẫn. `CLAUDE.md` chứa stack, quy ước, mục tiêu và phi mục tiêu, giữ ngắn. `REVIEW.md` do code owner viết: nêu kiểu thất bại (với docs là "nó nói sai"), giới hạn nit, liệt kê path bỏ qua, yêu cầu bằng chứng file và dòng.
2. **AI review trên mọi PR.** Bản research preview nâng tỉ lệ PR nội bộ nhận comment thực chất từ 16% lên 54%. PR trên 1.000 dòng thường có finding. Repo được đặt mức Quick, Standard hoặc Deep. Nhiều agent tìm bug, một nhóm bỏ phiếu lọc, finding chỉ về style bị bỏ. Nhãn: Important, Nit, Pre-existing. Mọi finding phải được sửa hoặc đóng kèm lý do. Bản local: `/code-review`.
3. **Security review có quyền chặn.** Finding mở từ một trong hai loại review sẽ chặn merge. Công cụ: `/security-review` hoặc GitHub Action mã nguồn mở.
4. **Check tự động có quyền chặn.** Lint, type, test mọi nền tảng, build. PR template hỏi: Testing, Risk, How to revert.
5. **Người duyệt theo mức rủi ro.**

   | Mức | Ví dụ | Người duyệt |
   |---|---|---|
   | Thấp | docs, tính năng nội bộ, thay đổi cộng thêm có flag | 0 (khi check tự động đã qua) |
   | Trung bình | thay đổi sản phẩm thường, vùng nhạy cảm như cache, auto-updater, system prompt | 1 |
   | Cao | | 2 |

   Classifier xác định mức theo *thay đổi*, không theo tác giả. File workflow CI và path nhạy cảm luôn cần người. Duyệt của agent không bao giờ tính là duyệt của người. Người ra prompt được tính là reviewer bắt buộc. Lượt duyệt chỉ có hiệu lực cho một commit.
6. **Merge queue, flag, release dần.** Queue chạy lại check trên main mới nhất có áp thay đổi. Tính năng tới nhân viên trước; release lên kênh `latest` trước `stable`.
7. **Phát hiện nhanh, rollback nhanh.** Flag tắt được không cần deploy; on-call xoay vòng hằng tuần.

## Làm reviewer tốt hơn

Mỗi sự cố trở thành một case eval được chuyên gia xác nhận; reviewer được chấm hằng ngày. Nhiễu được đo qua cách tác giả phản hồi (sửa, bác, cố ý, bỏ qua) và bằng cách chạy reviewer trên PR đã biết là sạch. Ưu tiên: bắt bug thật trước, giảm số vòng sau. Khoảng 59% cờ lặp lại là code cũ (phát hiện qua git blame). Một PR CLI từng chạy hơn 50 vòng review qua đêm. Cách hội tụ:

- Sau 3 vòng, tác giả xem lại cách tiếp cận.
- Sau vài lượt đầu, chỉ review lại diff.
- Gắn cờ cả lớp bug, không chỉ một dòng.
- Không lặp lại finding.

Kết quả: pass trong 1 vòng tăng từ 65% lên 78%; 5+ vòng giảm từ 8,9% xuống 1,5%; số review trung bình để pass giảm từ 2,08 xuống 1,32.

## Con người vẫn ở đâu trong vòng lặp

Quyết định có nên xây cái gì đó không; review code rủi ro (billing, auto-updater, CI); review kiến trúc; đọc bằng chứng; chịu trách nhiệm kết quả.

## Chia sẻ hiểu biết trong team

Không ai giữ toàn bộ mô hình hệ thống trong đầu. Kỹ sư nhờ Claude viết bản giải thích riêng cho phần sắp sửa (đôi khi là HTML artifact). Đọc bản giải thích module sắp đụng vào dạy được nhiều hơn đọc từng dòng diff vụn vặt.

## "Bạn land thì bạn chịu trách nhiệm"

Thay đổi nhỏ, hoàn tác được, mức độ ảnh hưởng quyết định mức yêu cầu, tín hiệu regression nhanh, văn hoá không đổ lỗi. Code rẻ nên đóng PR không đau: hãy nêu hướng khác **sớm** trong thread, đừng chặn PR đã xong.

## Áp dụng quy trình này

- [ ] `CLAUDE.md` ngắn, cộng hook formatter/linter.
- [ ] Dùng `/code-review` và `/security-review`.
- [ ] Viết `REVIEW.md`.
- [ ] CI và PR template (Testing, Risk, How to revert).
- [ ] Bật AI reviewer cho một repo, tinh chỉnh rồi mới mở rộng.
- [ ] CODEOWNERS và branch protection.
- [ ] Viết ra các mức rủi ro.
- [ ] Merge queue, flag, release theo giai đoạn, rollback một bước.
- [ ] Biến sự cố thành eval; đo thời gian của người.
