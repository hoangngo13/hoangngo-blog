---
title: "Viết code nhanh hơn, giao phần mềm có nhanh hơn không? Những gì các nghiên cứu đã đo được"
date: 2026-12-30 07:00:00 +0700
topic: "Năng suất"
summary: "Gần như kỹ sư nào cũng đã dùng AI để viết code, nhưng câu hỏi khó hơn là phần mềm có tới tay người dùng nhanh hơn không. Bài này đọc lại các thí nghiệm của METR, ba thí nghiệm thực địa ở Microsoft và Accenture, nghiên cứu hơn 100.000 lập trình viên trên GitHub và báo cáo DORA 2025, để thấy năng suất đang bị nghẽn ở đâu."
sources:
  - title: "Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools"
    author: "Mert Demirer, Leon Musolff, Liyuan Yang"
    site: "Bản thảo nghiên cứu (MIT, Wharton)"
    date: "27/05/2026"
    url: "https://demirermert.github.io/Papers/Demirer_Writing_vs_shipping_code.pdf"
  - title: "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity"
    author: "Joel Becker, Nate Rush, Beth Barnes, David Rein"
    site: "METR"
    date: "10/07/2025"
    url: "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"
  - title: "We are Changing our Developer Productivity Experiment Design"
    author: "Joel Becker, Nate Rush, Tom Cunningham, David Rein, Khalid Mahamud"
    site: "METR"
    date: "24/02/2026"
    url: "https://metr.org/blog/2026-02-24-uplift-update/"
  - title: "The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers"
    author: "Kevin Zheyuan Cui, Mert Demirer, Sonia Jaffe, Leon Musolff, Sida Peng, Tobias Salz"
    site: "Bản thảo nghiên cứu (MIT)"
    date: "02/2025"
    url: "https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf"
  - title: "How are developers using AI? Inside our 2025 DORA report"
    author: "Ryan J. Salva"
    site: "Google Blog"
    date: "23/09/2025"
    url: "https://blog.google/technology/developers/dora-report-2025/"
  - title: "Google DORA: Software delivery caught up to AI coding tools"
    author: "Beth Pariseau"
    site: "TechTarget"
    date: "23/09/2025"
    url: "https://www.techtarget.com/searchsoftwarequality/news/366631712/Google-DORA-Software-delivery-caught-up-to-AI-coding-tools"
  - title: "The AI Productivity Paradox Report 2025"
    author: "Faros Research"
    site: "Faros AI"
    date: "23/07/2025"
    url: "https://www.faros.ai/blog/ai-productivity-paradox-report-2025"
---

Bài hôm qua của mục Future nói về người mới vào nghề. Bài hôm nay hỏi một câu nằm phía dưới mọi tranh luận về AI trong ngành phần mềm: nếu AI giúp viết code nhanh hơn, thì **phần mềm có tới tay người dùng nhanh hơn không**? Hai câu hỏi này nghe giống nhau, nhưng các nghiên cứu nghiêm túc nhất cho tới cuối năm 2026 đang cho hai câu trả lời khác nhau. Khoảng cách giữa hai câu trả lời đó nói nhiều về việc nghề kỹ sư sẽ đổi hướng ra sao.

Như mọi bài trong mục, mình tách ba thứ: điều đã đo được, điều chính tác giả cảnh báo là chưa chắc, và nhận định riêng của người viết.

## Thí nghiệm gây sốc: chậm đi 19%

Tháng 7/2025, METR, một tổ chức nghiên cứu độc lập chuyên đánh giá năng lực AI, công bố một thí nghiệm có đối chứng ngẫu nhiên (randomized controlled trial, RCT: chia ngẫu nhiên để so sánh công bằng). 16 lập trình viên giàu kinh nghiệm làm việc trên chính các repo mã nguồn mở lớn mà họ đã đóng góp nhiều năm (trung bình hơn 22.000 sao và hơn 1 triệu dòng code). Họ đưa ra 246 issue thật, mỗi issue được chia ngẫu nhiên vào nhóm "được dùng AI" hoặc "không được dùng AI". Mỗi việc trung bình khoảng hai giờ.

Kết quả, theo METR: khi được dùng AI, họ mất **thêm 19%** thời gian. Điều đáng nói hơn con số là khoảng cách giữa cảm nhận và thực tế. Trước thí nghiệm, họ đoán AI sẽ giúp nhanh hơn 24%. Sau thí nghiệm, dù đã chậm đi, họ vẫn tin AI giúp họ nhanh hơn khoảng 20%.

Chính METR viết rõ những gì kết quả này **không** chứng minh: nó không nói AI làm chậm đa số lập trình viên, nó chỉ đo một kiểu người (rất quen codebase) với công cụ đầu năm 2025, những người kỳ vọng nhiều vào AI có thể đã từ chối tham gia, và AI vẫn có thể giúp người ít kinh nghiệm hoặc đang làm trên codebase lạ.

## Một năm sau: thí nghiệm không còn đo nổi

Tháng 2/2026, METR công bố bản cập nhật, và đây là phần mình thấy thú vị nhất. Đợt thứ hai có 57 lập trình viên (10 người cũ, 47 người mới), hơn 800 task trên 143 repo. Ước lượng thô:

| Nhóm | Ảnh hưởng ước lượng | Khoảng tin cậy 95% |
|---|---|---|
| Thí nghiệm đầu 2025 | chậm hơn 19% | chậm hơn 2% tới 39% |
| 10 người cũ, cuối 2025 | nhanh hơn 18% | nhanh hơn 38% tới chậm hơn 9% |
| 47 người mới, cuối 2025 | nhanh hơn 4% | nhanh hơn 15% tới chậm hơn 9% |

Bảng 1. Kết quả hai đợt thí nghiệm của METR. Nguồn: METR, 24/02/2026.
{: .caption}

Cả hai khoảng tin cậy của đợt sau đều chứa số 0, nên chưa kết luận được gì chắc chắn. Nhưng METR nói thẳng rằng con số này **có lẽ thấp hơn thực tế**, vì chính thiết kế thí nghiệm đã hỏng theo một cách rất đáng chú ý:

- Ngày càng nhiều lập trình viên **từ chối tham gia**, vì không muốn làm một nửa công việc mà không có AI, kể cả khi được trả 50 USD một giờ.
- Theo khảo sát của METR, 30% tới 50% người tham gia **giấu bớt task**, không đưa vào thí nghiệm những việc họ không muốn làm khi thiếu AI.
- Một người không hoàn thành task nào trong nhóm "không được dùng AI". Một người khác ví việc làm theo cách cũ như "đi bộ băng qua cả thành phố".

METR kết luận rằng lập trình viên đầu năm 2026 có lẽ được AI giúp nhiều hơn đầu năm 2025, nhưng dữ liệu của họ chỉ là bằng chứng rất yếu về mức độ, và họ dừng thiết kế thí nghiệm này để tìm cách đo khác.

**Nhận định của người viết:** việc người ta không chịu làm việc thiếu AI nữa tự nó đã là một dữ kiện. Nó cho thấy AI đã đi vào thói quen làm việc nhanh hơn khả năng của chúng ta đo xem nó giúp được bao nhiêu.

## Ở quy mô lớn: viết thì tăng, giao thì tăng ít

Nếu thí nghiệm nhỏ khó đo, thì dữ liệu lớn nói gì?

**Ba thí nghiệm thực địa.** Kevin Cui, Mert Demirer và các đồng tác giả chia ngẫu nhiên quyền dùng GitHub Copilot cho 4.867 lập trình viên ở Microsoft, Accenture và một công ty điện tử trong Fortune 100, ngay trong công việc thường ngày, kéo dài 2 tới 8 tháng. Số pull request hoàn thành mỗi tuần tăng **26,08%** (sai số chuẩn 10,3%). Ở Microsoft, nơi có dữ liệu thâm niên, người mới vào công ty tăng khoảng 27% tới 39%, người lâu năm chỉ khoảng 8% tới 13%, dù các tác giả lưu ý phần lớn chênh lệch này chưa có ý nghĩa thống kê. Khoảng 30% tới 40% kỹ sư không bao giờ thử công cụ.

**Hơn 100.000 lập trình viên trên GitHub.** Bản thảo ngày 27/05/2026 của Mert Demirer, Leon Musolff và Liyuan Yang, tên là "Writing Code vs. Shipping Code", là nguồn chính của bài này. Họ theo dõi hoạt động công khai trên GitHub, dữ liệu sử dụng Copilot nội bộ của Microsoft, và bốn chợ ứng dụng (App Store, Google Play, Chrome Web Store, SourceForge). Mỗi người bắt đầu dùng AI được ghép với một người tương tự chưa dùng, rồi so sánh qua từng thế hệ công cụ: gợi ý code (autocomplete), agent chạy cùng người (sync agent), agent tự chạy ở nền (async agent).

Theo tóm tắt của bài, số commit tăng dồn khoảng 40% với autocomplete, khoảng 140% khi thêm sync agent, và khoảng 180% khi thêm async agent. Nhưng càng đi xuống phía "giao hàng", con số càng teo lại: 180% commit chỉ còn khoảng 50% ở số dự án và khoảng 30% ở số bản phát hành (release).

| Tầng | Autocomplete | Sync agent |
|---|---|---|
| Dòng code | +228% | +741% |
| Commit | +36% | +109% |
| Pull request | +11% | +65% |
| Repo | +14% | +26% |
| Release | +10% | +20% |

Bảng 2. Mức tăng ở từng tầng, từ dòng code tới bản phát hành. Nguồn: Demirer, Musolff, Yang, 27/05/2026, bảng kết quả theo từng tầng.
{: .caption}

Ở các chợ ứng dụng, số app mới tăng từ giữa 2025, nhiều ít tuỳ chợ, nhưng **tổng lượt dùng** trong ba tháng đầu sau khi ra mắt không tăng ở chợ nào, và tỉ lệ app mới đạt được dù chỉ một lượng người dùng khiêm tốn còn giảm đi. Nói cách khác, có nhiều phần mềm hơn, nhưng phần tăng thêm dồn vào những app ít người dùng.

Các tác giả tự nêu giới hạn: họ chỉ thấy repo công khai (một kiểm tra tháng 11/2025 cho thấy dữ liệu công khai chỉ bắt được 24,2% người dùng async agent), không thấy phần mềm nội bộ doanh nghiệp, và chất lượng chỉ suy ra gián tiếp qua đánh giá và lượt tải. Đây cũng là nghiên cứu quan sát, không phải thí nghiệm ngẫu nhiên. Khi đọc bảng 2, nhớ rằng mỗi cột là ước lượng riêng cho một loại công cụ, còn các con số 40%, 140%, 180% ở trên là mức cộng dồn, nên hai bên không so trực tiếp với nhau được.

## Vì sao giao hàng tụt lại phía sau

Lời giải thích của Demirer và cộng sự rất gọn: phần mềm được làm qua nhiều tầng nối nhau, và ở **mỗi tầng** đều cần con người ghép, review và duyệt cái tầng trên đưa xuống.

1. **Viết** AI sinh dòng code, file, commit nhanh hơn nhiều lần.
2. **Review** Người đọc, hiểu và chấp nhận từng thay đổi.
3. **Tích hợp** Ghép vào hệ thống, giải quyết xung đột, phối hợp với người khác.
4. **Phát hành** Quyết định khi nào và cái gì tới tay người dùng.
{: .flow}

Hình 1. Các tầng từ viết code tới phát hành, mỗi tầng sau vẫn cần người. Tự vẽ theo mô hình của Demirer, Musolff, Yang.
{: .caption}

Vì các tầng sau bổ sung cho tầng trước chứ không thay được nhau (bài ước lượng hệ số thay thế giữa AI và công sức con người khoảng 0,25, tức hai bên gắn chặt với nhau), phần tăng tốc ở tầng viết bị "hấp thụ" dần khi đi xuống. Các tác giả gọi đây là hiệu ứng **mắt xích yếu** (weak-link): chuỗi chỉ nhanh bằng khâu chậm nhất. Ngay cả agent tự mở pull request thì pull request đó vẫn phải có người review trước khi được giao.

Dữ liệu doanh nghiệp từ một nguồn khác chỉ cùng hướng. Báo cáo của Faros AI (tháng 7/2025), dựa trên dữ liệu đo từ hơn 10.000 lập trình viên ở 1.255 đội, so sánh các đội dùng AI nhiều với các đội dùng ít:

- {: style="--v:154"} Kích thước trung bình mỗi PR **154%**
- {: style="--v:98"} Số PR được merge **98%**
- {: style="--v:91"} Thời gian review PR **91%**
- {: style="--v:21"} Số task hoàn thành **21%**
- {: style="--v:9"} Số bug trên mỗi lập trình viên **9%**
{: .bars style="--max:154"}

Hình 2. Mức tăng ở các đội dùng AI nhiều so với đội dùng ít. Nguồn: Faros AI, 23/07/2025.
{: .caption}

Faros cũng không thấy mối liên hệ đáng kể giữa mức dùng AI và mức cải thiện ở cấp **công ty**. Một lưu ý quan trọng: Faros bán nền tảng đo lường kỹ thuật, tức sản phẩm giải đúng loại vấn đề mà báo cáo mô tả, vì vậy hãy đọc báo cáo như một nguồn có lợi ích liên quan.

## DORA: AI là cái loa, không phải cây đũa thần

Báo cáo DORA 2025 của Google ("State of AI-assisted Software Development", gần 5.000 người làm công nghệ trả lời, cùng hơn 100 giờ phỏng vấn theo TechTarget) cho bức tranh từ phía tổ chức. Theo bài giới thiệu trên Google Blog, 90% người được hỏi dùng AI, hơn 80% thấy năng suất tăng, nhưng chỉ 24% tin AI "nhiều" hoặc "rất nhiều". TechTarget nhắc lại khảo sát DORA năm 2024: cứ mỗi 25% tăng mức dùng AI thì throughput giao phần mềm giảm 1,5% và độ ổn định giảm 7,2%. Năm 2025, mức dùng AI đã gắn với throughput **cao hơn**. Nathen Harvey, người phụ trách DORA, nói với TechTarget rằng đây "không phải cải thiện lớn, nhưng rõ ràng là cải thiện", còn độ ổn định thì thường đi sau.

Ý chính của báo cáo, theo Google Blog, là AI hoạt động như "tấm gương và hệ số nhân": ở tổ chức gắn kết, nó tăng hiệu quả; ở tổ chức rời rạc, nó phơi ra điểm yếu. DORA đề xuất bảy năng lực giúp khuếch đại tác dụng của AI, theo danh sách TechTarget đưa:

1. **Lập trường rõ:** có chính sách AI được nói rõ cho mọi người.
2. **Dữ liệu lành mạnh:** hệ sinh thái dữ liệu tốt.
3. **Dữ liệu nội bộ AI đọc được:** tài liệu, repo, tri thức nội bộ có thể tra cứu.
4. **Version control vững:** thực hành quản lý phiên bản chặt chẽ.
5. **Làm theo lô nhỏ:** thay đổi nhỏ, giao thường xuyên.
6. **Lấy người dùng làm trọng tâm:** biết mình đang làm cho ai.
7. **Nền tảng nội bộ tốt:** môi trường và pipeline chuẩn hoá.

Để ý rằng không có mục nào trong bảy mục là "chọn công cụ AI tốt hơn". Phần lớn là kỷ luật kỹ thuật và tổ chức bao quanh khâu viết code, không phải bản thân công cụ.

## Điều này nói gì về tương lai nghề phần mềm

Phần này là nhận định của người viết, dựa trên các nguồn trên.

**Nút thắt đã chuyển chỗ.** Trong nhiều thập kỷ, viết code thường được coi là khâu đắt nhất. Các số liệu ở trên gợi ý rằng khâu đắt nhất đang dời xuống phía review, tích hợp và quyết định phát hành. Kỹ sư giỏi trong vài năm tới có lẽ sẽ được đánh giá nhiều hơn bởi khả năng đọc nhanh và đúng một thay đổi lớn, chia việc thành lô nhỏ để review được, và thiết kế kiểm chứng tự động, hơn là bởi tốc độ gõ phím.

**Đo sai thì tối ưu sai.** Nếu một đội đo năng suất bằng số dòng code hay số commit, AI sẽ làm các con số đó đẹp lên rất nhiều (bảng 2 cho thấy dòng code có thể tăng vài trăm phần trăm) trong khi số bản phát hành tăng ít hơn hẳn. Câu hỏi đúng là "cái gì tới được tay người dùng, và nó có chạy ổn không".

**Cảm nhận không phải là số đo.** Thí nghiệm đầu tiên của METR cho thấy người ta có thể chậm hơn mà vẫn tin mình nhanh hơn. Đây không phải lý do để bỏ AI, mà là lý do để mỗi đội tự đo trên chính công việc của mình.

**Đầu tư vào các tầng sau.** Những thứ DORA liệt kê, như lô nhỏ, version control chặt chẽ, nền tảng nội bộ tốt, vốn là kỷ luật kỹ thuật cũ. AI không làm chúng lỗi thời, mà làm chúng đáng giá hơn, vì giờ chúng quyết định phần tăng tốc ở khâu viết có đi được tới người dùng hay không.

Còn một điều nên nói rõ: các số liệu ở đây đo công cụ từ nửa đầu 2026 trở về trước. Chính METR ghi rằng kết quả đầu năm 2025 của họ đã cũ, nên các con số khác cũng có thể đổi nhanh khi công cụ thay đổi. Điều mình nghĩ sẽ bền hơn con số là cái khung: hỏi về **giao hàng**, đừng chỉ hỏi về **viết**.

## Checklist thực hành

- [ ] Ngoài số PR hay commit, theo dõi ít nhất một chỉ số "giao hàng": số lần phát hành, thời gian từ commit tới production, tỉ lệ thay đổi gây lỗi.
- [ ] Đo thời gian review PR và kích thước PR trung bình của đội, trước và sau khi tăng dùng agent.
- [ ] Đặt giới hạn kích thước cho PR do agent tạo, để người review đọc hết được.
- [ ] Thử tự đo: chọn vài việc tương tự nhau, làm có và không có AI, ghi lại thời gian thật thay vì dựa vào cảm giác.
- [ ] Rà lại bảy năng lực của DORA cho đội mình, chọn một năng lực yếu nhất để cải thiện trong quý tới.
- [ ] Khi đọc một con số năng suất về AI, hỏi: đo ở tầng nào (dòng code, PR, release), ai đo, họ có bán sản phẩm liên quan không.
