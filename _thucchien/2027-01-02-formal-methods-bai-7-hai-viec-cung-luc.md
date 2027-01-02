---
title: "Formal methods từ đầu, bài 7: Hai việc cùng lúc: bug mà test hiếm khi thấy"
date: 2027-01-02 06:00:00 +0700
series: "Formal methods từ đầu"
series_order: 7
topic: "Formal methods"
summary: "Tài khoản có 6, hai lệnh rút 3 và 4 chạy cùng lúc, cuối cùng còn âm 1. Bài 7 giải thích vì sao code đúng khi chạy một mình lại sai khi chạy song song, vì sao 30.000 lần chạy thử không thấy lỗi, và dùng lại model checker 30 dòng của bài 6 để tìm ra lỗi ngay lần đầu."
sources:
  - title: "Conceptual Overview"
    author: "Hillel Wayne"
    site: "Learn TLA+"
    url: "https://learntla.com/intro/conceptual-overview.html"
  - title: "Concurrency"
    author: "Hillel Wayne"
    site: "Learn TLA+"
    url: "https://learntla.com/core/concurrency.html"
---

Hai vợ chồng dùng chung một thẻ, tài khoản còn 6 triệu. Cùng một buổi trưa, chồng rút 3 triệu ở cây ATM gần công ty, vợ chuyển 4 triệu trên điện thoại. Ngân hàng có luật rõ ràng: không cho rút quá số dư. Vậy mà tối đó tài khoản còn âm 1 triệu.

Không ai gian lận, và đoạn code kiểm số dư cũng không sai. Khi chỉ có một người rút, nó làm đúng mọi lần. Nó chỉ sai khi **hai việc chạy cùng lúc**, và sai theo một cách mà test thường gần như không bao giờ thấy.

Bài này có ba khái niệm mới: **xen kẽ** (interleaving), **race condition**, và **atomic** (liền một bước). Ta vẫn chỉ dùng Python, và dùng lại nguyên hàm `kiem` của [bài 6]({{ '/ai-coding/formal-methods-bai-6-tu-viet-model-checker/' | relative_url }}). Ví dụ phỏng theo ví dụ chuyển tiền trong trang mở đầu của Learn TLA+ (Hillel Wayne), cũng với 6, 3 và 4.

## Đoạn code rút tiền

Bỏ hết phần phụ, lệnh rút tiền làm hai việc:

```python
def rut(tien):
    if tk["so_du"] >= tien:          # bước 1: xem số dư
        tk["so_du"] -= tien          # bước 2: trừ tiền
```

Chạy một lệnh rồi tới lệnh kia: rút 3 trước thì còn 3, lệnh rút 4 xem thấy không đủ nên dừng. Rút 4 trước thì còn 2, lệnh rút 3 dừng. Cả hai cách đều giữ được luật. Một test viết theo kiểu thường (gọi `rut(3)`, rồi gọi `rut(4)`, rồi kiểm số dư) sẽ xanh.

Điểm mấu chốt nằm ở chữ "bước 1", "bước 2". Giữa hai bước đó có một khe hở. Nếu lệnh kia chen vào đúng khe hở ấy, chuyện khác hẳn.

## Xen kẽ: hai việc, nhiều thứ tự

Khi hai việc chạy cùng lúc (như hai yêu cầu rút tiền tới cùng một server), ta nên hình dung thế này: các bước của hai việc được **xen kẽ** với nhau theo một thứ tự nào đó, và ta không chọn được thứ tự nào. Mỗi việc giữ đúng thứ tự bước của riêng nó (lệnh 1 luôn xem trước rồi mới trừ), nhưng các bước của hai việc có thể chen nhau tuỳ ý.

Với hai lệnh, mỗi lệnh hai bước, có đúng 6 cách xen kẽ. Mình viết một đoạn Python nhỏ thử hết cả 6 và ghi lại số dư cuối (chạy thật):

| Thứ tự các bước | Số dư cuối | Luật |
| --- | --- | --- |
| lệnh 1 xem, lệnh 1 trừ, lệnh 2 xem, lệnh 2 trừ | 3 | giữ |
| lệnh 2 xem, lệnh 2 trừ, lệnh 1 xem, lệnh 1 trừ | 2 | giữ |
| lệnh 1 xem, lệnh 2 xem, lệnh 1 trừ, lệnh 2 trừ | −1 | **vỡ** |
| lệnh 1 xem, lệnh 2 xem, lệnh 2 trừ, lệnh 1 trừ | −1 | **vỡ** |
| lệnh 2 xem, lệnh 1 xem, lệnh 1 trừ, lệnh 2 trừ | −1 | **vỡ** |
| lệnh 2 xem, lệnh 1 xem, lệnh 2 trừ, lệnh 1 trừ | −1 | **vỡ** |

Bảng 1. Sáu cách xen kẽ của hai lệnh rút 3 và 4 từ tài khoản có 6. Ở hai dòng đầu, lệnh xem sau thấy không đủ nên không trừ. Kết quả chạy thật.
{: .caption}

Hai dòng đầu là hai cách "chạy lần lượt" mà test thường kiểm. Bốn dòng còn lại đều có chung một điểm: **cả hai lệnh cùng xem số dư trước khi lệnh nào kịp trừ**. Cả hai thấy 6, cả hai thấy đủ, cả hai trừ.

## Race condition: kết quả tuỳ vào ai nhanh hơn

Một lỗi mà kết quả đúng hay sai phụ thuộc vào thứ tự xen kẽ của các việc chạy cùng lúc gọi là **race condition** (điều kiện chạy đua): như hai người chạy đua, ai tới trước quyết định kết quả. Trang Concurrency của Learn TLA+ mô tả đúng kiểu này với hai luồng cùng tăng một bộ đếm: cả hai đọc giá trị 0, cả hai tính 0 + 1, và bộ đếm chỉ tăng một thay vì hai.

Nhìn Bảng 1, bạn có thể nghĩ: bốn trên sáu cách là sai, lỗi này phải lộ ra ngay chứ. Thực tế thì ngược lại. Wayne viết trong trang mở đầu Learn TLA+ rằng race condition như thế này "fundamentally rare" (về bản chất là hiếm), vì chỉ "in very particular orderings of events" (trong những thứ tự sự kiện rất đặc biệt) thì mới có bug. Sáu dòng trong bảng không xảy ra với khả năng ngang nhau. Hai bước của một lệnh thường cách nhau rất ít thời gian, nên lệnh kia gần như không kịp chen vào.

## Thử bằng cách chạy thật: 30.000 lần, không lần nào sai

Để thấy "hiếm" là thế nào, mình chạy đúng đoạn code trên với hai luồng (thread: hai dòng việc chạy song song trong cùng một chương trình Python), mỗi luồng một lệnh rút, lặp 10.000 lần, rồi đếm số lần số dư âm:

```python
import threading

def thu(lan):
    am = 0
    for _ in range(lan):
        tk = {"so_du": 6}
        def rut(tien):
            if tk["so_du"] >= tien:          # xem số dư
                tk["so_du"] -= tien          # trừ tiền
        a = threading.Thread(target=rut, args=(3,))
        b = threading.Thread(target=rut, args=(4,))
        a.start(); b.start(); a.join(); b.join()
        am += tk["so_du"] < 0
    return am

print("số lần âm trên 10000 lần chạy:", thu(10000))
```

Chạy ba lần liền (Python 3.13, Linux):

```text
số lần âm trên 10000 lần chạy: 0
số lần âm trên 10000 lần chạy: 0
số lần âm trên 10000 lần chạy: 0
```

Ba mươi nghìn lần chạy song song thật, không một lần nào âm. Nếu đây là bộ test của bạn, nó xanh. Trên máy khác, phiên bản Python khác hoặc lúc máy bận, con số có thể khác, và đó chính là vấn đề: bạn không điều khiển được nó.

Bây giờ thêm một dòng giữa hai bước, làm bước "xem" chậm đi 1 mili giây, giống như khi số dư phải đọc từ database qua mạng:

```python
            if tk["so_du"] >= tien:          # xem số dư
                time.sleep(0.001)            # chậm một chút, như khi gọi database
                tk["so_du"] -= tien          # trừ tiền
```

Chạy 1.000 lần (và thêm `import time` ở đầu file):

```text
số lần âm trên 1000 lần chạy: 1000
```

Lần nào cũng âm. Code y nguyên, chỉ khe hở giữa hai bước rộng ra. Trên máy bạn khi test, khe hở hẹp; trên server thật lúc đông khách, khe hở có thể rộng. Wayne nhắc trong trang Concurrency rằng với race condition trong code, có khi phải "days or weeks" (vài ngày hay vài tuần) nó mới cắn bạn.

## Model checker không cần may mắn

Chạy thử dựa vào may: thứ tự nào xảy ra thì ta thấy thứ tự đó. Model checker của bài 6 thì không chờ may. Nó đi hết mọi trạng thái tới được, tức là thử **mọi** cách xen kẽ, kể cả những cách hiếm nhất.

Ta chỉ cần viết model. Nhắc lại từ [bài 5]({{ '/ai-coding/formal-methods-bai-5-trang-thai-va-buoc-chuyen/' | relative_url }}): **trạng thái** là tấm ảnh chụp mọi dữ kiện ta quan tâm ở một thời điểm, **bước chuyển** là một việc làm đổi trạng thái. Ở đây trạng thái gồm ba dữ kiện: số dư, việc tiếp theo của lệnh 1, việc tiếp theo của lệnh 2. Việc tiếp theo là `"xem"`, `"trừ"` hoặc `"xong"`. Trạng thái đầu là `(6, "xem", "xem")`.

Ở mỗi trạng thái, **bất kỳ lệnh nào chưa xong** đều có thể đi bước tiếp theo của nó. Chính câu này là cách model nói "hai việc chạy cùng lúc": hàm `buoc_tiep` đưa ra bước của cả lệnh 1 lẫn lệnh 2, và model checker sẽ thử cả hai nhánh.

```python
RUT = (3, 4)                                   # hai lệnh rút, tài khoản có 6
# Trạng thái: (số dư, việc tiếp theo của lệnh 1, việc tiếp theo của lệnh 2)
DAU = (6, "xem", "xem")


def doi(tt, i, viec_moi, du_moi):              # đổi việc của lệnh i và số dư
    viec = list(tt[1:])
    viec[i] = viec_moi
    return (du_moi, *viec)


def buoc_tiep(tt):                             # mỗi lệnh có hai bước rời: xem, rồi trừ
    so_du = tt[0]
    for i, tien in enumerate(RUT):
        if tt[1 + i] == "xem":
            if so_du >= tien:
                yield f"lệnh {i+1} xem số dư: thấy đủ", doi(tt, i, "trừ", so_du)
            else:
                yield f"lệnh {i+1} xem số dư: không đủ, dừng", doi(tt, i, "xong", so_du)
        elif tt[1 + i] == "trừ":
            yield f"lệnh {i+1} trừ {tien}, còn {so_du - tien}", doi(tt, i, "xong", so_du - tien)


def luat(tt):                                  # số dư không bao giờ âm
    return tt[0] >= 0
```

Luật (invariant, điều phải đúng ở mọi trạng thái tới được) chỉ một dòng: số dư không bao giờ âm. Đưa ba thứ này cho hàm `kiem` của bài 6, không sửa chữ nào ở `kiem`:

```python
duong, so = kiem(DAU, buoc_tiep, luat)
print(f"Hai bước rời (đã gặp {so} trạng thái):", *duong, sep="\n  ")
```

```text
Hai bước rời (đã gặp 11 trạng thái):
  lệnh 1 xem số dư: thấy đủ
  lệnh 2 xem số dư: thấy đủ
  lệnh 1 trừ 3, còn 3
  lệnh 2 trừ 4, còn -1
```

Đây là error trace (đường đi tới lỗi) mà máy in ra: đúng dòng thứ ba của Bảng 1, đúng câu chuyện ATM và điện thoại. Lần chạy đầu tiên đã thấy, trong 11 trạng thái, không cần lặp 10.000 lần và không cần gặp may.

1. **Lệnh 1 xem** Số dư 6, thấy đủ để rút 3.
2. **Lệnh 2 xem** Số dư vẫn 6, thấy đủ để rút 4.
3. **Lệnh 1 trừ** Còn 3. Lệnh 2 không xem lại.
4. **Lệnh 2 trừ** Còn −1. Luật vỡ.
{: .flow}

Hình 1. Error trace model checker in ra. Khe hở nằm giữa bước 1 và bước 3 của lệnh 1. Tự vẽ từ kết quả chạy.
{: .caption}

## Atomic: đóng khe hở lại

Cách sửa là làm cho "xem" và "trừ" thành **một bước liền**, không cho việc nào chen vào giữa. Một bước không thể bị chen ngang như vậy gọi là **atomic** (chữ "atom" ngày xưa nghĩa là thứ không chia nhỏ được). Trang Concurrency của Learn TLA+ nói theo chiều ngược lại: tách một bước thành hai là "creating a point of concurrency", tức là tạo ra một chỗ mà việc khác có thể chen vào.

Trong model, ta gộp hai bước thành một:

```python
def buoc_tiep_lien(tt):                        # sửa: xem và trừ liền trong một bước
    so_du = tt[0]
    for i, tien in enumerate(RUT):
        if tt[1 + i] == "xem":
            if so_du >= tien:
                yield f"lệnh {i+1} xem và trừ {tien}, còn {so_du - tien}", doi(tt, i, "xong", so_du - tien)
            else:
                yield f"lệnh {i+1} xem số dư: không đủ, dừng", doi(tt, i, "xong", so_du)
```

Chạy lại với `kiem(DAU, buoc_tiep_lien, luat)`:

```text
Một bước liền: luật luôn giữ (đã duyệt 5 trạng thái)
```

Hai lệnh vẫn chạy cùng lúc, vẫn có thể xen kẽ, nhưng giờ chỉ xen kẽ được *giữa* các lệnh trọn vẹn. Cả 5 trạng thái tới được đều giữ luật.

Model nói "phải liền một bước", còn code thì làm thế nào? Một cách trong Python là dùng khoá (`threading.Lock`): chỉ một luồng được ở trong khối `with khoa:` tại một thời điểm, luồng kia phải chờ tới khi khối đó chạy xong. Mình chạy lại bản chậm 1 mili giây, có thêm khoá:

```python
khoa = threading.Lock()
...
        def rut(tien):
            with khoa:                           # chỉ một lệnh được ở trong khối này
                if tk["so_du"] >= tien:          # xem số dư
                    time.sleep(0.001)            # vẫn chậm như trước
                    tk["so_du"] -= tien          # trừ tiền
```

```text
số lần âm trên 1000 lần chạy: 0
```

Learn TLA+ cũng sửa ví dụ bộ đếm của nó bằng một khoá như vậy. Với database, theo hiểu biết của mình, ý tưởng giống hệt: để database làm "xem và trừ" trong một câu lệnh hoặc một giao dịch, thay vì đọc số dư lên rồi mới ghi xuống. Ta sẽ không đi sâu chuyện đó trong loạt này.

## Cách này không bảo đảm điều gì

- **Model chỉ biết các bước bạn tách ra.** Model của ta coi "trừ tiền" là một bước. Trong code thật, `tk["so_du"] -= tien` có thể gồm đọc, tính, ghi, tức là lại có khe hở bên trong. Model đúng không có nghĩa là code đúng, như bài 5 và bài 6 đã nhắc.
- **Chỉ đúng với số lệnh đã đặt.** Ta kiểm hai lệnh, số dư 6. Ba lệnh, hay số tiền khác, là một model khác, cần chạy lại. Wayne cũng nói model checker luôn chạy trong giới hạn như vậy.
- **Khoá sai chỗ thì vẫn lỗi.** Model nói cần liền một bước, nhưng nếu code đặt `with khoa:` chỉ quanh bước trừ mà không quanh bước xem, khe hở vẫn còn. Model checker không đọc code của bạn.
- **30.000 lần chạy không lỗi không chứng minh gì**, như bài 3 đã nói về test: không tìm thấy lỗi thì chưa phải là không có lỗi. Bài này là ví dụ rõ nhất cho câu đó.

## Nối với coding agent

Race condition là loại lỗi mà coding agent (AI viết code giúp bạn, như Claude Code) dễ bỏ qua cũng như người, vì nhìn từng hàm riêng lẻ thì không thấy gì sai, và test chạy lần lượt thì xanh. Nhận định của mình là đừng hỏi agent "code này có race condition không", mà bắt nó liệt kê khe hở rồi để model checker xét:

```prompt
Đây là hàm xử lý [tên việc] có thể được gọi nhiều lần cùng lúc.
1. Liệt kê từng bước đọc hoặc ghi dữ liệu dùng chung trong hàm, theo thứ tự.
   Đánh dấu mỗi chỗ giữa hai bước mà một lần gọi khác có thể chen vào.
2. Viết model Python gồm DAU, buoc_tiep, luat theo kiểu bài 7 cho 2 lần gọi cùng lúc,
   mỗi bước ở mục 1 là một bước chuyển riêng. Luật: [điều phải luôn đúng, bằng lời].
3. Chạy hàm kiem (tôi dán kèm) và in error trace thành lời.
4. Nếu có lỗi, đề xuất cách gộp các bước thành một bước liền trong model, chạy lại,
   rồi mới nói code cần đổi thế nào. Không sửa luat.
```

Phần bạn cần đọc kỹ là danh sách ở bước 1: agent tách bước thiếu thì model cũng thiếu khe hở.

## Tóm lại

- Khi nhiều việc chạy cùng lúc, các bước của chúng **xen kẽ** theo thứ tự ta không chọn được. Code đúng khi chạy một mình có thể sai ở một vài cách xen kẽ.
- Lỗi phụ thuộc vào thứ tự xen kẽ là **race condition**. Nó hiếm khi lộ ra khi chạy thử (30.000 lần không thấy), nhưng model checker đi hết mọi cách xen kẽ nên tìm ra ngay.
- Sửa bằng cách làm cho các bước liên quan thành **atomic**, liền một bước không ai chen vào được, ví dụ bằng khoá.

## Tự kiểm tra

Thử trả lời trước khi xem đáp án ở dưới.

1. Nếu tài khoản có 10 thay vì 6, model checker có tìm ra lỗi không?
2. Trong `buoc_tiep`, dòng nào là chỗ cho phép "hai việc chạy cùng lúc"?
3. Một đồng nghiệp nói: "Mình chạy bộ test song song 1 triệu lần không thấy âm, vậy là ổn." Bạn trả lời thế nào?

**Đáp án**

1. Không. 3 + 4 = 7, không vượt 10, nên dù cả hai cùng thấy đủ thì số dư cuối vẫn là 3. Luật giữ với số dư này, nhưng như vậy chỉ nói về số dư 10; đó là lý do phải chọn giới hạn cẩn thận.
2. Vòng `for i, tien in enumerate(RUT)`: ở mỗi trạng thái nó đưa ra bước tiếp theo của *mọi* lệnh chưa xong, nên model checker thử cả nhánh lệnh 1 đi trước lẫn nhánh lệnh 2 đi trước.
3. Chạy nhiều lần chỉ cho thấy những thứ tự đã tình cờ xảy ra trên máy đó. Lúc server chậm hơn, khe hở rộng ra và lỗi có thể xuất hiện mọi lần, như bản chậm 1 mili giây. Muốn chắc về mọi thứ tự thì cần kiểm mọi thứ tự, như model checker.

Bài 8 sẽ viết lại đúng bài toán rút tiền này bằng một công cụ thật, TLA+, đặt cạnh bản Python từng phần, để thấy công cụ chuyên dụng cho thêm được gì so với 30 dòng của ta.

## Checklist thực hành

- [ ] Chạy đoạn model và hàm `kiem` của bài 6, đối chiếu error trace với Hình 1.
- [ ] Đổi số dư đầu thành 7, rồi 10, và xem model checker nói gì (gợi ý: đối chiếu với câu 1 phần tự kiểm tra).
- [ ] Thêm lệnh rút thứ ba (`RUT = (3, 4, 2)`, trạng thái có bốn dữ kiện) và xem số trạng thái tăng thế nào.
- [ ] Chạy bản thử bằng luồng, có và không có `time.sleep(0.001)`, rồi thêm khoá và chạy lại.
- [ ] Tìm trong code của bạn một hàm "đọc rồi ghi" dữ liệu dùng chung (số lượng tồn kho, lượt đặt chỗ, bộ đếm) và tự hỏi: nếu hai lần gọi chen vào giữa nhau thì sao?
