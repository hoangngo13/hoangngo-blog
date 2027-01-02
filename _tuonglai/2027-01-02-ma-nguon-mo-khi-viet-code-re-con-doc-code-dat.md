---
title: "Mã nguồn mở khi viết code thì rẻ mà đọc code vẫn đắt: năm 2026 nhìn từ phía maintainer"
date: 2027-01-02 07:00:00 +0700
topic: "Mã nguồn mở"
summary: "Gần như mọi phần mềm hôm nay đứng trên mã nguồn mở, và AI agent cũng vậy. Bài này đọc lại chuyện curl bỏ bug bounty rồi lại ngập báo cáo tốt, khảo sát của Linux Foundation, các công cụ mới của GitHub và một mô hình kinh tế về vibe coding, để xem năm 2026 đã đổi gì với những người giữ nền móng đó."
sources:
  - title: "the end of the curl bug-bounty"
    author: "Daniel Stenberg"
    site: "daniel.haxx.se"
    date: "26/01/2026"
    url: "https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/"
  - title: "High-Quality Chaos"
    author: "Daniel Stenberg"
    site: "daniel.haxx.se"
    date: "22/04/2026"
    url: "https://daniel.haxx.se/blog/?p=29657"
  - title: "New LF Research Survey Shows Generative AI Cuts Open Source Coding Time in Half, but 25% of Incoming Pull Requests Are Considered AI Slop"
    author: "LF Research"
    site: "The Linux Foundation"
    date: "20/10/2026"
    url: "https://www.linuxfoundation.org/press/new-lf-research-survey-shows-generative-ai-cuts-open-source-coding-time-in-half-but-25-of-incoming-pull-requests-are-considered-ai-slop"
  - title: "Navigating Open Source Software Development in the Generative AI Era: Balancing Velocity and Community Health"
    author: "Hilary Carter"
    site: "The Linux Foundation"
    date: "26/10/2026"
    url: "https://www.linuxfoundation.org/blog/navigating-open-source-software-development-in-the-generative-ai-era-balancing-velocity-and-community-health"
  - title: "AI slop is piling up highest on the biggest open-source projects"
    author: "Mirko Zorz"
    site: "Help Net Security"
    date: "26/10/2026"
    url: "https://helpnetsecurity.com/2026/10/26/linux-foundation-open-source-ai-slop"
  - title: "Welcome to the Eternal September of open source. Here's what we plan to do for maintainers"
    author: "Ashley Wolf"
    site: "The GitHub Blog"
    date: "12/02/2026"
    url: "https://blog.github.com/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/"
  - title: "New repository settings for configuring pull request access"
    author: "GitHub"
    site: "GitHub Changelog"
    date: "13/02/2026"
    url: "https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/"
  - title: "How pull request limits are cutting down the noise"
    author: "Camilla Moraes, Ashley Wolf"
    site: "The GitHub Blog"
    date: "18/06/2026"
    url: "https://github.blog/open-source/maintainers/how-pull-request-limits-are-cutting-down-the-noise/"
  - title: "AI 'Vibe Coding' Threatens Open Source as Maintainers Face Crisis"
    author: "Steef-Jan Wiggers"
    site: "InfoQ"
    date: "24/02/2026"
    url: "https://infoq.com/news/2026/02/ai-floods-close-projects"
  - title: "AI Usage Policy (AI_POLICY.md)"
    author: "Ghostty"
    site: "GitHub"
    date: "bản đọc ngày 02/01/2027"
    url: "https://raw.githubusercontent.com/ghostty-org/ghostty/main/AI_POLICY.md"
  - title: "Vibe Coding Kills Open Source"
    author: "Miklós Koren, Gábor Békés, Julian Hinz, Aaron Lohmann"
    site: "arXiv 2601.15494"
    date: "21/01/2026"
    url: "https://arxiv.org/abs/2601.15494"
---

Hai bài cuối năm của mục Future hỏi AI có giúp giao phần mềm nhanh hơn không, và code AI viết có để lại nợ kỹ thuật không. Bài này nhìn xuống tầng thấp hơn: **mã nguồn mở**, thứ mà gần như mọi sản phẩm, và gần như mọi agent viết code, đều dựa vào. Một agent dựng ứng dụng trong vài phút được là vì nó ghép lại hàng trăm thư viện do người khác viết và giữ gìn.

Năm 2026 là năm những người giữ các thư viện đó (maintainer) lên tiếng nhiều nhất về AI. Câu tóm gọn nhất thuộc về Ashley Wolf, giám đốc chương trình mã nguồn mở của GitHub, trong bài ngày 12/02/2026: "The cost to create has dropped but the cost to review has not." Viết một pull request (PR), một issue hay một báo cáo lỗ hổng giờ gần như không tốn gì. Đọc và đánh giá chúng vẫn tốn nguyên giờ của một con người.

Bài này đi qua bốn lớp: một dự án cụ thể (curl), một khảo sát rộng (Linux Foundation), phản ứng của các dự án và của nền tảng (GitHub), và một lập luận kinh tế về lâu dài.

## curl: từ "ngập rác" đến "hỗn loạn chất lượng cao" trong ba tháng

curl là công cụ truyền dữ liệu qua mạng có mặt trong rất nhiều hệ điều hành và thiết bị. Dự án mở chương trình bug bounty (trả thưởng cho người báo lỗ hổng) trên HackerOne từ tháng 4/2019.

Ngày 26/01/2026, người đứng đầu dự án là Daniel Stenberg viết bài thông báo đóng chương trình từ ngày 31/01/2026. Các con số trong bài:

- Suốt thời gian chạy, chương trình xác nhận **87** lỗ hổng và trả hơn **100.000 USD** tiền thưởng, trong nhiều năm do dự án Internet Bug Bounty chi trả.
- Những năm trước, hơn **15%** báo cáo được xác nhận là lỗ hổng thật. Từ năm 2025, tỉ lệ đó tụt xuống **dưới 5%**.
- Số báo cáo tăng vọt trong bốn quý gần nhất, trong khi các chương trình trả thưởng tương tự của Ruby, Node và Rails thì đi ngang hoặc giảm nhẹ.

Lý do Stenberg nêu: báo cáo "slop" (rác do AI sinh ra, trông có vẻ hợp lý nhưng sai) bùng nổ năm 2025; ngay cả báo cáo không rõ là AI viết cũng kém hơn; thời gian và sức lực để phân loại và bác bỏ chúng quá lớn. Đội curl nghi chính tiền thưởng đã hút phần lớn tiếng ồn. Họ cân nhắc thu phí nộp báo cáo nhưng bỏ ý đó vì khó thanh toán quốc tế và sợ làm nản người báo cáo thật. Từ đó, báo cáo lỗ hổng đi qua tính năng báo cáo riêng tư của GitHub hoặc email cho đội bảo mật, không còn tiền thưởng. Bài cũng ghi một điểm đáng chú ý: PR thì ít thành vấn đề hơn, vì test tự động, công cụ quét và CI lọc được phần lớn đóng góp kém.

Phần bất ngờ đến ba tháng sau. Trong bài "High-Quality Chaos" (22/04/2026), Stenberg viết rằng dự án đã quay lại nhận báo cáo qua HackerOne từ tháng 3, và tình hình đã đảo chiều:

- "The slop situation is not a problem anymore."
- Gần như mọi báo cáo đều có dùng AI ở mức nào đó, dù người báo cáo ít khi nói dùng công cụ gì. Dự án không quan tâm công cụ nào.
- Tần suất báo cáo gần đây **gấp khoảng đôi năm 2025**, mà năm 2025 đã gấp hơn đôi các năm trước.
- Tỉ lệ được xác nhận là lỗ hổng đã trở lại, và vượt, mức năm 2024, khoảng **15 đến 16%**.
- curl có thể công bố "closer to 50" lỗ hổng trong năm 2026, một kỷ lục.

Nhưng Stenberg không coi đây là tin vui trọn vẹn. Việc tồn đọng của maintainer sẽ nặng hơn, kẻ tấn công cũng có thể dùng cùng công cụ để tìm lỗi trước khi dự án kịp vá, và người dùng phải cập nhật nhiều hơn. Stenberg dẫn một cuộc thăm dò không chính thức trên Mastodon cho thấy Apache httpd, BIND, Firefox, git, glibc và nhân Linux cũng gặp xu hướng tương tự. Câu kết: "We are up for a bumpy ride."

Nhận định của người viết: chuyện curl đáng đọc kỹ vì nó cho thấy vấn đề không phải là AI tốt hay AI dở. Khi AI dở, maintainer ngập trong rác. Khi AI giỏi lên, maintainer ngập trong việc thật. Cả hai trường hợp đều dồn về **cùng một điểm nghẽn: số giờ review của một nhóm người nhỏ**.

## Khảo sát của Linux Foundation: một phần tư PR là rác, và người giữ dự án lớn mệt nhất

Ngày 20/10/2026, LF Research (bộ phận nghiên cứu của Linux Foundation, với tài trợ của Red Hat và hỗ trợ của Futurewei, OpenSSF, LF AI & Data) công bố báo cáo về phát triển mã nguồn mở thời AI tạo sinh. Theo Help Net Security (26/10/2026), khảo sát có 234 người đóng góp và maintainer; "dự án lớn" là dự án có hơn 50 người đóng góp. Các con số dưới đây lấy từ thông cáo báo chí và bài blog của Hilary Carter, phó chủ tịch cấp cao về nghiên cứu của Linux Foundation (26/10/2026).

Về khối lượng và chất lượng:

- **59%** maintainer thấy lượng đóng góp tăng từ khi có AI tạo sinh, **69%** ở dự án lớn (thông cáo).
- Maintainer **ước tính** khoảng **25%** PR gửi đến là "AI slop" chất lượng thấp, **31%** ở dự án lớn. Đây là con số ước tính của người trả lời, không phải đếm thật.
- **64%** maintainer dự án lớn nói đóng góp có AI hỗ trợ làm chu kỳ review dài ra (blog).
- Ở dự án lớn, **kiệt sức** (burnout) đã thay chất lượng code thành mối lo số một. Dự án nhỏ vẫn lo chất lượng code nhất (Help Net Security).

Về mặt tích cực:

- **71%** maintainer đồng ý AI làm việc tham gia mã nguồn mở dễ hơn.
- Người dùng AI nói thời gian làm nhiều loại việc giảm đáng kể, nhiều nhất là viết code. Thông cáo và bài blog ghi hai con số khác nhau cho việc viết code (52% và 58%), nên mình chỉ ghi là "khoảng một nửa". **21%** nói việc rất phức tạp lại tốn nhiều thời gian hơn khi dùng AI.
- **77%** maintainer tự dùng AI để tóm tắt logic, bắt bug và quét lỗ hổng.

Về niềm tin và chính sách:

- **53%** maintainer không đồng ý rằng AI đã làm niềm tin trong cộng đồng tốt lên, chỉ **12%** đồng ý.
- **61%** người đóng góp nói họ review kỹ từng dòng và test đầy đủ code AI viết trước khi gửi; **5%** gần như không review.

Chính sách của các dự án về đóng góp có AI hỗ trợ chia như sau:

- {: style="--v:35"} Có chính sách cho phép **35%**
- {: style="--v:32"} Không có, không định có **32%**
- {: style="--v:23"} Đang định soạn **23%**
- {: style="--v:10"} Cấm hẳn **10%**
{: .bars style="--max:100"}

Hình 1. Chính sách của các dự án mã nguồn mở về đóng góp có AI hỗ trợ. Nguồn: Linux Foundation, blog của Hilary Carter, 26/10/2026.
{: .caption}

Trong các chính sách đã có, **76%** bắt người đóng góp tự chịu trách nhiệm test và review từng dòng, và **76%** bắt khai báo có dùng AI. Linux Foundation khuyên không cấm hẳn mà viết chính sách rõ ràng, yêu cầu khai báo theo một quy ước thống nhất, như dòng `Assisted-by:` trong commit mà nhân Linux dùng, và đầu tư vào việc kèm cặp người mới. Mark Collier của Linux Foundation tóm ý đó trong thông cáo: "investment in AI tools must go hand in hand with investment in maintainers, mentorship and trust."

## Các dự án tự vệ thế nào

Trước khi có khảo sát, nhiều dự án đã tự đặt luật. InfoQ (Steef-Jan Wiggers, 24/02/2026) tổng hợp vài cách làm tiêu biểu, và chính sách AI của Ghostty (một terminal mã nguồn mở) vẫn đang công khai trong kho code.

| Dự án | Cách làm | Nguồn |
|---|---|---|
| curl | Bỏ tiền thưởng cho báo cáo lỗ hổng, cấm và công khai người gửi rác | Stenberg, 26/01/2026 |
| Ghostty | Bắt khai báo công cụ AI và mức dùng; người gửi phải tự giải thích được code; gửi rác thì vào danh sách công khai bị chặn | AI_POLICY.md |
| tldraw | Tự động đóng mọi PR từ bên ngoài | InfoQ |
| Gentoo, NetBSD | Cấm đóng góp do AI tạo | InfoQ |
| Apache | Khuyến nghị thẻ `Generated-by:` trong đóng góp | InfoQ |

Bảng 1. Một số cách các dự án mã nguồn mở xử lý đóng góp do AI tạo. Tổng hợp từ các nguồn ghi trong bảng.
{: .caption}

Mấy câu của người trong cuộc nói rõ tinh thần. Mitchell Hashimoto, người tạo Ghostty, theo InfoQ: "This is not an anti-AI stance. This is an anti-idiot stance." Chính sách của Ghostty cũng ghi rằng bản thân Ghostty được viết với nhiều trợ giúp của AI, và maintainer được tự do dùng AI; luật chặt chỉ áp cho người ngoài, vì có quá nhiều người dùng AI mà thiếu hiểu biết. Steve Ruiz của tldraw đặt câu hỏi ngược, theo InfoQ: "If writing the code is the easy part, why would I want someone else to write it?" Stefan Prodan của Flux CD nói thẳng hơn: "AI slop is DDOSing OSS maintainers".

Câu của Ruiz đáng dừng lại. Lâu nay, một PR từ người lạ có giá trị vì người đó bỏ công sức viết code. Khi code rẻ, thứ có giá trị trong một đóng góp chuyển sang chỗ khác: **hiểu bài toán, chịu trách nhiệm với thay đổi, và ở lại để sửa khi có vấn đề**. Chính sách của Ghostty thật ra đang đo đúng mấy thứ đó: bạn có giải thích được code của mình không, bạn có nói thật mình đã dùng gì không.

## Nền tảng vào cuộc: GitHub thêm van điều tiết

GitHub là nơi phần lớn các cuộc tranh luận này diễn ra, và cũng là nơi tự làm ra công cụ tạo PR bằng AI. InfoQ ghi lời Prodan rằng các nền tảng "have no incentive to stop it". Năm 2026, GitHub trả lời bằng một loạt công cụ.

Trong bài "Eternal September" (12/02/2026), Ashley Wolf mượn một hình ảnh từ Usenet: ngày xưa mỗi tháng 9 có một đợt sinh viên mới vào và cộng đồng kiên nhẫn dạy họ luật chơi, cho tới khi người mới đổ vào liên tục và tháng 9 "không bao giờ kết thúc". Mã nguồn mở bây giờ cũng vậy, chỉ khác là thứ đổ vào không ngừng là khối lượng đóng góp. Bài nêu các việc đã làm và định làm:

- **Đã có** (changelog 13/02/2026): trong Settings > General > Features, chủ kho có thể tắt hẳn pull request, hoặc chỉ cho người có quyền ghi tạo PR mới, trong khi ai cũng vẫn xem và bình luận được.
- **Đang tìm hiểu**: chỉ cho mở PR khi đã có issue liên quan; công cụ phân loại đóng góp theo hướng dẫn của dự án (như file CONTRIBUTING.md); hiển thị "tín hiệu tin cậy" của người đóng góp, kể cả đóng góp không phải code.

Ngày 18/06/2026, Camilla Moraes và Ashley Wolf giới thiệu **giới hạn PR**: mỗi người không có quyền ghi chỉ được mở tối đa một số PR cùng lúc trong một kho, PR do Copilot hay agent khác mở cũng tính vào, còn người đáng tin được đưa vào danh sách miễn. Bài cho một con số về quy mô: tháng 1/2023, mỗi tháng có khoảng **25 triệu** PR được merge trên GitHub; hiện tại là hơn **90 triệu**, gấp khoảng 3,6 lần. Nicholas Tindle của AutoGPT nói, theo bài: "Knowing that someone hasn't just opened 5–10 pull requests that are slop makes it much easier to want to look." Các bước tiếp theo GitHub nêu là lưu trữ PR, giới hạn issue, tự động tin cậy người đã từng được merge, và phát hiện người mở PR hàng loạt trên nhiều kho.

Nhận định của người viết: hướng đi của GitHub cho thấy một điều khá lạ với văn hoá mã nguồn mở. Suốt nhiều năm, mục tiêu là hạ rào cản để ai cũng đóng góp được. Giờ nền tảng lớn nhất phải xây lại rào, có điều chỉnh được, vì khi gửi đóng góp gần như miễn phí thì **sự chú ý của maintainer** trở thành tài nguyên phải phân phối. Bài của GitHub cũng tự nhắc: "walls don't build communities." Cái khó là làm rào mà không đuổi mất người mới thật sự.

## Lớp sâu hơn: nếu agent dùng mã nguồn mở mà không ai ghé thăm

Các phần trên nói về thứ đổ vào quá nhiều. Bài báo "Vibe Coding Kills Open Source" của Miklós Koren, Gábor Békés, Julian Hinz và Aaron Lohmann (arXiv, 21/01/2026) nói về thứ có thể **biến mất**.

Các tác giả xây một mô hình kinh tế. "Vibe coding" ở đây là khi một agent dựng phần mềm bằng cách chọn và ghép các thư viện mã nguồn mở, thường mà người dùng không đọc tài liệu, không báo bug, không trao đổi với maintainer. Vibe coding làm năng suất tăng vì dùng lại code có sẵn rẻ hơn. Nhưng nó cũng làm yếu đi chính sự tương tác trực tiếp mà nhiều maintainer dựa vào để có thu nhập và động lực. Nếu mã nguồn mở chỉ được "trả công" qua kênh tương tác đó, thì vibe coding càng lan rộng, càng ít người mở dự án mới và chia sẻ code, và số lượng, chất lượng mã nguồn mở đều giảm.

1. **Agent ghép thư viện** Người dùng có phần mềm nhanh hơn, không cần đọc tài liệu.
2. **Ít người ghé thăm** Ít lượt đọc tài liệu, ít báo bug, ít trao đổi với maintainer.
3. **Maintainer nhận ít hơn** Thu nhập và động lực gắn với tương tác giảm theo.
4. **Nguồn code mỏng đi** Ít dự án mới, ít chia sẻ, chất lượng giảm, agent có ít thứ tốt để ghép.
{: .flow .loop}

Hình 2. Vòng lặp mà Koren và cộng sự mô tả. Tự vẽ theo bài báo.
{: .caption}

Kết luận của bài báo: dù năng suất tăng, phúc lợi chung có thể giảm, và muốn giữ mã nguồn mở ở quy mô hiện tại thì phải đổi lớn cách trả công cho maintainer. Cần nói rõ đây là một mô hình lý thuyết, không phải đo đạc, và nó giả định mã nguồn mở chỉ được trả công qua tương tác trực tiếp. Trên thực tế nhiều dự án còn sống nhờ công ty tài trợ hay trả lương cho maintainer.

Nhận định của người viết: mô hình này và chuyện curl, khảo sát Linux Foundation nhìn vào hai mặt của cùng một đồng xu. Một mặt là **quá nhiều** đóng góp kém chất lượng đổ vào. Mặt kia là **quá ít** sự quan tâm thật quay lại. Cả hai đều làm cái giá của việc giữ một dự án tăng lên, trong khi phần thưởng thì không tăng.

## Điều này nói gì về tương lai của ngành phần mềm

Phần này là nhận định của người viết, rút từ các nguồn trên.

**Review là điểm nghẽn, ở mọi tầng.** [Bài 30/12]({{ '/future/viet-code-nhanh-hon-giao-phan-mem-co-nhanh-hon/' | relative_url }}) cho thấy trong công ty, code tăng nhanh hơn nhiều so với phần mềm được giao. Mã nguồn mở là phiên bản công khai và khắc nghiệt hơn của cùng chuyện đó: người review không phải đồng nghiệp được trả lương, mà là tình nguyện viên, và người gửi là bất kỳ ai trên internet.

**Xuất xứ của code trở thành một phần của code.** Dòng `Assisted-by:` của nhân Linux, thẻ `Generated-by:` của Apache, yêu cầu khai báo của Ghostty và 76% chính sách trong khảo sát Linux Foundation đều đi về một hướng: ghi lại ai, hay cái gì, đã tạo ra thay đổi. Mình đoán quy ước này sẽ lan từ mã nguồn mở sang code nội bộ của công ty, vì ở đó người ta cũng cần biết phải hỏi ai khi một thay đổi hỏng.

**Giá trị của một người đóng góp chuyển sang sự hiểu biết và trách nhiệm.** Khi agent viết được code, người được các dự án chào đón là người hiểu bài toán, giải thích được thay đổi và ở lại để sửa. Đó cũng là kỹ năng khó tự động hoá nhất, và nó nối với câu hỏi của [bài 29/12]({{ '/future/bac-thang-dau-tien-cua-nghe-phan-mem/' | relative_url }}) về người mới vào nghề: đóng góp cho mã nguồn mở từng là một bậc thang tốt, và bậc thang đó vẫn còn, nhưng chỉ với người dùng AI như một công cụ chứ không như người viết thay.

**Công ty dùng mã nguồn mở cần coi maintainer là hạ tầng.** Nếu agent của bạn ghép hàng trăm thư viện mỗi ngày, thì sức khoẻ của những dự án đó là rủi ro của bạn. Đó là điều Linux Foundation nói khi gắn đầu tư vào AI với đầu tư vào maintainer, và là điều mô hình của Koren cảnh báo nếu không ai trả công.

**Chuyện chưa ngã ngũ.** Chỉ trong bốn tháng đầu năm 2026, curl đi từ ngập rác đến ngập báo cáo tốt. Một năm nữa, bức tranh có thể khác hẳn lần nữa. Những con số trong bài này nên được đọc như ảnh chụp của một năm chuyển tiếp, không phải xu hướng cố định.

## Checklist thực hành

- [ ] Trước khi gửi PR có AI hỗ trợ cho một dự án mã nguồn mở, đọc file CONTRIBUTING và chính sách AI của dự án (nếu có), và làm đúng yêu cầu khai báo.
- [ ] Chỉ gửi thay đổi bạn tự giải thích được, từng dòng, mà không cần hỏi lại AI. Chạy test và CI của dự án ở máy mình trước.
- [ ] Ưu tiên một PR nhỏ gắn với issue đã được maintainer đồng ý, thay vì nhiều PR tự phát cùng lúc.
- [ ] Nếu bạn là maintainer: viết một chính sách AI ngắn (cho phép hay không, khai báo thế nào, ai chịu trách nhiệm test), thay vì để trống như 32% dự án trong khảo sát.
- [ ] Nếu kho của bạn ở trên GitHub, xem lại các thiết lập PR (chỉ cho người có quyền ghi, giới hạn số PR mở cùng lúc, danh sách miễn cho người quen) và chọn mức hợp với dự án.
- [ ] Giữ test tự động và CI đủ chặt để lọc đóng góp kém trước khi tới lượt người review, như curl nói đã giúp họ với PR.
- [ ] Trong công ty: thêm quy ước ghi xuất xứ cho commit có AI hỗ trợ (ví dụ một dòng trailer như `Assisted-by:`), để sau này biết thay đổi đến từ đâu.
- [ ] Liệt kê các thư viện mã nguồn mở quan trọng nhất mà sản phẩm và agent của bạn dựa vào, rồi xem dự án nào đang có ít maintainer và đội bạn có thể đỡ bằng cách nào: báo bug có chất lượng, gửi bản vá, hoặc tài trợ.
