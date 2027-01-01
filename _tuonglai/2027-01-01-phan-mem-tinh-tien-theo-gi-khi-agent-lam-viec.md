---
title: "Khi agent làm việc thay người, phần mềm sẽ tính tiền theo gì? Ghế, mức dùng và kết quả"
date: 2027-01-01 07:00:00 +0700
topic: "Mô hình kinh doanh"
summary: "Lâu nay, phần mềm doanh nghiệp thường bán theo số người dùng. Khi một agent làm được việc của nhiều người, cách tính đó bắt đầu lung lay. Bài này đọc hai nghiên cứu của Bain, khảo sát của Oliver Wyman và Futurum, cùng dự báo của Deloitte, để xem giá phần mềm đang thật sự đổi ra sao, và vì sao nó đổi chậm hơn nhiều người nói."
sources:
  - title: "Per-Seat Software Pricing Isn't Dead, but New Models Are Gaining Steam"
    author: "Eric Maltiel, Josh Sandberg"
    site: "Bain & Company"
    date: "09/10/2025"
    url: "https://www.bain.com/insights/per-seat-software-pricing-isnt-dead-but-new-models-are-gaining-steam/"
  - title: "AI Pricing: A Reality Check on Effort, Usage, and Outcomes"
    author: "Eric Maltiel, Josh Sandberg"
    site: "Bain & Company"
    date: "10/08/2026"
    url: "https://www.bain.com/insights/ai-pricing-a-reality-check-on-effort-usage-and-outcomes/"
  - title: "Managing the AI pricing transition: Seats versus usage"
    author: "Steven Eisenberg, Gianluca Corradi, Prasan Srinivasan"
    site: "Oliver Wyman"
    date: "22/10/2026"
    url: "https://www.oliverwyman.com/our-expertise/insights/2026/oct/managing-ai-pricing-transition-beyond-seats.html"
  - title: "42.9% of Buyers Prefer Consumption Pricing for GenAI, Reject It for Core SaaS"
    author: "Keith Kirkpatrick"
    site: "The Futurum Group"
    date: "10/04/2026"
    url: "https://futurumgroup.com/press-release/42-9-of-buyers-prefer-consumption-pricing-for-genai-reject-it-for-core-saas/"
  - title: "SaaS meets AI agents: Transforming budgets, customer experience, and workforce dynamics"
    author: "Deloitte Center for Technology, Media & Telecommunications"
    site: "Deloitte Insights"
    date: "18/11/2025"
    url: "https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/saas-ai-agents.html"
---

Ba bài gần nhất của mục Future nhìn vào người làm phần mềm: người mới vào nghề, năng suất, chất lượng code. Bài đầu năm nay nhìn sang phía bên kia của cùng một thay đổi: **cách phần mềm được bán**. Đây không chỉ là chuyện của phòng kinh doanh. Cách tính tiền quyết định sản phẩm phải đo cái gì, hệ thống billing phải làm gì, và một đội kỹ sư xây agent sẽ được trả công dựa trên con số nào.

Câu hỏi bắt đầu từ một phép tính đơn giản. Phần lớn phần mềm doanh nghiệp (SaaS) bán theo **ghế** (seat): mỗi người dùng một giấy phép mỗi tháng. Cách này hợp lý khi giá trị của phần mềm tăng theo số người dùng nó. Nhưng theo Deloitte (18/11/2025), AI agent "could conceivably give one user the power of many users": một người cùng vài agent có thể làm việc của nhiều người, và khi công ty khách cần ít người hơn, bên bán phần mềm theo ghế mất doanh thu đúng lúc sản phẩm của họ làm được nhiều hơn.

Từ đó sinh ra khẩu hiệu "seats are dead". Các nguồn dưới đây cho thấy bức tranh chậm và rối hơn khẩu hiệu đó nhiều.

## Ghế chưa chết, nhưng không còn đứng một mình

Tháng 10/2025, hai partner của Bain là Eric Maltiel và Josh Sandberg xem cách hơn 30 công ty SaaS (không tính công ty sinh ra từ AI) định giá phần AI mới thêm vào. Kết quả, theo bài của họ:

- Khoảng **35%** tăng giá mỗi ghế và gộp AI vào các gói sẵn có. Zoom là ví dụ họ nêu.
- Khoảng **65%** giữ ghế và **thêm một "đồng hồ đo" AI** bên trên: tính theo lượt dùng hoặc quyền dùng tính năng. Adobe và Salesforce là ví dụ.
- **Không công ty nào** bỏ hẳn ghế để chuyển sang tính theo mức dùng hay theo kết quả.

Kết luận của họ: "seats are dead" là nói quá, nhưng cảm giác đằng sau nó không sai hẳn. Câu kết bài: "Seats may not be dead, but they are no longer the only game in town."

Vì sao không ai bỏ hẳn ghế? Bain nêu ba lớp trở ngại. Bên trong công ty: nhiều nơi không có telemetry (dữ liệu đo việc dùng sản phẩm) và hệ thống billing đủ để tính tiền theo mức dùng. Ở khâu bán hàng: nhân viên được huấn luyện và trả thưởng theo số ghế bán ra. Ở phía khách: bộ phận mua hàng quen mua theo đầu người, và muốn trả tiền cho agent thì phải chuyển ngân sách từ quỹ lương sang quỹ phần mềm.

Trở ngại khó nhất, theo Bain, là **khách phải chi thêm trước khi tiết kiệm được**. Ví dụ của họ: một agent giá 40.000 USD có thể dần thay một nhân viên phát triển kinh doanh (sales development rep) giá 80.000 USD. Nhưng trong thời gian chưa rõ bao lâu, khách vẫn trả cả hai, tức là tăng chi phí 50%. Bain gợi ý lùi ngày thanh toán, hợp đồng linh hoạt, hoặc cam kết hiệu quả để lấp khoảng này.

## "Tính theo mức dùng" thật ra là ba thứ khác nhau

Mười tháng sau (10/08/2026), cùng hai tác giả quay lại với dữ liệu lớn hơn: bảng giá công khai của khoảng 200 công ty B2B SaaS, xem tháng 6/2026. Điểm mới của bài là tách bạch những từ mà báo chí hay dùng lẫn lộn. Họ chia làm ba loại:

| Loại | Tính tiền theo | Ví dụ | Ai chịu rủi ro chất lượng |
|---|---|---|---|
| Công sức (effort) | Tài nguyên AI tiêu tốn: token, compute, giờ chạy agent | Hạ tầng, nền tảng AI rộng | Khách |
| Đầu ra (output) | Thứ AI làm ra: bản tóm tắt, bản nháp, bản ghi được cập nhật | Ứng dụng tập trung vào một việc | Khách |
| Kết quả (outcome) | Một kết quả kinh doanh: yêu cầu của khách được giải quyết, tiền bị gian lận được thu hồi | Chăm sóc khách hàng (Zendesk, Sierra, Fin) | Bên bán |

Bảng 1. Ba cách tính tiền cho AI. Tự vẽ theo phân loại của Bain, 10/08/2026; cột cuối là cách hiểu của người viết.
{: .caption}

Câu phân biệt dễ nhớ nhất trong bài: "A recommended lead is an output, but a qualified lead is an outcome." Một khách hàng tiềm năng được gợi ý là đầu ra; một khách hàng tiềm năng đã được xác nhận là kết quả. Với cách tính theo đầu ra, "the vendor gets paid regardless of whether the output creates value": bên bán vẫn được trả dù thứ làm ra có giá trị hay không.

Tỉ lệ họ đếm được ở các công ty có đồng hồ đo AI:

- {: style="--v:35"} Theo công sức **35%**
- {: style="--v:55"} Theo đầu ra **55%**
- {: style="--v:10"} Theo kết quả **10%**
{: .bars style="--max:100"}

Hình 1. Các công ty có đồng hồ đo AI tính tiền theo gì (số xấp xỉ, từ bảng giá của khoảng 200 công ty B2B SaaS). Nguồn: Bain, 10/08/2026.
{: .caption}

Bain còn thấy ba điều đáng chú ý. Thứ nhất, khoảng **một phần năm** công ty sinh ra từ AI vẫn chủ yếu bán theo ghế. Thứ hai, về tỉ lệ ba loại trên, không có khác biệt đáng kể giữa công ty sinh ra từ AI và công ty SaaS cũ thêm đồng hồ đo AI. Thứ ba, và đây là điểm mình thấy quan trọng nhất: khoảng **bốn phần năm** bên bán chọn mô hình **dung lượng** (capacity), tức khách mua trước một lượng cố định, dùng vượt thì trả thêm, không dùng hết thì không được hoàn hay chuyển sang kỳ sau. Tín dụng Rovo của Atlassian, gói Now Assist của ServiceNow, tín dụng Firefly của Adobe đều thuộc loại này. Bain viết: "In practice, most usage-based pricing is capacity-based pricing with overages."

Tính theo kết quả có thật, nhưng hẹp. Nó chỉ chạy được khi kết quả **quan sát được**, **quy được rõ cho AI**, và **ghi được vào hợp đồng**. Chăm sóc khách hàng đạt cả ba tốt nhất. Marketing, quyết định nhân sự và năng suất kỹ sư phần mềm thì thường không. Câu chốt của Bain: "The specific meter is the strategy", tức chọn đồng hồ đo cái gì mới là chiến lược, còn nhãn "usage" hay "outcome" chỉ là tiêu đề.

## Phía người mua: muốn đo cho AI, muốn cố định cho phần lõi

Nếu bên bán chậm đổi, bên mua có muốn đổi không? Hai khảo sát cho câu trả lời khá giống nhau: **muốn cả hai, tuỳ phần**.

Khảo sát của Futurum với 830 người ra quyết định IT trên thế giới (công bố 10/04/2026, nửa đầu 2026) cho thấy một sự tách đôi:

| Nhóm phần mềm | Thích tính theo mức dùng | Thích tính theo kết quả |
|---|---|---|
| Phần lõi (như ERP, CRM) | 30,1% (giảm 5,8 điểm) | 21,7% (tăng từ 18,4%) |
| Tính năng GenAI | 42,9% (tăng 5,3 điểm) | 26,8% (giảm từ 30,9%) |

Bảng 2. Người mua thích cách tính tiền nào. Nguồn: Futurum, 10/04/2026. Thông cáo không nêu chi tiết cách chọn mẫu.
{: .caption}

Với phần lõi, tỉ lệ thích giá cố định hoặc mua đứt còn tăng từ 18,7% lên 22,5%. Điều đáng chú ý là mức thích tính theo kết quả cho GenAI lại **giảm**. Futurum cho rằng lý do là người mua chưa biết định nghĩa và đo kết quả của AI thế nào. Keith Kirkpatrick, người viết thông cáo, kết luận: "Vendors offering a single pricing model across their entire portfolio will frustrate buyers in one dimension or the other", và gợi ý mô hình lai: thuê bao ổn định cho phần lõi, đo theo mức dùng cho phần AI.

Oliver Wyman (22/10/2026) khảo sát hơn 150 người mua phần mềm ở Bắc Mỹ và thấy cùng một mâu thuẫn:

- Gần **hai phần ba** có cảm nhận tốt về tính theo mức dùng, thấy dễ hiểu hơn.
- Nhưng khoảng **chín phần mười** lo chi phí khó đoán trước.
- Gần **65%** nói các tính năng AI gắn sẵn chưa tạo ra tác động kinh doanh đo được, và gần **80%** đã cắt hoặc dừng các dự án AI thử nghiệm không chứng minh được lợi ích.
- Dù vậy, gần **80%** dự kiến chi cho AI sẽ tăng tới 2029, và khoảng **93%** sẵn lòng chia một phần đáng kể phần tiết kiệm nhờ AI cho bên bán qua giá cao hơn.

Một phát hiện khác của Oliver Wyman giải thích vì sao ghế vẫn đứng vững: ít người mua nghĩ số ghế trong ba năm tới sẽ giảm mạnh hơn ba năm qua. Nói cách khác, làn sóng agent thay người chưa đến nhanh như lo ngại, nên bên bán có thêm thời gian. Họ gọi đó là một cửa sổ để hành động, không phải một sự ân xá trọn vẹn.

## Vì sao chi phí mới là lý do thật

Có một lý do ít được nói tới nhưng theo mình có lẽ mạnh hơn cả chuyện số ghế: **chi phí**. Phần mềm truyền thống gần như không tốn thêm gì khi khách dùng nhiều hơn. Phần mềm có AI thì khác: theo Oliver Wyman, mỗi lần tương tác với AI lại tốn thêm token và compute. Bain (2025) cũng nói suy luận (inference), fine-tuning và R&D riêng cho AI là đắt và có thể còn tăng.

Bán theo ghế với giá cố định nghĩa là khách càng dùng nhiều, lợi nhuận trên khách đó càng mỏng, tới mức có thể lỗ. Vì thế Oliver Wyman khuyên bên bán chạy thử mô hình doanh thu, chi phí suy luận và biên lợi nhuận ở mức **gấp ba và gấp năm** mức dùng hiện tại, để xem việc khách dùng nhiều lên làm lợi nhuận tăng hay mòn đi.

Họ cũng đưa ra hai câu hỏi để quyết định có nên chuyển sang tính theo mức dùng:

- **Có nên chuyển sang tính theo mức dùng không?**
  - Có khả thi không: đơn vị đo khách hiểu được, theo dõi và tính tiền chính xác, khách lập được ngân sách
    - Không: **giữ ghế, gộp AI hoặc bán gói thêm cố định**
    - Có: xét tiếp có lợi không
      - Doanh thu vượt chi phí và hơn hẳn bán theo ghế: **chuyển, nhất là khi tự động hoá làm giảm số ghế**
      - Chưa rõ: **mô hình lai, ghế tối thiểu cộng phần đo theo mức dùng**
{: .tree}

Hình 2. Hai câu hỏi trước khi bỏ ghế. Tự vẽ theo khung của Oliver Wyman, 22/10/2026; nhánh "Không" là gợi ý của người viết.
{: .caption}

Họ thừa nhận trường hợp rõ ràng rất hiếm, và với phần lớn bên bán thì câu trả lời không rõ. Một ví dụ thực tế trong bài: một công ty tung ra agent theo dõi danh mục đầu tư, giữ giá thuê bao cũ và thêm hạn mức tính theo "compute unit". Khách thấy đơn vị này khó hiểu và ngại trả theo lượt. Công ty phải đổi sang đếm theo những việc quen thuộc như số lần lấy dữ liệu, thì khách mới dễ hiểu và dễ dự trù.

## Nhìn xa hơn: dự báo tới 2030

Deloitte (18/11/2025) dẫn hai dự báo của Gartner tới năm 2030: khoảng 35% công cụ SaaS đơn lẻ (point-product) sẽ bị agent thay thế hoặc hấp thụ, và ít nhất 40% chi tiêu SaaS doanh nghiệp sẽ chuyển sang tính theo mức dùng, theo agent hoặc theo kết quả. Deloitte cũng dẫn số liệu của Maxio: 83% công ty SaaS sinh ra từ AI đang có cách tính theo mức dùng.

Nhưng chính Deloitte nói việc thay ứng dụng doanh nghiệp bằng agent "won't be in 2026", và cần ít nhất năm năm. Thay đổi sẽ bắt đầu ở việc đơn giản như chăm sóc khách hàng, rồi mới lan sang ERP và CRM. Và họ nhắc rằng các bên cần thống nhất định nghĩa "agent", "task", "outcome", trong khi "agentic systems still need to prove that they can produce consistent and reliable value."

## Nhận định: đồng hồ đo là một quyết định kỹ thuật

Sau khi đọc các nguồn trên, đây là mấy điều mình rút ra. Phần này là nhận định của người viết.

**Thay đổi đang diễn ra ở tầng trên, không phải tầng dưới.** Ghế không biến mất mà trở thành phần nền, còn AI được đo thêm ở trên. Dạng phổ biến nhất không phải "trả theo lượt" đúng nghĩa mà là mua trước tín dụng. Nếu bạn đang đọc tin "SaaS đã chết", số liệu của Bain là liều thuốc tỉnh táo tốt.

**Tính theo kết quả đi cùng khả năng đo kết quả.** Chăm sóc khách hàng đi trước vì "một yêu cầu đã được giải quyết" đo được, quy được cho agent, và ghi được vào hợp đồng. Điều này nối với [loạt bài FDE]({{ '/future/fde-thoi-agent/' | relative_url }}): thứ đầu tiên một FDE giao cho khách thường là bộ eval, và bộ eval tốt cũng chính là nền để hai bên đồng ý "thế nào là xong việc". Ai đo được kết quả đáng tin, người đó có quyền bán theo kết quả.

**Với kỹ sư, giá là yêu cầu sản phẩm.** Bain nhắc tới telemetry và billing, Oliver Wyman nhắc tới theo dõi mức dùng, tính tiền và hạn mức. Đó đều là việc của đội kỹ thuật. Một sản phẩm AI không đo được chính xác mình đã làm bao nhiêu việc và tốn bao nhiêu token cho mỗi việc thì sẽ không đổi được cách tính tiền, dù đội kinh doanh muốn đến đâu.

**Người mua cũng cần đổi cách tính.** Ví dụ agent 40.000 USD thay vị trí 80.000 USD của Bain cho thấy bài toán thật nằm ở ngân sách: khi agent làm việc của người, tiền phải đi từ quỹ lương sang quỹ phần mềm, và trong một thời gian khách trả cả hai. Bên mua nào không có con số nền (việc đó hiện tốn bao nhiêu, mất bao lâu) sẽ khó đòi được cam kết kết quả từ bên bán.

## Checklist thực hành

- [ ] Nếu bạn xây sản phẩm AI: ghi log cho mỗi việc agent làm xong, kèm số token và chi phí suy luận, ngay từ bây giờ, trước khi ai đó hỏi đến cách tính tiền.
- [ ] Tính thử biên lợi nhuận ở mức dùng gấp 3 và gấp 5 hiện tại, như Oliver Wyman gợi ý, để biết giá cố định có đang lỗ trên khách dùng nhiều không.
- [ ] Khi chọn đơn vị tính tiền, chọn thứ khách hiểu (một ticket, một báo cáo, một lần truy xuất) thay vì đơn vị kỹ thuật như "compute unit".
- [ ] Phân biệt rõ đầu ra và kết quả trong mọi hợp đồng: thứ được đếm là "bản nháp được tạo" hay "việc được hoàn thành và khách chấp nhận".
- [ ] Nếu bạn là bên mua: đo con số nền của quy trình (thời gian, chi phí mỗi việc) trước khi ký hợp đồng AI, để có căn cứ đòi cam kết kết quả.
- [ ] Với hợp đồng mua trước tín dụng, hỏi rõ tín dụng có được chuyển sang kỳ sau không, giá vượt hạn mức là bao nhiêu, và có cảnh báo khi sắp hết không.
- [ ] Đặt trần chi tiêu và cảnh báo hằng tháng cho mọi công cụ AI tính theo mức dùng trong đội.
- [ ] Khi đọc một dự báo kiểu "SaaS đã chết", tìm số liệu về cách các công ty thật đang định giá, như khảo sát bảng giá của Bain, trước khi tin.
