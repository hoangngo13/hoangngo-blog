---
title: "Formal methods từ đầu, bài 3: Để máy tự nghĩ ra test: property-based testing"
date: 2026-12-29 06:00:00 +0700
series: "Formal methods từ đầu"
series_order: 3
topic: "Formal methods"
summary: "Danh sách số thì nhiều vô hạn, nên không thể thử hết như bài 1 và bài 2. Bài 3 giao spec cho thư viện Hypothesis, để nó tự sinh cả trăm đầu vào ngẫu nhiên và tìm ra phản ví dụ [0, 0] cho một hàm sắp xếp qua test thường. Kèm một lời nhắc quan trọng: không tìm thấy lỗi chưa phải là chứng minh."
sources:
  - title: "From Tests to Properties"
    author: "Tim Nelson"
    site: "Logic for Systems, sách của môn học ở Brown University, bản 2026"
    url: "https://forge-fm.github.io/book/2026/chapters/properties/pbt.html"
  - title: "Introduction to Hypothesis"
    author: "Nhóm phát triển Hypothesis"
    site: "hypothesis.readthedocs.io (tài liệu chính thức)"
    url: "https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html"
  - title: "Glossary"
    author: "Nhóm phát triển Hypothesis"
    site: "hypothesis.readthedocs.io (tài liệu chính thức)"
    url: "https://hypothesis.readthedocs.io/en/latest/glossary.html"
---

Ở [bài 2]({{ '/ai-coding/formal-methods-bai-2-viet-spec/' | relative_url }}), ta đã kiểm hàm sắp xếp trên mọi danh sách nhỏ: dài tới 4 phần tử, mỗi phần tử là 0, 1 hoặc 2. Có 121 danh sách như vậy, máy chạy trong chớp mắt.

Nhưng danh sách thật thì dài hơn, và chứa số âm, số rất lớn, số lặp lại nhiều lần. Muốn thử hết thì không bao giờ xong, vì có vô hạn danh sách. Còn tự tay viết thêm test thì ta chỉ nghĩ ra được những ca ta đã nghĩ tới, mà lỗi lại thường nằm ở ca ta không nghĩ tới.

Bài này trả lời câu hỏi: đầu vào nhiều vô hạn thì làm gì, trước khi nghĩ tới chuyện chứng minh? Câu trả lời đầu tiên, và rẻ nhất: để máy tự nghĩ ra test.

## Một hàm sắp xếp qua được test thường

Đây là một hàm sắp xếp trông rất gọn:

```python
def sap_xep(ds):
    return sorted(set(ds))
```

`set(ds)` biến danh sách thành một *tập hợp*, tức là một nhóm các giá trị không có thứ tự và **không có số nào lặp lại**. `sorted(...)` xếp nó lại thành danh sách tăng dần. Người viết có lẽ định dùng `set` cho nhanh, mà quên mất việc nó bỏ số trùng.

Test thường, kiểu ai cũng viết:

```python
def test_vi_du():
    assert sap_xep([3, 1, 2]) == [1, 2, 3]
```

Test này xanh. `[3, 1, 2]` không có số nào trùng, nên `set` không bỏ mất gì. Ta có thể viết thêm mười test như vậy, và nếu cả mười đều không có số trùng thì cả mười vẫn xanh.

Còn spec thì sao? Spec lần 3 ở bài 2 nói: kết quả phải tăng dần, và gồm đúng các số của đầu vào, mỗi số xuất hiện đúng bấy nhiêu lần:

```python
from collections import Counter

def tang_dan(kq):
    return all(kq[i] <= kq[i + 1] for i in range(len(kq) - 1))

def spec_3(dau_vao, kq):
    return tang_dan(kq) and Counter(kq) == Counter(dau_vao)
```

Nếu ta có cách đưa thật nhiều danh sách khác nhau vào `spec_3`, kể cả những danh sách ta không bao giờ tự gõ ra, thì lỗi sẽ lộ. Đó chính là việc của phần còn lại của bài.

## Property: một câu đúng với mọi đầu vào

Một test thường nói: *với đầu vào này, kết quả phải là cái này*. Tim Nelson, trong sách *Logic for Systems* của môn học cùng tên ở Brown University, gọi test thường là một kiểu spec "theo từng điểm": mỗi test chỉ nói về đúng một đầu vào.

Một **property** (tính chất) nói một câu khác hẳn: *với mọi đầu vào, kết quả phải thoả điều này*. Nelson tóm sự khác nhau trong một câu, mình dịch: không phải "đây là đáp án", mà là "một đáp án đúng trông như thế này".

Bạn đã viết property rồi mà không gọi tên: `spec_3` chính là một property. Nó không biết trước đáp án của danh sách nào, nó chỉ biết nhìn một cặp (đầu vào, kết quả) và nói đúng hay sai. Spec ở bài 1 và bài 2 cũng vậy.

**Property-based testing** (viết tắt PBT, "test dựa trên tính chất") là cách test gồm hai phần:

- Bạn viết property.
- Một thư viện tự sinh rất nhiều đầu vào, chạy hàm với từng đầu vào, rồi hỏi property xem kết quả có đúng không.

## Hypothesis: thư viện làm việc đó cho Python

Với Python, thư viện PBT phổ biến là **Hypothesis**. Đây là lần đầu loạt bài cần cài thêm một thứ:

```bash
python3 -m pip install hypothesis
```

Viết test tính chất với Hypothesis:

```python
from hypothesis import given, strategies as st

@given(st.lists(st.integers()))
def test_tinh_chat(ds):
    assert spec_3(ds, sap_xep(list(ds)))
```

Đọc từng phần:

- `st.integers()` là một **strategy** (cách sinh đầu vào): nó sinh ra các số nguyên bất kỳ, âm, dương, rất lớn.
- `st.lists(st.integers())` là strategy sinh ra *danh sách* các số nguyên, dài ngắn tuỳ ý, kể cả danh sách rỗng.
- `@given(...)` gắn strategy đó vào hàm test. Tài liệu chính thức của Hypothesis viết rằng thêm `@given` là biến hàm đó thành một test Hypothesis. Mỗi lần chạy, Hypothesis gọi `test_tinh_chat` nhiều lần, mỗi lần với một danh sách `ds` khác nhau. Theo tài liệu đó, mặc định là 100 đầu vào.
- Bên trong chỉ có một dòng: hỏi `spec_3` xem kết quả của `sap_xep` có đúng không. `list(ds)` đưa cho hàm một bản sao, để lỡ hàm có sửa danh sách thì `ds` gốc vẫn còn nguyên cho spec so sánh.

1. **Sinh** Hypothesis tạo một danh sách mới theo strategy.
2. **Chạy** Gọi hàm sắp xếp với danh sách đó.
3. **Hỏi property** Kết quả có đúng theo `spec_3` không?
4. **Lặp lại** Đúng thì sinh danh sách tiếp theo; sai thì dừng và báo.
{: .flow .loop}

Hình 1. Vòng lặp của property-based testing. Tự vẽ theo mô tả của Tim Nelson trong Logic for Systems.
{: .caption}

## Chạy thử: máy tìm ra `[0, 0]`

Ghép tất cả vào một file (bản đầy đủ ở cuối bài) và chạy `python3 bai3.py`. Kết quả thật khi mình chạy:

```text
Test ví dụ: qua
Test tính chất: hỏng. Failing test case: test_tinh_chat(
    ds=[0, 0],
)
```

Test thường xanh. Test tính chất đỏ, và Hypothesis chỉ ra đúng đầu vào làm hỏng: `[0, 0]`. Thử bằng tay cho chắc: `set([0, 0])` là `{0}`, sắp xếp ra `[0]`. Đầu vào có hai số 0, kết quả chỉ còn một. `Counter` của hai bên khác nhau, nên `spec_3` nói sai.

Một đầu vào làm property sai như vậy có tên là **counterexample** (phản ví dụ): một ví dụ cụ thể chứng tỏ câu "đúng với mọi đầu vào" là không đúng. Chỉ cần một phản ví dụ là đủ biết hàm có lỗi.

### Vì sao lại gọn đúng `[0, 0]`?

Hypothesis không sinh ra `[0, 0]` ngay từ đầu. Mình đếm thử bằng cách ghi lại mọi danh sách nó đưa vào trong một lần chạy. Những danh sách làm hỏng đầu tiên trông như thế này (chép nguyên từ lần chạy đó):

```text
[3383, 3383, -321699469397992]
[3383, 3383, 3383]
```

Cả hai đều có số trùng, nên đều là phản ví dụ, nhưng khó nhìn ra lỗi. Sau khi tìm được một phản ví dụ, Hypothesis không dừng ngay, mà thử thu nó lại: bớt phần tử, thay số lớn bằng số nhỏ, mỗi lần kiểm xem nó còn làm hỏng không. Việc này gọi là **shrinking** (thu nhỏ). Bảng thuật ngữ trong tài liệu Hypothesis gọi kết quả cuối là *minimal failing test case*: phản ví dụ đã được thu nhỏ hết mức. Ở đây là `[0, 0]`, gọn tới mức đọc là thấy ngay "à, số trùng".

Mỗi lần chạy, Hypothesis có thể sinh các danh sách khác nhau, nên những danh sách hỏng đầu tiên mỗi lần một khác. Trong mấy lần mình chạy, phản ví dụ sau khi thu nhỏ đều là `[0, 0]`, nhưng đừng ngạc nhiên nếu máy bạn in ra số khác.

### Sửa xong thì làm gì với `[0, 0]`?

Sửa hàm thành `return sorted(ds)` và chạy lại:

```text
Test ví dụ: qua
Test tính chất: qua
```

Nelson khuyên hai việc sau khi PBT tìm ra lỗi. Thứ nhất, đưa phản ví dụ vào thành một test thường, để lỗi này không bao giờ quay lại mà không ai biết:

```python
def test_so_trung():
    assert sap_xep([0, 0]) == [0, 0]
```

Thứ hai, đừng bỏ test thường. Theo lời ông, bạn vẫn nên viết những test tự tay chọn cẩn thận, vì bạn biết những ca góc mà máy sinh ngẫu nhiên có thể bỏ qua. Tài liệu Hypothesis cũng nói PBT là phần *thêm vào* test thường (unit test), không phải lúc nào cũng thay được.

## Máy nghĩ ra những ca bạn không nghĩ tới

Ví dụ `[0, 0]` thì người cẩn thận có thể tự nghĩ ra. Nelson kể một ví dụ khó đoán hơn nhiều. Ông dùng Hypothesis kiểm hàm `statistics.median` của chính Python (hàm tìm số trung vị, tức là số đứng giữa khi xếp các số theo thứ tự) với property: ít nhất một nửa số phần tử nhỏ hơn hoặc bằng kết quả, và ít nhất một nửa lớn hơn hoặc bằng kết quả. Hypothesis tìm ra phản ví dụ `[9502318016360823, 9502318016360823]`: trung vị của hai số bằng nhau lại ra một số **lớn hơn cả hai**. Mình chạy lại và thấy đúng như vậy:

```text
>>> import statistics
>>> statistics.median([9502318016360823, 9502318016360823])
9502318016360824.0
```

Nguyên nhân, theo Nelson: `median` trả về số thực (`float`), mà số thực trong máy tính không giữ được chính xác những số nguyên lớn như vậy. Ông cũng ghi lại rằng khi giới hạn đầu vào chỉ gồm số nhỏ, lỗi không lộ ra suốt 50.000 lần thử. Không ai viết test thường với số 9502318016360823. Máy thì không có thành kiến về số nào "bình thường".

Nelson còn nói một điều mình thấy đáng nhớ: chính việc viết property thường làm lộ ra những điều tinh tế về ngôn ngữ hay hệ thống mà ta chưa để ý. Ở đây, việc cần quyết định "đúng là thế nào" đã buộc ông nhìn kỹ vào số thực.

## Cách này không bảo đảm điều gì

Đây là phần quan trọng nhất của bài.

- **Không tìm thấy lỗi chưa phải là chứng minh.** Nelson viết thẳng: không tìm ra phản ví dụ thì không phải là bằng chứng chương trình đúng. Khi hàm `sorted(ds)` qua 100 danh sách ngẫu nhiên, ta chỉ biết nó đúng với 100 danh sách đó. Danh sách thứ 101 có thể vẫn làm nó hỏng. Bài 1 thử hết được 576 ca nên có câu trả lời chắc chắn; ở đây thì không.
- **Máy sinh ngẫu nhiên có thể bỏ sót ca hiếm.** Ví dụ `median` cho thấy: chỉ cần đổi strategy sang số nhỏ là lỗi biến mất suốt 50.000 lần thử. Nếu lỗi chỉ xảy ra với một đầu vào rất đặc biệt, PBT có thể không bao giờ gặp nó.
- **Property thiếu ý thì vẫn cho qua hàm sai.** Nếu ta dùng spec lần 1 của bài 2 ("kết quả tăng dần") thì `sorted(set(ds))` sẽ qua mọi đầu vào, vì kết quả của nó luôn tăng dần. Hypothesis chỉ kiểm điều bạn viết ra, giống hệt vòng lặp của bài 1 và bài 2.

Nói gọn: PBT giỏi **tìm** lỗi, không **chứng minh** được là hết lỗi. Muốn chắc chắn cho mọi đầu vào thì phải chứng minh, và đó là chặng C của loạt bài, từ bài 10.

## Nối với coding agent

Một coding agent (AI viết code giúp bạn, như Claude Code) thường viết test kiểu `test_vi_du`: một đầu vào, một đáp án. Ở bài 2 ta đã nhờ agent viết spec bằng lời trước. Giờ có thể đi thêm một bước: nhờ nó biến spec đó thành test Hypothesis. Nhận định của mình: prompt nhỏ sau là đủ để thử, và phần đáng giữ nhất là bước 3, vì nó kiểm tra chính bài test:

```prompt
Với hàm sap_xep trong file này:
1. Viết property bằng lời: với MỌI danh sách đầu vào, kết quả phải thoả điều gì.
   Dừng lại cho tôi duyệt trước khi viết code.
2. Sau khi tôi duyệt, viết một test Hypothesis dùng @given cho property đó.
3. Cố ý làm hỏng hàm theo hai cách (ví dụ bỏ số trùng, trả về rỗng),
   chạy test và cho tôi xem test có bắt được cả hai không.
4. Không sửa property để test xanh. Nếu test đỏ với hàm thật, báo phản ví dụ cho tôi.
```

Bước 4 chặn một thói quen xấu: thấy test đỏ thì nới property cho xanh. Phản ví dụ là thông tin quý, người quyết định đó là lỗi của hàm hay lỗi của property vẫn là bạn.

## File đầy đủ để chạy

```python
from collections import Counter
from hypothesis import given, strategies as st

def sap_xep(ds):
    return sorted(set(ds))      # lỗi cố ý: set() bỏ mất các số trùng nhau

def tang_dan(kq):
    return all(kq[i] <= kq[i + 1] for i in range(len(kq) - 1))

def spec_3(dau_vao, kq):        # spec lần 3 của bài 2
    return tang_dan(kq) and Counter(kq) == Counter(dau_vao)

def test_vi_du():               # test thường, tự chọn một đầu vào
    assert sap_xep([3, 1, 2]) == [1, 2, 3]

@given(st.lists(st.integers()))
def test_tinh_chat(ds):         # property: đúng với MỌI danh sách số nguyên
    assert spec_3(ds, sap_xep(list(ds)))

if __name__ == "__main__":
    test_vi_du()
    print("Test ví dụ: qua")
    try:
        test_tinh_chat()
        print("Test tính chất: qua")
    except AssertionError as e:
        print("Test tính chất: hỏng.", *getattr(e, "__notes__", []))
```

Chạy bằng `python3 bai3.py`. Nếu bạn quen pytest thì chỉ cần chạy `pytest bai3.py`: tài liệu Hypothesis nói pytest tự nhận các hàm có tên bắt đầu bằng `test_`, kể cả hàm có `@given`.

## Tóm lại

- **Property** là một câu phải đúng với mọi đầu vào. Spec ở bài 1 và bài 2 đều là property.
- **Property-based testing** để thư viện như Hypothesis tự sinh rất nhiều đầu vào và hỏi property; khi gặp **counterexample** (phản ví dụ), nó thu nhỏ lại cho dễ đọc, như `[0, 0]`.
- Không tìm thấy phản ví dụ **chưa phải là chứng minh**: PBT tìm lỗi giỏi, nhưng không bảo đảm hết lỗi.

## Tự kiểm tra

Thử trả lời trước khi xem đáp án ở dưới.

1. Test thường `assert sap_xep([3, 1, 2]) == [1, 2, 3]` và property `spec_3` khác nhau ở điểm nào?
2. Hypothesis chạy 100 danh sách và không tìm ra phản ví dụ. Bạn được phép kết luận gì, và không được kết luận gì?
3. Thay `spec_3` bằng `tang_dan(kq)` trong test tính chất. Hàm `sorted(set(ds))` còn bị bắt không? Vì sao?

**Đáp án**

1. Test thường nói về đúng một đầu vào và biết trước đáp án. Property nói về mọi đầu vào và không cần biết đáp án, chỉ cần biết nhìn kết quả mà nói đúng hay sai.
2. Được kết luận: hàm đúng với 100 danh sách đã thử. Không được kết luận: hàm đúng với mọi danh sách. Một danh sách chưa thử vẫn có thể làm nó hỏng.
3. Không. Kết quả của `sorted(set(ds))` luôn tăng dần, nên property chỉ có ý "tăng dần" không bao giờ sai. Máy chỉ kiểm điều bạn viết ra; property thiếu ý thì sinh bao nhiêu đầu vào cũng vô ích.

## Checklist thực hành

- [ ] Cài Hypothesis, chạy file đầy đủ ở trên, thấy phản ví dụ của chính máy bạn.
- [ ] Sửa hàm thành `sorted(ds)`, chạy lại cho xanh, rồi thêm `test_so_trung` với phản ví dụ vừa tìm.
- [ ] Đổi property sang `tang_dan(kq)` và thấy hàm sai lọt qua, để nhớ property thiếu ý thì PBT cũng vô ích.
- [ ] Viết test Hypothesis cho hàm chia hoá đơn ở bài 2, dùng spec bằng lời bạn đã viết, với `@given(st.integers(min_value=0), st.integers(min_value=1, max_value=10))`.
- [ ] Chọn một hàm trong dự án của bạn đang chỉ có test theo từng điểm, viết thử một property cho nó.
