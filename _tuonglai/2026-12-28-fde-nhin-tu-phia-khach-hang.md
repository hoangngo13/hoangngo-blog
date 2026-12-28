---
title: "FDE nhìn từ phía khách hàng: mua thế nào, ký gì, và rút ra sao cho êm"
date: 2026-12-28 07:00:00 +0700
series: "FDE"
topic: "Bên mua"
summary: "Năm bài trước của loạt FDE nhìn từ phía công ty gửi kỹ sư đi. Bài này đổi chỗ ngồi: nếu bạn là doanh nghiệp nhận một đội FDE vào nhà, cần quyết gì trước khi ký, giữ gì trong lúc làm, và chuẩn bị ra sao để ngày đội FDE rời đi không phải là ngày hệ thống ngừng chạy."
sources:
  - title: "Gartner Predicts 70% of Enterprises Will Abandon Agentic AI Built by Vendor Forward-Deployed Engineering by 2028"
    author: "Gartner (Mukul Saha)"
    site: "Gartner Newsroom"
    date: "29/09/2026"
    url: "https://www.gartner.com/en/newsroom/press-releases/2026-09-29-gartner-predicts-70-percent-of-enterprises-will-abandon-agentic-ai-built-by-vendor-forward-deployed-engineering-by-2028"
  - title: "The boundaries CIOs need before vendor engineers move in"
    author: "Stephanie Overby"
    site: "InformationWeek"
    date: "25/11/2026"
    url: "https://www.informationweek.com/it-strategy/the-boundaries-cios-need-before-vendor-engineers-move-in"
  - title: "AI vendor FDEs: Key considerations and concerns"
    author: "Evan Schuman"
    site: "Computerworld"
    date: "11/06/2026"
    url: "https://www.computerworld.com/article/4180088/ai-vendor-fdes-key-considerations-and-concerns.html"
  - title: "Forward-Deployed Engineers Are The Training Wheels For AI Reinvention"
    author: "Ashutosh Sharma"
    site: "Forrester"
    date: "30/07/2026"
    url: "https://www.forrester.com/blogs/forward-deployed-engineers-are-the-training-wheels-for-ai-reinvention/"
  - title: "Demystifying the forward deployed engineer"
    author: "Santosh Iyer, Samma Hafeez"
    site: "Insight Partners"
    date: "14/07/2026"
    url: "https://www.insightpartners.com/ideas/demystifying-forward-deployed-engineers/"
---

Cả năm bài trước của loạt này đều đứng ở phía công ty bán: vì sao họ tuyển FDE, một dự án chạy ra sao, ai được tuyển, FDE làm ra những gì khi khách mua agent, và phép tính tiền bạc phía sau. Nhưng mỗi đội FDE đều đi vào nhà *một ai đó*. Với doanh nghiệp nhận họ, câu hỏi khác hẳn: mình đang mua cái gì, mình giữ lại được gì, và chuyện gì xảy ra khi họ đi.

Bài này tổng hợp các nguồn viết cho chính bên mua: thông cáo của Gartner tháng 9/2026, bài của InformationWeek và Computerworld phỏng vấn CIO, luật sư, nhà phân tích, một bài blog của Forrester, và một buổi thảo luận do Insight Partners tổ chức với những người điều hành đội FDE.

## Bạn đang mua người, không chỉ mua phần mềm

InformationWeek (Stephanie Overby, 25/11/2026) nêu một điểm khác biệt đơn giản: phần mềm truyền thống đến tay khách gần như là một sản phẩm làm xong, còn khi nhận đội FDE, một phần thứ CIO mua chính là *những người* đưa model vào dùng trong tổ chức mình. Bài dẫn các khoản tiền rất lớn mà nhà cung cấp đổ vào mô hình này trong năm 2026: AWS cam kết 1 tỷ USD (30/6) cho một đơn vị đặt kỹ sư vào đội của khách, Microsoft cam kết 2,5 tỷ USD cho một đơn vị tương tự hai ngày sau đó, Accenture và Google Cloud lập nhóm FDE chung vào tháng 9 với kế hoạch khoảng 1.000 người.

Forrester (Ashutosh Sharma, 30/07/2026) giải thích vì sao tiền đổ vào đây: theo ông, giới hạn của việc dùng AI không còn chỉ là năng lực của model mà là mức sẵn sàng của tổ chức. Phần khó là biến những thứ agent chưa đọc được (bảng tính, cách xử lý ngoại lệ, kinh nghiệm của nhân viên lâu năm) thành dạng mà agent dùng được. FDE làm đúng việc đó. Sharma gọi FDE là "bánh xe phụ" (training wheels): có ích trong lúc tổ chức còn chưa tự chạy được, và sớm muộn doanh nghiệp sẽ tự xây năng lực này bằng người của mình.

Nhận định của người viết: hình ảnh bánh xe phụ hữu ích cho bên mua vì nó đặt sẵn câu hỏi cuối cùng ngay từ đầu. Bánh xe phụ chỉ có nghĩa khi có ngày tháo ra.

## Lời cảnh báo của Gartner: hỏng vì cấu trúc trước khi hỏng vì kỹ thuật

Thông cáo của Gartner ngày 29/09/2026 là nguồn mạnh nhất cho góc nhìn bên mua. Gartner dự đoán:

- Tới năm 2028, **70%** doanh nghiệp sẽ bỏ các hệ thống agentic AI do FDE của nhà cung cấp xây, vì chi phí tăng vọt và vì doanh nghiệp không tự phát triển tiếp được.
- Từ nay tới hết năm 2028, **dưới 20%** hợp đồng FDE biến được nhu cầu lặp lại của khách thành tính năng trong sản phẩm lõi của nhà cung cấp.

Gartner cũng cảnh báo về "FDE washing": dịch vụ tư vấn được dán nhãn FDE.

Ý chính của Gartner là các hợp đồng FDE thường hỏng *về cấu trúc* trước khi hỏng về kỹ thuật. Kết quả phụ thuộc vào những quyết định đưa ra trước khi ký, trong lúc làm, và lúc chuyển giao. Mukul Saha, Sr Director Analyst ở Gartner, nói thành công của FDE bắt đầu từ việc dựng đúng cấu trúc hợp tác: phạm vi, động lực, quản trị, quyền sở hữu và cách rút ra.

Về chuyện dán nhãn, Saha cho rằng nhiều bên dùng chữ "forward deployed" cho những gì thực chất là triển khai, dịch vụ chuyên nghiệp, solution engineering hay tư vấn AI, có bên chỉ vì cái tên nghe chiến lược hơn. Rủi ro cho khách theo Gartner: thấy tiến bộ nhanh lúc đầu, nhưng không xây được năng lực nội bộ, và có thể trả giá cao cho phần việc mà một mô hình dịch vụ truyền thống làm được rẻ hơn.

Gartner chia lời khuyên thành ba chặng. Phần dưới của bài đi theo đúng ba chặng này, ghép thêm chi tiết từ các nguồn khác.

1. **Trước khi ký** Chỉ dùng FDE khi đúng loại bài toán, có người chịu trách nhiệm về kết quả, hợp đồng ghi rõ chuyển giao và rút lui.
2. **Trong lúc làm** Ghép FDE với người của mình, kiểm chứng theo nhịp đều, giữ quyền quyết định.
3. **Rút ra và chứng minh tự chủ** Làm đúng kế hoạch rút lui, đo bằng khả năng tự vận hành.
{: .flow}

Hình 1. Ba chặng của một hợp đồng FDE nhìn từ phía khách. Tự vẽ theo khuyến nghị của Gartner, 29/09/2026.
{: .caption}

## Chặng 1: trước khi ký

### Có thật sự cần FDE không?

Gartner khuyên chỉ dùng FDE cho bài toán cần hiểu sâu sản phẩm, cần thích nghi nhanh, hoặc cần gắn chặt công nghệ của nhà cung cấp với môi trường vận hành của mình. Nếu không, một đối tác dịch vụ thường có thể làm rẻ hơn.

Computerworld (Evan Schuman, 11/06/2026) đưa ra một bảng so sánh, ghi là lấy từ công ty tư vấn Acceligence, giữa FDE của nhà cung cấp AI và các lựa chọn khác. Bảng dưới tóm lại năm lựa chọn trong đó.

| Lựa chọn | Mạnh ở | Yếu ở |
|---|---|---|
| FDE của nhà cung cấp AI | Hiểu model chính hơn ai hết | Dễ bị khoá vào nhà cung cấp; chi tiết vận hành lọt ra ngoài |
| Công ty tư vấn IT truyền thống | Quản lý thay đổi, nối hệ thống cũ, quản trị | Có thể chậm, đắt, hoặc chung chung |
| Công ty tư vấn AI | Kinh nghiệm triển khai thực tế, ít bị khoá hơn | Có thể thiếu yêu cầu cấp doanh nghiệp như bảo mật, audit, tuân thủ |
| Người làm tự do | Việc hẹp như thiết kế eval, red teaming | Phụ thuộc vào một người |
| Tự triển khai mã nguồn mở | Bớt phụ thuộc một nhà cung cấp, giữ chủ quyền dữ liệu | Tự chịu hết bảo mật, vá lỗi, vòng đời |

Bảng 1. Các lựa chọn thay cho FDE của nhà cung cấp AI. Nguồn: Computerworld, 11/06/2026, dẫn Acceligence.
{: .caption}

Cũng trong bài Computerworld, Nader Henein (VP analyst ở Gartner) nhắc một giới hạn thực tế: FDE làm tại chỗ hiếm hơn ở ngoài Mỹ, có vùng có thể không có ai, nên nhiều công ty có muốn cũng chưa chắc có.

Phía nhà cung cấp cũng tự sàng lọc. Trong buổi thảo luận Insight Partners (14/07/2026), Rajkumar Irudayaraj của Alteryx khuyên định nghĩa sẵn entry criteria, exit criteria và kill triggers (điều kiện để dừng hẳn) trước khi bắt tay xây, và nhắc rằng "Interest is not the same as readiness". Bên mua có thể dùng chính câu này để tự hỏi: mình đã sẵn sàng, hay chỉ đang tò mò?

### Ai chịu trách nhiệm về kết quả?

Gartner khuyên chỉ định một executive sponsor chịu trách nhiệm về *kết quả kinh doanh*. Nhận định của người viết: điều này khác với chỉ giữ ngân sách, và khác biệt nghe nhỏ nhưng quyết định cách đo. Người giữ ngân sách hỏi "làm xong chưa", người giữ kết quả hỏi "có ai dùng và có đỡ việc không".

### Hợp đồng phải ghi những gì?

Gartner khuyên hợp đồng phải bao gồm deliverable, chuyển giao kiến thức, quyền IP và điều khoản rút lui. InformationWeek đi vào chi tiết hơn:

- **Quyền sở hữu thường bị chia đôi.** Phần cải tiến sản phẩm lõi thường thuộc về nhà cung cấp; code viết cho bài toán riêng của khách thường ở lại với khách, và khách gần như luôn giữ dữ liệu của mình. Hợp đồng cần ghi rõ ai sở hữu code, prompt, tài sản eval, workflow và các phần tích hợp.
- **Mua hàng và pháp lý phải vào sớm.** Mickey North Rizza (IDC) nói: "Procurement has to be at the table before the engineers arrive, not after". Bài dẫn khảo sát IDC trên 838 tổ chức: hơn bốn trong mười bên mua đã cam kết vẫn đang làm lại quy trình mua sắm, pháp lý và quản trị cho kiểu hợp đồng tính theo kết quả.
- **Cam kết đích danh người làm** (named-resource commitments), để biết chính xác ai sẽ vào làm cùng mình.
- **Điều khoản rút lui** gồm license công cụ, quyền với "residual knowledge" (hiểu biết mà kỹ sư mang theo trong đầu), và quyền sở hữu sản phẩm công việc. Luật sư Jason Epstein (Nelson Mullins) giải thích trong bài rằng FDE mang theo những công cụ và hiểu biết mà họ sẽ giữ lại, không chuyển giao.

Không phải ai cũng cần đòi IP. Mo Dawood, CIO của Eight Group (công ty quản lý cơ sở vật chất ở Anh), nói với InformationWeek: "We don't own the IP. We don't ask to own the IP". Phía nhà cung cấp, Jason Martin (Databricks) nói trong buổi Insight Partners rằng nhà cung cấp cần sở hữu IP của phần dùng lại được thì mới đưa vào sản phẩm được, còn model huấn luyện trên dữ liệu của khách thuộc về khách. Nhận định của người viết: hai cách nhìn này không mâu thuẫn. Điều quan trọng không phải là đòi hết, mà là biết rõ phần nào mình *phải* giữ để tự chạy tiếp được.

Thêm một rủi ro ít ai nghĩ tới. Justin Greis (Acceligence) nói với Computerworld rằng FDE học được những quy trình không có trên giấy, những lỗ hổng chất lượng dữ liệu, những chỗ tắc duyệt và cả những cách lách quy định bảo mật. NDA thường bảo vệ dữ liệu, nhưng nhiều khi không bao quy trình mà người ngoài *quan sát* được.

## Chặng 2: trong lúc làm

### Ghép FDE với người của mình

Gartner khuyên đặt FDE làm cùng chuyên gia nghiệp vụ và người dùng cuối của khách. Trong bài InformationWeek, Badri Narasimhan của William Grant & Sons dự định dần lập một nhóm AI nội bộ nhỏ để tiếp quản khi nhà cung cấp lùi lại. Computerworld dẫn John Sangyeob Kim (Solidroad): dấu hiệu dự báo thành công tốt nhất là có một kỹ sư nội bộ hiểu hệ thống trước khi bên triển khai rời đi.

### Giữ quyền quyết định khi các quyết định nhỏ cứ dồn lên

Katie Dunlap (Protiviti) nói với InformationWeek rằng "the vendor's team is making small calls constantly". Có thể hình dung đó là những việc như gọi API nào, xử lý ngoại lệ ra sao, agent được tự làm tới đâu (ví dụ của người viết). Mỗi quyết định như vậy là một viên gạch của hệ thống bạn sẽ phải sống cùng. Theo Dunlap, lãnh đạo cần chuyển từ việc duyệt từng deliverable sang bảo đảm nhà cung cấp làm theo đúng nguyên tắc. Gartner nói cùng ý ở cấp cao hơn: dùng mỗi vòng lặp để xác định quyền quyết định, cân giữa mức tự chủ của agent và sự giám sát của con người, làm rõ cách hệ thống báo mức tự tin và ngoại lệ.

### Đòi quan sát được hệ thống, và tính cả phần chi phí sau

Kim (Solidroad) đưa ra hai lời cảnh báo cụ thể trong bài Computerworld. Thứ nhất, theo ông triển khai chỉ chiếm khoảng **20%** tổng chi phí, còn khoảng **80%** là chi phí giữ cho hệ thống chạy qua các lần nâng model, dữ liệu trôi dạt (data drift) và các ca hiếm gặp, nhưng phần lớn hợp đồng chỉ định giá phần đầu.

Thứ hai, observability (khả năng quan sát hệ thống đang chạy) hay không được chú ý đủ. Nếu hệ thống dùng công cụ quan sát của nhà cung cấp, cần kế hoạch chuyển đổi trước khi họ đi. Nếu không dùng công cụ nào, doanh nghiệp sẽ không chẩn đoán được lỗi trên production. Kim nói khi thiếu observability thì eval và regression test cũng thường đã bị bỏ bê. Điều này nối thẳng với [bài 4 của loạt]({{ '/future/fde-thoi-agent/' | relative_url }}): bộ eval và lớp quan sát là những deliverable bên mua nên đòi, không phải phần phụ.

### Cẩn thận với động lực của bên bán

Computerworld nêu một điều hiển nhiên mà dễ quên: FDE của một nhà cung cấp có động lực mở rộng việc dùng sản phẩm của chính họ. Flavio Villanustre (CISO, LexisNexis Risk Solutions) khuyên luôn tìm thêm ý kiến chuyên gia không thiên vị. Sanchit Vir Gogia (Greyhound Research) nói FDE sẽ có xu hướng xây quanh họ model, công cụ và lộ trình của nhà cung cấp mình. Forrester cũng nhắc rằng khi dữ liệu, workflow và hiểu biết tích luỹ quanh một nền tảng thì chi phí chuyển đổi tăng lên. InformationWeek thì cảnh báo những giải pháp đo ni đóng giày tới mức chỉ nhà cung cấp mới bảo trì được.

## Chặng 3: rút ra và chứng minh tự chủ

Với chặng cuối, Gartner khuyên:

- Làm đúng kế hoạch rút lui đã đặt từ đầu, **không kéo dài** hợp đồng chỉ vì đội nội bộ chưa sẵn sàng.
- Đo thành công bằng khả năng tự quản lý, tối ưu và mở rộng công nghệ. **"Làm xong triển khai" không phải là thước đo.**

Alex Coqueiro (Senior Director Analyst, Gartner) tóm lại kịch bản xấu trong bài InformationWeek: hợp đồng "has produced a dependency, not a capability", tức là tạo ra sự phụ thuộc chứ không phải năng lực. Greis (Acceligence) nói tương tự với Computerworld: rủi ro là sự giúp đỡ từ bên ngoài để lại một doanh nghiệp kém năng lực hơn và phụ thuộc hơn sau khi hợp đồng kết thúc.

Thú vị là phía nhà cung cấp tốt cũng muốn điều này. Bài của Insight Partners khuyên thiết kế để mỗi hợp đồng có ngày kết thúc, và dẫn John Aisien (ServiceNow) nói mục tiêu ông đặt cho đội mình là "to do yourself out of business, literally". Khi cả hai phía cùng muốn có ngày rút, chuyện còn lại là ghi ngày đó vào giấy và giữ đúng.

Các chuyên gia trong bài Computerworld gợi ý vài câu để tự kiểm tra trước ngày FDE đi. Kim hỏi: nếu hợp đồng tạm dừng, thứ gì sẽ ngừng chạy? Khi model đổi phiên bản, chuyện gì xảy ra với prompt, scorer và guardrail? Ishraq Khan (Kodezi) hỏi: sau triển khai, ai là chủ của hệ thống? Sau này mình có đổi được nhà cung cấp không? Mình đang tối ưu cho tốc độ trước mắt hay cho sức bền lâu dài?

- **Hợp đồng FDE sắp kết thúc. Mình đã sẵn sàng chưa?**
  - Chưa có kỹ sư nội bộ nào hiểu hệ thống: **ghép người ngay, tăng tốc chuyển giao**
  - Đã có người hiểu hệ thống
    - Eval, observability chưa nằm trong hệ thống của mình: **lập kế hoạch chuyển trước ngày rút**
    - Đã nằm trong hệ thống của mình: **rút đúng hạn, theo dõi bằng chỉ số của mình**
{: .tree}

Hình 2. Tự kiểm tra trước ngày đội FDE rời đi. Nhận định của người viết, ghép từ Gartner, Computerworld và InformationWeek.
{: .caption}

## Đo bằng gì, và ai giữ thước đo

Forrester ghi nhận bên mua AI quan tâm tới tác động kinh doanh đo được, và AWS đo cách làm của mình theo kết quả kinh doanh thay vì số giờ tính tiền. Bài cũng chỉ ra rằng khi nhà cung cấp được trả theo kết quả, họ gánh phần rủi ro tích hợp mà doanh nghiệp thường phải chịu một mình. InformationWeek dẫn IDC: hiện chỉ **21%** hợp đồng dịch vụ AI tính theo kết quả, và IDC dự đoán tới năm 2029 một nửa Global 2000 sẽ đòi hợp đồng tính giá theo chi phí cho mỗi kết quả được giải quyết.

Nhưng tính tiền theo kết quả kéo theo một điều kiện: trong bài InformationWeek, North Rizza khuyên CIO **giữ quyền định nghĩa thành công và chỉ số đo**. Nhận định của người viết: nếu nhà cung cấp vừa xây hệ thống, vừa xây bộ eval, vừa định nghĩa "thành công", thì bên mua đang để người bán tự chấm bài của mình.

## Hai ví dụ về tốc độ

InformationWeek kể hai khách hàng của Nexus Black, đơn vị đổi mới của IFS. Với William Grant & Sons (hãng rượu Scotch), hai bên lên kế hoạch triển khai nền tảng AI cho dịch vụ hiện trường trong khoảng 12 tuần, và dựng một công cụ AI cho mua hàng trong ba tuần; Badri Narasimhan, giám đốc công nghệ và tăng trưởng kinh doanh của họ, nhớ lại lúc mới gặp Nexus Black: "we didn't even know what AI was". Eight Group ký hợp đồng vào tối thứ Sáu, có kỹ sư tới ngay thứ Bảy, và dựng xong công cụ dịch vụ hiện trường trong hai tuần. Hai ví dụ này cho thấy FDE có thể rất nhanh; các lời khuyên ở trên là để tốc độ đó không đổi lấy sự phụ thuộc.

## Nhìn rộng hơn: điều này nói gì về tương lai ngành phần mềm

Nhận định của người viết: trong nhiều năm, doanh nghiệp mua phần mềm theo một mô hình quen thuộc: mua license, thuê tích hợp, rồi tự vận hành. Với agent AI, ranh giới giữa "sản phẩm" và "dịch vụ" mờ đi, vì phần giá trị lớn nằm ở chỗ nối agent vào cách làm việc riêng của từng nơi. Bên bán đã thích nghi bằng FDE. Bên mua cũng phải thích nghi: mua hàng, pháp lý, bảo mật và đội kỹ thuật phải ngồi cùng nhau sớm hơn, và kỹ năng quan trọng nhất của đội kỹ thuật nội bộ có thể không phải là tự xây mọi thứ, mà là *tiếp nhận* và *làm chủ* thứ người khác xây cùng mình. Các con số cho năm 2028 và 2029 của Gartner và IDC ở trên là dự đoán, chưa phải kết quả, nên đáng xem như lời nhắc hơn là sự thật đã xảy ra.

## Checklist thực hành

Dành cho người ở phía doanh nghiệp đang cân nhắc nhận một đội FDE:

- [ ] Viết ra một câu: bài toán này cần FDE vì sao, và vì sao một đối tác dịch vụ thường không đủ.
- [ ] Chỉ định một người chịu trách nhiệm về kết quả kinh doanh, không chỉ về ngân sách.
- [ ] Đưa mua hàng và pháp lý vào trước khi kỹ sư đến.
- [ ] Ghi vào hợp đồng: ai sở hữu code, prompt, eval, workflow; điều khoản rút lui và residual knowledge; tên những kỹ sư chủ chốt.
- [ ] Hỏi xem NDA có bao những quy trình mà đội FDE quan sát được, không chỉ dữ liệu.
- [ ] Ghép ít nhất một kỹ sư nội bộ làm cùng từ tuần đầu.
- [ ] Đòi bộ eval và observability chạy trong hệ thống của mình, hoặc có kế hoạch chuyển trước ngày rút.
- [ ] Hỏi giá cho cả phần vận hành sau triển khai, không chỉ phần xây.
- [ ] Tự giữ định nghĩa thành công và chỉ số đo.
- [ ] Đặt ngày rút từ đầu, và trước ngày đó tự hỏi: nếu họ dừng ngày mai, thứ gì sẽ ngừng chạy?
