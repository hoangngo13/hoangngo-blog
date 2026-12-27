---
title: "Đường vào nghề FDE: ai được tuyển, phỏng vấn ra sao, và có nên đi đường này không"
date: 2026-12-25 07:00:00 +0700
redirect_from:
  - /tuong-lai-phan-mem/duong-vao-nghe-fde/
series: "FDE"
topic: "Nghề nghiệp"
summary: "Bài thứ ba của loạt FDE nhìn từ phía người muốn vào nghề: các công ty tuyển FDE từ những nguồn nào, họ tìm tố chất gì, buổi phỏng vấn khác phỏng vấn kỹ sư thường ở đâu, lương và lộ trình sau đó ra sao, và những câu nên tự hỏi trước khi nhận việc."
sources:
  - title: "How companies are building and scaling the FDE bench"
    author: "Santosh Iyer, Samma Hafeez"
    site: "Insight Partners"
    date: "21/07/2026"
    url: "https://www.insightpartners.com/ideas/scaling-fde-bench/"
  - title: "So You Want to Hire a Forward Deployed Engineer"
    author: "Shilpa Balaji, Jake Stauch, James Honsa, Frank Bien, Lloyd Tabb, Tiffany Siu"
    site: "First Round Review"
    date: "24/02/2026"
    url: "https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/"
  - title: "What are Forward Deployed Engineers, and why are they so in demand?"
    author: "Gergely Orosz"
    site: "The Pragmatic Engineer"
    date: "12/08/2025"
    url: "https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers"
  - title: "Is the FDE role becoming less desirable?"
    author: "Gergely Orosz"
    site: "The Pragmatic Engineer"
    date: "26/03/2026"
    url: "https://newsletter.pragmaticengineer.com/p/is-the-fde-role-becoming-less-desirable"
  - title: "What I learned as a forward-deployed engineer working at an AI startup"
    author: "Het Trivedi"
    site: "Baseten"
    date: "31/05/2024"
    url: "https://www.baseten.co/blog/what-i-learned-as-a-forward-deployed-engineer-working-at-an-ai-startup/"
  - title: "Forward Deployed Software Engineer (tin tuyển dụng)"
    author: "Palantir"
    site: "Lever"
    date: "đọc ngày 23/12/2026"
    url: "https://jobs.lever.co/palantir/7ea66860-ae93-4139-9388-b7284cb33f37"
---

[Bài đầu]({{ '/future/fde-la-gi-va-vi-sao-cac-cong-ty-ai-can-ho/' | relative_url }}) của loạt này giải thích FDE là gì, [bài thứ hai]({{ '/future/mot-du-an-fde-dien-ra-the-nao/' | relative_url }}) kể một dự án FDE đi từ tuần đầu đến lúc rút lui. Bài này đổi góc nhìn sang người đứng ngoài cửa: nếu bạn là một kỹ sư (hoặc sắp là kỹ sư) và thấy nghề này hấp dẫn, thì các công ty đang tìm ai, họ thử bạn bằng cách nào, và đi đường này rồi sẽ dẫn tới đâu.

Một lưu ý giống bài trước: phần lớn chất liệu dưới đây đến từ người *tuyển* FDE (lãnh đạo các công ty trong các buổi thảo luận của Insight Partners và First Round Review, trưởng nhóm FDE của Ramp trên The Pragmatic Engineer). Đó là điều họ nói họ tìm kiếm. Ở cuối có cả góc nhìn của những kỹ sư đã vào nghề rồi thất vọng.

## Họ tuyển từ đâu

Điều đáng chú ý đầu tiên là không có một "lý lịch chuẩn" cho FDE. Mỗi công ty đi một ngả.

- **Cựu founder.** Đây là nguồn được nhắc nhiều nhất. Theo bài của Insight Partners (21/7/2026), Boaz Francis của Wonderful (startup agent AI) cho biết khoảng một phần sáu đến một phần bảy nhân sự FDE mới của họ là người từng lập công ty. Jake Stauch (Serval) nói trên First Round Review rằng nhiều FDE mang dáng dấp của founder, hoặc đã từng, hoặc sẽ là. Ramp, theo The Pragmatic Engineer, cũng tuyển cựu founder vào vị trí này.
- **Sinh viên mới ra trường.** Shilpa Balaji, người từng làm FDE rồi phụ trách tuyển FDE ở Palantir, kể trên First Round Review rằng sinh viên mới tốt nghiệp chiếm một phần lớn đội FDE của Palantir. Lý do bà đưa ra: người mới đi làm thường cởi mở hơn với vấn đề. Ramp cũng tuyển một số người mới ra trường, và Workato tuyển qua các chương trình hợp tác với trường đại học (Insight Partners).
- **Dân tư vấn và tích hợp hệ thống.** Bhaskar Roy của Workato nói họ tuyển từ các công ty systems integrator, nơi người tư vấn vốn đã quen đứng trước khách (Insight Partners). Wonderful thì lấy cả người từ các hãng tư vấn hàng đầu.
- **Kỹ sư big tech "không vừa khuôn".** Francis dùng đúng cụm này: kỹ sư từ các công ty lớn nhưng chưa bao giờ hợp với khuôn mẫu thông thường.
- **Kỹ sư AI/ML hàng đầu.** Miku Jha (ServiceNow) nói họ lấy người từ nhóm đầu của dòng kỹ sư AI/ML (Insight Partners).

Một trường hợp cụ thể cho thấy "cửa sau" của nghề này trông ra sao: Het Trivedi kể trên blog của Baseten rằng năm 2023, khi startup của anh chưa tìm được product-market fit, anh chuyển sang làm side project với API của các model ngôn ngữ, dựng hệ thống RAG và chatbot nhỏ, rồi viết blog về những gì học được vì thấy ít hướng dẫn đi xa hơn mức cơ bản. Anh viết một bài về việc dùng Truss (công cụ mã nguồn mở) để triển khai model mã nguồn mở. Một đồng sáng lập Baseten, người góp phần làm ra Truss, đọc được bài, mời anh đến văn phòng và giao thử việc. Anh vào làm FDE toàn thời gian từ tháng 1/2024.

Ở đầu kia, vẫn có những tin tuyển dụng rất "bình thường". Tin tuyển Forward Deployed Software Engineer của Palantir (đọc ngày 23/12/2026) yêu cầu từ 1 năm kinh nghiệm sau đại học, nền tảng kỹ thuật vững (ưu tiên Khoa học máy tính), viết code tốt bằng các ngôn ngữ như Python, Java, C++, và sẵn sàng đi đến chỗ khách tới khoảng 25% thời gian. Mức lương cơ bản ước tính ghi trong tin là 135.000 đến 200.000 USD mỗi năm, chưa tính cổ phiếu và thưởng.

## Họ tìm tố chất gì

Khi gom lời của các nhà tuyển dụng lại, có vài chữ lặp đi lặp lại.

**Chịu khổ và bền bỉ.** Balaji nói những FDE giỏi nhất ở Palantir có "willingness to eat pain" (sẵn lòng nuốt đau). James Honsa, người từng dẫn đội legal engineering ở Ironclad, gọi những FDE giỏi nhất của họ là "grinders", người cứ cặm cụi mài (First Round Review). Leo Mehr, trưởng nhóm FDE của Ramp, nói với The Pragmatic Engineer rằng động lực và tinh thần làm việc là yếu tố dự báo thành công tốt nhất.

**Kỹ thuật thật, không phải "biết sơ".** Honsa nói các FDE hàng đầu của Ironclad đủ sức làm staff engineer ở công ty công nghệ lớn. Tiffany Siu ghi nhận FDE ở Palantir phải qua cùng vòng phỏng vấn như kỹ sư phần mềm (First Round Review). Mehr đặt "nền tảng kỹ thuật" ở vị trí thứ hai, và nói rõ đó là viết *phần mềm* tốt chứ không chỉ viết được code.

**Đi từ kết quả ngược về công nghệ.** Marcello Pedersen (Databricks) gọi người họ cần là "right-to-left builder": bắt đầu từ kết quả kinh doanh, suy ngược ra công nghệ cần dùng, rồi chứng minh thật nhanh. Francis (Wonderful) nói gọn là "kỹ sư bị ám ảnh bởi kết quả". Jha (ServiceNow) mô tả hình chữ T: thanh dọc là kỹ thuật AI/ML sâu, thanh ngang là khả năng biến một dự án thành kết quả đo được, làm việc với ban giám đốc và gặp khách ở đúng giai đoạn áp dụng AI của họ (đều theo Insight Partners).

**Tò mò về chuyện kinh doanh, và cả chuyện bán hàng.** Honsa nói FDE giỏi thích đào sâu vào vấn đề kinh doanh của khách, ví dụ rủi ro pháp lý. Stauch còn đi xa hơn: FDE cần có cảm quan sản phẩm và hứng thú với bán hàng, vì họ phải "thích việc mình đang làm để chốt được một hợp đồng" (First Round Review).

**Thích chỉ dạy và phục vụ.** Ramp liệt kê những tín hiệu họ thấy có giá trị dự báo (dù thiếu cũng không loại): từng làm trợ giảng hoặc dẫn dắt câu lạc bộ, thích giúp người khác, từng làm founder, từng ở startup giai đoạn đầu (The Pragmatic Engineer).

**Người tự xây.** Balaji nói FDE giỏi nhất là người cứ liên tục ship thứ gì đó: công cụ, ứng dụng, đóng góp mã nguồn mở.

Và có những điều bị coi là dấu hiệu xấu. Balaji cảnh giác với ứng viên giáo điều, cứng nhắc. Bà còn nói ứng viên ở một công ty FAANG hơn 10 năm từng là "no fly zone" (vùng cấm bay) với bà. Cả Balaji và Siu đều cho rằng chức danh và lý lịch đẹp có thể là tín hiệu đánh lừa (First Round Review).

## Phỏng vấn khác phỏng vấn kỹ sư thường ở đâu

Các nguồn không đưa ra một quy trình chuẩn hay số vòng cụ thể, nhưng mô tả được vài cách thử rất đặc trưng.

- **Đề bài mở, giống bài toán của khách thật.** Balaji kể Palantir bỏ dần kiểu xen kẽ vòng phỏng vấn và vòng code, thay bằng những bài toán mô phỏng khách hàng, ví dụ một vụ giao dịch nội gián, để xem cả cách suy luận kinh doanh lẫn kỹ thuật (First Round Review).
- **Kể lại một bài toán của chính mình.** Honsa nói cách hiệu quả nhất ở Ironclad là để ứng viên trình bày một vấn đề trong sự nghiệp và giải thích họ đã dùng công nghệ để giải nó thế nào. Ironclad nghiêng về ứng viên hào hứng trước đề bài mở, vì khách cũng đến với những bài toán mở.
- **Cố tình làm hỏng lời giải.** Francis (Wonderful) kể họ chủ động phá lời giải của ứng viên để xem người đó "sáng lên" hay đóng lại (Insight Partners).
- **Vẫn có bài test code.** First Round Review khuyên các công ty đừng bỏ phần đánh giá code dù buổi phỏng vấn tập trung vào giải quyết vấn đề.

Nói cách khác, nếu phỏng vấn kỹ sư thường hỏi "bạn có giải được bài này không", thì phỏng vấn FDE hỏi thêm "khi bài toán còn mờ, khi khách đổi ý, khi lời giải của bạn sập giữa chừng, bạn phản ứng thế nào".

## Lương và lộ trình sau đó

**Lương.** Gergely Orosz (The Pragmatic Engineer, 2025) nhận định lương FDE có lẽ ngang hoặc thấp hơn một chút so với kỹ sư phần mềm cùng cấp, và dẫn vài điểm dữ liệu từ Levels.fyi, ví dụ một FDE mới vào nghề ở Commure (Mountain View) khoảng 160.000 USD tổng thu nhập mỗi năm, và một FDE cấp trung ở Windsurf khoảng 185.000 USD. Orosz gọi các mức này là "tạm ổn" chứ không nổi bật với startup hàng đầu. Insight Partners thì ghi nhận cách nhìn khác nhau giữa các công ty: ServiceNow định mức ở đỉnh thang kỹ sư để hút người giỏi về AI, còn Databricks nhận ra vai trò này chỉ khoảng 40% là kỹ thuật phần mềm (họ từng tưởng là 70%), phần còn lại là quản lý sản phẩm và tư vấn. Một khuyến nghị chung của các công ty trong buổi thảo luận: nghiêng về lương cố định cao, vì đặt nhiều vào thưởng ngắn hạn là phạt kỹ sư cho những trì hoãn nằm ngoài tầm tay họ.

**Lộ trình.** Ở Ramp, theo Mehr, FDE dùng chung thang nghề với kỹ sư phần mềm; FDE junior tập trung thực thi, còn senior và staff dần thành người lai giữa quản lý sản phẩm và kỹ sư. Mehr dự đoán FDE sẽ ở lại Ramp 2 đến 4 năm, rồi nhiều người sẽ tự lập công ty. Anjor Kanekar, người làm FDE ở Palantir hơn 7 năm, kể với The Pragmatic Engineer rằng cựu FDE ở đó đã thành trưởng các mảng sản phẩm, quản lý các ngành dọc như y tế, dược, tài chính, hoặc thành chuyên gia kỹ thuật cá nhân. Workato xây thang nghề lên tới FDE "architect", Databricks cho kỹ sư luân chuyển qua lại giữa đội FDE và đội sản phẩm (Insight Partners).

Rủi ro cũng được nói thẳng: The Pragmatic Engineer lưu ý vai trò chuyên biệt có thể hạn chế đường thăng tiến, và ở công ty có ít FDE, người ta dễ bị "kẹt".

## Mặt kia: nhiều người vào rồi thất vọng

Trong bài tháng 3/2026, Orosz dẫn số liệu WSJ: tin tuyển FDE trên Indeed năm 2025 tăng hơn 10 lần so với 2024. Nhưng cũng theo WSJ, Patrick Kellenberger (Betts Recruiting) nói chỉ "có lẽ 10% thị trường" thực sự muốn làm vai trò này. Orosz cho rằng khi nhu cầu tuyển cao mà người muốn làm ít, thường là có một nhược điểm thật.

Những lời phàn nàn mà Orosz thu được khá giống nhau: công việc giống kỹ sư bán hàng hay tư vấn giải pháp hơn là phát triển phần mềm; FDE chỉ tích hợp thứ đội sản phẩm làm ra mà không đóng góp gì ngược lại nền tảng. Một kỹ sư nhận việc FDE kể nơi đó mang "tư duy dịch vụ IT điển hình" và nghỉ sau bốn tuần. Một số người khác phát hiện ngay trong lúc phỏng vấn rằng vai trò không phải kỹ thuật phần mềm và từ chối.

Đây cũng là điều bài đầu của loạt này đã chạm tới: cùng một chức danh "FDE" có thể là hai công việc rất khác nhau. Vì vậy câu hỏi quan trọng nhất khi đi phỏng vấn không phải "mình có đủ giỏi không" mà là "công việc này thật ra là gì". Tiffany Siu (First Round Review) gợi ý những câu mà phía tuyển dụng nên tự trả lời, và người ứng tuyển hoàn toàn có thể hỏi lại: điều gì khiến vị trí này được mở, ai đang làm việc này hiện nay, một ngày làm việc trông thế nào, và thành công được đo bằng gì. Siu lưu ý nếu thành công đo bằng số hợp đồng chốt được hay số buổi demo, đó là một vai trò bán hàng chứ không phải FDE.

## Nhận định: một con đường nhiều cửa, nhưng phải tự chọn đúng cửa

Phần này là nhận định riêng của mình, không phải kết luận của nguồn nào.

Điều mình thấy thú vị nhất khi đọc các nguồn là FDE có lẽ là một trong số ít vai trò kỹ thuật được trả lương tốt mà lý lịch "đẹp" không phải tấm vé chính. Người mới ra trường, cựu founder thất bại, người tư vấn biết code, kỹ sư viết blog về side project, tất cả đều có cửa. Thứ được thử là cách bạn hành xử trước một bài toán chưa rõ hình dạng, và bằng chứng rằng bạn đã từng tự đưa một thứ gì đó tới tay người dùng thật.

Với người đọc ở Việt Nam, mình nghĩ điều này đáng để ý vì hai lẽ. Một, những kỹ năng đó (khoanh vùng bài toán, nói chuyện với người không làm kỹ thuật, ship trọn một thứ chạy được) có thể tập từ bây giờ mà không cần chức danh FDE. Hai, như các nguồn cảnh báo, chức danh rất dễ bị dán lên những công việc khác hẳn, nên người đi tìm việc phải hỏi kỹ hơn bình thường.

Câu hỏi để mang theo: nếu một công ty giao cho bạn một bài toán mờ của khách vào sáng thứ Hai, bạn có thứ gì đã từng tự làm từ đầu đến cuối để chứng minh rằng đến thứ Sáu bạn sẽ có câu trả lời không?

## Checklist thực hành

- [ ] Làm một side project đi trọn vòng: có người dùng thật (dù chỉ vài người), chạy thật, và viết lại những gì học được thành một bài blog công khai.
- [ ] Chuẩn bị sẵn một "bài toán của mình" để kể trong phỏng vấn: vấn đề là gì, bạn khoanh vùng thế nào, chọn công nghệ gì, kết quả đo được ra sao.
- [ ] Tập giải đề bài mở: lấy một quy trình thật ở công ty hoặc quanh mình, tự viết ra câu hỏi cần hỏi trước khi viết dòng code nào.
- [ ] Đừng bỏ bê nền tảng kỹ thuật: vẫn luyện viết code sạch, có test, vì các công ty vẫn giữ bài đánh giá code.
- [ ] Khi đi phỏng vấn, hỏi: vì sao vị trí này được mở, một tuần điển hình thế nào, thành công đo bằng gì, FDE có đóng góp ngược vào sản phẩm không.
- [ ] Hỏi về cơ cấu lương (tỉ lệ cố định và thưởng), mức đi lại đến chỗ khách, và lộ trình nghề (có luân chuyển sang đội sản phẩm không).
- [ ] Nếu thành công được đo bằng số hợp đồng hay số buổi demo, cân nhắc lại: đó có thể là vai trò bán hàng mang tên FDE.
- [ ] Tự hỏi thật lòng: bạn có thích làm việc với khách, chịu được việc chuyển ngữ cảnh liên tục và bài toán thay đổi giữa chừng không. Theo các nguồn, đó là phần khiến nhiều người rời nghề.
