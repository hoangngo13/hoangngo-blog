---
title: "Formal methods từ đầu, bài 5: Hệ thống là các trạng thái và bước chuyển"
date: 2026-12-31 06:00:00 +0700
series: "Formal methods từ đầu"
series_order: 5
topic: "Formal methods"
summary: "Một đơn hàng không phải một hàm chạy một lần mà là thứ thay đổi qua nhiều bước: trả tiền, giao hàng, huỷ. Bài 5 dạy cách mô tả nó bằng trạng thái và bước chuyển, gói lại thành một model nhỏ bằng Python, rồi viết luật phải đúng ở mọi trạng thái: invariant."
sources:
  - title: "Transitions, Traces, and Verification"
    author: "Tim Nelson"
    site: "Logic for Systems, sách của môn học ở Brown University, bản 2026"
    url: "https://forge-fm.github.io/book/2026/chapters/ttt/ttt_games.html"
  - title: "Writing an Invariant"
    author: "Hillel Wayne"
    site: "Learn TLA+"
    url: "https://learntla.com/core/invariants.html"
---

Một shop online nhận một đơn hàng. Khách trả tiền. Một lúc sau khách đổi ý, bấm huỷ, và shop hoàn tiền. Nhưng kho không biết chuyện huỷ, vẫn đóng gói và giao hàng đi. Kết quả: khách có cả hàng lẫn tiền.

Không có hàm nào trong chuyện này "tính sai" theo kiểu của [bài 1]({{ '/ai-coding/formal-methods-bai-1-test-xanh-ma-van-sai/' | relative_url }}). Hàm trả tiền đúng, hàm huỷ đúng, hàm giao hàng cũng làm đúng việc của nó. Cái sai nằm ở **thứ tự** các việc xảy ra. Bốn bài trước, ta viết spec (bản mô tả thế nào là kết quả đúng) cho những hàm chạy một lần: nhận đầu vào, trả kết quả, xong. Một đơn hàng thì khác: nó sống qua nhiều bước, và câu hỏi "có đúng không" phải được hỏi sau *mỗi* bước.

Bài này dạy cách mô tả những thứ như vậy. Có bốn khái niệm mới: trạng thái, bước chuyển, model và invariant. Không cài gì, chỉ cần Python, và dùng lại các ký hiệu của [bài 4]({{ '/ai-coding/formal-methods-bai-4-sau-ky-hieu-logic/' | relative_url }}).

## Trạng thái: một tấm ảnh chụp

Hãy tưởng tượng bạn chụp ảnh đơn hàng ở một thời điểm bất kỳ. Tấm ảnh cần ghi những gì để biết đơn đang ở đâu? Với câu chuyện trên, chỉ cần ba câu trả lời có hoặc chưa:

- Khách **đã trả tiền** chưa?
- Shop **đã giao hàng** chưa?
- Đơn **đã bị huỷ** (và hoàn tiền) chưa?

Một bộ ba câu trả lời như vậy gọi là một **state** (trạng thái). Trong sách *Logic for Systems*, Tim Nelson dùng ván cờ ca-rô 3x3 làm ví dụ, và mỗi trạng thái ở đó là một cách bày bàn cờ. Ở đây, mỗi trạng thái là một cách trả lời ba câu hỏi.

Trong Python, một trạng thái là một bộ ba giá trị `True`/`False`, theo thứ tự (đã trả, đã giao, đã huỷ):

```python
DAU = (False, False, False)    # đơn vừa tạo: chưa trả, chưa giao, chưa huỷ
```

Ba câu hỏi, mỗi câu hai cách trả lời, nên có 2 × 2 × 2 = 8 trạng thái có thể viết ra. Chưa chắc cả 8 đều xảy ra được; lát nữa ta sẽ thấy.

## Bước chuyển: điều kiện và thay đổi

Đơn hàng đi từ trạng thái này sang trạng thái khác nhờ các việc xảy ra: khách trả tiền, kho giao hàng, khách huỷ. Mỗi việc như vậy là một **transition** (bước chuyển). Nelson mô tả bước chuyển là một điều kiện nói khi nào một trạng thái được phép biến thành trạng thái kia.

Mỗi bước chuyển có hai phần:

- **Điều kiện được phép làm.** Ví dụ, chỉ trả tiền được khi đơn chưa trả và chưa bị huỷ. Đây chính là precondition (điều phải đúng trước khi gọi) của [bài 2]({{ '/ai-coding/formal-methods-bai-2-viet-spec/' | relative_url }}), chỉ là đặt cho một bước thay vì cho một hàm.
- **Thay đổi.** Bước đó đổi câu trả lời nào. Mọi câu trả lời khác giữ nguyên. Nelson nhấn mạnh phần "giữ nguyên" này: trong ván ca-rô, đánh một ô thì các ô khác không được tự đổi.

| Bước chuyển | Được phép khi | Thay đổi |
| --- | --- | --- |
| Trả tiền | chưa trả **và** chưa huỷ | đã trả: chưa → có |
| Giao hàng | đã trả **và** chưa giao | đã giao: chưa → có |
| Huỷ và hoàn tiền | chưa huỷ **và** chưa giao | đã huỷ: chưa → có |

Bảng 1. Ba bước chuyển của đơn hàng. Ví dụ tự đặt, theo cách chia điều kiện và thay đổi của Tim Nelson.
{: .caption}

Viết thành Python: một hàm nhận trạng thái hiện tại, và liệt kê mọi bước được phép làm cùng trạng thái sau bước đó.

```python
def buoc_tiep(tt):
    tra, giao, huy = tt
    if not tra and not huy:
        yield "trả tiền", (True, giao, huy)
    if tra and not giao:
        yield "giao hàng", (tra, True, huy)
    if not huy and not giao:
        yield "huỷ và hoàn tiền", (tra, giao, True)
```

Chữ `yield` cho hàm trả ra từng kết quả một, để ta lặp qua bằng `for`. Mỗi `if` là phần "được phép khi", bộ ba sau `yield` là phần "thay đổi". Để ý mỗi bộ ba chỉ đổi đúng một giá trị, hai giá trị kia chép lại nguyên.

Hãy nhớ điều kiện của "giao hàng": đã trả **và** chưa giao. Câu 3 của phần tự kiểm tra sẽ quay lại đúng dòng này.

Thử hỏi: từ đơn vừa tạo, làm được gì?

```python
for buoc, moi in buoc_tiep(DAU):
    print(buoc, "->", moi)
```

```text
Từ trạng thái đầu có thể:
  trả tiền           -> trả=có, giao=chưa, huỷ=chưa
  huỷ và hoàn tiền   -> trả=chưa, giao=chưa, huỷ=có
```

(Kết quả ở đây in bằng chữ cho dễ đọc; file đầy đủ ở cuối bài có hàm in đó.) Hai việc: trả tiền, hoặc huỷ luôn. Chưa trả thì chưa giao được, đúng như ta muốn.

## Model: bản mô tả cố ý đơn giản

Một shop thật có cả trăm thứ: địa chỉ, giá, mã giảm giá, kho nào, người giao nào. Bộ ba câu hỏi và ba bước chuyển ở trên bỏ qua hết. Một bản mô tả như vậy gọi là **model**: bản mô tả đơn giản của hệ thống, chỉ giữ những gì liên quan tới câu hỏi ta đang hỏi.

Câu hỏi ta đang hỏi là "có khi nào giao hàng cho một đơn mà tiền không còn ở shop không?". Để trả lời câu đó, giá tiền hay địa chỉ không quan trọng. Thứ tự của trả tiền, huỷ và giao thì quan trọng. Model giữ đúng phần đó.

Đây là một kỹ năng hơn là một quy tắc: chọn giữ gì, bỏ gì. Giữ quá ít thì bỏ sót lỗi, giữ quá nhiều thì model rối và chạy lâu. Bài 6 sẽ cho thấy vì sao "chạy lâu" là chuyện thật.

Hai thứ, `DAU` (trạng thái đầu) và `buoc_tiep` (các bước chuyển), đã là một model đầy đủ. Từ chúng ta biết được mọi lượt đi có thể của đơn hàng: bắt đầu ở `DAU`, mỗi lần chọn một bước được phép. Nelson mô tả một ván ca-rô đúng như vậy: một chuỗi bước đi trên tấm bản đồ các trạng thái, bắt đầu từ bàn cờ trống.

Đi tay một lượt, chọn đường bình thường nhất là trả tiền rồi giao hàng:

1. **Đơn vừa tạo** chưa trả, chưa giao, chưa huỷ.
2. **Trả tiền** đã trả, chưa giao, chưa huỷ.
3. **Giao hàng** đã trả, đã giao, chưa huỷ. Không còn bước nào được phép.
{: .flow}

Hình 1. Một lượt đi của đơn hàng: trả tiền rồi giao hàng. Tự vẽ.
{: .caption}

## Invariant: luật phải đúng ở mọi trạng thái

Giờ viết điều ta lo ngay từ đầu bài thành một luật: **không bao giờ có đơn đã giao mà tiền không còn ở shop**. Tiền không còn ở shop khi khách chưa trả, hoặc khi đơn đã huỷ và tiền đã hoàn.

Một luật phải đúng ở *mọi* trạng thái mà hệ thống đi tới được gọi là **invariant** (bất biến, tức là thứ không bao giờ thay đổi). Learn TLA+, trang dạy formal methods của Hillel Wayne, định nghĩa invariant là điều phải đúng ở từng bước một của chương trình. Nelson nói cùng ý: câu hỏi trung tâm là làm sao biết *mọi* trạng thái tới được đều thoả một tính chất.

Viết luật bằng ký hiệu của bài 4:

> đã giao ⇒ (đã trả ∧ ¬đã huỷ)

Đọc: "nếu đơn đã giao thì đơn đã được trả tiền **và** không bị huỷ". Nhớ cách đọc ⇒ của bài 4: khi đơn chưa giao, vế trước sai, câu tự đúng. Luật chỉ đòi hỏi điều gì đó ở những đơn đã giao, đúng như ta muốn.

Trong Python có thể viết theo hai cách. Cách thứ nhất nói thẳng điều cấm: không được có chuyện "đã giao, và (đã huỷ hoặc chưa trả)":

```python
def luat(tt):
    tra, giao, huy = tt
    return not (giao and (huy or not tra))
```

Cách thứ hai chép đúng dòng ký hiệu, dùng hàm `keo_theo` của bài 4:

```python
def keo_theo(a, b):          # a ⇒ b
    return (not a) or b

def luat_ky_hieu(tt):        # đã giao ⇒ (đã trả ∧ ¬đã huỷ)
    tra, giao, huy = tt
    return keo_theo(giao, tra and not huy)
```

Hai cách có giống nhau không? Đừng đoán. Chỉ có 8 trạng thái, cho máy so hết:

```text
Hai cách viết luật khớp ở cả 8 trạng thái: True
```

Và xem luật nói gì về từng trạng thái:

```text
Mọi trạng thái:
  trả=chưa, giao=chưa, huỷ=chưa    luật: giữ
  trả=chưa, giao=chưa, huỷ=có      luật: giữ
  trả=chưa, giao=có, huỷ=chưa      luật: VỠ
  trả=chưa, giao=có, huỷ=có        luật: VỠ
  trả=có, giao=chưa, huỷ=chưa      luật: giữ
  trả=có, giao=chưa, huỷ=có        luật: giữ
  trả=có, giao=có, huỷ=chưa        luật: giữ
  trả=có, giao=có, huỷ=có          luật: VỠ
```

Ba trạng thái làm vỡ luật. Nhưng để ý: bảng này mới chỉ trả lời "trạng thái nào là xấu". Nó chưa trả lời câu thật sự quan trọng: **hệ thống có đi tới được trạng thái xấu nào không?** Một trạng thái xấu mà không đường nào dẫn tới thì vô hại. Đó là lý do định nghĩa nói "mọi trạng thái *tới được*", không phải "mọi trạng thái viết ra được".

Kiểm luật trên lượt đi ở Hình 1:

```text
Đi một đường: trả=chưa, giao=chưa, huỷ=chưa | luật: True
  sau 'trả tiền': trả=có, giao=chưa, huỷ=chưa | luật: True
  sau 'giao hàng': trả=có, giao=có, huỷ=chưa | luật: True
  bước còn được phép: []
```

Luật giữ ở cả ba trạng thái của đường này. Nhưng đây mới là *một* đường. Từ trạng thái đầu đã có hai lựa chọn, và mỗi lựa chọn lại mở ra lựa chọn khác. Muốn biết chắc thì phải đi hết mọi đường.

| Câu hỏi | Bài 1 đến 4 | Bài 5 |
| --- | --- | --- |
| Kiểm cái gì? | Một hàm chạy một lần | Một hệ thống đổi qua nhiều bước |
| Spec viết ra sao? | Precondition và postcondition của hàm | Điều kiện của từng bước chuyển, và invariant |
| "Đúng" nghĩa là gì? | Mọi đầu vào cho kết quả đúng | Mọi trạng thái tới được đều giữ invariant |

Bảng 2. Chỗ khác nhau giữa bốn bài đầu và bài này. Nhận định của người viết.
{: .caption}

## File đầy đủ để chạy

File dưới đây in ra mọi kết quả trong bài. Chỉ cần Python, không cài thêm gì: `python3 bai5.py`.

```python
from itertools import product

# Trạng thái: (đã trả tiền?, đã giao?, đã huỷ?)
DAU = (False, False, False)


def buoc_tiep(tt):
    tra, giao, huy = tt
    if not tra and not huy:
        yield "trả tiền", (True, giao, huy)
    if tra and not giao:
        yield "giao hàng", (tra, True, huy)
    if not huy and not giao:
        yield "huỷ và hoàn tiền", (tra, giao, True)


def luat(tt):
    tra, giao, huy = tt
    return not (giao and (huy or not tra))


def keo_theo(a, b):          # a ⇒ b, như bài 4
    return (not a) or b


def luat_ky_hieu(tt):        # giao ⇒ (tra ∧ ¬huy)
    tra, giao, huy = tt
    return keo_theo(giao, tra and not huy)


def ten(tt):
    tra, giao, huy = tt
    return f"trả={'có' if tra else 'chưa'}, giao={'có' if giao else 'chưa'}, huỷ={'có' if huy else 'chưa'}"


# 1. Mọi trạng thái có thể viết ra, và luật ở từng trạng thái
print("Mọi trạng thái:")
for tt in product((False, True), repeat=3):
    print(f"  {ten(tt):32} luật: {'giữ' if luat(tt) else 'VỠ'}")

# 2. Hai cách viết luật có khớp nhau không
print("Hai cách viết luật khớp ở cả 8 trạng thái:",
      all(luat(tt) == luat_ky_hieu(tt) for tt in product((False, True), repeat=3)))

# 3. Từ trạng thái đầu, bước nào được phép
print("Từ trạng thái đầu có thể:")
for buoc, moi in buoc_tiep(DAU):
    print(f"  {buoc:18} -> {ten(moi)}")

# 4. Đi tay một đường: trả tiền rồi giao hàng, kiểm luật sau mỗi bước
tt = DAU
print("Đi một đường:", ten(tt), "| luật:", luat(tt))
for muon in ("trả tiền", "giao hàng"):
    tt = dict(buoc_tiep(tt))[muon]
    print(f"  sau '{muon}':", ten(tt), "| luật:", luat(tt))
print("  bước còn được phép:", [b for b, _ in buoc_tiep(tt)])

# 5. Câu tự kiểm tra 3: từ "đã trả, chưa giao, đã huỷ"
tt = (True, False, True)
for buoc, moi in buoc_tiep(tt):
    print(f"Từ ({ten(tt)}): {buoc} -> {ten(moi)} | luật: {luat(moi)}")
```

## Cách này không bảo đảm điều gì

- **Model không phải là code thật.** Ba dòng `if` trong `buoc_tiep` là điều *ta nghĩ* hệ thống làm. Nếu code thật của shop làm khác, ví dụ kho giao hàng mà không hề xem đơn đã trả chưa, thì model đúng cũng không cứu được code sai. Khoảng cách giữa model và code là chuyện bài 15 sẽ quay lại.
- **Model chỉ trả lời câu hỏi nó được dựng ra để trả lời.** Model này bỏ qua tiền hoàn có tới tay khách thật không, hàng có tới đúng địa chỉ không. Nó im lặng về những chuyện đó, và im lặng không có nghĩa là đúng.
- **Kiểm luật trên một đường không phải là kiểm trên mọi đường.** Đường trả tiền rồi giao hàng giữ luật, nhưng đó là đường mà ai cũng đã nghĩ tới, giống như ba test xanh của bài 1. Đi hết mọi đường bằng tay thì mệt và dễ sót, kể cả khi chỉ có 8 trạng thái. Đó là việc của bài 6.

## Nối với coding agent

Khi nhờ một coding agent (AI viết code giúp bạn, như Claude Code) sửa code có nhiều bước, như đơn hàng, đặt phòng, hay một luồng duyệt bài, nhận định của mình là nên bắt nó dựng model nhỏ trước rồi mới sửa code. Phần bạn cần đọc kỹ là bảng bước chuyển và câu invariant, vì đó là chỗ ý của bạn được ghi lại.

```prompt
Trước khi sửa code, hãy dựng một model nhỏ của luồng này:
1. Liệt kê các câu hỏi có/chưa đủ để biết luồng đang ở đâu (tối đa 4 câu).
2. Lập bảng các bước chuyển: tên bước, được phép khi nào, đổi câu trả lời nào.
   Mọi câu trả lời khác phải giữ nguyên.
3. Viết invariant bằng một câu tiếng Việt, rồi bằng ký hiệu ∧ ∨ ¬ ⇒,
   và đọc lại ký hiệu thành lời.
4. Viết model bằng Python với ba thứ: trạng thái đầu, hàm buoc_tiep, hàm luat.
5. In bảng mọi trạng thái kèm luật giữ hay vỡ. Dừng lại chờ tôi duyệt, chưa sửa code.
```

Bước 5 dừng lại có chủ ý: model là chỗ bạn và agent thống nhất "đúng nghĩa là gì". Khi bạn đã duyệt model, bài 6 sẽ cho máy đi hết mọi đường trong đó.

## Tóm lại

- Hệ thống có nhiều bước được mô tả bằng **trạng thái** (tấm ảnh chụp các dữ kiện cần biết) và **bước chuyển** (điều kiện được phép làm, cộng thay đổi; mọi thứ khác giữ nguyên).
- **Model** là bản mô tả cố ý đơn giản: trạng thái đầu và các bước chuyển, chỉ giữ những gì câu hỏi cần.
- **Invariant** là luật phải đúng ở mọi trạng thái *tới được*. Biết trạng thái nào xấu chưa đủ, phải biết có đường nào dẫn tới nó không.

## Tự kiểm tra

Thử trả lời trước khi xem đáp án ở dưới.

1. Thêm câu hỏi thứ tư "khách đã nhận hàng chưa?" thì có bao nhiêu trạng thái có thể viết ra?
2. Luật "đơn chưa trả thì không được giao" viết bằng ký hiệu thế nào? Nó có đủ để chặn câu chuyện ở đầu bài không?
3. Ở trạng thái "đã trả, chưa giao, đã huỷ", `buoc_tiep` cho phép những bước nào? Đi bước đó thì luật còn giữ không?

**Đáp án**

1. 16. Mỗi câu hỏi có/chưa nhân đôi số trạng thái: 2 × 2 × 2 × 2.
2. ¬đã trả ⇒ ¬đã giao, đọc là "nếu chưa trả thì chưa giao". Không đủ: trong câu chuyện đầu bài, khách *đã* trả rồi mới huỷ, nên vế trước sai và luật này tự đúng. Phải thêm ý "chưa huỷ", như luật trong bài.
3. Chỉ có "giao hàng", vì điều kiện của nó chỉ xem "đã trả **và** chưa giao", không xem đơn đã huỷ chưa. Đi bước đó tới "đã trả, đã giao, đã huỷ", và luật vỡ:

```text
Từ (trả=có, giao=chưa, huỷ=có): giao hàng -> trả=có, giao=có, huỷ=có | luật: False
```

Đó đúng là câu chuyện ở đầu bài. Còn một câu hỏi bỏ ngỏ: từ đơn vừa tạo, có đường nào đi tới trạng thái "đã trả, chưa giao, đã huỷ" không? Bài 6 sẽ để máy trả lời, bằng một model checker (chương trình tự đi hết mọi trạng thái của model) tự viết.

## Checklist thực hành

- [ ] Chạy file đầy đủ ở trên, đối chiếu từng dòng in ra với bài.
- [ ] Vẽ trên giấy 8 trạng thái thành 8 ô, nối các ô bằng mũi tên theo `buoc_tiep`, rồi tô màu những ô làm vỡ luật.
- [ ] Từ ô "đơn vừa tạo", lần theo mũi tên xem đi tới được những ô nào, và có ô tô màu nào trong đó không.
- [ ] Sửa điều kiện của "giao hàng" sao cho câu 3 của phần tự kiểm tra không còn làm vỡ luật, rồi chạy lại.
- [ ] Chọn một luồng nhiều bước trong việc của bạn (đặt phòng, duyệt bài, nghỉ phép) và viết bảng bước chuyển cùng một câu invariant cho nó.
