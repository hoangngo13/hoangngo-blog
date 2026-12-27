---
title: "Kinh tế của mô hình FDE: đổi biên lợi nhuận lấy hào phòng thủ, và khi nào phép tính đó sai"
date: 2026-12-27 07:00:00 +0700
redirect_from:
  - /tuong-lai-phan-mem/kinh-te-cua-mo-hinh-fde/
series: "FDE"
topic: "Kinh tế"
summary: "Bài này của loạt FDE nhìn vào phép tính tiền bạc đằng sau việc gửi kỹ sư đến ngồi cạnh khách: lập luận 'đổi margin lấy moat' của các quỹ đầu tư, cách các công ty đang tính giá cho FDE, những ví dụ Palantir, Salesforce, Looker, và các cảnh báo rằng mô hình này dễ biến công ty phần mềm thành công ty tư vấn."
sources:
  - title: "Trading Margin for Moat: Why the Forward Deployed Engineer Is the Hottest Job in Startups"
    author: "Joe Schmidt"
    site: "a16z"
    date: "04/06/2025"
    url: "https://a16z.com/services-led-growth/"
  - title: "The Palantirization of Everything"
    author: "Marc Andrusko"
    site: "a16z"
    date: "16/01/2026"
    url: "https://a16z.com/the-palantirization-of-everything/"
  - title: "So You Want to Hire a Forward Deployed Engineer"
    author: "Shilpa Balaji, Jake Stauch, James Honsa, Frank Bien, Lloyd Tabb, Tiffany Siu"
    site: "First Round Review"
    date: "24/02/2026"
    url: "https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/"
  - title: "The FDE Advantage: Turning Deployment into Compounding Value"
    author: "ICONIQ Venture & Growth"
    site: "ICONIQ"
    date: "2026"
    url: "https://www.iconiq.com/growth/reports/the-fde-advantage-turning-deployment-into-compounding-value"
  - title: "Gartner Predicts 70% of Enterprises Will Abandon Agentic AI Built by Vendor Forward-Deployed Engineering by 2028"
    author: "Gartner (Mukul Saha)"
    site: "Gartner Newsroom"
    date: "29/09/2026"
    url: "https://www.gartner.com/en/newsroom/press-releases/2026-09-29-gartner-predicts-70-percent-of-enterprises-will-abandon-agentic-ai-built-by-vendor-forward-deployed-engineering-by-2028"
  - title: "The Forward Deployed Engineer dilemma"
    author: "Lak Ananth"
    site: "N47"
    date: "22/09/2025"
    url: "https://n47.com/insights/the-forward-deployed-engineer-dilemma"
  - title: "On the Forward Deployed Engineer, Product Led Growth and genuine adoption"
    author: "Thomas Otter"
    site: "Substack"
    date: "14/12/2025"
    url: "https://thomasotter.substack.com/p/on-the-forward-deployed-engineer"
  - title: "Palantir Looks Like a Consulting Company. Its Numbers Tell a Different Story."
    author: "Adam Spatacco"
    site: "The Motley Fool"
    date: "08/10/2026"
    url: "https://www.fool.com/investing/2026/10/08/palantir-looks-like-a-consulting-company-its-numbe/"
  - title: "Forward-deployed engineers: services or software?"
    author: "Agentic Exits"
    site: "agenticexits.com"
    date: "18/12/2026"
    url: "https://agenticexits.com/insights/forward-deployed-engineers-services-or-software"
  - title: "How companies are building and scaling the FDE bench"
    author: "Santosh Iyer, Samma Hafeez"
    site: "Insight Partners"
    date: "21/07/2026"
    url: "https://www.insightpartners.com/ideas/scaling-fde-bench/"
---

Các bài trước của loạt này nói về [FDE là gì]({{ '/future/fde-la-gi-va-vi-sao-cac-cong-ty-ai-can-ho/' | relative_url }}), [một dự án FDE diễn ra thế nào]({{ '/future/mot-du-an-fde-dien-ra-the-nao/' | relative_url }}) và [đường vào nghề]({{ '/future/duong-vao-nghe-fde/' | relative_url }}). Bài này đổi góc nhìn sang phía người cầm sổ sách: gửi một kỹ sư giỏi đến ngồi nhiều tuần ở chỗ khách là việc rất tốn tiền. Vậy phép tính nào khiến các công ty AI vẫn làm, và phép tính đó sai khi nào?

Câu hỏi này quan trọng hơn vẻ ngoài của nó. Ngành phần mềm mấy chục năm qua được định giá cao chính vì một tính chất: viết một lần, bán nhiều lần, chi phí gần như không tăng theo số khách. FDE đi ngược lại tính chất đó. Nếu mô hình này thành phổ biến, nó thay đổi cả cách người ta nghĩ về "công ty phần mềm là gì".

## Lập luận "đổi margin lấy moat"

Bài viết có ảnh hưởng nhất ủng hộ FDE là của Joe Schmidt, đối tác ở a16z (6/2025), với cái tên nói luôn ý chính: *Trading Margin for Moat*, đổi biên lợi nhuận lấy hào phòng thủ.

Lập luận của Schmidt đi theo ba bước:

1. **Những công ty phần mềm doanh nghiệp lớn nhất không lớn lên nhờ tự phục vụ.** Ông so các công ty tăng trưởng nhờ sản phẩm tự dùng (product-led growth, PLG) như Atlassian, Slack, Figma, Notion với các nền tảng cần triển khai nặng như Salesforce, ServiceNow, Workday. Theo số liệu vốn hoá ông dẫn (Salesforce khoảng 254 tỷ USD, ServiceNow 194 tỷ, Workday 63 tỷ), nhóm thứ hai lớn hơn nhiều.
2. **Lúc đầu margin thấp là chuyện bình thường.** Schmidt dẫn: khi IPO, biên lợi nhuận gộp của ServiceNow là 63,2% và Workday là 54,1%, thấp hơn nhiều so với mức khoảng 80% được coi là lý tưởng cho phần mềm. Đến 2024 hai con số này lần lượt là 79% và 75%. Ông giải thích rằng khi đã nắm được quy trình làm việc của khách, công ty có quyền định giá và margin tự tăng lên.
3. **AI làm cho mô hình này dễ hơn.** Theo Schmidt, chính AI có thể tự động hoá nhiều việc tích hợp (map dữ liệu, đọc tài liệu API, nối hệ thống), và agent cần người thiết kế lại quy trình công việc trước khi làm được việc của một nhân viên thật.

Tóm lại, theo cách nhìn này, FDE không phải chi phí mà là khoản đầu tư: tiền bỏ ra hôm nay để công ty trở thành nơi dữ liệu và quy trình của khách đi qua, và từ đó khó bị thay thế.

- {: style="--v:63.2"} ServiceNow, lúc IPO **63,2%**
- {: style="--v:79"} ServiceNow, năm 2024 **79%**
- {: style="--v:54.1"} Workday, lúc IPO **54,1%**
- {: style="--v:75"} Workday, năm 2024 **75%**
{: .bars style="--max:100"}

Hình 1. Biên lợi nhuận gộp lúc IPO và năm 2024. Nguồn: Joe Schmidt, a16z, 04/06/2025.
{: .caption}

## Palantir: bằng chứng hay ngoại lệ?

Ai ủng hộ FDE cũng nhắc Palantir. Bài của Lak Ananth (N47, 9/2025) ghi rằng Palantir giữ được biên lợi nhuận gộp trên 80% dù triển khai thực địa rất nhiều. Bài của Adam Spatacco trên The Motley Fool (10/2026) dẫn kết quả quý 2 của Palantir: doanh thu 1,94 tỷ USD, tăng 93% so với cùng kỳ; biên lợi nhuận hoạt động điều chỉnh 62%; 220 hợp đồng từ 1 triệu USD trở lên trong quý. Spatacco lập luận rằng công ty tư vấn kiếm tiền từ giờ làm của nhân viên nên margin thấp, còn Palantir triển khai cùng một nền tảng phần mềm cho nhiều khách nên chi phí không tăng theo doanh thu. FDE ở đây là cách đưa phần mềm vào, không phải sản phẩm bán ra.

Nhưng chính a16z lại có bài phản biện. Marc Andrusko (1/2026), trong *The Palantirization of Everything*, cho rằng mô hình Palantir khó sao chép, vì:

- Palantir giải bài toán sống còn (chống khủng bố, gian lận), đủ đắt để biện minh cho nhiều tháng kỹ sư ngồi tại chỗ. Một công cụ giúp doanh nghiệp vừa tăng hiệu suất vài phần trăm thì không.
- Hợp đồng của Palantir có thể trị giá hàng chục triệu USD mỗi năm, nhiều năm, và Palantir tự bỏ tiền trả công kỹ sư lúc đầu để giành khách.
- FDE của Palantir là những người toàn năng hiếm có. Nhiều startup chỉ đổi tên kỹ sư pre-sales thành FDE.

Andrusko viết rằng phần lớn công ty sao chép "phong cách" Palantir đang tự biến mình thành **"expensive services businesses with a software valuation multiple"**, tức một doanh nghiệp dịch vụ đắt đỏ được định giá như công ty phần mềm.

Nhận định của mình: Palantir cho thấy mô hình *có thể* có lãi, chứ không cho thấy mô hình *sẽ* có lãi. Điều khác biệt nằm ở thứ nằm dưới FDE: một nền tảng đủ chung để công việc ở khách này dùng lại được cho khách sau.

## Con số thật của mảng dịch vụ

Để thấy rủi ro, hãy nhìn một công ty đã tách hai mảng trong báo cáo. Bài của Agentic Exits (một công ty tư vấn mua bán sáp nhập phần mềm, 12/2026) tính từ báo cáo năm tài chính 2026 của Salesforce:

- Mảng thuê bao và hỗ trợ: doanh thu khoảng 39,4 tỷ USD, biên lợi nhuận gộp khoảng 82,7%.
- Mảng dịch vụ chuyên nghiệp và khác: doanh thu khoảng 2,1 tỷ USD, chi phí cao hơn doanh thu, biên lợi nhuận khoảng âm 15,8%.

Tức là ngay ở công ty mà Schmidt dùng làm ví dụ thành công, phần dịch vụ vẫn lỗ. Nó tồn tại để phần thuê bao bán được. Bài của N47 cũng nhắc mức margin quen thuộc mà giới phê bình hay dẫn: dịch vụ truyền thống khoảng 30 đến 40%, phần mềm từ 70 đến 80% trở lên.

Agentic Exits nói thêm một điều đáng chú ý với founder: khi định giá công ty, bên mua tách doanh thu phần mềm định kỳ ra khỏi doanh thu gắn với sức lao động, và họ "chuẩn hoá" chi phí FDE dù công ty xếp nó vào giá vốn hay vào chi phí bán hàng. Nói cách khác, đổi tên khoản chi không làm nó biến mất trong mắt người mua. Bài cũng ghi nhận rằng chưa có nghiên cứu công khai nào đo riêng cách bên mua định giá doanh thu nặng FDE.

## Các công ty đang tính giá FDE thế nào

Báo cáo *The FDE Advantage* của ICONIQ (2026), dựa trên khảo sát các công ty xây sản phẩm AI trong báo cáo *State of AI 2026* của họ, cho thấy chưa có cách làm chung:

- 37% đã dùng FDE, 22% đang tuyển, 50% định biến FDE thành phần cố định trong cách đi thị trường.
- 30% gộp FDE vào giá thuê bao, 29% tính phí dịch vụ riêng, 25% làm kiểu lai.
- 38% coi FDE chủ yếu là động cơ doanh thu (mở rộng hợp đồng, giữ khách), 24% coi là nguồn thông tin cho sản phẩm.

Ba ví dụ ICONIQ đưa ra cho thấy khoảng cách rất lớn: một công ty AI giai đoạn đầu bán hợp đồng năm 40 đến 45 nghìn USD kèm một tuần hỗ trợ FDE; một công ty AI doanh nghiệp đã niêm yết tính 500 nghìn USD cho một dự án thử sáu tháng và chỉ nhận việc nếu chứng minh được tác động tài chính gấp 10 lần; một công ty hạ tầng niêm yết tính theo giờ, tới 10 nghìn USD một ngày cho FDE. ICONIQ cũng nói các công ty thường không tách được bao nhiêu phần của một hợp đồng là nhờ FDE.

| Công ty | Cách tính tiền | Điều đi kèm |
|---|---|---|
| AI, giai đoạn đầu | Hợp đồng năm 40 đến 45 nghìn USD | Một tuần hỗ trợ FDE |
| AI doanh nghiệp, đã niêm yết | 500 nghìn USD cho dự án thử sáu tháng | Chỉ nhận khi chứng minh được tác động tài chính gấp 10 lần |
| Hạ tầng, đã niêm yết | Theo giờ, tới 10 nghìn USD một ngày cho FDE | Không nêu |

Bảng 1. Ba cách tính tiền cho FDE. Nguồn: ICONIQ, *The FDE Advantage*, 2026.
{: .caption}

Cách tính giá kéo theo cách trả lương. Cũng theo ICONIQ, 65% FDE có phần lương biến đổi, tỷ lệ trung bình 73/27 giữa lương cứng và biến đổi, thường gắn với việc khách gia hạn. Bài của Insight Partners (7/2026) lại khuyên nghiêng về lương cứng, vì thưởng ngắn hạn nặng sẽ phạt kỹ sư vì những chậm trễ của khách mà họ không kiểm soát được.

## Looker: khi phép tính được làm trước

Ví dụ rõ nhất về "làm phép tính trước khi tuyển" là Looker, kể trong bài của First Round Review (2/2026). Frank Bien, CEO cũ, kể rằng lúc đầu họ còn phân vân nên bán 500 hay 5.000 USD một tháng. Ông kết luận cần khoảng 25.000 USD mỗi khách mỗi năm; khoảng 2.000 khách sẽ cho khoảng 100 triệu USD doanh thu định kỳ, đủ cho con đường IPO. Chính con số đó biện minh cho việc đầu tư FDE từ sớm. Lloyd Tabb, đồng sáng lập, kể Looker đưa FDE vào ngay giai đoạn dùng thử, làm trên dữ liệu thật của khách, để khách dùng đủ nhiều và thấy yên tâm khi trả tiền.

Bien cũng nói điều ngược lại: nếu không rõ mình cần 2.000 hay 100.000 khách, thì vụ đặt cược này "cực kỳ rủi ro", và công ty có thể "đốt tiền của nhà đầu tư". Bài của First Round gọi đầu tư FDE là một vụ cược tốn kém, có thể đốt tiền rất nhanh nếu phép tính không khớp.

Từ các ý kiến trong bài, có thể rút ra bốn điều kiện: khách là doanh nghiệp lớn (James Honsa, từng ở Ironclad, nói đây "theo định nghĩa là chuyển động lên thị trường cao cấp", không hợp với freemium); bài toán của khách đa dạng và khó; sản phẩm chưa bị khoá vào một lộ trình cứng; và hiểu unit economics đủ để tính trước cần bao nhiêu người. Một chi tiết đáng học từ Ironclad: họ tính giá theo từng quy trình (workflow), nên khi khách muốn làm thêm thì phần "phình phạm vi" trở thành thứ bán được, thay vì thành việc làm không công.

## Mặt kia: phía khách hàng cũng làm phép tính

Hầu hết bài viết nhìn từ phía nhà cung cấp. Gartner (9/2026) nhìn từ phía khách và đưa ra một dự đoán gắt: đến 2028, 70% doanh nghiệp sẽ bỏ các hệ thống agentic AI do FDE của nhà cung cấp xây, vì bị "mắc kẹt bởi chi phí tăng vọt" và không tự phát triển tiếp được. Gartner cũng dự đoán đến 2028, dưới 20% các hợp đồng FDE biến được nhu cầu lặp lại của khách thành tính năng trong sản phẩm lõi. Đây là dự đoán, không phải số đo.

Mukul Saha, chuyên gia phân tích của Gartner, cảnh báo về "FDE washing": nhiều nhà cung cấp gắn nhãn FDE cho dịch vụ triển khai hay tư vấn thông thường, có nơi tính phí cao mà không có chiều sâu tương xứng. Gartner khuyên doanh nghiệp ký trước về sản phẩm bàn giao, chuyển giao kiến thức, quyền sở hữu trí tuệ và kế hoạch rút lui, và đo thành công bằng việc mình tự vận hành được hệ thống, không phải bằng việc triển khai xong.

Thomas Otter (12/2025), một nhà đầu tư, nói thẳng hơn: nếu FDE được tính tiền theo giờ, họ làm cho dự án chứ không làm cho sản phẩm; và xây riêng cho một khách là dự án, không phải sản phẩm. Ông dẫn lịch sử SAP như mẫu hình đúng: kỹ sư thời đầu ngồi ở chỗ khách, rồi SAP biến bài học thành nền tảng, còn việc tư vấn giao cho đối tác như IBM hay các hãng kiểm toán.

## Nhận định: phép tính thật nằm ở tốc độ chuyển code thành sản phẩm

Đọc qua các nguồn, mình thấy các bên tranh luận gần như đồng ý với nhau ở một điểm, dù kết luận khác nhau: FDE chỉ có lãi khi công việc ở khách hàng được biến thành sản phẩm dùng chung. Những gợi ý cụ thể nhất đều xoay quanh điều đó:

- Andrusko: đặt giới hạn thời gian (ví dụ 90 ngày đến production), giới hạn số kỹ sư trên mỗi 1 triệu USD doanh thu định kỳ của một khách, và mỗi quý gom code viết riêng thành template hay cấu hình.
- Ananth: theo dõi tỷ lệ cải tiến ở thực địa được đưa vào sản phẩm lõi, và cảnh giác khi số FDE tăng tuyến tính theo số khách.
- Marcello Pedersen ở Databricks (Insight Partners): mục tiêu là "tự làm mình hết việc", bằng cách nâng năng lực đội của khách và đưa phần việc mới ở thực địa vào nền tảng.

1. **Làm ở chỗ khách** Có giới hạn thời gian, ví dụ 90 ngày đến production.
2. **Gom code riêng** Mỗi quý chuyển thành template hay cấu hình.
3. **Đưa vào sản phẩm lõi** Theo dõi tỷ lệ cải tiến thực địa được đưa vào.
4. **Khách sau nhẹ hơn** Mỗi khách mới cần ít công sức FDE hơn khách trước.
{: .flow .loop}

Hình 2. Vòng lặp khiến FDE thành khoản đầu tư. Nhận định của người viết, ghép từ gợi ý của Andrusko, Ananth và Pedersen.
{: .caption}

Nhận định riêng của mình: nếu số FDE phải tăng cùng tốc độ với số khách, thì đó là công ty dịch vụ, dù tên nghề nghe hấp dẫn đến đâu. Còn nếu mỗi khách mới cần ít công sức hơn khách trước, thì FDE đúng là khoản đầu tư. Với người làm nghề, điều này cũng là một tín hiệu: nơi đáng làm là nơi công việc của bạn trở thành sản phẩm, vì đó cũng là nơi vai trò của bạn được coi trọng lâu dài.

## Checklist thực hành

Cho founder hoặc người quyết định lập đội FDE:
- [ ] Viết ra phép tính kiểu Looker: giá mỗi khách mỗi năm, cần bao nhiêu khách, mỗi khách tốn bao nhiêu tuần FDE, trước khi tuyển người đầu tiên.
- [ ] Chọn rõ cách tính giá FDE (gộp, phí riêng hay lai) và ghi lý do.
- [ ] Đặt giới hạn thời gian cho mỗi lần triển khai và giới hạn số kỹ sư trên mỗi đơn vị doanh thu của một khách.
- [ ] Mỗi quý đếm xem bao nhiêu phần code viết riêng đã thành template, cấu hình hay tính năng chung.
- [ ] Theo dõi xem số FDE có đang tăng tuyến tính theo số khách hay không.

Cho doanh nghiệp đang mua dịch vụ có FDE:
- [ ] Ghi trong hợp đồng: sản phẩm bàn giao, chuyển giao kiến thức, quyền sở hữu trí tuệ và kế hoạch rút lui.
- [ ] Có một người bảo trợ chịu trách nhiệm về kết quả kinh doanh, không chỉ về ngân sách triển khai.
- [ ] Hỏi nhà cung cấp: "FDE" của họ khác gì đội triển khai hay tư vấn thông thường.

Cho kỹ sư đang cân nhắc làm FDE:
- [ ] Hỏi công ty: công việc của FDE được đưa vào sản phẩm thế nào, và ai chịu trách nhiệm việc đó.
- [ ] Hỏi FDE có bị tính tiền theo giờ không, và lương biến đổi gắn với chỉ số nào.
