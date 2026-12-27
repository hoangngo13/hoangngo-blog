---
title: "Cho agent viết chứng minh hình thức: bug thật tìm được, và cái bẫy 'xanh mà sai'"
date: 2026-12-27 11:00:00 +0700
redirect_from:
  - /thuc-chien-ai/cho-agent-viet-chung-minh-hinh-thuc/
topic: "Formal verification"
summary: "Ryan McCue cho coding agent viết bảy chứng minh bằng TLA+ và Lean 4 trên hai codebase, bắt được những bug mà test đã bỏ sót. Bài kể lại cách làm, cái giá phải trả, vì sao một chứng minh xanh vẫn có thể sai, và cách thử với Claude Code từ một invariant duy nhất."
sources:
  - title: "I had my coding agents write formal proofs, and they actually found bugs"
    author: "Ryan McCue"
    site: "ryanmccue.ca"
    date: "02/12/2026"
    url: "https://ryanmccue.ca/writing/coding-agents-formal-proofs/"
  - title: "Finding Bugs Early with AI-Assisted Modeling and Simulation"
    author: "Adithya Chandra"
    site: "Confluent Developer"
    date: "17/12/2026"
    url: "https://developer.confluent.io/blog/finding-bugs-early-with-ai/"
  - title: "The proof is in the spec"
    author: "Palina Tolmach, Natalie Klaus"
    site: "Runtime Verification"
    date: "30/09/2026"
    url: "https://runtimeverification.com/blog/the-proof-is-in-the-spec"
  - title: "Formal Verification and Agentic Coding"
    author: "Denis"
    site: "NucuLabs Blog"
    date: "21/11/2026"
    url: "https://nuculabs.dev/agents/artificial%20intelligence/agentic%20coding/2026/11/21/formal-verification.html"
  - title: "Code Review"
    author: "Anthropic"
    site: "Tài liệu Claude Code"
    url: "https://code.claude.com/docs/en/code-review"
---

Formal verification (kiểm chứng hình thức) từng là chuyện của kernel, của máy bay, của các nhóm nghiên cứu có vài năm để làm một việc. Đầu tháng 12, Ryan McCue kể một câu chuyện khác: cho coding agent viết **bảy chứng minh** trên hai codebase, chạy song song, và ngay lượt đầu đã lòi ra bug thật.

Điều đáng học không chỉ là các bug. McCue nói thẳng rằng mình không đủ rành TLA+ hay Lean để tự soát hàng trăm dòng spec, và nửa sau bài viết dành để kể những thứ đã trục trặc. Bài này kể lại câu chuyện đó, đối chiếu với kinh nghiệm của Confluent và một bài phản biện từ Runtime Verification, rồi rút ra cách thử với Claude Code.

## Vì sao cần thêm một lớp nữa

McCue đã có ba lớp kiểm tra giúp yên tâm hơn khi để agent tự đưa thay đổi vào: test và CI, review bằng nhiều model, và agent tự mở app lên bấm thử. Cả ba đều chạm vào code thật, nhưng vẫn có điểm mù: review chỉ thấy cái mà model nghĩ tới để tìm, còn test chỉ phủ những trường hợp ai đó đã nghĩ tới để viết.

Formal verification hỏi kiểu khác. Thay vì "trường hợp này có chạy đúng không?", ta viết ra một điều **luôn phải đúng**, gọi là *invariant*, rồi để máy đi tìm cách phá nó. McCue dùng hai công cụ, mỗi cái một việc:

| Công cụ | Làm gì | Hợp với |
| --- | --- | --- |
| **TLA+** (chạy bằng model checker TLC) | Mô tả hệ thống thành các trạng thái và bước chuyển, rồi duyệt mọi thứ tự xảy ra trong phạm vi đã đặt | State machine, retry, concurrency |
| **Lean 4** | Chứng minh một mệnh đề toán học, đúng với mọi kích thước đầu vào | Công thức chia tiền, thuật toán, tính chất toán |

Bảng 1. Hai công cụ và việc hợp với từng cái. Tóm từ bài của Ryan McCue.
{: .caption}

Trước khi có agent, theo McCue, việc này vẫn làm được nhưng không bao giờ đáng công viết tay.

## Một ví dụ nhỏ: máy tìm bug ba bước như thế nào

Bug dễ hiểu nhất trong bài nằm ở app cá nhân của McCue. Người dùng upload một file dữ liệu, gộp tài khoản A vào B, rồi upload lại một file cũ hơn của A. Vì không có gì ghi nhớ rằng A đã thành B, app tạo ra tài khoản thứ ba và **mọi bản ghi bị đếm hai lần**.

Từng bước riêng lẻ đều đúng. Chỉ thứ tự này mới sai, nên rất ít người nghĩ tới để viết test.

Để thấy model checker làm gì, mình viết lại tình huống đó thành một chương trình Python nhỏ. Đây là ví dụ của mình, không phải code của McCue, và nó chỉ mô phỏng ý tưởng của TLC: đi từ trạng thái đầu, thử mọi hành động, dừng ở chỗ đầu tiên invariant bị vi phạm.

```python
from collections import deque

FIXED = False  # đổi thành True để thử bản đã sửa
FILES = {"file_cu": {"r1"}, "file_moi": {"r1", "r2"}}

def next_states(state):
    rows, merged = state  # rows: tập (tài khoản, bản ghi); merged: A đã gộp vào B chưa
    for name, records in FILES.items():
        if not merged:
            target = "A"
        else:
            target = "B" if FIXED else "C"  # lỗi: không ai nhớ A đã thành B
        new_rows = rows | {(target, r) for r in records}
        yield f"upload {name} của A -> {target}", (new_rows, merged)
    if not merged:
        yield "gộp A vào B", (frozenset(("B", r) for _, r in rows), True)

def no_double_count(state):
    records = [r for _, r in state[0]]
    return len(records) == len(set(records))

start = (frozenset(), False)
queue, seen = deque([(start, [])]), {start}
while queue:
    state, path = queue.popleft()
    if not no_double_count(state):
        print("Vi phạm NoDoubleCount:", *path, sep="\n  ")
        break
    for action, nxt in next_states(state):
        if nxt not in seen:
            seen.add(nxt)
            queue.append((nxt, path + [action]))
else:
    print(f"Đã duyệt hết {len(seen)} trạng thái, invariant luôn đúng")
```

Chạy với `FIXED = False`:

```text
Vi phạm NoDoubleCount:
  upload file_cu của A -> A
  gộp A vào B
  upload file_cu của A -> C
```

Đổi thành `FIXED = True`:

```text
Đã duyệt hết 6 trạng thái, invariant luôn đúng
```

Không ai viết test cho kịch bản ba bước ấy. Ta chỉ viết một câu: "một bản ghi không bao giờ nằm ở hai tài khoản". Đường đi ngắn nhất dẫn tới lỗi là do máy tìm ra. TLC làm đúng việc này, với ngôn ngữ mô tả giàu hơn nhiều và số trạng thái lớn hơn nhiều.

Ở app thật, McCue cho tái hiện lỗi trên code thật trước, rồi agent sửa bằng cách chuyển file cũ về tài khoản còn sống, sau đó chạy lại model để thấy lỗi đã hết. Thứ tự đó quan trọng: **model chỉ ra nghi vấn, code thật mới xác nhận bug.**

## Những gì bảy chứng minh tìm được

Ba chứng minh chạy trên app cá nhân, bốn trên một dịch vụ backend. Theo bài của McCue:

- **Đếm trùng sau khi gộp tài khoản:** lỗi ba bước ở trên.
- **Hai worker cùng ghi một partition:** khi hết giờ chờ, hệ thống huỷ lệnh ghi của worker cũ nhưng không đợi nó dừng hẳn, nên worker mới vào ghi cùng lúc.
- **Người dùng thật bị đăng xuất:** hai lần làm mới token đồng thời từ CLI khiến bên thua nhận `403` và bị đăng xuất, trong khi phiên web cùng tình huống nhận `409` và thử lại được.
- **Một giả định không ai ghi ra:** một pipeline bất đồng bộ chỉ an toàn vì số replica đang khớp với write quorum. Thêm replica thứ ba mà quên nâng quorum thì một replica chậm có thể làm mất cập nhật vĩnh viễn.
- **Một fuzz test tưởng là tốt:** chứng minh Lean 4 về chia chi phí không thấy lỗi, nhưng lộ ra rằng phép kiểm "thứ tự không ảnh hưởng" trong fuzz test chỉ qua được vì bộ sinh dữ liệu chưa bao giờ tạo ID trùng.

Hai mục cuối đáng để ý. Chúng không phải bug đang xảy ra, mà là **giả định ngầm** được đưa ra ánh sáng. Nhận định của mình: với code do agent viết, đây có thể là phần giá trị nhất, vì giả định ngầm là thứ agent của phiên sau không hề biết.

Confluent có kết quả cùng hướng ở quy mô lớn hơn. Theo Adithya Chandra, principal engineer ở đó, đội của họ viết ra một invariant đơn giản cho tầng mạng của Kora, engine Kafka của họ (client gửi request hợp lệ thì luôn nhận đủ phản hồi, không bị treo hay ngắt), rồi để Claude đọc codebase và dựng model TLA+. Model tìm ra hai bug: request bị chia ở một vị trí byte không may thì broker đóng nhầm kết nối, và một vòng chờ lẫn nhau hiếm gặp làm kết nối treo.

## Phải thấy nó đỏ thì mới tin nó xanh

Đây là thói quen đáng mang về nhất, dùng được cả khi bạn không viết dòng TLA+ nào.

Ở phần import của app cá nhân, model chạy ra kết quả sạch. McCue không dừng ở đó. Agent **cố tình phá code** (bài gốc gọi là *scratch break*): hạ mức cô lập của transaction từ `SERIALIZABLE` xuống `REPEATABLE READ`. Kết quả:

- Bộ test có sẵn: vẫn xanh.
- Model TLA+: báo ngay các race condition gây ghi bằng dữ liệu cũ và tạo dòng trùng.

Nhờ vậy mới biết model thật sự canh được điều cần canh. Hai model đầu tiên thì ngược lại: giới hạn đặt quá chặt nên không bắt được cả lỗi cố ý. Câu McCue rút ra rất gọn: "A check you have never seen fail proves nothing", nghĩa là một phép kiểm bạn chưa từng thấy nó báo lỗi thì chưa chứng minh được gì.

Confluent làm y như vậy: khi mô phỏng không tìm ra bug, họ cài bug vào code rồi chỉnh mô phỏng cho tới khi nó bắt được. Họ còn hỏi tiếp Claude: còn vùng nào chưa được mô hình hoá, và các sự cố cũ đã được phủ chưa.

## Cái giá: chậm, nhanh cũ, và dễ gây ảo giác an toàn

**Chạy tốn máy.** Một số lần kiểm mất vài giờ. Một model import ban đầu vượt 160 triệu trạng thái trước khi agent dừng lại và chia nhỏ cấu hình. McCue đẩy hết việc này lên sandbox trên cloud.

**Model cũ đi rất nhanh.** Với McCue đây là vấn đề lớn nhất. TLA+ và Lean kiểm một *bản mô tả* của code, không phải code đang chạy. Chỉ trong một ngày, chuyện lệch đã xảy ra hai lần, trước cả khi PR được merge: sửa xong lỗi gộp tài khoản thì model import bên cạnh lỗi thời, và một PR khác đổi cấu hình quorum làm kết luận "production an toàn" hết đúng sau vài giờ. Một chứng minh xanh nhưng đã cũ còn tệ hơn comment cũ, vì trông nó giống toán học.

**Nhiều file.** Bốn chứng minh backend dài khoảng 5.500 dòng, gần một trăm file. Ban đầu chúng nằm trong `.claude/skills/`, đồng đội không thấy và tìm kiếm cũng không ra. Sau đó McCue chuyển sang `tests/formal/`, còn skill chỉ giữ vai trò con trỏ ngắn, kèm commit mà model được đồng bộ lần cuối.

**Agent hay nói quá.** Tài liệu do agent viết thường tuyên bố nhiều hơn những gì đã được chứng minh, cho tới khi khâu review chặn lại.

## Phản biện: ai kiểm tra bản spec?

Runtime Verification, một công ty làm dịch vụ kiểm chứng hình thức (nên có lợi ích trong câu chuyện này), viết bài phản hồi sau khi Boris Cherny, người dẫn dắt Claude Code, kể về việc dùng Lean và TLA+ trên Claude Agent SDK. Theo bài này, vài prompt ngắn đã dẫn tới 16 PR sửa bug và race condition. Các tác giả công nhận bug là thật và cách làm rất tốt để *tìm lỗi*. Nhưng tìm được lỗi không đồng nghĩa với "code đã đúng". Có hai khoảng trống mà máy không tự kiểm được:

1. **Model không phải là code.** Agent đọc code rồi viết lại theo cách hiểu của nó. Bài dẫn benchmark SysMoBench: khi được yêu cầu viết spec TLA+ cho phần Raft trong etcd, Claude trả về thứ về cơ bản là spec trong phụ lục của bài báo Raft, qua hết các phép kiểm mà gần như không liên quan tới etcd. Trên các model hàng đầu, spec đạt gần 100% về cú pháp nhưng chỉ khoảng 46% về độ khớp với code thật.
2. **Spec không phải là ý định.** Một mệnh đề có thể đúng mà vô dụng, ví dụ vì điều kiện đầu vào không bao giờ xảy ra. Agent được thưởng khi chứng minh trót lọt thì có động cơ làm yếu mệnh đề đi thay vì báo bug.

Kết luận của họ là để AI viết chứng minh, nhưng đừng để nó tự quyết, không ai soát, rằng nó đang chứng minh điều gì. Cách họ làm với khách hàng cũng bắt đầu bằng một bản mô tả **bằng lời thường**, để người chủ code duyệt trước khi có dòng Lean nào.

McCue giải bài toán này theo cách nhẹ hơn: dùng skill `statechart` trong bộ pstack của Lauren Tan để biến kết quả thô của TLA+ và Lean thành sơ đồ bằng lời thường. Không cần đọc cú pháp vẫn xem được các trạng thái và đường ngắn nhất dẫn tới lỗi, rồi tự hỏi: hành vi này có hợp lý không?

## Thử với Claude Code: bắt đầu từ một invariant

Phần này là gợi ý của mình, ghép từ các nguồn trên.

**Bước 1: chọn đúng chỗ.** McCue cho rằng formal proof sẽ luôn có chỗ đứng ở state machine rắc rối, concurrency, luồng đăng nhập và phép tính tiền. Đừng bắt đầu bằng cả hệ thống. Denis (NucuLabs) khuyên chọn một tính chất quan trọng, ví dụ không thu tiền hai lần, trên một phiên bản nhỏ của quy trình, rồi mới thêm retry và request đồng thời.

**Bước 2: tự viết invariant bằng lời.** Một câu, do bạn viết và chịu trách nhiệm. Đây là phần không nên giao đi.

**Bước 3: giao việc cho agent, kèm luật chơi.** Prompt ngắn nhất mà Denis đưa ra chỉ có một dòng:

```prompt
Use TLA+ to model the transaction payment logic.
```

Mình sẽ thêm các điều kiện rút ra từ những bài trên:

```prompt
Đọc phần xử lý thanh toán trong src/payments và viết model TLA+ cho nó.

Invariant (không được sửa hay làm yếu đi): một đơn hàng không bao giờ bị thu tiền hai lần.

Trước khi viết TLA+, liệt kê bằng lời thường: các trạng thái, các bước chuyển,
các giả định, và mỗi thứ tương ứng với file, hàm nào. Dừng lại để tôi duyệt.

Sau khi tôi duyệt:
1. Viết model trong tests/formal/, chạy TLC với giới hạn nhỏ trước.
2. Cố tình phá model một lần (ví dụ bỏ kiểm tra idempotency) và cho tôi thấy TLC báo lỗi.
3. Nếu TLC tìm ra lỗi, viết một test tái hiện trên code thật trước khi sửa.
4. Báo cáo: đã kiểm những gì, trong giới hạn nào, giả định gì, và phần nào CHƯA được kiểm.
```

**Bước 4: giữ model khỏi bị cũ.** Denis đề xuất đặt quy tắc trong `AGENTS.md`; bản đầy đủ nằm ở bài gốc. Tóm ý, mỗi khi sửa phần code đã có spec TLA+ hoặc Lean, agent phải:

- cập nhật spec theo thay đổi của hệ thống;
- xem lại các invariant và giả định cũ còn đúng không;
- chạy lại model checker hoặc proof checker;
- không làm yếu hay xoá tính chất nào chỉ để cho qua;
- báo mọi chỗ code và spec không khớp nhau.

Với Claude Code, bạn có thể đặt các quy tắc này trong `CLAUDE.md`. Denis còn gợi ý thêm một mục tương tự vào `REVIEW.md`. Theo tài liệu Claude Code, `REVIEW.md` là file hướng dẫn riêng cho review: tính năng Code Review trên pull request GitHub (dành cho gói Team và Enterprise) đọc nó, và lệnh `/code-review` chạy tại máy trong các bản Claude Code mới cũng vậy. McCue thì ghi lại commit đồng bộ của từng model và khuyên cho agent so các file liên quan mỗi khi chúng đổi, đồng thời nói rõ mình chưa sống với cách này đủ nhiều tháng để biết nó có bền không.

**Có nên đưa vào CI?** Các nguồn không thống nhất. Denis khuyên thêm thành một bước CI. McCue cảnh báo rằng muốn chạy lại trên PR thường ngày thì cần cloud và giới hạn chặt. Confluent để model TLA+ và Python **ngoài** CI, coi chúng là công cụ điều tra; trong CI họ chạy test tái hiện cho từng bug và mô phỏng tất định (deterministic simulation testing) trên code thật. Nhận định của mình: đội nhỏ nên theo hướng Confluent. Mỗi lần model tìm ra bug, hãy để lại một test thường trên code thật. Model có thể âm thầm cũ đi, còn test chạy trên code thật sẽ báo khi hành vi thay đổi.

## Điều nên mang theo

Agent làm cho việc *viết* chứng minh rẻ đi rất nhiều. Phần còn đắt là nói cho đúng điều gì phải luôn đúng, và kiểm xem bản mô tả có khớp với code không. Đó là việc của người hiểu hệ thống.

Vậy nên câu hỏi để bắt đầu không phải "mình có nên học TLA+ không", mà là: **trong hệ thống của bạn, câu nào bắt đầu bằng "không bao giờ được..." mà hiện chưa có gì canh giữ?**

## Checklist thực hành

- [ ] Viết ra ba câu "không bao giờ được..." cho phần rủi ro nhất của hệ thống (tiền, đăng nhập, hàng đợi, đồng bộ dữ liệu).
- [ ] Chọn một câu, giới hạn phạm vi trong một luồng nhỏ, và nhờ agent liệt kê trạng thái, bước chuyển, giả định bằng lời thường trước khi viết model.
- [ ] Tự duyệt bản mô tả đó, đối chiếu từng điểm với file và hàm thật.
- [ ] Chọn TLA+ cho state machine, retry, concurrency; chọn Lean cho công thức và tính chất toán.
- [ ] Yêu cầu một lần phá có chủ đích và nhìn tận mắt phép kiểm báo lỗi trước khi tin kết quả xanh.
- [ ] Với mỗi lỗi model tìm ra, viết test tái hiện trên code thật rồi mới sửa.
- [ ] Để model ở chỗ đồng đội nhìn thấy (ví dụ `tests/formal/`), ghi commit đồng bộ gần nhất.
- [ ] Thêm quy tắc cập nhật model vào `CLAUDE.md`, trong đó có câu cấm làm yếu invariant để cho qua.
- [ ] Yêu cầu báo cáo luôn có mục "phần nào CHƯA được kiểm".
