---
title: "FDE là gì, và vì sao các công ty AI đang tranh nhau tuyển họ"
date: 2026-12-23 18:00:00 +0700
redirect_from:
  - /tuong-lai-phan-mem/fde-la-gi-va-vi-sao-cac-cong-ty-ai-can-ho/
series: "FDE"
topic: "Vai trò mới"
summary: "Forward Deployed Engineer (FDE) là kỹ sư ngồi cạnh khách hàng và viết code chạy thật trong hệ thống của họ. Bài này tổng hợp nguồn gốc ở Palantir, lý do OpenAI, Anthropic và các startup AI đổ xô tuyển, hai kiểu FDE rất khác nhau, mặt trái của nghề, và điều nó nói về tương lai ngành phần mềm."
sources:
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
  - title: "Trading Margin for Moat: Why the Forward Deployed Engineer Is the Hottest Job in Startups"
    author: "Joe Schmidt"
    site: "a16z"
    date: "04/06/2025"
    url: "https://a16z.com/services-led-growth/"
  - title: "Forward-deployed Job Titles"
    author: "Tom Hollands"
    site: "a16z"
    date: "27/01/2026"
    url: "https://a16z.com/forward-deployed-job-titles/"
  - title: "WTF is a forward deployed engineer? (and why everyone is hiring them)"
    author: "Jina Yoon"
    site: "PostHog"
    date: "11/02/2026"
    url: "https://posthog.com/blog/forward-deployed-engineer"
  - title: "So You Want to Hire a Forward Deployed Engineer"
    author: "Shilpa Balaji, Jake Stauch, James Honsa, Frank Bien, Lloyd Tabb, Tiffany Siu"
    site: "First Round Review"
    date: "24/02/2026"
    url: "https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/"
  - title: "Forward Deployed Engineers"
    author: "Marty Cagan"
    site: "SVPG"
    date: "17/09/2025"
    url: "https://www.svpg.com/forward-deployed-engineers"
  - title: "There are two completely different roles called ‘FDE’"
    author: "Kabir Sial"
    site: "CIO"
    date: "07/08/2026"
    url: "https://www.cio.com/article/4206312/there-are-two-completely-different-roles-called-fde.html"
  - title: "Demystifying the forward deployed engineer"
    author: "Santosh Iyer, Samma Hafeez"
    site: "Insight Partners"
    date: "14/07/2026"
    url: "https://www.insightpartners.com/ideas/demystifying-forward-deployed-engineers/"
  - title: "Forward Deployed Engineer (tin tuyển dụng, nhóm Applied AI)"
    site: "Anthropic"
    url: "https://www.anthropic.com/careers/jobs/4985877008"
  - title: "Forward Deployed Software Engineer (tin tuyển dụng)"
    site: "Palantir"
    url: "https://jobs.lever.co/palantir/7ea66860-ae93-4139-9388-b7284cb33f37"
---

Trong khoảng hai năm, "Forward Deployed Engineer" (FDE) đi từ một chức danh nội bộ của Palantir thành một trong những chức danh được tuyển nhiều nhất ở các công ty AI. Theo số liệu Wall Street Journal mà Gergely Orosz (The Pragmatic Engineer) dẫn lại, tin tuyển FDE trên Indeed năm 2025 tăng hơn 10 lần so với 2024, và số lần cụm từ này xuất hiện trong biên bản họp của các công ty niêm yết (dữ liệu AlphaSense) tăng từ 8 lên 50. First Round Review thì dẫn con số tin tuyển tăng khoảng 800% chỉ trong 9 tháng đầu 2025. a16z gọi thẳng đây là "công việc hot nhất ở startup".

Nhưng cũng chính Orosz, đầu 2026, viết rằng phần lớn kỹ sư *không* muốn làm FDE. Hai điều đó cùng đúng, và khoảng cách giữa chúng chính là chỗ đáng tìm hiểu. Bài này là bài mở đầu của loạt bài về FDE: nghề này là gì, từ đâu ra, vì sao bây giờ ai cũng cần, và nó nói gì về hướng đi của ngành phần mềm.

## FDE là gì, nói ngắn gọn

FDE (tạm dịch: kỹ sư triển khai ở tuyến đầu) là **kỹ sư phần mềm làm việc ngay bên cạnh khách hàng**, viết code chạy thật trong môi trường của khách, để lấp khoảng trống giữa "sản phẩm làm được gì" và "khách hàng thật sự cần gì". Họ thường luân phiên giữa hai nơi: một thời gian ở chỗ khách (ngồi tại văn phòng, nhà máy, vào Slack và hạ tầng của khách), rồi quay về đội sản phẩm để viết code, review PR và đưa những gì học được vào sản phẩm chung.

Palantir có một cách phân biệt rất gọn, được The Pragmatic Engineer trích lại:

- Kỹ sư phần mềm thông thường: **một năng lực, nhiều khách hàng** (làm một tính năng dùng cho mọi người).
- FDE: **một khách hàng, nhiều năng lực** (lo trọn vấn đề của một khách, dùng bất cứ thứ gì cần).

Bài của PostHog dẫn thêm một hình ảnh của Bob McGrew: FDE làm ra **con đường sỏi** để khách đi được ngay, còn đội kỹ sư lõi **trải nhựa** con đường đó thành đường cao tốc cho những khách hàng sau. Hình ảnh này tóm được cả giá trị lẫn rủi ro của nghề, như phần sau sẽ nói.

## Nguồn gốc: Palantir và những "Delta"

Palantir (thành lập 2003) bán phần mềm phân tích dữ liệu cho cơ quan chính phủ và doanh nghiệp có dữ liệu nhạy cảm. Theo PostHog, chỉ một buổi demo cho khách hàng tình báo cũng có thể mất hàng tuần cho thoả thuận bảo mật và giấy phép an ninh. Cách Palantir giải bài toán là đưa kỹ sư (có đủ giấy phép) đến tận nơi, làm việc cạnh người dùng thật trên dữ liệu thật.

Trong nội bộ, những kỹ sư này có biệt danh **"Delta"**. Theo bài "Forward-deployed Job Titles" của a16z, khoảng năm 2011 Palantir đổi tên nhóm kỹ sư giải pháp và tích hợp thành "forward-deployed engineer", và chính cái tên mới đã biến một công việc từng bị xem nhẹ thành một vai trò danh giá, thu hút những kỹ sư có tính chủ động cao. Tác giả gọi đó là "title arbitrage": đặt tên mới cho một loại công việc mới để nó có vị thế.

Hai chi tiết lịch sử đáng nhớ, theo The Pragmatic Engineer:

- Đến khoảng năm 2016, Palantir có **nhiều FDE hơn kỹ sư phần mềm thông thường**.
- Năm 2016 Palantir ra mắt nền tảng **Foundry**, và nhiều FDE chuyển về làm sản phẩm lõi. Nói cách khác, những "con đường sỏi" làm cho từng khách được gom lại thành một nền tảng chung.

Marty Cagan (SVPG) nhấn mạnh đúng điểm này: Palantir **không phải công ty tư vấn**, mà là công ty sản phẩm áp dụng cách làm sản phẩm vào bài toán tuỳ biến. Điều làm mô hình chạy được là có một chức năng "platform" đứng sau, tổng hợp bài học từ nhiều khách rồi biến nhu cầu lặp lại thành năng lực dùng chung. Không có phần đó, theo Cagan, FDE chỉ đẻ ra hàng nghìn giải pháp riêng lẻ phải bảo trì mãi mãi.

## Vì sao các công ty AI đổ xô tuyển FDE

Các nguồn khá thống nhất ở một ý: **sản phẩm AI mạnh hơn nhưng cũng "dở dang" hơn**. Insight Partners mô tả cách mua của doanh nghiệp đã đổi: khách bắt đầu từ một bài toán khó rồi chọn ai giải được, thay vì chọn nền tảng trước. Mà phần lớn giải pháp AI không chạy ngay cho đúng trường hợp cụ thể của khách, nên rất nhiều dự án dừng ở mức proof of concept. FDE là người đưa nó qua được khoảng cách đó.

PostHog liệt kê thêm vài lý do thực tế:

- Khách ngại đưa dữ liệu nhạy cảm cho bên ngoài, nên cần một người được tin để làm việc trực tiếp với dữ liệu đó.
- Hợp đồng AI doanh nghiệp rất lớn, đủ để gửi kỹ sư đến ngồi với khách hàng tháng trời.
- Lãnh đạo còn hoài nghi muốn thấy kết quả **trên dữ liệu của chính họ**, không phải trên demo.

### OpenAI và Anthropic làm FDE thế nào

**OpenAI** (theo The Pragmatic Engineer, 2025): đội FDE do Colin Jarvis dẫn, bắt đầu với hai người và lên hơn 10 người ở Mỹ, châu Âu và châu Á. Khác với Solutions Architect thiên về tư vấn, FDE của OpenAI viết code trên hạ tầng của khách. Điểm đáng chú ý: OpenAI **không** bán FDE như dịch vụ đại trà mà chọn khách hàng giúp đẩy nghiên cứu đi tiếp. Dự án đi qua ba pha: scoping, validation, delivery. Một ví dụ được cả Pragmatic Engineer lẫn PostHog nhắc: với một khách hàng tổng đài dùng giọng nói, FDE xây eval, đưa kết quả về đội nghiên cứu, và các cải tiến sau đó vào Realtime API. Đội FDE cũng đóng góp vào Agents SDK.

**Anthropic** có FDE trong nhóm Applied AI. Tin tuyển dụng hiện tại mô tả công việc là làm việc bên trong hệ thống của các khách hàng doanh nghiệp chiến lược để xây ứng dụng production trên Claude, và giao những "sản phẩm kỹ thuật" rất cụ thể: **MCP server, subagent và agent skill**. Tin cũng yêu cầu ghi lại các mẫu triển khai lặp lại được và chuyển insight về đội Product và Engineering, với 25 đến 50% thời gian ở chỗ khách. Yêu cầu kỹ năng gồm kinh nghiệm LLM trong production (prompt, phát triển agent, eval framework) và Python vững. Chỉ riêng danh sách này đã cho thấy FDE thời AI khác FDE thời Palantir: vật liệu không còn là connector dữ liệu và giao diện, mà là agent và eval.

### Lý lẽ kinh tế: đổi biên lợi nhuận lấy "con hào"

Bài của Joe Schmidt (a16z, 6/2025) đưa ra lập luận kinh doanh đứng sau làn sóng này. Suốt một thập kỷ, mô hình product-led growth (người dùng tự đăng ký, tự dùng) được xem là chuẩn mực, còn phần mềm phải triển khai nặng bị coi là kém. Schmidt cho rằng lịch sử nói điều ngược lại: Salesforce, ServiceNow, Workday đều sống nhờ cấu hình, tích hợp, chuyển dữ liệu. Biên lợi nhuận gộp của ServiceNow lúc IPO là 63,2%, của Workday là 54,1%, thấp hơn mức khoảng 80% "lý tưởng" của phần mềm, nhưng đến 2024 đã lên 79% và 75% khi sản phẩm đã bám rễ vào quy trình của khách.

Từ đó ông khuyên startup AI chấp nhận biên lợi nhuận thấp lúc đầu để trở thành "system of work" của khách hàng. Bài cũng ghi nhận lúc viết, 22 trong 311 vị trí đang tuyển của OpenAI là forward deployed hoặc solutions engineering. Nên đọc lập luận này với một chút dè dặt: đây là quan điểm của một quỹ đầu tư, dựa chủ yếu vào vài công ty thành công, và chính bài cũng thừa nhận dịch vụ có thể kìm khả năng mở rộng.

## FDE khác các vai trò quen thuộc thế nào

Dễ nhầm FDE với vài vai trò đã có. Bảng dưới gộp cách phân biệt từ The Pragmatic Engineer, PostHog, First Round và Insight Partners:

| Vai trò | Làm gì chính | Thành công đo bằng |
|---|---|---|
| Kỹ sư phần mềm | Xây hệ thống mở rộng được, dễ bảo trì, cho nhiều khách | Mức dùng tính năng, độ ổn định |
| FDE | Nhận một vấn đề chưa rõ phạm vi của một khách, viết code production để giải, đưa bài học về sản phẩm | Khách thành công, gia hạn, sản phẩm tốt lên |
| Solutions engineer / architect | Tư vấn, làm proof of concept, thường trên dữ liệu ẩn danh | Giải pháp được chấp nhận |
| Sales engineer | Demo, hỗ trợ chốt hợp đồng | Hợp đồng được ký |
| Consultant | Làm theo phạm vi cố định, đưa khuyến nghị một lần | Bàn giao đúng phạm vi |

Về thời gian, các con số dao động mạnh. PostHog ước FDE dành 60 đến 80% thời gian với khách, so với 10 đến 20% của kỹ sư thông thường. Tin tuyển của Palantir ghi đi lại tới 25%, của Anthropic 25 đến 50%, còn FDE ở Serval (theo First Round) chỉ khoảng 20% thời gian với khách. Bản thân sự dao động này đã là một tín hiệu: mỗi công ty hiểu "FDE" một kiểu.

Insight Partners thêm một ý hay: FDE **không phải vị trí vĩnh viễn** trong một tài khoản. Khi giải pháp đã chứng minh được, quyền sở hữu chuyển cho đội sản phẩm và vận hành, và FDE chuyển sang bài toán tiếp theo. Mỗi đợt làm việc nên được thiết kế để có điểm kết thúc.

## Hai nghề khác hẳn nhau dùng chung một tên

Kabir Sial, người từng làm FDE ở Palantir gần năm năm, viết trên CIO (8/2026) rằng "FDE" đang được dùng cho hai công việc khác hẳn nhau:

1. **Product builder:** kiểu Palantir gốc. Tự tìm ra cần xây gì cho khách và tự viết phần mềm đó, kể cả connector, giao diện, backend nằm ngoài nền tảng.
2. **Platform operator:** triển khai và vận hành sản phẩm có sẵn. Cấu hình nền tảng, quản lý quan hệ tài khoản, thúc đẩy mức dùng. Gần với solutions engineering và customer success, dù ngày càng phải dựng prototype, cấu hình eval và xây MCP.

Quan điểm của Sial khá bất ngờ: với **đa số công ty**, tuyển product builder là sai lầm, và platform operator nên là mặc định, vì một người có thể lo khoảng 5 đến 10 tài khoản, còn tính năng tuỳ biến làm đội lõi phân tâm. Product builder chỉ hợp khi khách hàng rất lớn (cỡ Fortune 500, hạ tầng cũ chằng chịt) hoặc khi công ty phục vụ nhiều loại khách và quy trình đến mức sản phẩm chưa dùng được ngay.

The Pragmatic Engineer chia theo một trục khác, thành ba nhóm: nhà tích hợp doanh nghiệp truyền thống (kiểu Palantir), "agent engineer" ở các công ty AI cần kỹ năng LLM, và các công ty B2B đang lớn cần tích hợp sâu với khách hàng lớn. Hai cách chia bổ sung cho nhau: một bên nói về *công việc*, một bên nói về *bối cảnh*.

## Mặt trái: vì sao nhiều kỹ sư không muốn làm FDE

Bài tháng 3/2026 của Orosz là liều thuốc giải cho cơn sốt. Một nhà tuyển dụng ước chỉ khoảng **10% thị trường** thật sự muốn vai trò này. Orosz kể về hai kỹ sư nhận việc FDE rồi thất vọng; một người nghỉ sau bốn tuần vì thấy công việc gần như không có phát triển phần mềm, giống làm dịch vụ IT hơn. Ở nhiều nơi, FDE thực chất là sales engineering hoặc tư vấn: giúp chốt hợp đồng, ráp giải pháp từ phần mềm đội khác làm, và rất ít đóng góp ngược vào nền tảng. Phần cập nhật 2026 của bài gốc cũng ghi rằng đóng góp vào platform "thường không xảy ra" trên thực tế.

Những điểm trừ khác được nhắc nhiều lần:

- **Như làm hai việc một lúc**, phải nói "không" thường xuyên.
- **Đi lại nhiều**, môi trường làm việc có khi là sàn nhà máy hay hệ thống cách ly mạng.
- **Mơ hồ và chữa cháy liên tục.**
- **Ít đường thăng tiến** ở những nơi chỉ có vài FDE.

Từ phía công ty, First Round gọi FDE là "một công cụ cùn" nếu dùng cho cả doanh nghiệp, và rất tốn tiền lúc đầu. Frank Bien (cựu CEO Looker) kể Looker chỉ dám làm vì đã nắm rõ unit economics: cần khoảng 25.000 USD mỗi khách mỗi năm, và đã mô hình được con đường tới khoảng 100 triệu USD ARR với khoảng 2.000 khách. Không có sự chắc chắn đó, ông nói, đặt cược như vậy là liều lĩnh. Tiffany Siu (First Round) còn cảnh báo nhiều founder đòi tuyển FDE trong khi thứ họ thật sự cần là một kỹ sư phần mềm, một người lo triển khai, hoặc customer success.

## FDE nói gì về tương lai ngành phần mềm

Phần này là nhận định của bài viết, rút từ các nguồn trên, không phải dự báo chắc chắn.

**Một, nút thắt đang dời chỗ.** Khi AI làm việc viết code rẻ đi, phần khó còn lại là hiểu đúng vấn đề trong môi trường thật, và làm cho một hệ thống không tất định chạy đáng tin cho một trường hợp cụ thể. Sial nói thẳng FDE nên tập trung vào những quy trình quan trọng nhất của khách và vào việc làm sản phẩm AI đáng tin qua eval và cấu hình. Tin tuyển của Anthropic cũng đặt eval framework cạnh prompt và agent. Kỹ năng "hiểu khách hàng" và "đo được chất lượng" đang trở thành kỹ năng kỹ thuật, không còn là kỹ năng mềm.

**Hai, ranh giới giữa sản phẩm, kỹ thuật và bán hàng mờ dần.** FDE là kỹ sư làm một phần việc của PM, một phần việc của sales và một phần việc của tư vấn. Ramp (theo Pragmatic Engineer) để FDE cấp cao thành "PM lai kỹ sư". Cagan khuyên gửi cả kỹ sư giỏi nhất, PM và designer đến chỗ khách. Hướng đi chung là kỹ sư ngày càng gần người dùng.

**Ba, nhưng giá trị lâu dài vẫn nằm ở sản phẩm chung.** Mọi nguồn nghiêm túc đều quay về một điều kiện: bài học ở tuyến đầu phải được gom lại thành nền tảng. Nguyên tắc thứ hai của đội FDE ở Ramp là "tổng quát hoá công việc" để tránh code tuỳ biến mọc tua tủa như bạch tuộc; một tính năng thanh toán công tác phí làm cho một khách quốc phòng sau đó được mở cho mọi khách. FDE mà không có platform phía sau thì chỉ là dịch vụ tư vấn đắt tiền.

**Bốn, chức danh sẽ còn đổi.** a16z nhắc "prompt engineer" như bài học: nó lỗi thời nhanh vì viết prompt trở thành một phần của mọi công việc. FDE có thể đi theo đường đó, hoặc tách thành nhiều nghề (agent engineer, legal engineer, GTM engineer) như các ví dụ trong bài. Thứ ổn định hơn chức danh là tổ hợp kỹ năng bên dưới.

## Nếu bạn muốn làm, hoặc muốn tuyển, FDE

Những phẩm chất được nhắc nhiều nhất:

- **Ramp** xếp thứ tự: động lực và sự chăm chỉ, nền tảng kỹ thuật, thấu hiểu khách hàng, giao tiếp.
- **First Round** nhấn vào: chịu được khổ ("willingness to eat pain"), thích tự làm ra đồ (tool, app, dự án mã nguồn mở ngoài giờ), tò mò về nghiệp vụ, và ít định kiến về cách làm. Palantir từng tuyển nhiều sinh viên mới ra trường và giữ cùng vòng phỏng vấn như kỹ sư phần mềm.
- **Anthropic** (thời AI): kinh nghiệm LLM trong production, phát triển agent, eval, Python vững, cộng với ít nhất 4 năm ở vai trò kỹ thuật làm việc với khách hàng hoặc kỹ sư có kinh nghiệm tư vấn.

Về đường nghề, Pragmatic Engineer ghi nhận nhiều cựu FDE ở Palantir trở thành trưởng dòng sản phẩm, lãnh đạo mảng ngành, hoặc founder. Leo Mehr ở Ramp dự đoán nhiều người ở lại 2 đến 4 năm rồi đi khởi nghiệp. Về lương, các ví dụ từ Levels.fyi trong bài năm 2025 cho thấy dải lương FDE thường tương đương kỹ sư phần mềm cùng cấp, không cao vượt trội.

Và vì "FDE" có thể là hai nghề khác nhau, câu hỏi quan trọng nhất là hỏi *trước* khi nhận việc (hoặc trước khi mở vị trí). First Round gợi ý vài câu:

- Một tuần điển hình trông như thế nào? Câu trả lời mơ hồ là dấu hiệu chưa rõ vai trò.
- Thành công đo bằng gì? Nếu là quota hay số hợp đồng chốt, đó là vai trò bán hàng.
- Ai đang làm việc này bây giờ, và chuyện gì xảy ra nếu không tuyển?

## Checklist thực hành

- [ ] Khi thấy tin tuyển FDE, xác định nó là **product builder** hay **platform operator** trước khi quan tâm đến lương.
- [ ] Hỏi nhà tuyển dụng: bao nhiêu phần trăm thời gian là viết code, bao nhiêu là họp và hỗ trợ bán hàng, code có được đưa về sản phẩm chung không.
- [ ] Hỏi một tuần điển hình và cách đo thành công; quota hay số hợp đồng nghĩa là vai trò sales.
- [ ] Hỏi tỉ lệ đi lại và làm tại chỗ khách (các tin tuyển dao động từ khoảng 20% đến 50%).
- [ ] Nếu muốn theo hướng FDE thời AI: luyện xây agent, MCP server, skill, và đặc biệt là **eval** trên dữ liệu thật.
- [ ] Tập viết lại "con đường sỏi" thành "đường nhựa": sau mỗi giải pháp tuỳ biến, ghi lại phần nào tổng quát hoá được cho khách khác.
- [ ] Nếu đang ở vị trí tuyển: kiểm tra ba điều kiện của First Round (khách hàng lớn, tầm nhìn sản phẩm không quá cứng, khách hàng đa dạng) và tính unit economics trước khi lập đội FDE.
- [ ] Thiết kế mỗi đợt FDE có điểm kết thúc và điều kiện dừng, như Insight Partners gợi ý.
