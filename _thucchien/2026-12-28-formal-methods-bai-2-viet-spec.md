---
title: "Formal methods từ đầu, bài 2: Viết spec: nói cho máy hiểu thế nào là đúng"
date: 2026-12-28 06:00:00 +0700
series: "Formal methods từ đầu"
series_order: 2
topic: "Formal methods"
summary: "Spec của hàm sắp xếp chỉ ghi \"kết quả tăng dần\" thì một hàm luôn trả về danh sách rỗng cũng qua. Bài 2 sửa spec đó từng bước, rồi giới thiệu hai nửa của mọi spec: precondition là phần người gọi phải lo, postcondition là phần hàm phải hứa."
sources:
  - title: "A Very Brief Intro to Formal Methods (aka my job)"
    author: "Hillel Wayne"
    site: "Computer Things"
    date: "06/04/2020"
    url: "https://buttondown.com/hillelwayne/archive/a-very-brief-intro-to-formal-methods-aka-my-job"
  - title: "Getting Started with Dafny: A Guide"
    author: "Nhóm phát triển Dafny"
    site: "dafny.org (hướng dẫn chính thức)"
    url: "https://dafny.org/dafny/OnlineTutorial/guide"
  - title: "From Tests to Properties"
    author: "Tim Nelson"
    site: "Logic for Systems, sách của môn học ở Brown University, bản 2026"
    url: "https://forge-fm.github.io/book/2026/chapters/properties/pbt.html"
---

Bạn nhờ một người bạn viết hàm sắp xếp một danh sách số, và dặn đúng một câu: "kết quả phải tăng dần". Hôm sau bạn ấy gửi lại:

```python
def sap_xep(l):
    return []
```

Danh sách rỗng thì không có hai số nào đứng sai thứ tự, nên nó "tăng dần". Đúng từng chữ lời dặn, mà vô dụng.

Ví dụ này là của Hillel Wayne, trong bài giới thiệu ngắn về formal methods mà [bài 1]({{ '/ai-coding/formal-methods-bai-1-test-xanh-ma-van-sai/' | relative_url }}) đã dùng. Ông viết spec "kết quả tăng dần" một cách rất chặt chẽ, rồi chỉ ra rằng hàm trả về `[]` vẫn khớp với nó. Lý do, theo lời ông: ta đã không nói rằng chính danh sách *đầu vào* phải được sắp xếp. Ông kết luận: viết được spec đúng ngay từ đầu đã là một nửa trận đánh.

Bài này là về nửa trận đánh đó: làm sao viết một spec không thiếu ý.

## Nhắc lại: spec là gì

Ở bài 1, **spec** (viết tắt của *specification*) là bản mô tả thế nào là kết quả đúng, rõ tới mức chỉ có một cách hiểu. Nó không nói cách tính, chỉ nói kết quả đúng trông như thế nào. Ta đã viết spec cho hàm tính giờ ca làm thành một hàm Python, `dung_spec`, rồi cho máy kiểm tra hết 576 ca.

Hôm nay làm lại đúng việc đó cho hàm sắp xếp. Khác ở chỗ: lần này spec đầu tiên ta viết sẽ thiếu ý, và ta sẽ dùng chính máy để thấy nó thiếu.

## Spec lần 1: "kết quả tăng dần"

Viết lời dặn thành Python. "Tăng dần" nghĩa là mỗi số không lớn hơn số đứng ngay sau nó:

```python
def tang_dan(kq):
    return all(kq[i] <= kq[i + 1] for i in range(len(kq) - 1))

def spec_1(dau_vao, kq):
    return tang_dan(kq)
```

`all(...)` trả về `True` khi mọi phép so sánh bên trong đều đúng. Danh sách rỗng hay chỉ có một số thì không có phép so sánh nào, nên `all` trả về `True`.

Danh sách thì nhiều vô hạn, nên không thử hết được như 576 ca của bài 1. Nhưng ta có thể thử hết **mọi danh sách nhỏ**: dài từ 0 tới 4 phần tử, mỗi phần tử là 0, 1 hoặc 2. Tính ra có 121 danh sách như vậy. Lỗi của một hàm sắp xếp thường đã lộ ra ở những danh sách ngắn thế này.

Ta thử ba hàm. Một hàm đúng, và hai hàm "láu cá" chỉ cố cho qua spec:

```python
from itertools import product

def sap_xep_rong(l):
    return []

def sap_xep_toan_so_0(l):
    return [0] * len(l)

def sap_xep_dung(l):
    return sorted(l)

def moi_danh_sach_nho():
    for do_dai in range(5):
        for l in product(range(3), repeat=do_dai):
            yield list(l)
```

`product(range(3), repeat=2)` sinh ra mọi cặp gồm các số 0, 1, 2, tức là (0, 0), (0, 1), ... (2, 2). `sap_xep_toan_so_0` trả về một danh sách dài bằng đầu vào nhưng toàn số 0.

Rồi kiểm như bài 1: với mỗi danh sách nhỏ, gọi hàm, hỏi spec xem kết quả có đúng không, đếm số ca sai.

```python
for ham in (sap_xep_rong, sap_xep_toan_so_0, sap_xep_dung):
    sai = [l for l in moi_danh_sach_nho() if not spec_1(l, ham(list(l)))]
    print(ham.__name__, "sai", len(sai), "ca")
```

Cả ba hàm đều **sai 0 ca**. Spec lần 1 không phân biệt được hàm đúng với hai hàm vô dụng.

## Spec lần 2 và lần 3: thêm ý còn thiếu

Hàm `[]` qua được vì spec không nói gì về độ dài. Thêm ý: kết quả dài bằng đầu vào.

```python
def spec_2(dau_vao, kq):
    return tang_dan(kq) and len(kq) == len(dau_vao)
```

Lần này `sap_xep_rong` sai 120 trên 121 ca (chỉ qua được khi đầu vào cũng rỗng). Nhưng `sap_xep_toan_so_0` vẫn sai 0 ca: dài đúng, tăng dần đúng, mà mọi số đã bị thay thành 0.

Ý thật sự còn thiếu là: **kết quả phải gồm đúng những số của đầu vào, mỗi số xuất hiện đúng bấy nhiêu lần**. Chỉ được đổi chỗ, không được thêm, bớt hay thay số nào. Trong Python, `Counter` đếm mỗi giá trị xuất hiện bao nhiêu lần, nên so hai `Counter` là đúng ý này:

```python
from collections import Counter

def spec_3(dau_vao, kq):
    return tang_dan(kq) and Counter(kq) == Counter(dau_vao)
```

Để ý: ý "giữ nguyên các phần tử" đã bao gồm luôn ý "dài bằng nhau" của spec lần 2, nên spec lần 3 không cần dòng `len` nữa.

Chạy cả ba spec với cả ba hàm (file đầy đủ ở cuối bài in thêm một danh sách làm ví dụ cho mỗi lần sai):

```text
spec_1 | sap_xep_rong       | sai   0 ca | ví dụ: -
spec_1 | sap_xep_toan_so_0  | sai   0 ca | ví dụ: -
spec_1 | sap_xep_dung       | sai   0 ca | ví dụ: -
spec_2 | sap_xep_rong       | sai 120 ca | ví dụ: [0]
spec_2 | sap_xep_toan_so_0  | sai   0 ca | ví dụ: -
spec_2 | sap_xep_dung       | sai   0 ca | ví dụ: -
spec_3 | sap_xep_rong       | sai 120 ca | ví dụ: [0]
spec_3 | sap_xep_toan_so_0  | sai 116 ca | ví dụ: [1]
spec_3 | sap_xep_dung       | sai   0 ca | ví dụ: -
```

| Spec | Ý đã ghi | Hàm sai vẫn lọt qua |
| --- | --- | --- |
| Lần 1 | Kết quả tăng dần | Cả `sap_xep_rong` lẫn `sap_xep_toan_so_0` |
| Lần 2 | Tăng dần, dài bằng đầu vào | `sap_xep_toan_so_0` |
| Lần 3 | Tăng dần, gồm đúng các số của đầu vào | Không hàm nào trong ba hàm thử |

Bảng 1. Mỗi lần thêm một ý, spec chặn thêm được một hàm sai. Tự lập từ kết quả chạy ở trên.
{: .caption}

Spec lần 3 giờ chỉ cho qua đúng một kiểu kết quả: chính các số của đầu vào, xếp tăng dần. Với một danh sách cho trước, chỉ có một danh sách như vậy.

### Mẹo tìm ý thiếu: tự đóng vai người láu cá

Cách vừa làm dùng được cho mọi spec: tự hỏi "hàm lười nhất, láu cá nhất nào vẫn qua được spec này?". Trả về rỗng, trả về toàn số 0, trả về luôn đầu vào, trả về một hằng số. Nếu một hàm như vậy qua được thì spec đang thiếu ý, và chính hàm đó chỉ cho bạn ý nào thiếu.

Một dấu hiệu khác: spec chỉ nói về **kết quả** mà không nhắc tới **đầu vào**. Spec lần 1 chỉ nhìn `kq`. Hầu như mọi hàm hữu ích đều có kết quả phụ thuộc vào đầu vào, nên spec của nó cũng phải nối hai thứ đó với nhau.

## Hai nửa của một spec: precondition và postcondition

Cả ba spec trên đều trả lời một câu hỏi: **sau khi hàm chạy xong**, điều gì phải đúng? Phần này có tên riêng là **postcondition** (điều kiện sau). Spec lần 3 là postcondition của hàm sắp xếp.

Còn một câu hỏi nữa: **trước khi gọi hàm**, điều gì phải đúng? Phần này là **precondition** (điều kiện trước).

Quay lại hàm giờ ca làm của bài 1, bản đã sửa:

```python
def so_gio_ca(bat_dau, ket_thuc):
    return (ket_thuc - bat_dau) % 24
```

Gọi `so_gio_ca(8, 30)` thì máy trả về `22`. Không có lỗi gì hiện ra, nhưng con số 22 vô nghĩa, vì không có 30 giờ. Ở bài 1 ta chỉ kiểm giờ từ 0 tới 23, và lặng lẽ coi như mọi người sẽ gọi hàm đúng cách. Precondition là viết điều "coi như" đó ra cho rõ: *giờ bắt đầu và giờ kết thúc là số nguyên từ 0 tới 23*.

Hàm sắp xếp cũng có precondition, dù ta chưa ghi: các phần tử phải so sánh được với nhau. Gọi `sorted([3, "a", 1])` trong Python thì gặp lỗi `TypeError`, vì Python không biết số 3 và chữ "a" cái nào nhỏ hơn.

Hướng dẫn chính thức của Dafny (một ngôn ngữ có sẵn chỗ viết spec, sẽ học ở bài 12) giải thích hai nửa này bằng chuyện chia việc. Diễn đạt lại theo hướng dẫn đó:

- **Người gọi hàm** có nhiệm vụ làm cho precondition đúng trước khi gọi.
- **Người viết hàm** được phép coi precondition là đúng, và có nhiệm vụ làm cho postcondition đúng khi hàm chạy xong.
- **Người gọi hàm**, sau khi gọi, được phép coi postcondition là đúng.

1. **Người gọi** Lo cho precondition đúng: giờ nằm trong 0 tới 23.
2. **Hàm chạy** Được coi precondition là đúng, không cần tự kiểm lại.
3. **Người gọi nhận kết quả** Được tin postcondition: kết quả từ 0 tới 23, cộng vào giờ bắt đầu thì ra giờ kết thúc.
{: .flow}

Hình 1. Precondition và postcondition như một thoả thuận giữa người gọi và hàm. Tự vẽ, theo cách giải thích trong hướng dẫn của Dafny.
{: .caption}

Vì vậy spec giống một hợp đồng: precondition là phần người gọi cam kết, postcondition là phần hàm hứa lại. Khi có sự cố, hợp đồng nói rõ lỗi của ai. `so_gio_ca(8, 30)` ra 22 không phải lỗi của hàm, vì người gọi đã không giữ phần cam kết của mình.

### Ca 8 giờ đến 8 giờ, lần này rõ ràng hơn

Bài 1 để lại một câu hỏi: ca 8 giờ đến 8 giờ là 0 hay 24 tiếng? Có precondition rồi thì có thêm một cách trả lời. Nếu quán không bao giờ có ca 0 tiếng hay ca trọn ngày, ta có thể ghi vào precondition: *giờ bắt đầu khác giờ kết thúc*. Hàm khỏi phải quyết định gì về ca đó, vì nó không bao giờ được gọi với ca đó.

Cách này chỉ đúng khi điều ghi vào precondition là sự thật về quán. Nếu quán thật sự có người trực trọn ngày thì đẩy ca đó vào precondition chỉ là giấu câu hỏi đi, và người gọi sẽ vấp phải nó. Chọn đặt một điều vào precondition hay vào postcondition là một quyết định về nghiệp vụ, không phải về code.

## Spec bằng lời, trước khi viết bằng code

Cả bài ta viết spec thẳng bằng Python. Thực tế, việc khó nhất là nghĩ ra các ý, chứ không phải gõ chúng thành code. Nên bước đầu tiên thường là viết bằng lời, theo khuôn:

- **Trước khi gọi** (precondition): đầu vào phải thoả điều gì?
- **Sau khi chạy** (postcondition): kết quả phải thoả điều gì, *so với đầu vào*?
- **Hàm láu cá:** hàm lười nhất nào vẫn qua được hai câu trên? Nếu có thì thêm ý.

Đây là bài tập của bài này. Viết spec bằng lời cho hàm chia tiền một hoá đơn: nhận tổng số tiền (số nguyên, tính bằng đồng) và số người, trả về danh sách số tiền mỗi người phải trả. Thử tự làm trước khi đọc gợi ý ở phần Tự kiểm tra.

## Cách này không bảo đảm điều gì

- **Spec lần 3 vẫn chỉ được kiểm trên 121 danh sách nhỏ.** Ta mới biết hàm `sorted` khớp spec với những danh sách đó, chưa phải với mọi danh sách. Bài 3 sẽ để máy tự sinh danh sách lớn hơn, và các bài sau mới tới chuyện chứng minh cho mọi trường hợp.
- **Spec đầy đủ ý vẫn có thể sai ý.** Nếu bạn cần sắp xếp *giảm dần* mà spec ghi tăng dần, máy sẽ vui vẻ xác nhận một hàm làm đúng điều bạn không cần. Tim Nelson viết trong *Logic for Systems* rằng test cũng là một dạng spec, nhưng chỉ nói về từng điểm và chưa đầy đủ. Một spec viết cho mọi đầu vào bao quát hơn nhiều, nhưng theo mình, nó vẫn chỉ đầy đủ tới mức người viết nghĩ tới.
- **Không có mẹo nào chắc chắn tìm ra mọi ý thiếu.** Mẹo "hàm láu cá" chỉ tìm được những ý thiếu mà bạn nghĩ ra được hàm láu cá tương ứng.

## Nối với coding agent

Một coding agent (AI viết code giúp bạn, như Claude Code) khi được yêu cầu "viết test cho hàm sắp xếp" có thể viết đúng những test như spec lần 1: kiểm kết quả có tăng dần không. Test đó xanh với cả hàm trả về `[]`. Nhận định của mình: cách rẻ nhất để bắt chuyện này là bắt agent tự đóng vai người láu cá với chính spec của nó:

```prompt
Với hàm tôi sắp nhờ bạn viết, trước khi viết code:
1. Viết precondition bằng lời: đầu vào phải thoả điều gì trước khi gọi.
2. Viết postcondition bằng lời: kết quả phải thoả điều gì, so với đầu vào.
3. Nghĩ ra ít nhất ba hàm lười hoặc láu cá (trả về rỗng, hằng số, trả lại đầu vào...)
   và cho biết hàm nào vẫn qua được postcondition. Nếu có, bổ sung ý còn thiếu.
4. Dừng lại chờ tôi duyệt spec. Chỉ viết code sau khi tôi đồng ý.
```

Bước 4 là phần quan trọng nhất: spec do agent đề xuất, nhưng người quyết định nó có đúng ý không vẫn là bạn.

## File đầy đủ để chạy

```python
from collections import Counter
from itertools import product

def tang_dan(kq):
    return all(kq[i] <= kq[i + 1] for i in range(len(kq) - 1))

def spec_1(dau_vao, kq):
    return tang_dan(kq)

def spec_2(dau_vao, kq):
    return tang_dan(kq) and len(kq) == len(dau_vao)

def spec_3(dau_vao, kq):
    return tang_dan(kq) and Counter(kq) == Counter(dau_vao)

def sap_xep_rong(l):
    return []

def sap_xep_toan_so_0(l):
    return [0] * len(l)

def sap_xep_dung(l):
    return sorted(l)

def moi_danh_sach_nho():
    for do_dai in range(5):
        for l in product(range(3), repeat=do_dai):
            yield list(l)

for spec in (spec_1, spec_2, spec_3):
    for ham in (sap_xep_rong, sap_xep_toan_so_0, sap_xep_dung):
        sai = [l for l in moi_danh_sach_nho() if not spec(l, ham(list(l)))]
        vi_du = sai[0] if sai else "-"
        print(f"{spec.__name__} | {ham.__name__:18} | sai {len(sai):3} ca | ví dụ: {vi_du}")
```

## Tóm lại

- Một spec thiếu ý sẽ cho qua cả những hàm vô dụng. Cách tìm ý thiếu: tự hỏi hàm lười nhất nào vẫn qua được.
- **Postcondition** là điều phải đúng sau khi hàm chạy, và nên nói kết quả liên quan thế nào tới đầu vào. **Precondition** là điều phải đúng trước khi gọi.
- Precondition là việc của người gọi, postcondition là lời hứa của hàm. Đặt một điều vào bên nào là quyết định nghiệp vụ.

## Tự kiểm tra

Thử trả lời trước khi xem đáp án ở dưới.

1. Spec "kết quả dài bằng đầu vào và gồm đúng các số của đầu vào" (bỏ ý tăng dần). Hàm láu cá nào qua được?
2. `so_gio_ca(8, 30)` trả về 22. Đó là lỗi của hàm hay của người gọi, và vì sao?
3. Với hàm chia hoá đơn ở bài tập, hàm "mỗi người trả `tong // so_nguoi`" (chia lấy phần nguyên) có qua được spec của bạn không? Nếu qua thì spec của bạn thiếu ý gì?

**Đáp án**

1. Hàm trả lại nguyên đầu vào, `return l`. Nó giữ đúng các số, đúng độ dài, chỉ là không sắp xếp gì cả.
2. Của người gọi. Precondition nói giờ phải từ 0 tới 23, người gọi đưa vào 30 là đã không giữ phần cam kết, nên hàm không hứa gì về kết quả.
3. Với 100.000 đồng chia 3 người, hàm đó trả về ba lần 33.333 đồng, cộng lại 99.999 đồng, mất 1 đồng. Nếu spec của bạn để nó qua thì đang thiếu ý "các phần cộng lại đúng bằng tổng". Một spec đủ ý có thể là: precondition "tổng là số nguyên không âm, số người ít nhất là 1"; postcondition "danh sách có đúng số người phần tử, cộng lại đúng bằng tổng, và hai phần bất kỳ chênh nhau không quá 1 đồng". Ý cuối chặn hàm láu cá "một người trả hết, những người khác trả 0".

## Checklist thực hành

- [ ] Chạy file đầy đủ ở trên, thấy đúng bảng kết quả.
- [ ] Thêm hàm `return l` (trả lại đầu vào) vào danh sách hàm thử, đoán trước spec nào sẽ cho nó qua, rồi chạy để kiểm.
- [ ] Viết spec bằng lời cho hàm chia hoá đơn theo khuôn ba dòng: trước khi gọi, sau khi chạy, hàm láu cá.
- [ ] Viết spec đó thành một hàm Python và kiểm hết các ca nhỏ (tổng từ 0 tới 20, từ 1 tới 4 người).
- [ ] Chọn một hàm trong dự án của bạn, viết precondition của nó ra một dòng. Có phải chỗ gọi nào cũng đang giữ điều đó không?
