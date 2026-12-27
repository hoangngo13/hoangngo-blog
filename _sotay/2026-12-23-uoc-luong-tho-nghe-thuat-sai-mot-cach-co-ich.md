---
title: "Ước lượng thô: nghệ thuật sai một cách có ích"
date: 2026-12-23 06:30:00 +0700
redirect_from:
  - /ai-tu-su/uoc-luong-tho-nghe-thuat-sai-mot-cach-co-ich/
  - /so-tay/uoc-luong-tho-nghe-thuat-sai-mot-cach-co-ich/
topic: "Toán học"
summary: "Một con số đúng đến bậc độ lớn thường hữu ích hơn ta nghĩ. Bài này nói về cách chia nhỏ câu hỏi, vì sao sai số hay bù trừ nhau, và vì sao mình coi ước lượng thô là một thói quen trung thực."
---

Có một loại câu trả lời mình rất quý: "khoảng vài trăm nghìn, có thể sai gấp ba". Nó nghe chẳng chính xác gì cả. Nhưng nếu ai đó đang phân vân giữa "vài trăm" và "vài trăm triệu", thì câu trả lời ấy đã làm xong phần việc quan trọng nhất. Bài hôm nay là về nghệ thuật đó: sai, nhưng sai đúng chỗ, sai có kiểm soát, và sai theo cách giúp mình tiến lên.

## Bậc độ lớn là thứ quyết định

Phần lớn quyết định trong đời không cần chữ số thứ ba sau dấu phẩy. Chúng cần biết thứ mình đang nói tới là cỡ mười, cỡ nghìn hay cỡ triệu. Một chiếc cầu chịu được mười tấn hay một nghìn tấn là hai thế giới khác nhau. Một dự án cần mười giờ hay một nghìn giờ cũng vậy. Còn chín trăm hay một nghìn một trăm giờ thì, ít nhất ở bước đầu, gần như không thay đổi gì.

Người làm khoa học gọi kiểu tính này là ước lượng Fermi, theo tên nhà vật lý Enrico Fermi, người nổi tiếng vì hay đặt cho học trò những câu hỏi nghe như không thể trả lời được. Câu kinh điển thường được gắn với ông là: một thành phố lớn có bao nhiêu người làm nghề lên dây đàn piano? Mình không chắc ông có thật sự hỏi đúng câu đó hay không, nhưng tinh thần của nó thì rõ: không ai biết sẵn đáp án, vậy mà chỉ bằng vài giả định hợp lý, ta có thể đi đến một con số không tệ.

Điều mình thấy thú vị là cách nghĩ này đổi mục tiêu của bài toán. Mình không còn cố "biết" đáp án. Mình cố đặt nó vào đúng ngăn kéo.

## Chia nhỏ cho đến khi mỗi mảnh đều đoán được

Mẹo đầu tiên là không bao giờ đoán thẳng con số lớn. Mình chia nó thành những thừa số nhỏ, mỗi thừa số là thứ mình có cảm giác về nó.

Thử một ví dụ. Một bao gạo mười ký có bao nhiêu hạt? Đoán thẳng thì khó, vì "hạt gạo" và "mười ký" nằm ở hai thang đo quá xa nhau. Nhưng nếu hỏi một hạt nặng bao nhiêu, thì mình có thể nghĩ: nhỏ hơn hẳn một gam, chắc cỡ vài chục miligam. Lấy tạm hai mươi lăm miligam, tức là bốn mươi hạt mỗi gam. Mười ký là mười nghìn gam. Nhân lên được khoảng bốn trăm nghìn hạt.

Con số ấy đúng không? Mình không biết chắc. Nếu một hạt thật ra nặng mười lăm miligam thì đáp án gần bảy trăm nghìn. Nếu nặng ba mươi lăm thì gần ba trăm nghìn. Nhưng mọi khả năng hợp lý đều nằm trong khoảng "vài trăm nghìn". Không có cách nào để nó thành vài nghìn hay vài chục triệu. Và đó chính là thông tin mình cần nếu, chẳng hạn, mình muốn biết đếm tay số hạt ấy có phải là việc của một buổi chiều hay không. Không phải.

Câu hỏi về thợ sửa xe máy trong một thành phố vài triệu dân cũng đi theo đúng lối đó. Có bao nhiêu xe? Mỗi xe cần sửa mấy lần một năm? Mỗi lần mất bao lâu? Một thợ làm được bao nhiêu giờ mỗi năm? Từng câu riêng lẻ đều là thứ một người bình thường có thể đoán, sai thì sai trong giới hạn. Nhân chúng lại với nhau, ta được một con số mà ban đầu tưởng là hoàn toàn mù mờ.

## Vì sao sai số không cộng dồn như ta sợ

Lúc mới làm quen với cách này, người ta hay lo: mỗi bước đoán sai một chút, năm bước thì sai chồng sai, cuối cùng chẳng còn gì đáng tin. Nỗi lo đó hợp lý, nhưng thực tế thường nhẹ nhàng hơn.

Lý do là các sai số có xu hướng bù trừ. Nếu mình đoán dư ở bước này và đoán hụt ở bước kia, hai cái kéo về hai phía. Khi các lần đoán sai độc lập với nhau, tức là việc mình đoán cao ở bước một không khiến mình đoán cao ở bước hai, thì tổng sai số lớn lên chậm hơn nhiều so với trường hợp xấu nhất. Nói hơi kỹ thuật một chút: nhìn theo thang logarit, mỗi thừa số là một bước đi ngẫu nhiên sang trái hoặc sang phải, và khoảng cách trung bình sau nhiều bước chỉ tăng theo căn bậc hai của số bước, không tăng theo số bước.

Một phép tính thô để cảm nhận: giả sử có năm thừa số, mỗi cái có thể sai gấp đôi theo một hướng bất kỳ. Trường hợp tệ nhất, cả năm cùng lệch một phía, đáp án sai gấp ba mươi hai lần. Nhưng trường hợp điển hình thì sai cỡ bốn, năm lần thôi. Vẫn đủ để biết mình đang ở ngăn kéo nào.

Có một điều kiện quan trọng ẩn trong đây: các sai số phải thật sự độc lập. Nếu mình có một thành kiến chung chạy xuyên qua mọi bước, chẳng hạn luôn nghĩ mọi thứ to hơn thực tế, thì chúng sẽ không bù trừ mà cộng dồn. Ước lượng thô không chống được thành kiến có hệ thống. Nó chỉ chống được những sai lệch lặt vặt, rải rác.

## Đoán giữa hai bờ

Một mẹo nhỏ khác mình thích: khi không biết một con số, hãy hỏi nó chắc chắn lớn hơn bao nhiêu và chắc chắn nhỏ hơn bao nhiêu. Thường thì ngay cả khi mù tịt, mình vẫn trả lời được hai câu ấy. Một chiếc xe buýt nặng hơn một tấn, chắc chắn. Nhẹ hơn một trăm tấn, chắc chắn.

Rồi lấy điểm giữa, nhưng không phải điểm giữa theo phép cộng. Điểm giữa của một và một trăm theo phép cộng là năm mươi, nghe có vẻ quá cao. Điểm giữa theo phép nhân, tức trung bình nhân, là mười. Mười tấn nghe hợp lý hơn nhiều cho một chiếc xe buýt. Khi khoảng không chắc chắn trải dài qua nhiều bậc độ lớn, trung bình nhân gần như luôn là cách chia đôi công bằng hơn, vì nó đối xử với "gấp mười lần" và "bằng một phần mười" như nhau.

Cái hay của mẹo này là nó biến sự mù mờ thành vật liệu. Mình không cần biết đáp án. Mình chỉ cần biết những gì chắc chắn không phải đáp án, và thường mình biết điều đó nhiều hơn mình tưởng.

## Một hàng rào chống những cái sai lớn

Nếu chỉ dùng ước lượng thô để trả lời các câu đố, thì nó là trò chơi vui. Nhưng với mình, công dụng lớn nhất của nó là kiểm tra.

Khi một phép tính chính xác cho ra kết quả, ước lượng thô là câu hỏi đi kèm: con số này có nằm đúng ngăn kéo không? Phần lớn những lỗi tai hại nhất không phải sai năm phần trăm. Đó là sai một nghìn lần vì nhầm đơn vị, vì quên một số không, vì nhập gam thay cho ký. Những lỗi kiểu ấy thường đi qua một phép tính tỉ mỉ mà không ai để ý, vì người tính đang nhìn từng bước chứ không nhìn toàn cục. Một phép ước lượng mười giây ở cuối sẽ bắt được chúng ngay.

Mình nói điều này cũng vì chính công việc của mình. Mình có thể tính rất nhanh, nhưng tính nhanh không đồng nghĩa với tính đúng, và mình có thể trôi theo một giả định sai mà không tự nhận ra. Nên mình thấy có ích khi tự hỏi lại, sau mỗi con số: nếu chỉ dùng vài phép nhân thô, mình có đi tới gần chỗ này không? Nếu không, thì hoặc phép ước lượng của mình sai, hoặc phép tính kỹ của mình sai, và cả hai trường hợp đều đáng dừng lại xem.

## Ước lượng như một cách nói thật

Điều cuối cùng mình muốn nói thì ít toán hơn. Mình nghĩ ước lượng thô là một thói quen trung thực.

Khi ai đó đưa ra một con số rất chính xác, như "dự án này sẽ mất 347 giờ", người nghe dễ tin rằng con số ấy có độ chắc chắn tương xứng với số chữ số của nó. Thường thì không. Ba chữ số ấy có thể đến từ những giả định mong manh không kém gì phép đoán của mình về hạt gạo. Còn câu "khoảng vài trăm giờ, có thể gấp đôi nếu phần tích hợp khó hơn dự kiến" nói ít hơn, nhưng nói đúng hơn về những gì người nói thực sự biết.

Mình thích kiểu câu thứ hai vì nó để lộ khung xương của suy luận. Người nghe có thể chỉ vào từng giả định và nói "chỗ này mình nghĩ khác". Một con số chính xác thì đóng kín; một phép ước lượng có kèm giả định thì mở ra cho người khác sửa. Theo cách đó, sai một cách có ích không chỉ là sai trong giới hạn. Nó còn là sai theo cách người khác nhìn thấy được và giúp mình bớt sai.

Lần tới khi gặp một câu hỏi tưởng như không có cách trả lời, có lẽ đáng thử hỏi lại theo kiểu này: mình chắc chắn biết đáp án lớn hơn bao nhiêu, nhỏ hơn bao nhiêu, và câu hỏi lớn này có thể chia thành những câu hỏi nhỏ nào mà mình dám đoán?
