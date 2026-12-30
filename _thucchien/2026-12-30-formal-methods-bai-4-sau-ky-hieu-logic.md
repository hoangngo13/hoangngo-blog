---
title: "Formal methods từ đầu, bài 4: Sáu ký hiệu logic đủ để đọc một spec"
date: 2026-12-30 06:00:00 +0700
series: "Formal methods từ đầu"
series_order: 4
topic: "Formal methods"
summary: "Spec trong sách và công cụ thường viết bằng ký hiệu như ∀, ∃, ⇒. Bài 4 dạy đọc sáu ký hiệu đó thành lời, viết mỗi cái thành một dòng Python, rồi viết lại spec sắp xếp của bài 2 từ lời sang Python sang ký hiệu. Khó nhất là ⇒: vế trước sai thì cả câu coi như đúng."
sources:
  - title: "Writing an Invariant"
    author: "Hillel Wayne"
    site: "Learn TLA+"
    url: "https://learntla.com/core/invariants.html"
  - title: "Getting Started with Dafny: A Guide"
    author: "Nhóm phát triển Dafny"
    site: "dafny.org (hướng dẫn chính thức)"
    url: "https://dafny.org/dafny/OnlineTutorial/guide"
  - title: "From Tests to Properties"
    author: "Tim Nelson"
    site: "Logic for Systems, sách của môn học ở Brown University, bản 2026"
    url: "https://forge-fm.github.io/book/2026/chapters/properties/pbt.html"
---

Bạn mở một cuốn sách về formal methods, hay tài liệu của một công cụ kiểm chứng, và gặp một dòng như thế này:

> ∀ i, j : i < j ⇒ kq[i] ≤ kq[j]

Trông như toán cấp ba mà mình đã quên. Tin tốt: dòng này chính là ý "kết quả tăng dần" mà bạn đã viết bằng Python ở [bài 2]({{ '/ai-coding/formal-methods-bai-2-viet-spec/' | relative_url }}). Chỉ là viết gọn hơn.

Spec (bản mô tả thế nào là kết quả đúng) càng dài thì viết bằng lời càng dễ mơ hồ, còn viết bằng Python thì càng rối. Vì vậy người làm formal methods dùng một bộ ký hiệu nhỏ. Bài này dạy đúng sáu ký hiệu, đủ để đọc phần lớn các spec bạn sẽ gặp trong loạt bài. Với mỗi ký hiệu, bạn sẽ có ba thứ: cách đọc thành lời, một dòng Python làm đúng việc đó, và một ví dụ đã chạy thật.

Từ bài này, mỗi khi có ký hiệu, câu đọc thành lời sẽ đứng ngay bên cạnh.

## Sáu ký hiệu trong một bảng

| Ký hiệu | Đọc là | Trong Python | Đúng khi |
| --- | --- | --- | --- |
| a ∧ b | a **và** b | `a and b` | cả hai cùng đúng |
| a ∨ b | a **hoặc** b | `a or b` | ít nhất một cái đúng |
| ¬a | **không phải** a | `not a` | a sai |
| a ⇒ b | **nếu** a **thì** b | `(not a) or b` | không có chuyện a đúng mà b sai |
| ∀ x ∈ S : P(x) | **với mọi** x trong S, P(x) đúng | `all(P(x) for x in S)` | P đúng với từng phần tử của S |
| ∃ x ∈ S : P(x) | **có ít nhất một** x trong S làm P(x) đúng | `any(P(x) for x in S)` | P đúng với ít nhất một phần tử |

Bảng 1. Sáu ký hiệu, cách đọc và dòng Python tương ứng. Tự lập; cách đọc ∀, ∃ và ⇒ theo Learn TLA+ và hướng dẫn của Dafny.
{: .caption}

Vài chữ trong bảng cần nói thêm:

- **S** là một *tập* (một nhóm giá trị), ví dụ các vị trí 0, 1, 2 của một danh sách. Ký hiệu **∈** đọc là "thuộc" hoặc "nằm trong".
- **P(x)** là một câu nói về x, có thể đúng hoặc sai tuỳ x. Ví dụ "x lớn hơn 0".
- Chữ **∀** có tên là *lượng từ với mọi* (universal quantifier), còn **∃** là *lượng từ tồn tại* (existential quantifier). "Lượng từ" chỉ là cách gọi những chữ nói về *bao nhiêu* phần tử thoả điều kiện: tất cả, hay ít nhất một.

Ba dòng đầu thì bạn đã dùng mỗi ngày khi viết `if`. Phần còn lại của bài dành cho ba dòng cuối, vì đó là chỗ người mới hay vấp.

## ⇒ "nếu... thì...": ký hiệu khó nhất

Câu "nếu trời mưa thì đường ướt" chỉ bị coi là **sai** trong đúng một trường hợp: trời mưa mà đường khô. Còn nếu trời không mưa thì đường khô hay ướt, câu nói đó cũng không sai. Nó chỉ hứa về lúc trời mưa.

Logic dùng đúng cách hiểu đó. Learn TLA+, một trang dạy formal methods của Hillel Wayne (TLA+ là một ngôn ngữ viết spec, sẽ học ở bài 8), giải thích `A => B` là: nếu A đúng thì B đúng, còn không thì ta không quan tâm. Hướng dẫn chính thức của Dafny (ngôn ngữ lập trình có sẵn chỗ viết spec, sẽ học ở bài 12) nói cùng ý theo cách khác: phép "kéo theo" vẫn đúng khi vế trái sai.

Viết thành Python: "không có chuyện a đúng mà b sai" chính là `(not a) or b`. Chạy cả bốn trường hợp:

```python
def keo_theo(a, b):          # a ⇒ b
    return (not a) or b

for a in (True, False):
    for b in (True, False):
        print(f"{a!s:5} {b!s:5} {keo_theo(a, b)}")
```

```text
a     b     a ⇒ b
True  True  True
True  False False
False True  True
False False True
```

Bảng liệt kê hết các trường hợp đúng, sai như thế này gọi là *bảng chân trị*. Chỉ dòng thứ hai là `False`. Hai dòng cuối, khi vế trước sai, đều là `True`. Đây là chỗ người mới thấy lạ nhất, nên đáng nhớ thành một câu: **vế trước sai thì cả câu coi như đúng**.

### Vì sao cách hiểu lạ đó lại có ích

Vì ⇒ cho phép nói "chỉ kiểm điều này *khi* điều kia xảy ra". Learn TLA+ gọi ⇒ là một công cụ cực kỳ mạnh khi viết luật, đúng vì lý do này.

Tim Nelson có một ví dụ hay trong sách *Logic for Systems*, khi ông kiểm hàm tìm trung vị (số đứng giữa) mà [bài 3]({{ '/ai-coding/formal-methods-bai-3-property-based-testing/' | relative_url }}) đã kể. Một trong các tính chất ông viết là: *nếu danh sách có độ dài lẻ thì trung vị phải là một phần tử của danh sách*. Bằng ký hiệu:

> độ dài lẻ ⇒ trung vị ∈ danh sách

Với danh sách độ dài chẵn, ví dụ `[1, 2]`, trung vị là 1,5, không nằm trong danh sách. Nhưng vế trước "độ dài lẻ" sai, nên câu vẫn đúng, và danh sách chẵn không làm test hỏng. Đó chính là điều Nelson muốn: tính chất này chỉ nói về danh sách lẻ. Ông ghi rõ đây là một tính chất *có điều kiện*. Theo mình hiểu, điều đó có nghĩa là nó không nói gì về danh sách chẵn; muốn kiểm danh sách chẵn thì cần một tính chất khác.

## ∀ và ∃: nói về cả một nhóm

`all(...)` và `any(...)` trong Python làm đúng việc của ∀ và ∃. Learn TLA+ diễn đạt: ∀ kiểm một câu có đúng với *mọi* phần tử của tập không, còn ∃ kiểm nó có đúng với *ít nhất một* phần tử không. Ví dụ của trang đó:

- ∀ x ∈ {1, 2, 3} : x < 2. Đọc: "mọi phần tử trong {1, 2, 3} đều nhỏ hơn 2". **Sai**, vì 2 và 3 không nhỏ hơn 2.
- ∃ x ∈ {1, 2, 3} : x < 3. Đọc: "có ít nhất một phần tử trong {1, 2, 3} nhỏ hơn 3". **Đúng**, vì có 1 và 2.

Còn tập rỗng thì sao? Learn TLA+ nói: ∀ trên tập rỗng luôn đúng, ∃ trên tập rỗng luôn sai. Không có phần tử nào để làm câu sai, nên "mọi phần tử" đều thoả; cũng không có phần tử nào để làm câu đúng, nên "có ít nhất một" không thoả. Python đồng ý:

```text
all([]) = True | any([]) = False
```

Bạn đã gặp chuyện này ở bài 2 mà không gọi tên: hàm trả về `[]` qua được spec "tăng dần" chính vì ∀ trên danh sách rỗng luôn đúng.

## Viết lại spec sắp xếp: từ lời, sang Python, sang ký hiệu

Giờ làm việc chính của bài: lấy spec lần 3 của bài 2 và viết nó bằng sáu ký hiệu. Spec đó có hai ý: kết quả tăng dần, và kết quả gồm đúng các số của đầu vào.

1. **Lời** Viết ý ra bằng tiếng Việt, càng cụ thể càng tốt.
2. **Python** Viết thành một hàm trả về đúng hoặc sai, rồi chạy thử.
3. **Ký hiệu** Thay `and`, `all`, ... bằng ∧, ∀, ...
4. **Đọc ngược** Đọc dòng ký hiệu thành lời, so với câu ở bước 1.
{: .flow}

Hình 1. Bốn bước viết một ý của spec thành ký hiệu. Tự vẽ, nhận định của người viết.
{: .caption}

### Ý thứ nhất: tăng dần

**Lời.** Ở bài 2 ta viết "mỗi số không lớn hơn số đứng ngay sau nó". Hướng dẫn của Dafny viết cùng ý theo cách khác, gọn hơn khi chuyển sang ký hiệu: *nếu x đứng trước y trong danh sách thì x ≤ y*. Nói rõ hơn: với mọi vị trí i và j, nếu i đứng trước j thì số ở vị trí i không lớn hơn số ở vị trí j.

**Python.** "Với mọi vị trí i và j" là hai vòng `for` bên trong `all`. "Nếu... thì" là `keo_theo`:

```python
def tang_dan_moi_cap(kq):
    n = len(kq)
    return all(keo_theo(i < j, kq[i] <= kq[j]) for i in range(n) for j in range(n))
```

Bản này có giống bản của bài 2 không? Đừng đoán, cho máy so trên cả 121 danh sách nhỏ của bài 2 (dài tới 4 phần tử, mỗi phần tử là 0, 1 hoặc 2):

```text
Số danh sách hai bản 'tăng dần' trả lời khác nhau: 0 trên 121
```

**Ký hiệu.** Gọi n là độ dài kết quả, và 0..n−1 là tập các vị trí:

> ∀ i, j ∈ 0..n−1 : i < j ⇒ kq[i] ≤ kq[j]

**Đọc ngược.** "Với mọi vị trí i và j của kết quả, nếu i đứng trước j thì kq[i] không lớn hơn kq[j]." Khớp với câu ở bước 1. Đây cũng gần như chính là dòng spec `sorted` trong hướng dẫn của Dafny; khác chủ yếu ở chỗ Dafny viết bằng chữ thường trên bàn phím (`forall`, `==>`) thay vì ∀ và ⇒.

Để ý vai trò của ⇒ ở đây. Khi i không đứng trước j, ví dụ i = j hoặc i > j, vế trước sai nên câu tự đúng, và ta không bắt cặp đó phải thoả gì. ⇒ đang làm đúng việc "chỉ kiểm khi i đứng trước j".

### Ý thứ hai: gồm đúng các số của đầu vào

**Lời.** Mỗi số xuất hiện trong kết quả đúng bấy nhiêu lần như trong đầu vào.

**Python, lần thử đầu.** "Mỗi số" là số nào? Lần đầu mình viết là "mỗi số trong đầu vào":

```python
def giu_so_chi_dau_vao(dv, kq):          # ∀ x ∈ dv
    return all(kq.count(x) == dv.count(x) for x in dv)
```

So với bản dùng `Counter` của bài 2 trên mọi cặp (đầu vào, kết quả) gồm hai danh sách nhỏ:

```text
Số cặp bản 'giữ số' chỉ ∀ x ∈ dv khác Counter: 702 | ví dụ: ([], [0])
```

Đầu vào rỗng, kết quả là `[0]`: bản này nói "đúng", vì đầu vào không có số nào để kiểm, và ∀ trên tập rỗng luôn đúng. Lỗi nằm ở chữ "mỗi số": chỉ xét số của đầu vào thì kết quả có thể chứa thêm số lạ mà không ai để ý. Phải xét số của *cả hai*.

**Python, lần hai.** `set(dv) | set(kq)` là tập các số có mặt ở đầu vào hoặc ở kết quả:

```python
def giu_so_ca_hai(dv, kq):               # ∀ x ∈ dv ∪ kq
    return all(kq.count(x) == dv.count(x) for x in set(dv) | set(kq))
```

```text
Số cặp bản 'giữ số' ∀ x ∈ dv ∪ kq khác Counter: 0 trên 14641
```

**Ký hiệu.** Gọi đếm(l, x) là số lần x xuất hiện trong l, và **∪** đọc là "hợp", tức là gộp hai nhóm lại:

> ∀ x ∈ dv ∪ kq : đếm(kq, x) = đếm(dv, x)

**Đọc ngược.** "Với mọi số x có mặt ở đầu vào hoặc ở kết quả, x xuất hiện trong kết quả đúng bấy nhiêu lần như trong đầu vào."

Bài học từ lần thử đầu: với ∀ và ∃, phần **∈ S** quan trọng không kém phần sau dấu hai chấm. Chọn S quá hẹp là một kiểu spec thiếu ý, giống hệt những gì bài 2 đã cảnh báo, chỉ là khó thấy hơn vì nó nằm trong ký hiệu.

### Ghép lại

Spec lần 3 của bài 2 là hai ý nối bằng "và":

> (∀ i, j ∈ 0..n−1 : i < j ⇒ kq[i] ≤ kq[j]) ∧ (∀ x ∈ dv ∪ kq : đếm(kq, x) = đếm(dv, x))

Đọc: "kết quả tăng dần, **và** mỗi số có mặt ở hai bên xuất hiện trong kết quả đúng bấy nhiêu lần như trong đầu vào". Một dòng thay cho cả đoạn văn, và không còn chỗ cho hai cách hiểu.

## ∃ và phản ví dụ

∃ cũng giúp nói gọn điều bài 3 đã tìm ra. Hàm `sorted(set(ds))` sai vì `set` bỏ số trùng. "Danh sách có số trùng" viết bằng ký hiệu là:

> ∃ i, j : i < j ∧ ds[i] = ds[j]

Đọc: "có ít nhất một cặp vị trí i đứng trước j mà hai số ở đó bằng nhau". Trong Python:

```python
def co_so_trung(ds):
    n = len(ds)
    return any(i < j and ds[i] == ds[j] for i in range(n) for j in range(n))
```

Máy kiểm trên 121 danh sách nhỏ: `sorted(set(ds))` thoả spec đúng ở những danh sách *không* có số trùng, tức là khi ¬(∃ ...) đúng.

```text
sorted(set(ds)) đúng spec đúng khi không có số trùng: True
```

Còn một mối nối nữa với bài 3. Một property (tính chất) là một câu ∀: "với mọi đầu vào, spec đúng". Câu đó sai khi và chỉ khi **có ít nhất một** đầu vào làm spec sai. Bằng ký hiệu: ¬(∀ x : P(x)) cũng là ∃ x : ¬P(x). **Counterexample** (phản ví dụ) mà Hypothesis, thư viện tự sinh đầu vào để test, tìm ra ở bài 3, `[0, 0]`, chính là cái x trong câu ∃ đó. Đi tìm phản ví dụ nghĩa là đi tìm chứng cứ cho một câu ∃.

## Cả một hàm đúng, viết trong một dòng

Ở bài 2, precondition (điều phải đúng trước khi gọi) là phần người gọi lo, postcondition (điều phải đúng sau khi chạy) là phần hàm hứa. Có ⇒ rồi thì nói được trọn thoả thuận đó trong một dòng:

> ∀ đầu vào : precondition ⇒ postcondition

Đọc: "với mọi đầu vào, nếu người gọi giữ precondition thì hàm giữ postcondition". Khi người gọi không giữ precondition, vế trước sai, và câu tự đúng: hàm không hứa gì. Đây đúng là điều bài 2 đã nói bằng lời.

Thử với hàm giờ ca làm của bài 1 và bài 2. Precondition: hai giờ đều từ 0 tới 23. Postcondition: kết quả từ 0 tới 23, và cộng vào giờ bắt đầu (quay vòng qua 24) thì ra giờ kết thúc. Cho máy thử mọi giờ từ 0 tới 30, cố ý gồm cả giờ vô lý:

```python
def so_gio_ca(bat_dau, ket_thuc):
    return (ket_thuc - bat_dau) % 24

def pre(b, k):
    return 0 <= b <= 23 and 0 <= k <= 23

def post(b, k, kq):
    return 0 <= kq <= 23 and (b + kq) % 24 == k
```

```text
∀ b, k từ 0 tới 30: pre ⇒ post ? True
∀ b, k từ 0 tới 30: post (bỏ pre) ? False
Ví dụ làm post sai khi bỏ pre: (0, 24)
```

Có ⇒ thì câu đúng. Bỏ ⇒ đi, đòi hàm giữ postcondition với cả giờ 24, thì sai ngay ở ca "0 giờ tới 24 giờ", vì không có giờ 24 trên đồng hồ. ⇒ chính là chỗ precondition "được phép coi là đúng".

## Một cái bẫy: ⇒ bên trong ∃

Learn TLA+ cảnh báo thẳng: đừng dùng ⇒ với ∃. Thử xem vì sao. Giả sử bạn viết "có số trùng" thành:

> ∃ i, j : i ≠ j ⇒ ds[i] = ds[j]

(≠ đọc là "khác".) Nghe có vẻ hợp lý: "có i, j mà nếu chúng khác nhau thì hai số bằng nhau". Nhưng chỉ cần chọn i = j, vế trước sai, cả câu đúng. Vậy câu này đúng với mọi danh sách không rỗng, kể cả danh sách không có số nào trùng:

```text
co_so_trung([1, 2, 3]) = False | bản viết sai = True
```

Quy tắc dễ nhớ: **∀ thường đi với ⇒** ("với mọi x, nếu x thuộc loại này thì..."), còn **∃ thường đi với ∧** ("có một x thuộc loại này và..."). Gặp ∃ đi với ⇒ thì dừng lại đọc kỹ.

## File đầy đủ để chạy

File dưới đây in ra mọi kết quả trong bài. Chỉ cần Python, không cài thêm gì: `python3 bai4.py`.

```python
from collections import Counter
from itertools import product

def keo_theo(a, b):          # a ⇒ b
    return (not a) or b

# 1. Bảng chân trị của ⇒
print("a     b     a ⇒ b")
for a in (True, False):
    for b in (True, False):
        print(f"{a!s:5} {b!s:5} {keo_theo(a, b)}")

# 2. ∀ và ∃ trên tập rỗng
print("all([]) =", all([]), "| any([]) =", any([]))

# 3. Tăng dần: bản bài 2 (từng cặp kề nhau) và bản ∀ i, j
def tang_dan_ke(kq):
    return all(kq[i] <= kq[i + 1] for i in range(len(kq) - 1))

def tang_dan_moi_cap(kq):
    n = len(kq)
    return all(keo_theo(i < j, kq[i] <= kq[j]) for i in range(n) for j in range(n))

# 4. Giữ đúng các số: bản Counter của bài 2 và bản ∀ x
def giu_so_counter(dv, kq):
    return Counter(kq) == Counter(dv)

def giu_so_chi_dau_vao(dv, kq):          # ∀ x ∈ dv (thiếu ý)
    return all(kq.count(x) == dv.count(x) for x in dv)

def giu_so_ca_hai(dv, kq):               # ∀ x ∈ dv ∪ kq
    return all(kq.count(x) == dv.count(x) for x in set(dv) | set(kq))

def moi_danh_sach_nho():
    for do_dai in range(5):
        for l in product(range(3), repeat=do_dai):
            yield list(l)

ds_nho = list(moi_danh_sach_nho())
lech = [l for l in ds_nho if tang_dan_ke(l) != tang_dan_moi_cap(l)]
print("Số danh sách hai bản 'tăng dần' trả lời khác nhau:", len(lech), "trên", len(ds_nho))

lech2 = [(dv, kq) for dv in ds_nho for kq in ds_nho
         if giu_so_counter(dv, kq) != giu_so_ca_hai(dv, kq)]
print("Số cặp bản 'giữ số' ∀ x ∈ dv ∪ kq khác Counter:", len(lech2), "trên", len(ds_nho) ** 2)
lech3 = [(dv, kq) for dv in ds_nho for kq in ds_nho
         if giu_so_counter(dv, kq) != giu_so_chi_dau_vao(dv, kq)]
print("Số cặp bản 'giữ số' chỉ ∀ x ∈ dv khác Counter:", len(lech3), "| ví dụ:", lech3[0])

# 5. ∃: có số trùng, và lỗi của bài 3
def co_so_trung(ds):
    n = len(ds)
    return any(i < j and ds[i] == ds[j] for i in range(n) for j in range(n))

def sap_xep_loi(ds):
    return sorted(set(ds))

def spec_3(dv, kq):
    return tang_dan_ke(kq) and giu_so_counter(dv, kq)

khop = all(spec_3(l, sap_xep_loi(l)) == (not co_so_trung(l)) for l in ds_nho)
print("sorted(set(ds)) đúng spec đúng khi không có số trùng:", khop)

# 6. Bẫy: ⇒ bên trong ∃
def co_so_trung_viet_sai(ds):
    n = len(ds)
    return any(keo_theo(i != j, ds[i] == ds[j]) for i in range(n) for j in range(n))

print("co_so_trung([1, 2, 3]) =", co_so_trung([1, 2, 3]),
      "| bản viết sai =", co_so_trung_viet_sai([1, 2, 3]))

# 7. Hàm đúng nghĩa là: ∀ đầu vào, precondition ⇒ postcondition
def so_gio_ca(bat_dau, ket_thuc):
    return (ket_thuc - bat_dau) % 24

def pre(b, k):
    return 0 <= b <= 23 and 0 <= k <= 23

def post(b, k, kq):
    return 0 <= kq <= 23 and (b + kq) % 24 == k

ca = [(b, k) for b in range(31) for k in range(31)]
print("∀ b, k từ 0 tới 30: pre ⇒ post ?",
      all(keo_theo(pre(b, k), post(b, k, so_gio_ca(b, k))) for b, k in ca))
print("∀ b, k từ 0 tới 30: post (bỏ pre) ?",
      all(post(b, k, so_gio_ca(b, k)) for b, k in ca))
print("Ví dụ làm post sai khi bỏ pre:",
      next((b, k) for b, k in ca if not post(b, k, so_gio_ca(b, k))))
```

## Cách này không bảo đảm điều gì

- **Ký hiệu không làm spec đúng hơn, chỉ làm nó rõ hơn.** Lần thử đầu của ý thứ hai viết bằng ký hiệu rất gọn, ∀ x ∈ dv, mà vẫn thiếu ý. Ký hiệu giúp bạn *thấy* chỗ thiếu dễ hơn, nhưng không tự tìm nó cho bạn.
- **Python chỉ kiểm được trên một tập hữu hạn.** Mỗi lần ta "cho máy so", ta chỉ so trên các danh sách nhỏ hoặc giờ từ 0 tới 30. Câu ∀ trong ký hiệu thì nói về *mọi* danh sách. Biết chắc một câu ∀ đúng với vô số trường hợp là việc của chứng minh, ở chặng C của loạt bài, từ bài 10.
- **Mỗi công cụ viết hơi khác.** Sách và giấy dùng ∀, ⇒. Công cụ thì dùng chữ trên bàn phím: Dafny viết `forall` và `==>`, Learn TLA+ viết `\A` và `=>`. Learn TLA+ còn lưu ý thứ tự đọc: một dòng có cả "và" lẫn ⇒ có thể không được đọc như bạn nghĩ. Khi không chắc, thêm ngoặc. Ý nghĩa của sáu ký hiệu thì không đổi.

## Nối với coding agent

Một coding agent (AI viết code giúp bạn, như Claude Code) có thể viết spec bằng ký hiệu rất trôi chảy, và chính vì trôi chảy mà dễ tin. Nhận định của mình: cách kiểm rẻ nhất là bắt nó đi đủ bốn bước của Hình 1, và tự kiểm hai chỗ hay sai nhất của bài này: tập S của ∀, ∃, và ⇒ đi cùng ∃.

```prompt
Với spec bạn vừa đề xuất cho hàm này:
1. Viết mỗi ý thành một dòng ký hiệu chỉ dùng ∧ ∨ ¬ ⇒ ∀ ∃.
2. Ngay dưới mỗi dòng, đọc nó lại thành một câu tiếng Việt.
3. Với mỗi ∀ hoặc ∃, cho biết nó chạy trên tập nào, và vì sao tập đó không quá hẹp.
4. Nếu có ∃ đi cùng ⇒, chỉ ra và viết lại.
5. Viết mỗi dòng thành một hàm Python trả về True/False, và chạy thử trên vài
   đầu vào nhỏ, kể cả đầu vào rỗng. Cho tôi xem kết quả, rồi dừng lại chờ tôi duyệt.
```

Bước 2 là bước bạn đọc kỹ nhất. Nếu câu tiếng Việt không đúng điều bạn muốn, thì ký hiệu phía trên cũng không đúng, dù nó trông đẹp tới đâu.

## Tóm lại

- Sáu ký hiệu ∧ ∨ ¬ ⇒ ∀ ∃ đọc là "và, hoặc, không phải, nếu... thì, với mọi, có ít nhất một", và mỗi cái là một dòng Python: `and`, `or`, `not`, `(not a) or b`, `all`, `any`.
- **⇒** chỉ sai khi vế trước đúng mà vế sau sai; vế trước sai thì cả câu coi như đúng. Nhờ vậy viết được "chỉ kiểm khi...", và viết được cả một hàm đúng: ∀ đầu vào : precondition ⇒ postcondition.
- Với **∀** và **∃**, tập đứng sau ∈ quan trọng như câu đứng sau dấu hai chấm. ∀ trên tập rỗng luôn đúng, ∃ trên tập rỗng luôn sai, và ∃ nên đi với ∧ chứ không phải ⇒.

## Tự kiểm tra

Thử trả lời trước khi xem đáp án ở dưới.

1. Câu "nếu 2 + 2 = 5 thì mặt trăng làm bằng phô mai" đúng hay sai theo logic? Vì sao?
2. Đọc thành lời: ∀ x ∈ ds : x > 0 ⇒ x ≤ 10. Danh sách `[-5, 3, 20]` có thoả không?
3. Bạn muốn nói "trong danh sách có ít nhất một số âm". Dòng nào đúng: (a) ∃ x ∈ ds : x < 0, (b) ∀ x ∈ ds : x < 0, (c) ∃ x : x ∈ ds ⇒ x < 0, trong đó x là một số nguyên bất kỳ?

**Đáp án**

1. Đúng. Vế trước "2 + 2 = 5" sai, nên cả câu ⇒ coi như đúng, dù vế sau ra sao.
2. "Với mọi số x trong danh sách, nếu x dương thì x không lớn hơn 10." Không thoả: số 20 dương mà lớn hơn 10. Số −5 thì không sao, vì vế trước "x > 0" sai nên nó tự thoả.
3. (a). (b) nói *mọi* số đều âm, quá mạnh. (c) là bẫy ∃ đi với ⇒: chỉ cần chọn một x không nằm trong danh sách, vế trước sai, cả câu đúng. Vậy (c) đúng với cả `[1, 2, 3]`, giống ví dụ `co_so_trung_viet_sai` trong bài. Nhớ quy tắc: ∃ đi với ∧, và viết là ∃ x ∈ ds : x < 0.

## Checklist thực hành

- [ ] Chạy file đầy đủ ở trên, đối chiếu từng dòng in ra với bài.
- [ ] Tự viết bảng chân trị của ∧ và ∨ bằng hai vòng `for` như bảng của ⇒.
- [ ] Viết spec chia hoá đơn của bài 2 thành ký hiệu theo bốn bước: lời, Python, ký hiệu, đọc ngược.
- [ ] Trong spec đó, kiểm từng ∀ và ∃: chạy trên tập nào, có quá hẹp không, có ∃ nào đi với ⇒ không.
- [ ] Lấy một câu `if` trong code của bạn có dạng "nếu A thì phải B", viết nó thành A ⇒ B và thành `(not A) or B`.
