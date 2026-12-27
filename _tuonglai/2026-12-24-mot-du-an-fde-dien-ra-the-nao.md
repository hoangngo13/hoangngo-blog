---
title: "Một dự án FDE diễn ra thế nào: từ tuần đầu ở chỗ khách đến lúc tự rút lui"
date: 2026-12-24 18:00:00 +0700
redirect_from:
  - /tuong-lai-phan-mem/mot-du-an-fde-dien-ra-the-nao/
series: "FDE"
topic: "Công việc thực tế"
summary: "Bài thứ hai của loạt FDE đi vào công việc hằng ngày: một tuần của FDE trông ra sao, một dự án đi qua những pha nào ở OpenAI, ServiceNow, nCino, Ramp, làm sao đưa bài học về sản phẩm, đo thành công bằng gì, và vì sao mục tiêu cuối của FDE là tự làm mình thừa."
sources:
  - title: "What are Forward Deployed Engineers, and why are they so in demand?"
    author: "Gergely Orosz"
    site: "The Pragmatic Engineer"
    date: "12/08/2025"
    url: "https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers"
  - title: "Demystifying the forward deployed engineer"
    author: "Santosh Iyer, Samma Hafeez"
    site: "Insight Partners"
    date: "14/07/2026"
    url: "https://www.insightpartners.com/ideas/demystifying-forward-deployed-engineers/"
  - title: "How companies are building and scaling the FDE bench"
    author: "Santosh Iyer, Samma Hafeez"
    site: "Insight Partners"
    date: "21/07/2026"
    url: "https://www.insightpartners.com/ideas/scaling-fde-bench/"
  - title: "A day in the life: How four companies run FDE motions"
    author: "Santosh Iyer, Samma Hafeez"
    site: "Insight Partners"
    date: "27/07/2026"
    url: "https://www.insightpartners.com/ideas/a-day-in-the-life-how-four-companies-run-fde-motions/"
  - title: "What I learned as a forward-deployed engineer working at an AI startup"
    author: "Het Trivedi"
    site: "Baseten"
    date: "31/05/2024"
    url: "https://www.baseten.co/blog/what-i-learned-as-a-forward-deployed-engineer-working-at-an-ai-startup/"
  - title: "On the Forward Deployed Engineer, Product Led Growth and genuine adoption"
    author: "Thomas Otter"
    site: "Work in Progress (Substack)"
    date: "14/12/2025"
    url: "https://thomasotter.substack.com/p/on-the-forward-deployed-engineer"
  - title: "So You Want to Hire a Forward Deployed Engineer"
    author: "Shilpa Balaji, Jake Stauch, James Honsa, Frank Bien, Lloyd Tabb, Tiffany Siu"
    site: "First Round Review"
    date: "24/02/2026"
    url: "https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/"
---

[Bài trước]({{ '/future/fde-la-gi-va-vi-sao-cac-cong-ty-ai-can-ho/' | relative_url }}) trả lời câu hỏi FDE là gì và vì sao các công ty AI tranh nhau tuyển. Bài này hỏi một câu thực tế hơn: một FDE làm gì từ thứ Hai đến thứ Sáu, và một dự án của họ bắt đầu, kéo dài, kết thúc ra sao. First Round Review từng khuyên người đi phỏng vấn FDE hỏi ngay "một tuần điển hình trông thế nào", vì câu trả lời mơ hồ là dấu hiệu vai trò chưa rõ. Bài này gom những câu trả lời cụ thể nhất mà mình tìm được.

Một lưu ý trước khi đọc: gần như mọi mô tả dưới đây đến từ chính các công ty tuyển FDE (qua phỏng vấn trên The Pragmatic Engineer, các buổi thảo luận do Insight Partners tổ chức) hoặc từ một FDE kể về công việc của mình. Đó là bức tranh các công ty *muốn* vẽ về quy trình của họ. Ở cuối bài có cả những tiếng nói hoài nghi.

## Một tuần điển hình: gần như không có tuần nào giống tuần nào

Cách nhanh nhất để hình dung công việc là xem vài người làm nghề tự kể.

**Palantir.** The Pragmatic Engineer dẫn lại bài blog năm 2019 của Palantir về hai FDE (Palantir gọi là "Delta"). Một người ở Abu Dhabi dành vài ngày mỗi tuần tại chỗ khách hàng, trong các cuộc họp và trong việc "theo dõi, debug, triển khai hoặc cấu hình" phần mềm. Khi về văn phòng, người này sửa code nhỏ, review PR và lên kế hoạch giải pháp. Người kia ở São Paulo thì có nhịp thay đổi theo tháng: có tuần chủ yếu viết code và review, có tuần dồn vào việc khoanh vùng dự án cho khách hoặc kiểm tra tính năng đã xây có đúng nhu cầu người dùng không. Nhìn chung, tuần của một Delta chia ba phần: việc dự án của khách (phần chính), cải thiện nền tảng của Palantir (cấu hình data model, sửa lỗi ổn định, đẩy bản sửa vào platform), và việc nội bộ như email, họp, standup.

**Wonderful** (startup agent AI). Theo bài "A day in the life" của Insight Partners (27/7/2026), Panos Michelakis, một FDE ở văn phòng Hy Lạp, kể rằng mỗi ngày một khác: có ngày gần như toàn viết code và sửa bug, có ngày ở chỗ khách để làm việc với ban lãnh đạo và đội kỹ thuật của họ, có ngày làm với đội product và R&D. Michelakis mô tả vai trò là "một phần là systems engineer", tức người nối agent vào hệ thống cũ hoặc mới của khách, và nói FDE phải là "jack of all trades and master of at least one" (biết nhiều thứ và giỏi hẳn ít nhất một).

**Baseten** (hạ tầng chạy model). Het Trivedi, FDE ở Baseten từ đầu 2024, là người duy nhất trong các nguồn đưa ra tỉ lệ thời gian cụ thể cho một tuần của mình: khoảng **75%** kỹ thuật phần mềm và tối ưu model, **15%** tư vấn kỹ thuật và thiết kế giải pháp, **10%** quản lý quan hệ khách hàng. Việc cụ thể là đưa model của khách (mã nguồn mở, fine-tune hoặc tự xây) ra sau một API đạt yêu cầu về độ trễ, thông lượng và chi phí, rồi giữ cho traffic thật chạy ổn. Ví dụ Trivedi nêu: giảm độ trễ phục vụ 10 lần mà chi phí không đổi, hoặc mở rộng một pipeline để chịu lượng truy cập gấp 100 lần.

Về đi lại, The Pragmatic Engineer ghi nhận Palantir kỳ vọng khoảng 25% thời gian FDE ở chỗ khách, còn Commure ước tính đến 50%. Có những nơi làm việc khá đặc biệt: một cựu FDE Palantir kể từng làm ở dây chuyền lắp ráp cuối của Airbus và trong môi trường air-gapped (mạng tách biệt hoàn toàn khỏi internet).

Điểm chung của các lời kể: FDE không có một "ngày chuẩn". Thứ cố định là trách nhiệm với một kết quả của khách hàng, còn hình dạng của ngày làm việc thay đổi theo pha của dự án. Vậy nên cách hiểu công việc tốt hơn là nhìn theo vòng đời dự án.

## Vòng đời một dự án FDE

Ghép các nguồn lại, một dự án FDE có năm chặng khá rõ. Mỗi công ty gọi tên khác nhau, nhưng logic giống nhau.

1. **Cổng vào** Khách đã sẵn sàng chưa, và khi nào thì dừng?
2. **Khoanh vùng** Việc nào đáng làm nhất cho khách?
3. **Chứng minh** Eval từ ví dụ của khách có đạt không?
4. **Giao hàng** Đơn vị nhỏ nhất nào chạy trọn vẹn?
5. **Rút lui** Khách tự vận hành được chưa?
{: .flow .tu-0}

Hình 1. Năm chặng của một dự án FDE và câu hỏi phải trả lời ở mỗi chặng. Tự vẽ, ghép từ mô tả của các công ty trong bài.
{: .caption}

### Chặng 0: cổng vào, trước khi FDE đặt chân tới

Ở bài thứ nhất trong loạt của Insight Partners (14/7/2026), Irudayaraj (Alteryx) nhấn mạnh rằng khách hàng *quan tâm* chưa có nghĩa là khách hàng *sẵn sàng*, và cho rằng nếu làm lại thì nên nói rõ từ đầu những điều gì phải đúng trước khi một FDE tham gia. Alteryx coi FDE là "năng lực khan hiếm" và đặt nó sau một cánh cổng nghiêm ngặt, cùng với đội sales engineering và customer success. Cũng người này đề nghị định nghĩa luôn **điều kiện dừng** ("kill triggers") trước khi bắt đầu xây.

Thomas Otter (nhà đầu tư, từng làm tư vấn triển khai phần mềm nhân sự) đưa ra một phép thử tương tự từ góc hoài nghi: chỉ nên dùng FDE khi bài toán kỹ thuật phức tạp, phạm vi còn rất mơ hồ, vấn đề mới, và giá trị hợp đồng đủ lớn. Otter viết, đại ý, đừng mặc định sản phẩm nào cũng cần FDE, càng đừng mặc định cần nhiều.

### Chặng 1: khoanh vùng (scoping)

Đây là chặng mà gần như mọi nguồn đều coi là quan trọng nhất.

Ở OpenAI, theo Colin Jarvis (trưởng đội FDE, trên The Pragmatic Engineer), pha đầu là vài ngày tại chỗ khách: ngồi với người dùng, vẽ lại quy trình của họ, tìm chỗ có giá trị lớn nhất, làm prototype với dữ liệu tổng hợp (synthetic data), rồi cùng khách vẽ bảng trắng và xếp thứ tự ưu tiên các ý tưởng.

ServiceNow (Shailesh Ratadia, giám đốc FDE, trong bài "A day in the life") bắt đầu từ cấp C của các khách hàng chiến lược để tìm ra kết quả kinh doanh quan trọng nhất, rồi dùng process mining để tìm xem thời gian bị mất ở đâu và gắn một con số cho phần mất đó. Sau đó đội chỉ chọn **một** use case để xây.

Ramp có hẳn một nguyên tắc cho chặng này. Leo Mehr (trưởng đội FDE ở Ramp) gọi nó là "Always Be Scoping": nhiều yêu cầu của khách thực ra giải quyết được bằng cách chỉnh lại quy trình hoặc công cụ có sẵn, không cần viết dòng code nào, và hỏi thêm vài câu đã nhiều lần tiết kiệm cho đội vài ngày công.

nCino (Jon Perry, FDE) thì khoanh vùng theo kiểu ranh giới: tách rõ phần đội FDE chịu trách nhiệm (đưa khách dùng được các năng lực AI "Banking Advisor") khỏi phần chuyển sang đội triển khai, product hay customer success.

### Chặng 2: chứng minh, với eval làm thước đo

OpenAI tách riêng một pha validation trước khi xây thật. FDE quay lại chỗ khách để trả lời câu hỏi: việc vừa khoanh vùng có thật là thứ giá trị nhất có thể làm không. Nếu có, hai bên thống nhất tiêu chí chứng minh. Trong thực tế, theo Jarvis, việc này thường có nghĩa là **xây eval** với đầu vào và nhãn từ chính người dùng, mở rộng việc gắn nhãn, xây tính năng rồi "hill-climb" trên eval (cải tiến dần cho điểm eval tăng lên), và cuối cùng trình một báo cáo đối chiếu với mục tiêu. Lý do làm validation trước, theo lời Jarvis: "FDEs work in a ton of ambiguity" (FDE làm việc trong rất nhiều sự mơ hồ). Mục tiêu là đi nhanh và phát hiện sớm những bức tường không vượt qua được.

Chi tiết này đáng dừng lại. Ở thời Palantir, "chứng minh" thường là một dashboard chạy trên dữ liệu thật của khách. Ở thời AI, thứ chứng minh là một bộ eval mà khách hàng tin, vì nó được xây từ chính ví dụ và nhãn của họ.

### Chặng 3: giao hàng, bằng đơn vị nhỏ nhất chạy trọn vẹn

Pha delivery ở OpenAI có FDE ở chỗ khách vài ngày mỗi tuần để chốt chi tiết vấn đề và lấy dữ liệu, còn việc xây thường làm ở văn phòng OpenAI rồi demo lại cho khách. Họ nhắm tới "smallest unit possible", đơn vị nhỏ nhất có thể tạo ra một giải pháp chạy từ đầu đến cuối.

Các công ty đặt khung thời gian khá khác nhau cho chặng này (theo bài "A day in the life" của Insight Partners):

| Công ty | Khung thời gian một đợt |
|---|---|
| Rocketlane | 3 đến 4 tuần để ra giá trị production |
| nCino | 6 đến 8 tuần |
| ServiceNow | 12 đến 14 tuần |

Ratadia của ServiceNow tóm mục tiêu thành một câu, đại ý: lấy use case có tác động lớn nhất và bắt đầu cho thấy giá trị kinh doanh thật trong vòng 12 tuần.

Ở Baseten, Trivedi mô tả phần cuối của chặng này là "làm cứng" (hardening): test, benchmark kỹ lưỡng, thường làm ngay khi có khách ngồi cùng để không có bất ngờ kiểu "máy mình chạy được mà". Sau khi ship, FDE chuyển sang hỗ trợ để bàn giao trơn tru.

### Chặng 4: rút lui, tức là tự làm mình thừa

Đây là chặng làm FDE khác hẳn tư vấn kiểu tính tiền theo giờ. Gần như mọi công ty trong các buổi thảo luận của Insight Partners đều nói cùng một ý bằng những câu khác nhau:

- Aisien (ServiceNow) nói với trưởng nhóm của mình rằng mục tiêu là tự làm mình hết việc, "literally" (đúng nghĩa đen).
- Pedersen (Databricks) gọi đó là "work ourselves out of a job".
- Irudayaraj (Alteryx) nói FDE phải là một vòng học liên tục cho công ty, không phải cái nạng vĩnh viễn cho khách hàng.
- nCino coi việc khách hàng học được cách tự làm là một thành công ngang với một giải pháp FDE ship được. Khi đó quyền sở hữu chuyển đi và FDE sang bài toán tiếp theo.

Cách bàn giao cụ thể: ServiceNow chạy đợt chuyển giao kiến thức để đội developer của khách tự bảo trì, và mời CSM cùng sales tham gia ngay từ cuộc nói chuyện đầu tiên để có người tiếp nối khi FDE rời đi. Wonderful thì dẫn dắt trước để chứng minh giá trị, sau đó tổ chức workshop để cùng xây với kỹ sư của khách; có khách muốn FDE dẫn mọi đợt triển khai, có khách muốn đội của mình tự xây trên nền tảng.

## Phần việc ít ai thấy: đưa bài học về sản phẩm

Nếu chỉ có năm chặng trên, FDE không khác một đội tư vấn giỏi là bao. Thứ tạo khác biệt, theo các nguồn, là phần việc diễn ra *sau lưng* khách hàng: biến những gì học được ở hiện trường thành sản phẩm cho mọi khách hàng khác.

<figure>
<svg class="viz" viewBox="0 0 360 312" role="img" aria-label="FDE nhận bài toán từ một khách hàng và giao lại giải pháp, đồng thời đưa mẫu lặp lại về đội sản phẩm; đội sản phẩm đưa tính năng chung tới mọi khách hàng khác">
  <rect class="box" x="100" y="10" width="160" height="56" rx="8"/>
  <text class="b m" x="180" y="34">Một khách hàng</text>
  <text class="m" x="180" y="53">bài toán cụ thể</text>
  <path class="line" d="M150 66 V120" marker-end="url(#mui-ten)"/>
  <text x="86" y="98">bài toán</text>
  <path class="line" d="M210 122 V68" marker-end="url(#mui-ten)"/>
  <text x="220" y="98">giải pháp</text>
  <rect class="hl" x="100" y="122" width="160" height="56" rx="8"/>
  <text class="b m" x="180" y="146">FDE</text>
  <text class="m" x="180" y="165">ở hiện trường</text>
  <path class="line" d="M130 178 V204 H80 V244" marker-end="url(#mui-ten)"/>
  <text x="90" y="226">mẫu lặp lại</text>
  <rect class="box" x="10" y="246" width="140" height="56" rx="8"/>
  <text class="b m" x="80" y="270">Đội sản phẩm</text>
  <text class="m" x="80" y="289">và Research</text>
  <path class="line" d="M150 274 H208" marker-end="url(#mui-ten)"/>
  <rect class="box" x="210" y="246" width="140" height="56" rx="8"/>
  <text class="b m" x="280" y="270">Khách khác</text>
  <text class="m" x="280" y="289">dùng bản chung</text>
</svg>
<figcaption>Hình 2. Hai hướng làm việc của FDE: giao giải pháp cho một khách, và mang mẫu lặp lại về thành sản phẩm chung. Tự vẽ theo các ví dụ của OpenAI, Ramp, nCino và ServiceNow bên dưới.</figcaption>
</figure>

Các cơ chế cụ thể được kể lại:

- **OpenAI** (The Pragmatic Engineer): chia sẻ kiến thức hai tuần một lần với đội Research, báo cáo định kỳ hai tuần với trưởng bộ phận Product và các PM, một kênh Slack nội bộ "FDE Field notes", bootcamp hằng quý. Ví dụ hay được nhắc: ở một khách hàng tổng đài giọng nói, FDE xây eval cho model giọng nói; khi model làm chưa tốt, đội mang dữ liệu về cho Research cải thiện model, và cải tiến đó vào cả Realtime API.
- **Ramp**: nguyên tắc "Generalize our work", tránh những bản dựng một lần làm sản phẩm thêm phức tạp, tránh biến code thành một "con bạch tuộc" logic riêng cho từng khách. Ví dụ: với một công ty công nghệ quốc phòng có kế toán chính phủ phức tạp, đội xây một lớp trừu tượng cho hoàn ứng công tác phí ("per diem"), giờ các khách hàng khác của Ramp cũng dùng.
- **nCino**: code của FDE phải đạt cùng tiêu chuẩn và cùng bộ test như đội engineering lõi, để đội product chấp nhận và nhận quyền sở hữu. Perry kiểm tra mỗi bản dựng xem nó là trường hợp một lần hay một mẫu sẽ gặp lại; mẫu lặp lại thì được đưa vào sản phẩm.
- **ServiceNow**: khi một khách muốn tự mang guardrail của mình (tính năng ServiceNow chưa có), FDE làm cùng đội platform engineering từ sớm, xây xong rồi bàn giao để đưa vào sản phẩm ở quý sau.
- **Databricks** (Martin, trong bài thứ nhất của Insight Partners): phần nào tái sử dụng được thì nhà cung cấp phải giữ quyền sở hữu trí tuệ, nếu không nó không thể quay về sản phẩm; còn model riêng huấn luyện trên dữ liệu của khách thì thuộc về khách.

Nhưng cần đọc phần này với sự tỉnh táo. Trong bản cập nhật năm 2026, chính Gergely Orosz ghi rằng phần lớn FDE ở các công ty đang tuyển dường như **không** đóng góp ngược lại cho nền tảng, và vai trò này ngày càng giống một tổ hợp "solutions architect rành AI cộng product engineer". Thomas Otter nói thẳng hơn: xây cho riêng một khách hàng thì đó là dự án, không phải sản phẩm, và một công ty xoay quanh FDE có nguy cơ trở nên không khác gì một công ty tư vấn nặng phần mềm được quản lý kém.

## Không ai làm một mình: pod

Một hiểu lầm phổ biến là FDE là một "người hùng" đơn độc ở chỗ khách. Bài "How companies are building and scaling the FDE bench" (Insight Partners, 21/7/2026) cho thấy điều ngược lại. Miku Jha (ServiceNow) nói đơn vị giao hàng "luôn là một pod", "không bao giờ là một FDE đơn lẻ". Một FDE đóng vai chủ sở hữu và điều phối, còn data science, data engineering, chuyên gia nghiệp vụ và đối tác tích hợp được xoay vào khi cần.

Mỗi nơi chia vai khác nhau. Ở ServiceNow, FDE sở hữu bài toán. Ở Workato, CSM sở hữu tài khoản khách. Databricks và Wonderful dùng mô hình "two-in-a-box": một FDE (giống vai CTO) đi cặp với một deployment strategist (giống vai CEO). Ramp, theo The Pragmatic Engineer, có khoảng 15 FDE chia thành các pod, mỗi pod có một trưởng nhóm nhiều kinh nghiệm (thường 4 đến 15 năm) kèm cặp người trẻ, kể cả sinh viên mới ra trường.

## Đo thành công bằng gì

Các công ty đo rất khác nhau (theo Insight Partners, phần 2):

- **ServiceNow**: tỉ lệ chuyển từ "kích hoạt" sang "mở rộng", cộng số tài sản được sản phẩm hoá. Jha cho hai vế này trọng số ngang nhau.
- **Databricks**: giá trị kinh doanh mang lại, rồi mức độ dùng nền tảng.
- **Workato**: tăng trưởng mức sử dụng và tiêu thụ.
- **Wonderful**: giá trị tạo ra cho khách, và sự phát triển tự định hướng của chính FDE.
- **Ramp** (The Pragmatic Engineer): "We win when our customers win", đo bằng kết quả của khách, không bằng số tính năng ship.

| Công ty | Ai làm cùng FDE | Đưa bài học về sản phẩm | Đo thành công |
|---|---|---|---|
| ServiceNow | Một pod, FDE sở hữu bài toán | Làm cùng đội platform, vào sản phẩm quý sau | Kích hoạt sang mở rộng, số tài sản được sản phẩm hoá |
| Databricks | Đi cặp với deployment strategist | Giữ quyền sở hữu phần tái sử dụng được | Giá trị kinh doanh, rồi mức dùng nền tảng |
| Ramp | Pod có trưởng nhóm kèm cặp người trẻ | "Generalize our work", tránh bản dựng một lần | Kết quả của khách |

Bảng 1. Ba công ty đặt cạnh nhau theo ba phần vừa nói. Nguồn: Insight Partners (ServiceNow, Databricks), The Pragmatic Engineer (Ramp).
{: .caption}

Hai chi tiết về đãi ngộ cũng nói lên bản chất công việc. Databricks khi định mức lương cho FDE chỉ đặt trọng số phần kỹ sư phần mềm khoảng 40%, thấp hơn mức 70% đội từng giả định, vì đây không phải ghế "kỹ sư thuần". Và các lãnh đạo trong buổi thảo luận khuyên lương nên nặng phần cố định, vì thưởng gắn với kết quả ngắn hạn sẽ phạt kỹ sư vì những chậm trễ ngoài tầm kiểm soát của họ.

## Những ngày tệ

Không nguồn nào giấu mặt khó của nghề:

- **Bị chặn quyền truy cập.** Srikrishnan Ganesan (CEO Rocketlane) lấy ví dụ một ngày tệ: FDE bay tới chỗ khách, bị kẹt vì chưa được cấp quyền truy cập, và mất hết đà.
- **Chuyển ngữ cảnh liên tục.** Trivedi (Baseten) kể FDE phải tung hứng nhiều dự án sâu cùng lúc với các mối quan hệ khách hàng, và rất dễ sa vào "hang thỏ" kỹ thuật. Mặt khác, tác động của FDE dễ thấy hơn kỹ sư thường, nhưng một dự án thất bại cũng đổ lên đầu FDE, và mất một khách hàng là chuyện khó quên.
- **Làm "bao cát".** Otter kể lại thời làm tư vấn phần mềm nhân sự: có lúc phải đọc code qua điện thoại cho kỹ sư lúc nửa đêm để kịp triển khai lên mainframe của khách sáng hôm sau, và tự gọi bản thân là "forward deployed punchbag".
- **Bị biến thành cầu nối vĩnh viễn.** Jha (ServiceNow) cảnh báo cách nhanh nhất để mất một FDE là bắt họ làm đường nối thường trực giữa khách và sản phẩm, hoặc làm "coder đứng trước khách" nhảy từ dự án này sang dự án khác cho tới khi kiệt sức. Cách giữ người là để họ thấy dấu tay mình trên sản phẩm và cho họ luân chuyển qua R&D.

## Nhận định: công việc này nói gì về tương lai

Phần này là nhận định riêng của mình khi đọc các nguồn, không phải kết luận của nguồn nào.

Nếu nhìn kỹ vòng đời ở trên, phần "viết code" chỉ là một chặng, và có lẽ là chặng đang rẻ đi nhanh nhất. Ba chặng còn lại mới là chỗ khó: **khoanh vùng** (hỏi đúng câu để biết có cần xây gì không), **chứng minh** (xây một bộ eval mà khách tin), và **rút lui** (để lại thứ khách tự vận hành được, và mang về thứ sản phẩm dùng lại được). Cả ba đều là kỹ năng phán đoán và giao tiếp gắn với một kết quả, không phải kỹ năng gõ phím.

Khi agent giúp việc xây prototype chỉ còn vài ngày (bài của Insight Partners cũng ghi nhận với công cụ hiện đại, một giải pháp có thể thành hình trong vài ngày, vài tuần), mình đoán tỉ trọng thời gian của FDE sẽ dịch dần về các chặng hai đầu. Và nếu điều đó đúng, nó không chỉ là chuyện của FDE: nhiều kỹ sư phần mềm khác cũng sẽ thấy phần giá trị nhất trong việc của mình nằm ở chỗ hiểu bài toán và chứng minh kết quả, hơn là ở chỗ viết ra lời giải.

Câu hỏi để mang theo: trong dự án gần nhất của bạn, nếu phần viết code được làm hộ, thì phần còn lại của công việc là gì, và bạn có giỏi phần đó không?

## Checklist thực hành

- [ ] Trước khi nhận một dự án kiểu FDE (hoặc bất kỳ dự án tuỳ biến cho khách nào), viết ra điều kiện vào, điều kiện xong và điều kiện dừng.
- [ ] Tập thói quen "Always Be Scoping": trước khi viết code, hỏi thêm hai ba câu để xem chỉnh quy trình hay công cụ có sẵn có đủ không.
- [ ] Với dự án AI, xây eval từ ví dụ và nhãn của chính người dùng *trước* khi xây tính năng, và dùng nó làm tiêu chí chứng minh với khách.
- [ ] Đặt khung thời gian cho mỗi đợt (tham khảo: 3 đến 4 tuần, 6 đến 8 tuần, 12 đến 14 tuần tuỳ độ lớn) và giao "đơn vị nhỏ nhất chạy trọn vẹn" trước.
- [ ] Test và benchmark cùng khách trước khi bàn giao, để tránh bất ngờ "máy mình chạy được".
- [ ] Sau mỗi giải pháp, tự hỏi: đây là trường hợp một lần hay một mẫu sẽ gặp lại? Ghi lại và đưa mẫu lặp lại về đội sản phẩm.
- [ ] Viết code dự án theo cùng tiêu chuẩn và bộ test như code sản phẩm lõi, để đội sản phẩm có thể nhận lại.
- [ ] Lên kế hoạch bàn giao ngay từ đầu: ai bên khách sẽ bảo trì, ai bên mình (CSM, sales) tiếp nối khi FDE rời đi.
- [ ] Nếu đang tuyển hoặc đi phỏng vấn FDE: hỏi cách đo thành công, cơ cấu lương (nặng phần cố định hay thưởng), và FDE có được luân chuyển về R&D không.
