---
title: "Formal methods từ đầu, bài 6: Tự viết một model checker 30 dòng"
date: 2027-01-01 06:00:00 +0700
series: "Formal methods từ đầu"
series_order: 6
topic: "Formal methods"
summary: "Bài 5 dựng model đơn hàng và luật phải giữ, nhưng mới đi tay một đường. Bài 6 viết một chương trình Python nhỏ tự đi hết mọi trạng thái tới được, kiểm luật ở từng trạng thái, và khi luật vỡ thì in ra đúng đường đi dẫn tới lỗi: trả tiền, huỷ và hoàn tiền, rồi giao hàng."
sources:
  - title: "Conceptual Overview"
    author: "Hillel Wayne"
    site: "Learn TLA+"
    url: "https://learntla.com/intro/conceptual-overview.html"
  - title: "Transitions, Traces, and Verification"
    author: "Tim Nelson"
    site: "Logic for Systems, sách của môn học ở Brown University, bản 2026"
    url: "https://forge-fm.github.io/book/2026/chapters/ttt/ttt_games.html"
---

Bạn đứng ở cổng một mê cung nhỏ và được hỏi: trong mê cung có phòng nào chứa bẫy không? Đi một lối rồi quay ra thì chưa trả lời được. Muốn chắc, phải đi vào *mọi* lối, đánh dấu phòng nào đã vào để khỏi vào lại, và nhớ mình đi đường nào tới mỗi phòng, để nếu thấy bẫy thì chỉ lại được cho người khác.

[Bài 5]({{ '/ai-coding/formal-methods-bai-5-trang-thai-va-buoc-chuyen/' | relative_url }}) đã vẽ xong "mê cung" của một đơn hàng. Mỗi phòng là một trạng thái (tấm ảnh chụp ba dữ kiện: đã trả tiền chưa, đã giao chưa, đã huỷ chưa). Mỗi lối đi là một bước chuyển (trả tiền, giao hàng, huỷ và hoàn tiền, mỗi bước có điều kiện được phép làm). Căn phòng có bẫy là trạng thái làm vỡ luật:

> đã giao ⇒ (đã trả ∧ ¬đã huỷ)

Đọc là "nếu đơn đã giao thì đơn đã được trả tiền **và** không bị huỷ". Luật phải đúng ở mọi trạng thái tới được như vậy gọi là invariant (bất biến).

Bài 5 dừng ở một câu hỏi bỏ ngỏ: từ đơn vừa tạo, có đường nào dẫn tới căn phòng có bẫy không? Bài này viết một chương trình đi mê cung thay ta. Ba khái niệm mới: **model checker**, **trạng thái tới được**, và **error trace** (đường đi tới lỗi). Vẫn chỉ cần Python, không cài gì.

## Model checker là gì

Hillel Wayne, trong trang mở đầu của Learn TLA+, mô tả model checker là công cụ kiểm một *thiết kế* chứ không chạy code thật. Nó nhận vào một spec (bản mô tả hệ thống làm được gì) cùng các tính chất phải đúng, rồi, theo lời Wayne, sinh ra "every possible behavior" (mọi cách chạy có thể) và kiểm xem tất cả có thoả tính chất không. Chỉ cần một cách chạy làm vỡ tính chất là đủ để báo lỗi.

Với ta, "spec" chính là model của bài 5: trạng thái đầu `DAU` và hàm `buoc_tiep`. "Tính chất" là hàm `luat`. Việc còn lại là đi hết.

## Trạng thái tới được: không phải cả 8

Ba dữ kiện có hoặc chưa cho 2 × 2 × 2 = 8 trạng thái viết ra được. Bài 5 đã thấy 3 trong số đó làm vỡ luật. Nhưng điều ta cần biết là trạng thái nào **tới được**: bắt đầu từ đơn vừa tạo, đi qua các bước được phép, thì có thể đến đâu.

Ví dụ trạng thái "chưa trả, đã giao, chưa huỷ" làm vỡ luật. Nhưng bước "giao hàng" chỉ được phép khi đã trả, nên không có đường nào dẫn tới nó. Phòng có bẫy mà không có cửa thì vô hại. Tim Nelson, trong sách *Logic for Systems*, đặt câu hỏi trung tâm đúng như vậy: làm sao biết *mọi trạng thái tới được* đều thoả một tính chất.

## Cách đi mê cung: từng lớp một

Chiến lược đơn giản nhất, làm được bằng tay, gồm ba thứ:

- **Danh sách chờ.** Những phòng đã thấy cửa nhưng chưa bước vào xem. Lúc đầu chỉ có phòng ở cổng.
- **Sổ đánh dấu.** Những phòng đã từng thấy, để không xếp hàng một phòng hai lần.
- **Đường đi kèm theo.** Mỗi phòng trong danh sách chờ mang theo danh sách các bước đã đi để tới nó.

Rồi lặp lại: lấy phòng đứng đầu danh sách chờ, kiểm luật ở đó. Nếu luật vỡ thì dừng và đưa ra đường đi. Nếu luật giữ thì xem mọi cửa ra (mọi bước được phép), phòng nào chưa có trong sổ thì ghi vào sổ và xếp vào cuối danh sách chờ.

Vì lấy từ đầu và xếp vào cuối, chương trình xem hết các phòng cách cổng một bước, rồi mới tới các phòng cách hai bước, và cứ thế. Cách đi theo từng lớp này có tên là breadth-first search (tìm theo chiều rộng), nhưng bạn không cần nhớ tên. Chỉ cần nhớ hệ quả: đường đi tới lỗi đầu tiên tìm được luôn là một trong những đường **ngắn nhất**.

1. **Lấy** phòng đứng đầu danh sách chờ.
2. **Kiểm luật** Vỡ thì dừng, in đường đi tới phòng này.
3. **Mở cửa** Mỗi phòng kế tiếp chưa có trong sổ thì ghi sổ, xếp cuối hàng.
{: .flow .loop}

Hình 1. Vòng lặp của model checker trong bài. Lặp cho tới khi danh sách chờ hết hoặc gặp lỗi. Tự vẽ.
{: .caption}

## Code: phần kiểm chỉ có 12 dòng

Trong Python, danh sách chờ là một `deque` (một kiểu danh sách lấy ra ở đầu nhanh, có sẵn trong thư viện chuẩn), sổ đánh dấu là một `set`:

```python
from collections import deque


def kiem(dau, buoc_tiep, luat):
    hang = deque([(dau, [])])                  # hàng đợi: trạng thái chờ xem, kèm đường đi tới nó
    da_gap = {dau}                             # mọi trạng thái đã gặp
    while hang:
        tt, duong = hang.popleft()
        if not luat(tt):
            return duong, len(da_gap)          # tìm thấy lỗi: trả về đường đi tới lỗi
        for ten, moi in buoc_tiep(tt):
            if moi not in da_gap:
                da_gap.add(moi)
                hang.append((moi, duong + [ten]))
    return None, len(da_gap)                   # đi hết mà luật luôn giữ
```

Để ý hàm `kiem` không biết gì về đơn hàng. Nó chỉ cần ba thứ: trạng thái đầu, một hàm cho biết đi tiếp được đâu, và một hàm kiểm luật. Đổi model khác, như ván cờ ca-rô của Nelson hay luồng duyệt bài của bạn, vẫn dùng nguyên hàm này.

Cộng với model của bài 5 (khoảng 15 dòng) là gần 30 dòng như tên bài. File đầy đủ ở cuối bài.

## Chạy thử: máy tìm ra câu chuyện ở bài 5

Model của bài 5 có một chỗ hở mà câu 3 phần tự kiểm tra đã chỉ ra: điều kiện của "giao hàng" chỉ xem "đã trả **và** chưa giao", không xem đơn đã huỷ chưa. Chạy:

```text
Bản đầu: trả tiền -> huỷ và hoàn tiền -> giao hàng (đã gặp 6 trạng thái)
```

Đây là kết quả thật của file ở cuối bài. Dòng `trả tiền -> huỷ và hoàn tiền -> giao hàng` là một **error trace**: đường đi từ trạng thái đầu tới trạng thái làm vỡ luật. Wayne mô tả nó là bản ghi "showing how to reproduce the violation", tức là chỉ cho ta cách làm lại lỗi. Đọc thành lời: khách trả tiền, khách huỷ và được hoàn tiền, rồi kho vẫn giao hàng. Đúng câu chuyện mở đầu bài 5, nhưng lần này không ai phải nghĩ ra nó: máy tự tìm.

1. **Đơn vừa tạo** chưa trả, chưa giao, chưa huỷ. Luật giữ.
2. **Trả tiền** đã trả, chưa giao, chưa huỷ. Luật giữ.
3. **Huỷ và hoàn tiền** đã trả, chưa giao, đã huỷ. Luật giữ.
4. **Giao hàng** đã trả, đã giao, đã huỷ. Luật vỡ.
{: .flow}

Hình 2. Error trace mà model checker in ra. Tự vẽ từ kết quả chạy.
{: .caption}

Để thấy máy đi từng lớp ra sao, đây là thứ tự nó lấy các trạng thái ra khỏi danh sách chờ (in thêm bằng một đoạn code nhỏ, cũng chạy thật):

| Thứ tự | Trạng thái | Cách cổng | Luật |
| --- | --- | --- | --- |
| 1 | chưa trả, chưa giao, chưa huỷ | 0 bước | giữ |
| 2 | đã trả, chưa giao, chưa huỷ | 1 bước | giữ |
| 3 | chưa trả, chưa giao, đã huỷ | 1 bước | giữ |
| 4 | đã trả, đã giao, chưa huỷ | 2 bước | giữ |
| 5 | đã trả, chưa giao, đã huỷ | 2 bước | giữ |
| 6 | đã trả, đã giao, đã huỷ | 3 bước | **vỡ** |

Bảng 1. Sáu trạng thái tới được, theo thứ tự model checker xem. Kết quả chạy thật.
{: .caption}

Hai trạng thái "chưa trả, đã giao" (có huỷ hoặc không) không bao giờ xuất hiện: chúng xấu nhưng không tới được, đúng như ta lập luận ở trên.

## Sửa và chạy lại

Thêm "chưa huỷ" vào điều kiện của bước giao hàng:

```python
    if tra and not giao and not huy:           # sửa: chỉ giao khi chưa huỷ
        yield "giao hàng", (tra, True, huy)
```

Chạy lại:

```text
Bản đã sửa: luật luôn giữ (đã duyệt 5 trạng thái)
```

Bây giờ chỉ có 5 trạng thái tới được, và cả 5 đều giữ luật. Khác với ba test xanh của [bài 1]({{ '/ai-coding/formal-methods-bai-1-test-xanh-ma-van-sai/' | relative_url }}), câu này nói về *mọi* đường đi của model, không phải vài đường ta nghĩ ra. Model nhỏ, máy đi hết được, nên với model này ta biết chắc.

## Số trạng thái tăng rất nhanh

Model của ta có 8 trạng thái viết ra được. Mỗi dữ kiện có hoặc chưa thêm vào lại nhân đôi con số đó: 10 dữ kiện là 1.024, 20 dữ kiện là 1.048.576, 30 dữ kiện là hơn một tỉ. Nếu shop có 10 đơn hàng chạy cùng lúc, mỗi đơn 8 trạng thái, thì số cách kết hợp viết ra được là 8 mũ 10, cũng hơn một tỉ. Đây là phép nhân, không phải số đo từ công cụ nào.

Không phải tất cả đều tới được, nhưng xu hướng thì rõ: mỗi thứ thêm vào model nhân số trạng thái lên. Wayne nói thẳng trong Learn TLA+ rằng model checker không kiểm được mọi cách chạy khi có vô hạn khả năng, nên người ta giới hạn lại: số tài khoản cố định, số tiền tối đa, số lần chuyển tiền nhất định. Ông cũng nhắc model qua kiểm "doesn't guarantee the spec is correct" (không bảo đảm spec đúng), nhưng theo kinh nghiệm của ông, phần lớn lỗi đã hiện ra ở cỡ rất nhỏ.

Đây là lý do bài 5 nói chọn giữ gì, bỏ gì là một kỹ năng. Và cũng là lý do về sau cần tới công cụ chuyên dụng, nhanh hơn và khéo hơn 12 dòng của ta rất nhiều.

## File đầy đủ để chạy

Chỉ cần Python, không cài thêm gì: `python3 bai6.py`.

```python
from collections import deque

# Trạng thái: (đã trả tiền?, đã giao?, đã huỷ?), như bài 5
DAU = (False, False, False)


def buoc_tiep(tt):
    tra, giao, huy = tt
    if not tra and not huy:
        yield "trả tiền", (True, giao, huy)
    if tra and not giao:                       # lỗi: không xem đơn đã huỷ chưa
        yield "giao hàng", (tra, True, huy)
    if not huy and not giao:
        yield "huỷ và hoàn tiền", (tra, giao, True)


def luat(tt):                                  # đã giao ⇒ (đã trả ∧ ¬đã huỷ)
    tra, giao, huy = tt
    return not (giao and (huy or not tra))


def kiem(dau, buoc_tiep, luat):
    hang = deque([(dau, [])])                  # hàng đợi: trạng thái chờ xem, kèm đường đi tới nó
    da_gap = {dau}                             # mọi trạng thái đã gặp
    while hang:
        tt, duong = hang.popleft()
        if not luat(tt):
            return duong, len(da_gap)          # tìm thấy lỗi: trả về đường đi tới lỗi
        for ten, moi in buoc_tiep(tt):
            if moi not in da_gap:
                da_gap.add(moi)
                hang.append((moi, duong + [ten]))
    return None, len(da_gap)                   # đi hết mà luật luôn giữ


duong, so = kiem(DAU, buoc_tiep, luat)
print("Bản đầu:", " -> ".join(duong), f"(đã gặp {so} trạng thái)")


def buoc_tiep_sua(tt):
    tra, giao, huy = tt
    if not tra and not huy:
        yield "trả tiền", (True, giao, huy)
    if tra and not giao and not huy:           # sửa: chỉ giao khi chưa huỷ
        yield "giao hàng", (tra, True, huy)
    if not huy and not giao:
        yield "huỷ và hoàn tiền", (tra, giao, True)


duong, so = kiem(DAU, buoc_tiep_sua, luat)
print("Bản đã sửa:", "luật luôn giữ" if duong is None else duong, f"(đã duyệt {so} trạng thái)")
```

Kết quả:

```text
Bản đầu: trả tiền -> huỷ và hoàn tiền -> giao hàng (đã gặp 6 trạng thái)
Bản đã sửa: luật luôn giữ (đã duyệt 5 trạng thái)
```

Con số 6 ở dòng đầu là số trạng thái đã ghi sổ lúc dừng, kể cả trạng thái lỗi.

## Cách này không bảo đảm điều gì

- **"Luật luôn giữ" là nói về model, không phải về code thật.** Như bài 5 đã nhắc, nếu code của shop làm khác với ba dòng `if` trong `buoc_tiep`, model checker không biết.
- **Chỉ đúng trong giới hạn đã đặt.** Model của ta có hữu hạn trạng thái nên đi hết được. Khi thêm số tiền, số đơn, số lần thử lại, ta phải giới hạn chúng, và kết quả chỉ nói về phần nằm trong giới hạn đó.
- **Model checker chỉ kiểm luật bạn viết.** Nếu luật thiếu ý, như câu 2 phần tự kiểm tra của bài 5, máy sẽ báo "luật luôn giữ" một cách vui vẻ. Spec thiếu ý vẫn là rủi ro lớn nhất, như bài 2 đã nói.

## Nối với coding agent

Một model nhỏ như thế này là thứ coding agent (AI viết code giúp bạn, như Claude Code) dựng được nhanh, còn phần bạn cần đọc là bảng bước chuyển, câu luật và error trace. Nhận định của mình là nên tách ba việc, và đòi agent cố tình phá model để chứng tỏ model checker thật sự bắt được lỗi:

```prompt
Đây là model Python của luồng (trạng thái đầu, buoc_tiep, luat) mà tôi đã duyệt.
1. Thêm hàm kiem(dau, buoc_tiep, luat) đi hết mọi trạng thái tới được theo từng lớp,
   dùng deque và set, trả về đường đi tới trạng thái đầu tiên làm vỡ luật.
2. Chạy và in error trace thành lời, mỗi bước một dòng, hoặc in "luật luôn giữ"
   kèm số trạng thái đã duyệt.
3. Cố tình bỏ một điều kiện trong buoc_tiep và chạy lại, để chứng tỏ kiem bắt được lỗi.
   Rồi trả lại điều kiện đó.
Không sửa luat. Nếu thấy luat thiếu ý, chỉ nêu ra để tôi quyết.
```

Bước 3 quan trọng: một công cụ kiểm chưa từng báo lỗi lần nào thì bạn chưa biết nó có hoạt động không.

## Tóm lại

- **Model checker** là chương trình đi hết mọi trạng thái tới được của một model và kiểm luật ở từng trạng thái. Bản tự viết chỉ cần danh sách chờ, sổ đánh dấu và đường đi kèm theo.
- Chỉ **trạng thái tới được** mới đáng lo: trạng thái xấu mà không đường nào dẫn tới thì vô hại.
- Khi luật vỡ, **error trace** là đường đi cụ thể dẫn tới lỗi, để người đọc làm lại được. Đi theo từng lớp thì đường đó thuộc loại ngắn nhất. Cái giá là số trạng thái tăng rất nhanh khi model lớn lên.

## Tự kiểm tra

Thử trả lời trước khi xem đáp án ở dưới.

1. Nếu bỏ sổ đánh dấu `da_gap` (xếp mọi trạng thái kế tiếp vào hàng, kể cả đã gặp), chuyện gì có thể xảy ra?
2. Bản đã sửa duyệt 5 trạng thái và báo "luật luôn giữ". Có nghĩa là shop thật không bao giờ giao hàng cho đơn đã huỷ không?
3. Vì sao error trace in ra có 3 bước mà không phải dài hơn?

**Đáp án**

1. Trạng thái bị xem lại nhiều lần, tốn công gấp bội; nếu model có đường đi vòng (quay lại trạng thái cũ), chương trình chạy mãi không dừng. Model đơn hàng này không có vòng, nhưng nhiều model khác có.
2. Không. Nó chỉ nói *model* không có đường nào như vậy. Code thật có làm đúng như `buoc_tiep_sua` không là chuyện khác.
3. Vì chương trình xem hết các trạng thái cách đầu 0, 1, 2 bước trước khi xem trạng thái cách 3 bước. Nếu có lỗi ở gần hơn, nó đã gặp trước.

Bài 7 sẽ dùng chính hàm `kiem` này cho một loại lỗi khó thấy hơn nhiều: hai việc chạy cùng lúc.

## Checklist thực hành

- [ ] Chạy file đầy đủ ở trên và đối chiếu hai dòng kết quả với bài.
- [ ] Thêm một dòng `print` trong vòng `while` để in từng trạng thái được lấy ra, rồi so với Bảng 1.
- [ ] Đổi `hang.popleft()` thành `hang.pop()` (lấy ở cuối thay vì ở đầu) và xem error trace có đổi không.
- [ ] Thêm dữ kiện thứ tư "khách đã nhận hàng" và một bước chuyển cho nó, rồi xem số trạng thái tới được tăng thế nào.
- [ ] Lấy model bạn viết cho luồng của mình ở checklist bài 5, chạy `kiem` trên đó, và cố tình phá một điều kiện để chắc là nó bắt được lỗi.
