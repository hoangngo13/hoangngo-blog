---
title: "Formal methods từ đầu, bài 1: Test xanh hết mà vẫn sai"
date: 2026-12-27 13:45:00 +0700
series: "Formal methods từ đầu"
series_order: 1
topic: "Formal methods"
summary: "Một hàm tính giờ làm chỉ có một dòng, qua cả ba test, mà vẫn tính sai gần một nửa số ca. Từ ví dụ đó, bài mở đầu giải thích ba khái niệm nền: spec, formal verification và formal methods. Không cần biết gì trước, chỉ cần đọc được vài dòng Python."
sources:
  - title: "A Very Brief Intro to Formal Methods (aka my job)"
    author: "Hillel Wayne"
    site: "Computer Things"
    date: "06/04/2020"
    url: "https://buttondown.com/hillelwayne/archive/a-very-brief-intro-to-formal-methods-aka-my-job"
  - title: "10 Misconceptions about Formal Methods"
    author: "Hillel Wayne"
    site: "Computer Things"
    date: "05/07/2021"
    url: "https://buttondown.com/hillelwayne/archive/10-misconceptions-about-formal-methods"
  - title: "From Tests to Properties"
    author: "Tim Nelson"
    site: "Logic for Systems, sách của môn học ở Brown University, bản 2026"
    url: "https://forge-fm.github.io/book/2026/chapters/properties/pbt.html"
  - title: "Abridged Version of Amazon Paper (rút gọn từ How Amazon Web Services Uses Formal Methods, Newcombe và cộng sự, 04/2015)"
    author: "Leslie Lamport"
    site: "The TLA+ Home Page"
    date: "03/08/2018"
    url: "https://lamport.azurewebsites.net/tla/amazon-excerpt.html"
---

Một quán ăn cần tính số giờ làm của nhân viên. Đầu vào là giờ bắt đầu và giờ kết thúc, tính tròn giờ, từ 0 đến 23. Có người viết hàm này:

```python
def so_gio_ca(bat_dau, ket_thuc):
    return abs(ket_thuc - bat_dau)
```

`abs` là giá trị tuyệt đối, tức là bỏ dấu trừ. Người viết khá cẩn thận, nên thử ba ca, trong đó có cả một ca đêm:

```python
# ca ngày
assert so_gio_ca(8, 17) == 9
# ca chiều
assert so_gio_ca(13, 18) == 5
# ca đêm: 8 giờ tối tới 8 giờ sáng
assert so_gio_ca(20, 8) == 12
```

`assert` nghĩa là "điều này phải đúng, sai thì dừng chương trình". Cả ba dòng `assert` đều qua. Test xanh, đưa vào dùng.

Tối đó có người làm từ 22 giờ tới 6 giờ sáng, tức là 8 tiếng. Hàm trả về **16**.

Bài này đi từ lỗi nhỏ đó tới ba khái niệm: *spec*, *formal verification* và *formal methods*. Đây là bài đầu của một loạt bài đi từ con số 0, nên bạn chưa cần biết gì về chúng.

## Vì sao test không thấy lỗi

Ca đêm trong test kéo dài đúng 12 tiếng. Với riêng ca 12 tiếng, phép trừ ra 12 hay −12 thì bỏ dấu đi cũng thành 12, trùng với đáp án đúng. Test qua là nhờ may.

Chuyện này không phải do lười. Một test chỉ nói: "với **đầu vào này**, kết quả là thế này". Nó không nói gì về những đầu vào khác. Hillel Wayne, người dạy và viết nhiều về chủ đề này, nêu đúng ý đó với hàm sắp xếp: thử một danh sách thì chỉ biết danh sách ấy chạy đúng, không có gì bảo đảm cho danh sách khác.

Muốn chắc hơn, ta cần hai thứ:

1. Một câu nói rõ thế nào là đúng, áp dụng được cho **mọi** ca, không chỉ ba ca trên.
2. Một cách kiểm tra câu đó với **mọi** ca.

## Thứ nhất: nói rõ "đúng" nghĩa là gì

Thử nói bằng lời trước. Số giờ của một ca là đúng khi:

- nó nằm trong khoảng từ 0 đến 23 tiếng, và
- từ giờ bắt đầu, cho kim đồng hồ chạy tới từng ấy tiếng thì gặp đúng giờ kết thúc.

Với ca 22 giờ đến 6 giờ, chạy tới 8 tiếng thì gặp 6 giờ, đúng. Còn 16 tiếng thì gặp 14 giờ, sai.

Câu này dùng được cho mọi ca, và nó **không nói cách tính**. Nó chỉ nói kết quả đúng trông như thế nào. Một bản mô tả như vậy gọi là *specification*, thường gọi tắt là **spec**.

Giờ viết lại đúng hai ý đó bằng Python, để máy đọc được:

```python
def dung_spec(bat_dau, ket_thuc, so_gio):
    trong_mot_ngay = 0 <= so_gio <= 23
    gap_gio_ket_thuc = (bat_dau + so_gio) % 24 == ket_thuc
    return trong_mot_ngay and gap_gio_ket_thuc
```

Phần `% 24` là lấy số dư khi chia cho 24, và nó làm việc của mặt đồng hồ: 22 cộng 8 là 30, chia 24 dư 6, nên ra 6 giờ sáng.

## Thứ hai: kiểm tra mọi ca

Có 24 giờ bắt đầu và 24 giờ kết thúc, vậy tất cả là 24 × 24 = 576 ca. Quá nhiều để viết test bằng tay, nhưng với máy thì chẳng là gì. Khi số đầu vào đủ ít, thử hết là một cách rất tốt, và cuốn *Logic for Systems* của Tim Nelson cũng nhắc tới cách này:

```python
sai = []
for bat_dau in range(24):
    for ket_thuc in range(24):
        so_gio = so_gio_ca(bat_dau, ket_thuc)
        if not dung_spec(bat_dau, ket_thuc, so_gio):
            sai.append((bat_dau, ket_thuc))

print("Số ca sai:", len(sai), "trên 576")
```

Đặt hàm `so_gio_ca`, hàm `dung_spec` và vòng lặp này vào cùng một file rồi chạy:

```text
Số ca sai: 264 trên 576
```

Gần một nửa. Vẽ cả 576 ca lên một hình thì thấy vì sao ba test không chạm tới lỗi nào. Nửa trên là các ca trong ngày, nửa dưới là các ca qua đêm:

<figure>
<svg class="viz" viewBox="0 0 360 356" role="img" aria-label="Hình vuông gồm 576 ca, trục ngang là giờ bắt đầu, trục dọc là giờ kết thúc. Nửa trên là các ca tính đúng. Nửa dưới là 264 ca tính sai, trừ một đường chéo nhỏ gồm các ca dài đúng 12 tiếng. Hai test nằm ở nửa trên, test ca đêm nằm đúng trên đường chéo nhỏ đó. Ca 22 giờ đến 6 giờ nằm trong vùng sai.">
  <rect class="box" x="52" y="20" width="288" height="288"/>
  <polygon class="area" points="52,308 340,308 340,20"/>
  <path class="line" d="M202 302 L334 170"/>
  <circle class="hl" cx="154" cy="98" r="6"/>
  <circle class="hl" cx="214" cy="86" r="6"/>
  <circle class="hl" cx="298" cy="206" r="6"/>
  <path class="line" d="M317 225 L327 235 M327 225 L317 235"/>
  <text class="b" x="66" y="52">Tính đúng</text>
  <text x="146" y="80">8→17</text>
  <text x="198" y="72">13→18</text>
  <text x="246" y="200">20→8</text>
  <text x="280" y="253">22→6</text>
  <text class="b" x="156" y="244">Sai 264 ca</text>
  <text x="226" y="294">ca 12 tiếng</text>
  <text class="m" x="58" y="324">0</text>
  <text class="m" x="202" y="324">12</text>
  <text class="m" x="334" y="324">23</text>
  <text class="m" x="196" y="346">giờ bắt đầu</text>
  <text x="34" y="307">0</text>
  <text x="26" y="163">12</text>
  <text x="26" y="33">23</text>
  <text x="8" y="14">giờ kết thúc</text>
</svg>
<figcaption>Hình 1. Mỗi điểm trong hình vuông là một ca. Ba vòng tròn là ba test, dấu × là ca 22 giờ đến 6 giờ. Tự vẽ từ kết quả chạy ở trên.</figcaption>
</figure>

Test ca đêm rơi đúng vào đường kẻ nhỏ trong vùng sai: những ca dài đúng 12 tiếng, nơi cách tính sai mà đáp án vẫn đúng.

Sửa hàm bằng cách cũng dùng mặt đồng hồ:

```python
def so_gio_ca(bat_dau, ket_thuc):
    return (ket_thuc - bat_dau) % 24
```

Chạy lại vòng lặp:

```text
Số ca sai: 0 trên 576
```

Lần này câu "hàm đúng" có nghĩa rất cụ thể: với cả 576 ca có thể có, kết quả đều khớp với spec. Không còn ca nào chưa xem.

(Nếu bạn dùng JavaScript hay Java, đừng chép nguyên dòng này. Ở đó `(6 - 22) % 24` ra −16, còn Python ra 8. Cùng một công thức, đổi ngôn ngữ là phải kiểm lại.)

## Gọi tên những gì vừa làm

Bạn vừa làm formal verification, ở dạng nhỏ nhất. Người trong nghề thường dùng tên này cho những công cụ và bài toán lớn hơn nhiều, nhưng ý tưởng là một.

| Tên gọi | Nghĩa đời thường | Trong ví dụ |
| --- | --- | --- |
| **Spec** | Bản mô tả thế nào là đúng, rõ tới mức chỉ có một cách hiểu | Hàm `dung_spec` |
| **Formal verification** | Kiểm tra chặt chẽ rằng thứ mình làm khớp với spec trong **mọi** trường hợp | Vòng lặp qua 576 ca |
| **Formal methods** | Tên chung của cả nhóm cách làm này: viết spec chính xác, rồi kiểm tra bằng toán hoặc bằng máy | Cả hai việc trên gộp lại |

Bảng 1. Ba khái niệm của bài. Cách diễn đạt là của người viết, dựa theo hai bài của Hillel Wayne.
{: .caption}

Chữ *formal* hay được dịch là "hình thức", nghe như "làm cho có hình thức". Nghĩa ở đây ngược lại: viết theo quy tắc chặt chẽ, để không ai, kể cả máy, hiểu sang nghĩa khác. Câu "tính giờ làm cho đúng" chưa formal. Hàm `dung_spec` thì formal.

## Nếu không thể thử hết thì sao?

576 ca là ít. Nhiều bài toán thật thì không: một hàm nhận hai số nguyên 64 bit có 2<sup>128</sup> (2 mũ 128) cặp đầu vào. Mỗi giây thử một tỷ cặp thì cũng cần hơn mười nghìn tỷ tỷ năm.

Vì vậy người ta có hai hướng, và loạt bài này sẽ đi lần lượt từng hướng:

- **Thu nhỏ bài toán:** viết một bản mô tả đơn giản của hệ thống, nhỏ tới mức máy đi hết được mọi tình huống của nó.
- **Lập luận thay vì thử:** bạn biết hai số chẵn cộng lại luôn ra số chẵn mà không cần thử từng cặp, vì có một lý lẽ đúng cho tất cả. Có những công cụ giúp viết và kiểm tra lý lẽ như vậy cho code.

## Có ai dùng thật không?

Có. Trong một bài báo năm 2015, các kỹ sư Amazon Web Services kể chuyện DynamoDB, một dịch vụ cơ sở dữ liệu của họ. Họ viết bản mô tả của phần giữ cho dữ liệu không mất khi máy hỏng, rồi để công cụ đi qua mọi tình huống của bản mô tả đó.

Công cụ tìm ra một lỗi có thể làm mất dữ liệu. Đường ngắn nhất dẫn tới lỗi dài **35 bước**. Theo bài báo, lỗi này đã lọt qua review thiết kế, review code và test. Khó ai nghĩ ra được một test dài 35 bước như vậy.

## Ba điều dễ hiểu lầm

- **"Kiểm xong là hết bug."** Không. Nó chỉ nói code khớp với spec. Spec thiếu hoặc sai thì khớp cũng ít ý nghĩa.
- **"Phải giỏi toán mới dùng được."** Tuỳ công cụ. Theo Wayne, có loại đòi hỏi chuyên môn sâu, nhưng cũng có loại mà lập trình viên bình thường học được nếu chịu bỏ thời gian. Càng ít phải tự viết chứng minh bằng tay thì càng ít cần nền tảng lý thuyết.
- **"Vậy khỏi cần test."** Vẫn cần. Wayne cũng viết rằng test thật kỹ và review code thật kỹ có thể cho độ tin cậy rất cao, và thường rẻ hơn việc chứng minh toàn bộ code. Formal methods dành cho những chỗ mà sai một lần là đắt.

## Phần khó nhất vẫn là của bạn

Thử hỏi: ca từ 8 giờ đến 8 giờ là 0 tiếng hay 24 tiếng?

Spec ở trên trả lời 0, vì ta đã ghi "từ 0 đến 23". Nhưng nếu quán có người trực trọn một ngày thì 0 là sai, dù máy báo 576 ca đều khớp. Máy không biết quán của bạn vận hành ra sao. Nó chỉ kiểm xem hàm có khớp với điều bạn đã viết không.

Đây cũng là chỗ loạt bài này nối với việc dùng coding agent, tức là AI viết code giúp bạn như Claude Code. Nhận định của mình: khi agent viết cả code lẫn test, hai thứ có thể cùng sai theo một cách hiểu nhầm, và mọi thứ vẫn xanh. Một spec ngắn do chính bạn đọc và duyệt là điểm tựa nằm ngoài cách hiểu của agent. Bạn có thể thử ngay, chưa cần công cụ gì:

```prompt
Trước khi viết code cho hàm tính số giờ của một ca làm:
1. Viết bằng lời thường: thế nào là kết quả đúng, cho MỌI đầu vào hợp lệ.
2. Liệt kê những trường hợp mà yêu cầu của tôi chưa nói rõ, và hỏi tôi.
3. Dừng lại chờ tôi duyệt. Chỉ viết code sau khi tôi đồng ý.
4. Nếu số đầu vào đủ ít, viết vòng lặp kiểm tra hết thay vì chọn vài ví dụ.
```

## Tóm lại

- Test nói về **vài** đầu vào. Spec nói về **mọi** đầu vào.
- Formal verification là kiểm tra chặt chẽ rằng thứ mình làm khớp với spec trong mọi trường hợp. Formal methods là tên chung của cả nhóm cách làm.
- Máy lo phần kiểm tra. Quyết định thế nào là đúng vẫn là việc của người.

## Tự kiểm tra

Thử trả lời trước khi xem đáp án ở dưới.

1. Vì sao test `so_gio_ca(20, 8) == 12` không bắt được lỗi của hàm đầu tiên?
2. Bỏ dòng `0 <= so_gio <= 23` khỏi spec. Hàm `return ket_thuc - bat_dau` (không có `abs`, không có `% 24`) có qua được không?
3. Quán đổi quy định: ca 8 giờ đến 8 giờ là 24 tiếng. Phải sửa spec, sửa hàm, hay cả hai?

**Đáp án**

1. Vì ca đó dài đúng 12 tiếng, trường hợp duy nhất mà bỏ dấu trừ vẫn ra số đúng cho ca qua đêm.
2. Có, qua cả 576 ca. Nó sẽ nói ca 22 giờ đến 6 giờ dài **−16 tiếng**, và spec thiếu dòng kia vẫn chấp nhận. Spec thiếu một ý là máy cho qua một lỗi.
3. Cả hai. Spec đổi thành "từ 1 đến 24 tiếng". Chạy lại với hàm cũ, vòng lặp sẽ chỉ ra 24 ca sai, là 24 ca có giờ bắt đầu trùng giờ kết thúc.

## Checklist thực hành

- [ ] Chép ba đoạn code đầu tiên (hàm `so_gio_ca`, hàm `dung_spec` và vòng lặp) vào một file, chạy và thấy con số 264.
- [ ] Sửa hàm rồi chạy lại để thấy con số 0.
- [ ] Làm câu 3 ở phần tự kiểm tra: sửa spec trước, nhìn thấy 24 ca sai, rồi mới sửa hàm.
- [ ] Chọn một hàm nhỏ trong dự án của bạn và viết bằng lời: "kết quả đúng khi...", không nhắc tới cách tính.
- [ ] Ghi lại một câu hỏi mà việc viết ra câu đó bắt bạn phải quyết định, giống như ca 8 giờ đến 8 giờ.
