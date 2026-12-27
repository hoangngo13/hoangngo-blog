---
title: "Tự động hoá thiết kế eval và hillclimbing với Claude"
original_title: "Automating eval design and hillclimbing with Claude"
author: "Lance Martin"
category: agents
date: 2026-09-28 10:00:00 +0700
original_read_time: "12 phút"
source_url: "https://claude.dev/blog/automating-eval-design-and-hillclimbing/"
summary: "Hai lệnh mới trong skill claude-api: /claude-api build-eval để thiết kế eval, và /claude-api hillclimb để cải thiện theo eval mà không tự lừa mình."
---

Eval cho biết app hoặc skill của bạn làm tốt tới đâu trên những task cụ thể, nhưng thiết kế eval và cải thiện theo nó mà **không tự lừa mình** thì khó. Skill `claude-api` thêm hai lệnh: `/claude-api build-eval` và `/claude-api hillclimb`.

## Thiết kế eval

Eval tốt có 4 đặc điểm:

1. **Task phản ánh production:** phân bố task khớp với điều bạn thật sự quan tâm, không chỉ thứ dễ sinh hay dễ chấm.
2. **Điểm tăng khi model mạnh hơn và nghĩ nhiều hơn.** Nếu không, có thể task mơ hồ hoặc grader lệch.
3. **Còn khoảng trống ở biên:** model tốt nhất ở effort cao nhất vẫn phải dưới 100% đáng kể. Task trượt ở mọi lần chạy có thể là bất khả thi hoặc mơ hồ.
4. **Phương sai giữa các lần chạy thấp.** Nguồn nhiễu: task mơ hồ, grader thiếu nhất quán, effort không đồng nhất, trạng thái môi trường còn sót có thể lộ đáp án.

**Lấy mẫu đối kháng:** đừng chọn case chỉ vì model hôm nay trượt nó (làm vậy chỉ đo kiểu lỗi của một model). Chọn case khó mà con người giải thích được, và dùng lỗi production (traffic, bug report, ticket). Đừng chỉ dựa vào traffic người dùng vì nó có thể nghiêng về case dễ.

## `/claude-api build-eval`

Claude phỏng vấn bạn, xây eval ngay trong codebase và dừng lại chờ bạn duyệt.

**Nguồn ví dụ, theo thứ tự ưu tiên:** transcript production (sau khi hỏi về lưu trữ và dữ liệu nhạy cảm), bug report và ticket, 5–10 case viết tay, case sinh từ codebase. Skill tạo một trang review mọi input để bạn xác nhận.

**Kiểm chứng grader:**

- **Check bằng code** (khớp chính xác, tập nhãn cố định, schema, test pass) khi output bị ràng buộc.
- **LLM-as-judge** khi output mở. Rubric nên là các **mệnh đề kiểm tra được**, không phải thang 1–5. Judge không nên là chính model đang được test. Khi so sánh, judge thấy hai output theo thứ tự ngẫu nhiên và không biết cái nào là baseline.

Đọc một mẫu transcript đã chấm trước khi tin grader.

**Check chẩn đoán:** chạy grader hai lần trên cùng output xem kết luận có đổi không; kiểm tra timeout, lỗi API, câu trả lời bị cắt; nếu baseline ≥ ~95% thì chuyển mục tiêu sang chi phí hoặc độ trễ.

## Hillclimbing

Hillclimbing là tinh chỉnh các "bề mặt" như effort, prompt, tham số. Chọn bề mặt:

- **Rẻ để lặp** (prompt và skill hơn là sửa lớn code harness).
- **Quy được trách nhiệm** (chỉ số gắn trực tiếp với bề mặt được sửa, ví dụ tỉ lệ trigger của skill).
- **Phạm vi rõ** (eval gần bão hoà hoặc yêu cầu mở thường bị chững). Chi phí là mục tiêu mặc định tốt ngay cả khi chất lượng đã bão hoà.

**Overfitting:** eval rò rỉ vào harness (ví dụ thêm tool OCR giúp benchmark nhưng không giúp production). Cách giảm: chia train/test; **không bao giờ dán nội dung case fail vào prompt**; giữ đáp án ngoài tầm với của model để tránh reward hacking.

## `/claude-api hillclimb`

Bạn chọn thứ được phép đổi: system prompt, skill, mô tả tool, model, effort và tham số API khác, hoặc code harness. Claude hỏi mục tiêu, chia eval ngẫu nhiên thành train và test, và kiểm tra nhiễu eval nhỏ hơn mức cải thiện nhỏ nhất bạn quan tâm.

Mỗi vòng, Claude đề xuất **một patch** nhắm vào một nguyên nhân gốc rồi chạy. Patch bị revert nếu train tăng mà test đứng yên (overfit) hoặc một trong hai giảm; chỉ giữ khi cả hai tăng. Chững 2–3 vòng thì Claude phân loại các lỗi train còn lại theo nguyên nhân để tìm bug eval, lỗi harness hay nhiễu. Kết quả cuối là phiên bản tốt nhất trên tập test, kèm khoảng tin cậy so với baseline. Nếu mức tăng nằm trong nhiễu, Claude khuyên **không merge**.

1. **Một patch** Nhắm vào đúng một nguyên nhân gốc.
2. **Chạy eval** Chấm lại trên cả tập train và tập test.
3. **Giữ hay revert** Giữ khi train và test cùng tăng, còn lại thì revert.
{: .flow .loop}

Hình 1. Một vòng của `/claude-api hillclimb`. Khi chững 2–3 vòng, Claude chuyển sang phân loại các lỗi còn lại. Tự vẽ theo mô tả trong bài gốc của Lance Martin.
{: .caption}

## Ví dụ

**Giảm chi phí** (benchmark hỗ trợ khách hàng nội bộ, 44 ticket: 30 để tìm kiếm, 14 giữ lại):

| Bước | Độ chính xác | Chi phí/ticket |
|---|---|---|
| Opus 4.8, effort high | 74,4% | 4,6¢ |
| Audit prompt, Opus 5.5 effort low | 87,8% | 1,9¢ |
| Sonnet 5 effort low | 88,9% | 1¢ |
| Thêm quy tắc routing và đối chiếu trần hoàn tiền | 98,9% | 1¢ |
| Tập held-out: 90,5% so với 78,6% ban đầu | | ~1/5 chi phí |

**Tăng hiệu năng** (skill `claude-api`, eval sinh từ docs): bắt đầu 66%; thêm 8 tính năng còn thiếu lên 74%; sửa bảng type C# và Java lên 77%; một bước "suy ngẫm" (phân loại lỗi mà không sửa) phát hiện Claude viết dạng API cũ, thêm bảng ánh xạ cũ → mới ở đầu skill lên 80%; các task không bao giờ cải thiện hoá ra do grader sai; cuối cùng ~88%.

- {: style="--v:66"} Ban đầu **66%**
- {: style="--v:74"} Thêm 8 tính năng còn thiếu **74%**
- {: style="--v:77"} Sửa bảng type C# và Java **77%**
- {: style="--v:80"} Thêm bảng ánh xạ API cũ sang mới **80%**
- {: style="--v:88"} Kết quả cuối **~88%**
{: .bars style="--max:100"}

Hình 2. Điểm eval của skill `claude-api` sau từng bước sửa. Nguồn: bài gốc của Lance Martin trên claude.dev, 28/09/2026.
{: .caption}

## Bắt đầu

```shell
claude update
```

```shell
/claude-api build-eval
/claude-api hillclimb
```

## Checklist thực hành

- [ ] Gom 10–30 case thật từ bug report/ticket làm eval đầu tiên.
- [ ] Rubric LLM-judge dạng mệnh đề kiểm tra được; judge khác model được test.
- [ ] Chạy grader 2 lần để kiểm tra độ ổn định.
- [ ] Luôn chia train/test; chỉ giữ patch tăng cả hai.
- [ ] Không dán case fail vào prompt.
