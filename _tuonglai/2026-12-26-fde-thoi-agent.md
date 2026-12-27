---
title: "FDE thời agent: khi thứ bàn giao cho khách là MCP server, skill và bộ eval"
date: 2026-12-26 07:00:00 +0700
redirect_from:
  - /tuong-lai-phan-mem/fde-thoi-agent/
series: "FDE"
topic: "Công cụ và kỹ năng"
summary: "Bài thứ tư của loạt FDE nhìn vào chính sản phẩm mà một FDE làm ra khi khách mua agent AI: MCP server nối agent vào hệ thống cũ, skill đóng gói quy trình của khách, bộ eval làm thước đo, và lớp quan sát để agent vẫn chạy đúng sau khi FDE rời đi."
sources:
  - title: "Forward Deployed Engineer, Applied AI (tin tuyển dụng)"
    author: "Anthropic"
    site: "anthropic.com"
    date: "đọc ngày 26/12/2026"
    url: "https://www.anthropic.com/careers/jobs/4985877008"
  - title: "There are two completely different roles called 'FDE'"
    author: "Kabir Sial"
    site: "CIO"
    date: "07/08/2026"
    url: "https://www.cio.com/article/4206312/there-are-two-completely-different-roles-called-fde.html"
  - title: "The Pulse: Forward deployed engineering heats up again"
    author: "Gergely Orosz"
    site: "The Pragmatic Engineer"
    date: "24/05/2026"
    url: "https://blog.pragmaticengineer.com/the-pulse-forward-deployed-engineering-heats-up-again/"
  - title: "Demystifying evals for AI agents"
    author: "Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe"
    site: "Anthropic Engineering"
    date: "09/01/2026"
    url: "https://anthropic.com/engineering/demystifying-evals-for-ai-agents"
  - title: "Equipping agents for the real world with Agent Skills"
    author: "Barry Zhang, Keith Lazuka, Mahesh Murag"
    site: "Anthropic Engineering"
    date: "16/10/2025"
    url: "https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills"
  - title: "Do You Need Forward Deployed Engineers? 5 Signals from New Relic Now"
    author: "Stela Udovicic"
    site: "New Relic"
    date: "27/10/2026"
    url: "https://newrelic.com/blog/ai/do-you-need-forward-deployed-engineers"
  - title: "Forward-Deployed Engineers: Why Evals Are the First Deliverable"
    author: "ibl.ai Engineering"
    site: "ibl.ai"
    date: "12/12/2026"
    url: "https://ibl.ai/blog/forward-deployed-engineer-first-deliverable-evals"
  - title: "Why OpenAI and Anthropic are hiring forward deployed engineer teams"
    author: "Oluwadamilola Oshungboye"
    site: "The New Stack"
    date: "28/05/2026"
    url: "https://thenewstack.io/forward-deployed-engineers-ai/"
---

Ba bài trước của loạt này nói về [FDE là gì]({{ '/future/fde-la-gi-va-vi-sao-cac-cong-ty-ai-can-ho/' | relative_url }}), [một dự án FDE diễn ra thế nào]({{ '/future/mot-du-an-fde-dien-ra-the-nao/' | relative_url }}) và [đường vào nghề]({{ '/future/duong-vao-nghe-fde/' | relative_url }}). Bài này hỏi một câu cụ thể hơn: khi khách hàng mua một agent AI, thì cuối dự án FDE thực sự **bàn giao cái gì**?

Ở Palantir thời đầu, câu trả lời là connector, giao diện, backend viết riêng cho từng khách. Với các công ty AI bây giờ, danh sách đã khác. Tin tuyển Forward Deployed Engineer (Applied AI) của Anthropic ghi thẳng: FDE giao các "technical artifact" gồm **MCP server, sub-agent và agent skill**, dùng trong quy trình chạy thật của khách. Aaron Levie (CEO Box), được Gergely Orosz dẫn lại trên The Pragmatic Engineer (5/2026), nói ứng viên FDE giỏi nhất cần thông thạo "coding agents, MCP, CLIs, Skills". Kabir Sial (CIO, 8/2026) mô tả kiểu FDE phổ biến nhất hiện nay là người cấu hình nền tảng, nhưng "giờ thì build prototype, cấu hình eval và build MCP".

Nói cách khác, vật liệu của nghề đã đổi. Bài này đi qua từng thứ một.

## Vì sao vật liệu đổi: agent hỏng theo kiểu khác

Phần mềm truyền thống hỏng thì thường hỏng hẳn: lỗi, crash, trả sai rõ ràng. Agent thì không. Bài của The New Stack (28/5/2026) mô tả: một hệ thống AI có thể qua hết bài test rồi xuống cấp dần trên dữ liệu thật, cho kết quả lúc đúng lúc sai, và **bào mòn lòng tin của người dùng** chứ không gãy một lần. Bài cũng dẫn lời một FDE giấu tên: phần khó là tìm ra quy trình mà không ai từng viết thành tài liệu. Model thường là phần dễ nhất.

Bài trên blog New Relic (27/10/2026) kể một ví dụ từ hội nghị của họ: một agent xử lý hoàn tiền tự "nghĩ ra" chính sách hoàn tiền của riêng nó. Đội phát triển lần ra nguyên nhân là một thay đổi nhỏ trong prompt. Bài cũng nhấn mạnh rằng một agent có thể trả về phản hồi "thành công" về mặt kỹ thuật mà vẫn đưa cho khách câu trả lời sai.

Lưu ý về nguồn: New Relic là công ty bán công cụ quan sát (observability), còn The New Stack ghi rõ chủ sở hữu của họ là nhà đầu tư vào OpenAI và Anthropic. Mình dùng các ví dụ vì chúng minh hoạ đúng kiểu lỗi, không dùng phần quảng bá sản phẩm.

Từ đó, Sial rút ra một điểm quan trọng: khi công ty AI bán **kết quả** chứ không bán công cụ, trách nhiệm làm cho hệ thống đáng tin chuyển từ đội sản phẩm và hỗ trợ sang đội FDE. Và để làm hệ thống không tất định (nondeterministic) trở nên đáng tin cho một việc cụ thể, FDE cần ba thứ: nối agent vào đúng dữ liệu, dạy nó đúng quy trình, và đo được nó đúng hay sai.

## Thứ nhất: MCP server, đường ống nối agent vào hệ thống cũ

Model Context Protocol (MCP) là chuẩn mở để nối model với các hệ thống lưu trữ dữ liệu và công cụ. Với FDE, đây là phiên bản mới của công việc cũ nhất trong nghề: tích hợp. Sial viết rằng tích hợp dữ liệu phức tạp và connector vẫn là trung tâm, nhất là ở môi trường có hệ thống cũ (legacy). Orosz ước lượng (ông nói rõ đây là ước đoán của ông, không phải số liệu) thời gian của FDE ở các đội mới chia khoảng 25% viết code, 50% tích hợp và "đi ống nước", 25% họp và làm việc với khách.

Điểm khác là bây giờ người dùng của đường ống không chỉ là con người mà là agent. Bài của New Relic có một lời khuyên đáng nhớ: **hãy cho agent ngữ cảnh như cho một nhân viên mới**, tức là quyền truy cập vào chính các hệ thống mà con người dùng. Bài dẫn lời một trưởng bộ phận vận hành IT ở một công ty quản lý phúc lợi lớn: những bot đầu tiên của họ đọc được ticket IT nhưng không thấy telemetry, mà telemetry mới cho biết chuyện gì thực sự đã xảy ra. Còn Turo, theo cùng bài, có agent tự kiểm tra dữ liệu giám sát khi có cảnh báo và chuẩn bị sẵn phân tích nguyên nhân gốc trước khi kỹ sư kịp online.

Nhận định của mình: câu hỏi FDE phải trả lời ở bước này không còn chỉ là "dữ liệu nằm ở đâu" mà là "agent cần thấy gì để quyết định đúng, và không được thấy gì". Ranh giới quyền truy cập trở thành một phần của thiết kế.

## Thứ hai: skill, đóng gói quy trình mà không ai viết ra

Nếu MCP trả lời câu "agent chạm được vào đâu", thì skill trả lời câu "agent làm việc này theo cách nào". Bài trên blog kỹ thuật của Anthropic (10/2025) giải thích: một Agent Skill là một thư mục có file `SKILL.md`, mở đầu bằng YAML frontmatter gồm `name` và `description`, kèm thêm tài liệu và script nếu cần. Skill nạp ngữ cảnh theo kiểu "tiết lộ dần" (progressive disclosure), gồm ba lớp:

1. **Metadata:** tên và mô tả của mọi skill được nạp sẵn lúc khởi động, để agent biết khi nào một skill có liên quan.
2. **Hướng dẫn chính:** khi thấy liên quan, agent mới đọc toàn bộ `SKILL.md`.
3. **File đính kèm:** các file phụ chỉ được đọc khi nhiệm vụ cần đến.

Bài so sánh việc viết skill với việc soạn tài liệu hướng dẫn cho người mới vào làm. Thay vì dựng một agent riêng cho từng việc, người ta đóng gói kiến thức quy trình thành các skill ghép được, chia sẻ được. Bài cũng nói Anthropic định tìm cách để skill bổ sung cho MCP server, bằng cách dạy agent các quy trình nhiều bước có dùng công cụ bên ngoài.

Đặt cạnh câu nói "phần khó là tìm ra quy trình không ai viết thành tài liệu", ta thấy vì sao skill hợp với FDE đến vậy. Công việc discovery mà FDE vốn làm (ngồi với khách, xem họ thực sự làm việc thế nào) giờ có một nơi để đổ kết quả vào: một skill mà agent đọc được và đội của khách sửa được. Lời khuyên của bài viết về cách xây skill cũng rất giống cách FDE làm việc: chạy agent trên các nhiệm vụ đại diện để tìm chỗ hổng, rồi viết skill lấp vào; theo dõi agent dùng skill ra sao; chú ý tên và mô tả vì chúng quyết định khi nào skill được kích hoạt; và chỉ cài skill từ nguồn tin cậy, kiểm tra code và kết nối mạng đi kèm trước khi dùng.

## Thứ ba: bộ eval, thước đo đi theo khách sau khi FDE rời đi

Trong ba thứ, eval có lẽ là thứ quan trọng nhất và dễ bị bỏ qua nhất. Bài của ibl.ai (12/12/2026) lập luận rằng eval nên là **sản phẩm bàn giao đầu tiên** của FDE, không phải thứ làm thêm ở cuối. Lý do: bộ eval cho biết hệ thống còn chạy đúng không sau mỗi lần đổi prompt, đổi công cụ hay đổi model. Không có nó, mọi quyết định về hệ thống chỉ dựa trên cảm giác.

Hướng dẫn về eval cho agent của Anthropic (1/2026) cho một điểm bắt đầu rất thực tế:

- **Không cần hàng trăm bài.** Khoảng 20 đến 50 nhiệm vụ đơn giản lấy từ các lỗi thật đã là khởi đầu tốt. Bắt đầu sớm, vì càng để lâu eval càng khó xây.
- **Ba loại bộ chấm:** chấm bằng code (so chuỗi, test nhị phân, kiểm tra trạng thái sau khi gọi công cụ) nhanh và khách quan nhưng cứng; chấm bằng model (rubric, so sánh từng cặp) linh hoạt nhưng không tất định và cần người hiệu chỉnh; chấm bằng người (chuyên gia nghiệp vụ, kiểm tra ngẫu nhiên) chuẩn nhất nhưng chậm và đắt. Nguyên tắc: dùng code khi có thể, dùng model khi cần, dùng người có chọn lọc. Chấm **kết quả**, không chấm đúng từng bước đi.
- **Eval năng lực và eval hồi quy.** Eval năng lực hỏi "agent làm tốt được gì", nên bắt đầu ở tỉ lệ đạt thấp để có mục tiêu. Eval hồi quy hỏi "agent còn làm được việc cũ không", nên ở gần 100%. Khi một eval năng lực đạt cao, nó "tốt nghiệp" thành eval hồi quy chạy liên tục.
- **pass@k và pass^k.** pass@k là xác suất có ít nhất một lần đúng trong k lần thử, hợp khi chỉ cần một kết quả tốt. pass^k là xác suất cả k lần đều đúng, hợp khi cần sự ổn định, như agent làm việc trực tiếp với khách. Ví dụ trong bài: tỉ lệ đúng 75% mỗi lần, qua 3 lần thì pass^3 chỉ còn khoảng 42%.
- **Đọc transcript.** Đừng tin điểm số cho tới khi có người đọc transcript của nhiều lần chạy, vì một lỗi có thể là agent sai thật, hoặc là bộ chấm từ chối một lời giải đúng.

ibl.ai đề xuất bộ eval tháng đầu gồm năm phần, đều lấy từ công việc của chính khách: yêu cầu thật (ticket, email, biểu mẫu), các ca pilot đã làm sai (giữ làm kiểm tra hồi quy), giới hạn chính sách (những gì agent phải từ chối hoặc chuyển lên người), trạng thái hệ thống sau khi agent gọi công cụ (không chỉ đọc transcript), và kiểm tra ngẫu nhiên bởi chính người phụ trách quy trình. Họ cũng cho rằng **khách hàng nên sở hữu bộ eval**, vì nó mã hoá chính sách và cách nói của khách, và là thứ cho khách biết model mới có làm hệ thống tệ đi hay không. (ibl.ai là công ty bán nền tảng, nên phần nói về sản phẩm của họ là lời tự mô tả.)

Kevin Bai thuộc đội applied AI của Anthropic, được blog New Relic dẫn lời, tóm lại tinh thần này: bạn không thể hiểu thứ bạn không đo được, và càng không thể cải thiện thứ bạn không có thước chuẩn. New Relic cũng dẫn một dự báo của Gartner: đến năm 2028, 70% đội kỹ thuật phần mềm sẽ áp dụng cách phát triển dựa trên eval (eval-driven development), từ mức dưới 20% năm 2026. Đây là dự báo do một bên thứ ba dẫn lại, nên mình xem nó như một tín hiệu hướng đi hơn là con số chắc chắn.

## Lớp cuối: quan sát, để hệ thống không "trôi" sau khi bàn giao

Bài thứ hai của loạt này nói mục tiêu cuối của FDE là tự làm mình thừa. Với agent, điều đó khó hơn phần mềm thường, vì hệ thống có thể trôi dần mà không ai để ý. New Relic kết bài bằng ý: FDE, dù từ nhà cung cấp hay đội nội bộ, phải xây những hệ thống vẫn chạy, vẫn tốt lên và vẫn chứng minh được giá trị sau khi dự án kết thúc; muốn vậy cần nhìn thấy từng agent, từng hệ thống nó chạm vào, từng prompt và từng token. Trong báo cáo của chính họ, New Relic nói cứ bốn tổ chức thì có một tổ chức chạy agent trong môi trường thật mà không có chút quan sát nào. Bài cũng nhấn mạnh eval phải **chạy liên tục**, vì ứng dụng, connector và model đều thay đổi.

Ghép lại, một bộ bàn giao tốt của FDE thời agent trông như thế này (nhận định của mình, tổng hợp từ các nguồn trên):

| Thành phần | Trả lời câu hỏi | Ai giữ sau khi FDE rời đi |
|---|---|---|
| MCP server, connector | Agent chạm được vào dữ liệu và công cụ nào | Đội IT hoặc nền tảng của khách |
| Skill, sub-agent | Agent làm việc này theo quy trình nào | Người phụ trách quy trình nghiệp vụ |
| Bộ eval | Agent còn làm đúng không | Khách hàng (theo ibl.ai) |
| Quan sát, cảnh báo | Khi nào agent bắt đầu sai | Đội vận hành |

## Nhận định: AI có thay luôn FDE không?

Một câu hỏi tự nhiên: nếu coding agent viết được phần lớn code, liệu FDE có bị thay thế? Các nguồn mình đọc không trả lời thẳng câu này, nên mình sẽ không giả vờ là có. Bài của The New Stack nói rõ nó không bàn chuyện AI tự động hoá công việc FDE. Bài của Orosz cũng không phân tích trực tiếp.

Điều các nguồn cho thấy là phần việc *dịch chuyển*. Viết code tích hợp có thể nhanh hơn nhiều với coding agent. Nhưng những phần còn lại đều nằm ở chỗ agent yếu nhất: tìm ra quy trình không ai ghi lại, quyết định agent được thấy gì, định nghĩa thế nào là "đúng" cho một khách cụ thể, và chịu trách nhiệm khi nó sai. New Relic dẫn khảo sát của chính họ: 67% lãnh đạo nói AI giờ viết phần lớn code trong một tuần bình thường, và 78% báo có nhiều sự cố trong môi trường thật hơn. Mình không suy ra quan hệ nhân quả từ hai con số đó, nhưng chúng gợi ý rằng khi code rẻ đi, việc **kiểm chứng** trở nên đắt hơn.

Cũng cần nhớ hai điểm từ các bài trước. Một, theo Orosz (5/2026), nhiều đội FDE đang được tách thành công ty riêng chuyên triển khai (OpenAI và Anthropic đều đã công bố những đơn vị như vậy), nên vai trò này có thể ngày càng giống tư vấn. Hai, theo Sial, phần lớn FDE nên là kiểu vận hành nền tảng chứ không phải kiểu tự xây sản phẩm. Cả hai điều đó đều khớp với bức tranh ở đây: giá trị của FDE thời agent nằm ít hơn ở dòng code, và nhiều hơn ở chỗ biến một model chung chung thành một hệ thống mà một khách hàng cụ thể dám tin.

Câu hỏi để mang theo: nếu ngày mai bạn rời khỏi dự án agent đang làm, thì người còn lại có cách nào biết agent đã bắt đầu sai, trước khi khách hàng là người báo cho họ không?

## Checklist thực hành

- [ ] Tự viết một MCP server nhỏ nối một agent với một nguồn dữ liệu bạn dùng thật (một bảng tính, một API nội bộ), và ghi rõ agent được đọc gì, được ghi gì.
- [ ] Chọn một quy trình lặp lại trong công việc, viết nó thành một skill có `SKILL.md` với `name` và `description` rõ ràng, rồi xem agent có tự chọn đúng skill đó không.
- [ ] Gom 20 đến 50 ca thật (gồm cả những lần agent làm sai) thành bộ eval đầu tiên trước khi tối ưu prompt.
- [ ] Ưu tiên bộ chấm bằng code (kiểm tra trạng thái sau khi agent gọi công cụ), chỉ dùng model chấm khi cần, và đọc transcript trước khi tin điểm số.
- [ ] Với agent làm việc trực tiếp với người dùng, đo pass^k (mọi lần đều đúng) chứ không chỉ pass@k.
- [ ] Tách eval năng lực (mục tiêu mới) và eval hồi quy (việc cũ phải giữ gần 100%), và chạy eval hồi quy mỗi lần đổi prompt, công cụ hay model.
- [ ] Viết ra danh sách việc agent phải từ chối hoặc chuyển cho người, và kiểm tra chúng bằng test tất định.
- [ ] Trước khi bàn giao, ghi rõ ai giữ từng phần: connector, skill, bộ eval, cảnh báo. Nếu một phần không có người giữ, hệ thống sẽ trôi.
