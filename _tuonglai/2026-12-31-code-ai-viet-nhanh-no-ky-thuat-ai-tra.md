---
title: "Code AI viết nhanh, nợ kỹ thuật ai trả? Những gì đã đo được về chất lượng code thời AI"
date: 2026-12-31 07:00:00 +0700
topic: "Chất lượng phần mềm"
summary: "Bài hôm qua hỏi AI có giúp giao phần mềm nhanh hơn không. Bài này hỏi mặt còn lại: code do AI viết có bền không, và ai sẽ trả phần nợ kỹ thuật nó để lại. Bài đọc kỹ một nghiên cứu hơn 300.000 commit, các báo cáo của GitClear, SIG, Veracode, CodeRabbit và Sonar, để tách điều đã đo được khỏi điều người ta đoán."
sources:
  - title: "Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild"
    author: "Yue Liu, Ratnadira Widyasari, Yanjie Zhao, Ivana Clairine Irsan, Junkai Chen, David Lo"
    site: "arXiv"
    date: "13/10/2026"
    url: "https://arxiv.org/abs/2603.28592"
  - title: "State of Software 2026"
    author: "Software Improvement Group"
    site: "Software Improvement Group"
    date: "09/06/2026"
    url: "https://www.softwareimprovementgroup.com/publications/state-of-software-2026/"
  - title: "Your AI coding spend bought 25% more output. Duplication rose 81%."
    author: "Steve Fenton"
    site: "The New Stack"
    date: "14/09/2026"
    url: "https://thenewstack.io/ai-coding-duplication-rose/"
  - title: "Our new report: AI code creates 1.7x more problems"
    author: "David Loker"
    site: "CodeRabbit"
    date: "17/12/2025"
    url: "https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report"
  - title: "2025 GenAI Code Security Report"
    author: "Veracode"
    site: "Veracode"
    date: "30/07/2025"
    url: "https://www.veracode.com/genai-code-security-report"
  - title: "2026 GenAI Code Security Report (infographic)"
    author: "Veracode"
    site: "Veracode"
    date: "2026"
    url: "https://www.veracode.com/wp-content/uploads/2026-GenAI-Report-Infographic.pdf"
  - title: "State of Code Developer Survey report 2026"
    author: "Sonar"
    site: "Sonar"
    date: "2026"
    url: "https://www.sonarsource.com/state-of-code-developer-survey-report.pdf"
  - title: "CodeRabbit Survey Finds AI Is Producing Code Faster Than Humans Can Validate It"
    author: "SD Times"
    site: "SD Times"
    date: "11/2026"
    url: "https://sdtimes.com/coderabbit-survey-finds-ai-is-producing-code-faster-than-humans-can-validate-it/"
---

Bài hôm qua kết luận rằng AI làm khâu **viết** code nhanh lên rất nhiều, còn khâu **giao** phần mềm tăng chậm hơn hẳn. Bài hôm nay nhìn sang câu hỏi thứ hai mà nhiều đội chỉ nhận ra sau vài tháng: phần code viết nhanh đó có bền không? Nếu mỗi tuần đội của bạn merge gấp đôi số dòng code, thì một năm sau ai sẽ đọc, sửa và chịu trách nhiệm cho chúng?

Nợ kỹ thuật (technical debt) là cách gọi phần việc "nợ lại" khi chọn cách làm nhanh hôm nay: code trùng lặp, cấu trúc rối, lỗi tiềm ẩn. Nợ không làm hệ thống ngừng chạy ngay, nhưng lãi của nó là thời gian sửa đổi về sau. Dưới đây là những gì các nghiên cứu và báo cáo gần đây đo được, kèm giới hạn của từng nguồn.

## Nghiên cứu quy mô lớn: hơn 300.000 commit do AI viết trên GitHub

Nhóm của Yue Liu và David Lo (bản sửa đổi ngày 13/10/2026 trên arXiv, phần lớn tác giả ở Singapore Management University) làm một việc khá thẳng: tìm các commit trên GitHub có dấu vết rõ ràng là do công cụ AI viết, rồi chạy công cụ phân tích tĩnh trước và sau mỗi commit để xem commit đó thêm vào vấn đề gì.

Cách họ làm, theo bài báo:

1. **Gom dữ liệu** Push event trên GitHub từ 01/2024 tới 03/2026, repo từ 100 sao, code Python, JavaScript hoặc TypeScript.
2. **Nhận diện AI** Chỉ dựa vào dấu vết rõ trong Git: tài khoản bot, tên và email tác giả, dòng `Co-authored-by`.
3. **Đo vấn đề** Chạy ESLint, Pylint và Semgrep, chỉ tính vấn đề nằm trên dòng mà commit thay đổi.
4. **Theo dõi** Kiểm tra vấn đề đó còn tồn tại ở phiên bản mới nhất của repo hay không.
{: .flow}

Hình 1. Cách nghiên cứu "Debt Behind the AI Boom" đo nợ kỹ thuật của commit do AI viết. Tự vẽ theo mô tả của bài báo.
{: .caption}

Kết quả chính, theo bài báo:

- Bộ dữ liệu có **302.579 commit** do AI viết trong **6.299 repo**.
- Các commit này đưa vào **484.366 vấn đề**, ở 62,6% số repo, nhưng chỉ ở 9,1% số commit. Nghĩa là phần lớn commit sạch, còn vấn đề tập trung ở một phần nhỏ.
- Phân theo loại: **89,3%** là code smell (dấu hiệu code khó bảo trì, như bắt lỗi quá rộng, biến không dùng), **6,0%** là lỗi về tính đúng (như dùng biến chưa khai báo), **4,7%** là vấn đề bảo mật (như path traversal, chạy tiến trình con, câu SQL thô).
- Tỉ lệ commit đưa vào ít nhất một vấn đề dao động từ 7,5% tới 14,8% tuỳ công cụ.

Chi tiết đáng chú ý nhất là chuyện **nợ có được trả hay không**. Theo bài báo, code smell được sửa nhiều hơn một chút so với số được thêm vào, tức đội ngũ vẫn dọn dẹp loại này. Nhưng với lỗi tính đúng và lỗi bảo mật thì ngược lại: số được thêm vào nhiều hơn số được sửa, riêng bảo mật thì khoảng **1,5 lần**. Và **22,7%** số vấn đề được theo dõi vẫn còn nằm trong code ở phiên bản mới nhất, kể cả những vấn đề đã hơn 9 tháng tuổi. Tới tháng 2/2026, tổng số vấn đề còn tồn tại đã vượt 100.000.

Các tác giả tự nêu giới hạn rõ ràng, và chúng quan trọng:

- **Không có nhóm so sánh là người.** Nghiên cứu không đo commit do người viết thuần tuý, nên không nói được AI tệ hơn hay tốt hơn người. Nó chỉ cho thấy nợ do AI để lại có thật và không tự biến mất.
- Chỉ thấy commit có dấu vết AI rõ; công việc có AI trợ giúp mà không để lại dấu vết thì bị bỏ sót.
- Phân tích tĩnh có báo động giả (kiểm tra thủ công cho thấy độ chính xác khoảng 85,9%), và không đo được nợ về kiến trúc, tài liệu hay test.

## So với code do người viết: các báo cáo của nhà cung cấp

Những nguồn có so sánh trực tiếp AI với người trong bài này đều đến từ công ty bán công cụ liên quan, nên cần đọc kèm dấu hỏi.

**CodeRabbit** (bán công cụ review code bằng AI) phân tích 470 pull request mã nguồn mở, 320 cái có dấu hiệu AI đồng tác giả và 150 cái được coi là chỉ do người viết. Theo bài blog ngày 17/12/2025 của David Loker, PR có AI trung bình có 10,83 vấn đề so với 6,45 ở PR của người, tức khoảng **1,7 lần**. Tỉ lệ khác nhau nhiều theo loại:

- {: style="--v:8"} Hiệu năng (I/O thừa) **8**
- {: style="--v:3"} Khả năng đọc **3**
- {: style="--v:2.74"} Bảo mật (tối đa) **2,74**
- {: style="--v:2"} Xử lý lỗi và ngoại lệ **2**
- {: style="--v:1.75"} Logic và tính đúng **1,75**
{: .bars style="--max:8"}

Hình 2. Số vấn đề ở PR có AI so với PR của người, tính bằng lần. Nguồn: CodeRabbit, 17/12/2025. Số "8", "3" và "2" là các mức "khoảng 8 lần", "hơn 3 lần" và "gần 2 lần" mà bài viết nêu.
{: .caption}

Báo cáo cũng ghi rằng không có loại lỗi nào chỉ AI mới mắc: người và AI mắc cùng kiểu lỗi, AI mắc nhiều hơn. Giới hạn: mẫu nhỏ, nhãn "người" chỉ là suy đoán (có thể vẫn có AI trợ giúp), và chỉ là mã nguồn mở.

**Software Improvement Group (SIG)**, công ty đo chất lượng phần mềm cho doanh nghiệp, trong báo cáo State of Software 2026 (09/06/2026) nói rằng, theo dữ liệu Java quý 1/2026 của họ, code do AI viết kém bảo trì hơn code của người, và khoảng cách rộng ra khi hệ thống lớn lên. Trong một thí nghiệm 16 dự án, code AI có số vi phạm rủi ro bảo mật khoảng gấp đôi code của người (SIG tự nhận mẫu nhỏ). SIG cũng chấm ba hệ thống được AI xây gần như toàn bộ, theo thang 1 tới 5 sao với mức khuyến nghị về bảo trì là 3,5:

| Hệ thống | Cách xây | Bảo trì | Kiến trúc |
|---|---|---|---|
| Trình duyệt thử nghiệm | Chỉ agent | 1,1 | 2,2 |
| Trình biên dịch C | Một đội agent tự chạy | 1,9 | 2,4 |
| Trợ lý mã nguồn mở | Có người tham gia vòng lặp | 3,1 | 4,4 |

Bảng 1. Điểm bảo trì và kiến trúc (trên 5) của ba hệ thống do AI xây. Nguồn: SIG, State of Software 2026.
{: .caption}

Ba điểm dữ liệu không đủ để kết luận chắc, nhưng hướng của chúng khớp với trực giác: hệ thống có người giữ vai trò định hướng và review có điểm cao hơn hẳn hệ thống để agent tự chạy.

**GitClear** nhìn ở cấp xu hướng. Theo bài của Steve Fenton trên The New Stack (14/09/2026), báo cáo "Maintainability Gap" của GitClear phân tích 623 triệu thay đổi từ 2023 tới 2026: số khối code trùng lặp tăng 81% (từ 40,3 lên 73,0 trên mỗi triệu dòng thay đổi), còn tỉ lệ dòng được di chuyển, một dấu hiệu của refactoring, giảm từ 21% năm 2022 xuống 3,8% năm 2026. Fenton giải thích vì sao trùng lặp đáng lo: các bản sao của cùng một ý tưởng dần lệch nhau và sinh ra những lỗi "đập chuột", sửa chỗ này lại mọc chỗ khác. Bài là ý kiến cá nhân và không giải thích cách GitClear định nghĩa các chỉ số, nên hãy coi đây là tín hiệu xu hướng hơn là số đo chính xác.

## Bảo mật: code chạy được không có nghĩa là an toàn

**Veracode** (bán công cụ kiểm tra bảo mật) cho hơn 100 mô hình làm các bài viết code bằng Java, Python, C# và JavaScript, rồi kiểm tra theo OWASP Top 10. Theo trang báo cáo năm 2025 (30/07/2025), **45%** mẫu code có lỗ hổng; Java tệ nhất với 72%, Python 38%. Lỗ hổng XSS bị bỏ sót ở 86% số mẫu liên quan. Điều đáng để ý hơn con số: Veracode nói mô hình mới hơn viết code chạy đúng tốt hơn hẳn, nhưng độ an toàn thì gần như đứng yên, bất kể kích thước mô hình.

Bản infographic năm 2026 của Veracode nói cú pháp gần như đã "được giải" ở mức 99,9%, nhưng **44%** bài vẫn cho ra code có lỗ hổng rủi ro, và tỉ lệ này "gần như không nhúc nhích" từ khi nghiên cứu bắt đầu. Mô hình lớn, vừa và nhỏ có tỉ lệ đạt bảo mật gần nhau (53,3%, 51,3%, 51,1%); mô hình có suy luận đạt 56% so với 51% ở nhóm còn lại.

Ghép với nghiên cứu commit trên GitHub ở trên (lỗi bảo mật được thêm vào nhiều hơn được sửa), bức tranh khá nhất quán: AI ngày càng giỏi viết code **chạy được**, còn chuyện code **an toàn** vẫn phụ thuộc vào việc con người và công cụ kiểm tra có bắt được hay không.

## Nút thắt thật: hiểu và chịu trách nhiệm

Nếu code AI cần được kiểm tra kỹ, thì câu hỏi tiếp theo là: người ta có kiểm tra kỹ không?

Khảo sát của Sonar, công ty bán công cụ kiểm tra code (1.149 lập trình viên, thực hiện tháng 10/2025), cho thấy lập trình viên ước tính **42%** code của họ do AI viết hoặc hỗ trợ, so với 6% năm 2023. **96%** không hoàn toàn tin code AI đúng về chức năng, nhưng chỉ **48%** luôn kiểm tra code có AI trước khi commit. 38% nói review code AI tốn công hơn review code của đồng nghiệp, so với 27% nói ít hơn.

Khảo sát của LeadDev do CodeRabbit tài trợ (377 kỹ sư và quản lý ở Mỹ và châu Âu, thực hiện từ 29/09 tới 17/10/2026, theo SD Times) đi sâu hơn vào chuyện hiểu:

- {: style="--v:70"} Không hiểu hết code AI mà mình duyệt **70%**
- {: style="--v:68"} Người review không phải lúc nào cũng biết thay đổi nào cần soi kỹ hơn **68%**
- {: style="--v:47"} Dùng chính agent đã viết code để review nó **47%**
- {: style="--v:18"} Người review thường có đủ ngữ cảnh để đánh giá ảnh hưởng kiến trúc **18%**
- {: style="--v:14"} Có chuẩn review code AI rõ ràng, áp dụng nhất quán **14%**
{: .bars style="--max:100"}

Hình 3. Một số kết quả khảo sát LeadDev AI Code Review Report 2026. Nguồn: SD Times. Khảo sát do CodeRabbit tài trợ.
{: .caption}

Cũng trong khảo sát này, khi được hỏi ai chịu trách nhiệm cho hành vi của code trên production, 48% nói là người yêu cầu thay đổi, chỉ 14% nói là người duyệt. Michael Hill của LeadDev tóm lại rằng AI làm cho việc tạo code trở nên dồi dào và đẩy gánh nặng xuống khâu review (diễn đạt lại).

Cả hai khảo sát đều dựa trên lời tự khai và đều gắn với nhà cung cấp công cụ, nên con số cụ thể có thể lệch. Nhưng chúng cùng chỉ một khoảng trống: lượng code tăng nhanh hơn khả năng con người hiểu nó.

## Nhận định: nợ không biến mất, nó đổi người trả

Phần này là nhận định của người viết, dựa trên các nguồn trên.

**Nợ kỹ thuật thời AI rẻ để tạo ra, đắt để phát hiện.** Ngày trước, viết code tệ cũng tốn công, nên lượng code tệ bị giới hạn bởi tốc độ gõ của người. Giờ giới hạn đó không còn. Các báo cáo có so sánh với người đều cho thấy code AI nhiều vấn đề hơn, nhưng chúng đến từ nhà cung cấp, còn nghiên cứu commit trên GitHub thì không có nhóm so sánh. Điều mình thấy chắc hơn là AI viết **nhiều**, và phần nợ trong đó, nhất là lỗi bảo mật và lỗi tính đúng, không được trả kịp.

**Người trả nợ là người bảo trì, không phải người viết.** Khảo sát LeadDev cho thấy trách nhiệm đang mơ hồ: người yêu cầu, người duyệt, hay agent? Theo mình, trong vài năm tới, kỹ năng có giá của kỹ sư sẽ dời về phía "chủ sở hữu code": người hiểu một phần hệ thống đủ sâu để nói không với một thay đổi, và chịu trách nhiệm khi nó hỏng. Điều này nối với [bài 29/12 về người mới vào nghề]({{ '/future/bac-thang-dau-tien-cua-nghe-phan-mem/' | relative_url }}): nếu không ai được rèn khả năng đọc hiểu code sâu, thì sẽ thiếu người trả nợ.

**Kiểm tra tự động trở thành hạ tầng, không còn là tuỳ chọn.** Theo mình, các nguồn trên cùng gợi ý một hướng: linter, SAST, test và chuẩn review chạy trong CI cho mọi thay đổi, vì con người không thể đọc kỹ hết. Đây cũng là chỗ loạt "Formal methods từ đầu" ở mục AI Coding của blog có ích: khi code rẻ, thứ đắt là cách chứng minh nó đúng.

**Đừng để chính agent tự chấm bài mình.** Việc 47% người trả lời khảo sát LeadDev dùng chính agent đã viết code để review nó là điều mình thấy đáng lo nhất trong các số liệu. Một người review khác (người hoặc công cụ độc lập) có ích chính vì nó ít chia sẻ điểm mù với người viết hơn.

Cuối cùng, cũng như bài hôm qua, các con số ở đây sẽ đổi nhanh khi công cụ thay đổi. Câu hỏi bền hơn con số là: với mỗi dòng code đội mình merge, ai hiểu nó, cái gì kiểm tra nó, và ai sẽ sửa nó khi nó hỏng?

## Checklist thực hành

- [ ] Bật linter, phân tích tĩnh (như Semgrep) và quét bảo mật trong CI cho mọi PR, kể cả PR do agent tạo, và chặn merge khi có lỗi mức cao.
- [ ] Đánh dấu commit có AI tham gia (ví dụ dòng `Co-authored-by`) để sau này đo được nợ do AI để lại trong chính repo của mình.
- [ ] Mỗi quý, đếm số vấn đề bảo mật và lỗi tính đúng được thêm vào so với được sửa, thay vì chỉ đếm tổng số issue.
- [ ] Ghi rõ người chịu trách nhiệm cho mỗi phần hệ thống (ví dụ CODEOWNERS), và yêu cầu người đó duyệt thay đổi trong phần của mình.
- [ ] Không dùng cùng một agent vừa viết vừa review; nếu dùng AI để review, chọn công cụ hoặc cấu hình khác với công cụ đã viết.
- [ ] Viết chuẩn review cho code AI: lỗi và ngoại lệ được xử lý chưa, đầu vào được kiểm tra chưa, có đoạn nào trùng với code sẵn có không.
- [ ] Dành thời gian cố định cho refactoring, vì dữ liệu của GitClear cho thấy đây là việc đang bị bỏ quên.
- [ ] Khi đọc một báo cáo về chất lượng code AI, hỏi: có nhóm so sánh không, nhãn AI được xác định thế nào, và tác giả có bán công cụ giải đúng vấn đề đó không.
