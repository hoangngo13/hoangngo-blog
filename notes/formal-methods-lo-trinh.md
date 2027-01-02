# Lộ trình loạt bài "Formal methods từ đầu" (mục AI Coding)

Chủ blog yêu cầu ngày 2026-12-27: cần bài nền tảng về formal methods và formal verification, đi từ đơn giản tới phức tạp, vì gần như chưa biết gì về hai khái niệm này.

**Cách dùng file này:** mỗi ngày viết bài có số nhỏ nhất còn ghi `chưa viết`. Mỗi bài chỉ được dùng khái niệm đã dạy ở các bài trước nó. Thứ tự là một chuỗi phụ thuộc, đừng đảo.

Trạng thái: `chưa viết` → `chờ duyệt` (đã có bản nháp) → `đã đăng`. Người duyệt đổi sang `đã đăng` khi đẩy bài lên `main`.

## Bảng trạng thái

| Bài | Tên tạm | Chặng | Cần đã đọc | Trạng thái |
|---|---|---|---|---|
| 1 | Test xanh hết mà vẫn sai | A | không | đã đăng (27/12) |
| 2 | Viết spec: nói cho máy hiểu thế nào là đúng | A | 1 | đã đăng (28/12) |
| 3 | Để máy tự nghĩ ra test: property-based testing | A | 2 | đã đăng (29/12) |
| 4 | Sáu ký hiệu logic đủ để đọc một spec | A | 2, 3 | đã đăng (30/12) |
| 5 | Hệ thống là các trạng thái và bước chuyển | B | 4 | đã đăng (31/12) |
| 6 | Tự viết một model checker 30 dòng | B | 5 | đã đăng (01/01) |
| 7 | Hai việc cùng lúc: bug mà test hiếm khi thấy | B | 6 | đã đăng (02/01) |
| 8 | TLA+ lần đầu: viết lại bài 7 bằng công cụ thật | B | 4, 7 | chưa viết |
| 9 | "Không bao giờ xấu" và "rồi sẽ tốt": safety và liveness | B | 8 | chưa viết |
| 10 | Khi không đếm hết được: chứng minh là gì | C | 6 | chưa viết |
| 11 | SMT solver: nhờ máy đi tìm trường hợp sai | C | 4, 10 | chưa viết |
| 12 | Dafny lần đầu: hàm đi kèm hợp đồng | C | 2, 11 | chưa viết |
| 13 | Loop invariant: chứng minh một vòng lặp | C | 10, 12 | chưa viết |
| 14 | Lean lần đầu: đọc và viết một chứng minh nhỏ | C | 10, 13 | chưa viết |
| 15 | Chọn công cụ nào, và khi nào thì đừng dùng | D | 1 đến 14 | chưa viết |
| 16 | Làm việc với coding agent: người giữ spec, máy giữ luật | D | 15 | chưa viết |

Các chặng:

- **A. Ý tưởng, chỉ cần Python** (1 đến 4). Bài 3 là lần đầu cài thêm một thư viện.
- **B. Hệ thống có nhiều bước** (5 đến 9). Bài 5 đến 7 vẫn chỉ cần Python. **Bài 8 là chỗ chuyển sang công cụ chuyên dụng.**
- **C. Chứng minh** (10 đến 14). Bài 10 không cần công cụ, từ bài 11 mỗi bài một công cụ.
- **D. Mang về dùng** (15, 16). Bài 16 dẫn tới bài 27/12 "Cho agent viết chứng minh hình thức", lúc này người đọc đã đủ nền để hiểu.

**Nối với coding agent:** bài nào cũng có một đoạn ngắn hoặc một prompt nhỏ để thử với Claude Code, chỉ dùng điều vừa học. Bài 16 mới nói trọn vẹn.

**Vì sao thứ tự này:** đi từ test (thứ người đọc đã biết) sang tính chất, rồi mô hình, rồi mới tới chứng minh. Môn Logic for Systems ở Brown đi như vậy và giải thích lý do trong bài báo của họ (nguồn G2). Learn TLA+ cũng dạy concurrency và invariant trước, để tính chất theo thời gian lại sau (nguồn T2). Dafny dạy precondition, postcondition trước loop invariant (nguồn D1).

## Chi tiết từng bài

Mã nguồn trong ngoặc trỏ tới danh sách ở dưới. "Ví dụ" có file kèm theo thì code đã được chạy thử.

### 1. Test xanh hết mà vẫn sai
- **Trả lời:** formal methods và formal verification là gì, khác test ở đâu?
- **Khái niệm mới:** spec, formal verification, formal methods.
- **Ví dụ:** hàm tính giờ ca làm `abs(ket_thuc - bat_dau)`, qua 3 test, sai 264 trên 576 ca. Kiểm bằng vòng lặp hết mọi ca.
- **Nguồn:** G1, G3, G4, A1.

### 2. Viết spec: nói cho máy hiểu thế nào là đúng
- **Trả lời:** làm sao viết một spec không thiếu ý?
- **Khái niệm mới:** precondition (điều phải đúng trước khi gọi), postcondition (điều phải đúng sau khi chạy), spec thiếu ý.
- **Đã biết:** spec là gì.
- **Ví dụ:** hàm sắp xếp. Spec "kết quả tăng dần" cho qua cả hàm luôn trả về danh sách rỗng (ví dụ của Wayne, G1). Thêm ý "giữ nguyên các phần tử". Nhắc lại ca 8 giờ đến 8 giờ của bài 1 cho precondition.
- **Bài tập:** viết spec bằng lời cho hàm chia tiền một hoá đơn.
- **Nguồn:** G1, G3, G5, D1 (phần precondition, postcondition).

### 3. Để máy tự nghĩ ra test: property-based testing
- **Trả lời:** đầu vào nhiều vô hạn thì làm gì trước khi nghĩ tới chứng minh?
- **Khái niệm mới:** property (tính chất), counterexample (phản ví dụ). Nói rõ: không tìm thấy lỗi thì chưa phải là chứng minh.
- **Ví dụ:** `notes/formal-methods-vi-du/bai-03.py`, hàm sắp xếp làm mất số trùng, Hypothesis tìm ra `[0, 0]`.
- **Nguồn:** G4, P1.

### 4. Sáu ký hiệu logic đủ để đọc một spec
- **Trả lời:** ∧ ∨ ¬ ⇒ ∀ ∃ đọc thành lời thế nào?
- **Khái niệm mới:** sáu ký hiệu, mỗi cái có câu tiếng Việt và dòng Python tương ứng (`and`, `or`, `not`, `not a or b`, `all`, `any`). Khó nhất là ⇒: vế trước sai thì cả câu coi như đúng.
- **Ví dụ:** viết lại spec sắp xếp của bài 2 từng bước, từ lời sang Python sang ký hiệu, rồi đọc ngược lại.
- **Nguồn:** T3 (phần `\A`, `\E`, `=>`), G4, D1 (phần quantifier).

### 5. Hệ thống là các trạng thái và bước chuyển
- **Trả lời:** thứ có nhiều bước, như một đơn hàng, thì viết spec ra sao?
- **Khái niệm mới:** state (trạng thái), transition (bước chuyển), model (bản mô tả đơn giản của hệ thống), invariant (điều phải đúng ở mọi trạng thái).
- **Ví dụ:** đơn hàng với ba dữ kiện: đã trả tiền, đã giao, đã huỷ. Vẽ trên giấy trước. Dùng phần `buoc_tiep` và `luat` trong `bai-06.py`.
- **Nguồn:** F1, T3.

### 6. Tự viết một model checker 30 dòng
- **Trả lời:** máy đi hết mọi trạng thái bằng cách nào?
- **Khái niệm mới:** model checker, trạng thái tới được, error trace (đường đi tới lỗi). Nhắc trước chuyện số trạng thái tăng rất nhanh.
- **Ví dụ:** `bai-06.py`. Kết quả: trả tiền → huỷ và hoàn tiền → giao hàng.
- **Nguồn:** T1, F1.

### 7. Hai việc cùng lúc: bug mà test hiếm khi thấy
- **Trả lời:** vì sao code đúng khi chạy một mình lại sai khi chạy song song?
- **Khái niệm mới:** xen kẽ (interleaving), race condition, atomic (liền một bước).
- **Ví dụ:** `bai-07.py`, hai lệnh rút 3 và 4 từ tài khoản có 6, còn −1. Phỏng theo ví dụ chuyển tiền của Learn TLA+ (T1), nhớ ghi nguồn.
- **Nguồn:** T1, T4.

### 8. TLA+ lần đầu: viết lại bài 7 bằng công cụ thật
- **Trả lời:** công cụ thật trông thế nào, cho thêm được gì so với 30 dòng Python?
- **Khái niệm mới:** TLA+, PlusCal, TLC. Chỉ dạy đủ cú pháp cho đúng ví dụ này, đặt cạnh bản Python từng phần.
- **Ví dụ:** `bai-08/`, cùng bài toán rút tiền của bài 7. TLC tìm ra đúng đường đi mà 30 dòng Python đã tìm: cả hai lệnh cùng xem số dư, rồi cùng trừ, còn −1. Bản sửa (`RutTienSua.tla`) chỉ bỏ một nhãn, để xem và trừ thành một bước, và không còn lỗi.
- **Nguồn:** T1, T2, T3, T4, A1.

### 9. "Không bao giờ xấu" và "rồi sẽ tốt": safety và liveness
- **Trả lời:** hệ thống đứng im thì không làm gì sai, nhưng có đúng không?
- **Khái niệm mới:** safety, liveness, fairness (chỉ mức yếu, giải thích bằng lời).
- **Ví dụ:** `bai-09/`, lệnh rút tiền phải có lúc xong. Luật "không âm" vẫn giữ, nhưng TLC chỉ ra một lượt chạy trong đó một lệnh xong rồi hệ thống đứng im mãi (`Stuttering`). Thêm chữ `fair` trước `process` thì qua.
- **Nguồn:** T5, T6, F3.

### 10. Khi không đếm hết được: chứng minh là gì
- **Trả lời:** làm sao biết chắc về vô số trường hợp mà không thử từng cái?
- **Khái niệm mới:** chứng minh, quy nạp hai bước (lúc đầu đúng; đang đúng thì bước sau vẫn đúng), invariant tự giữ được (inductive).
- **Ví dụ:** tài khoản nạp và rút số tiền bất kỳ, vô hạn trạng thái, luật "không âm". Mở đầu bằng hàng domino.
- **Nguồn:** F1 (phần induction), F2.

### 11. SMT solver: nhờ máy đi tìm trường hợp sai
- **Trả lời:** có cách nào để máy lập luận hộ, không cần thử từng số?
- **Khái niệm mới:** SMT solver, câu hỏi ngược ("có trường hợp nào làm spec sai không?"), `unsat` nghĩa là không có.
- **Ví dụ:** `bai-11.py`: hàm giờ ca làm của bài 1, rồi lỗi `(low + high) / 2` của tìm kiếm nhị phân (B1).
- **Nguồn:** S1, S2, B1, F2.

### 12. Dafny lần đầu: hàm đi kèm hợp đồng
- **Trả lời:** ngôn ngữ lập trình có sẵn spec thì viết code ra sao?
- **Khái niệm mới:** `requires`, `ensures` (chính là precondition, postcondition của bài 2), kiểm lúc biên dịch.
- **Ví dụ:** hàm giờ ca làm thêm lần nữa, trong `bai-12/`. Bản đúng: Dafny xác nhận. Bản lỗi của bài 1: Dafny từ chối và chỉ đúng dòng `ensures` không giữ được, không cần test nào.
- **Nguồn:** D1.

### 13. Loop invariant: chứng minh một vòng lặp
- **Trả lời:** vì sao Dafny không tự hiểu vòng lặp, và ta phải nói thêm gì?
- **Khái niệm mới:** loop invariant (quy nạp của bài 10, áp vào vòng lặp), chứng minh vòng lặp dừng.
- **Ví dụ:** `bai-13/`, tìm số lớn nhất trong mảng. Bỏ hết `invariant` thì cùng đoạn code đúng ấy lại không chứng minh được (2 lỗi); thêm ba dòng `invariant` thì qua.
- **Nguồn:** D1.

### 14. Lean lần đầu: đọc và viết một chứng minh nhỏ
- **Trả lời:** khi máy không tự chứng minh được thì người và máy chia việc thế nào?
- **Khái niệm mới:** proof assistant, tactic (bước chứng minh), bộ kiểm chứng minh.
- **Ví dụ:** `bai-14/`, hai số chẵn cộng lại là số chẵn (đã nhắc ở bài 1), rồi hàm giờ ca làm. Thử chứng minh điều sai "hai số lẻ cộng lại là số lẻ" thì Lean từ chối.
- **Nguồn:** L1, L2.

### 15. Chọn công cụ nào, và khi nào thì đừng dùng
- **Trả lời:** việc của mình hợp với công cụ nào, có đáng công không?
- **Khái niệm mới:** khoảng cách giữa model và code, giữa spec và ý định. Còn lại là ôn và so sánh các công cụ đã học.
- **Ví dụ:** cây quyết định và bảng so sánh. Chi phí thật: seL4 (K1), cách AWS dùng nhiều mức khác nhau (A2).
- **Nguồn:** G3, G5, G6, A1, A2, K1.

### 16. Làm việc với coding agent: người giữ spec, máy giữ luật
- **Trả lời:** giao việc gì cho agent, giữ lại việc gì?
- **Khái niệm mới:** quy trình spec bằng lời → duyệt → model hoặc chứng minh → cố tình phá để thử → test trên code thật.
- **Ví dụ:** làm trọn một vòng với đơn hàng của bài 5.
- **Nguồn:** K1, W1, và các nguồn đã đọc cho bài 27/12 trong `thuc-chien-nguon.md`.

### Sau bài 16, nếu người đọc muốn đi tiếp
Alloy (quan hệ, phân quyền), P và Quint, Kani cho Rust, deterministic simulation testing. Không nằm trong chuỗi chính vì không bài nào ở trên cần tới.

## Nguồn đã mở, ngày 2026-12-27

Dấu ✔ là đã đọc nguyên văn. Các nguồn khác mới đọc qua bản tóm lược của công cụ: **mở lại trang gốc trước khi trích số liệu hay câu chữ.**

- G1 ✔ Hillel Wayne, "A Very Brief Intro to Formal Methods (aka my job)", 06/04/2020. https://buttondown.com/hillelwayne/archive/a-very-brief-intro-to-formal-methods-aka-my-job
- G2 "Logic for Systems", bài báo về cách dạy của môn học, Tim Nelson và cộng sự. https://tnelson.github.io/publications/lfs-edu-column.pdf
- G3 ✔ Hillel Wayne, "10 Misconceptions about Formal Methods", 05/07/2021. https://buttondown.com/hillelwayne/archive/10-misconceptions-about-formal-methods
- G4 ✔ Tim Nelson, "From Tests to Properties", sách Logic for Systems 2026. https://forge-fm.github.io/book/2026/chapters/properties/pbt.html
- G5 Hillel Wayne, "Why Don't People Use Formal Methods?", 21/01/2019. https://www.hillelwayne.com/post/why-dont-people-use-formal-methods/
- G6 Hillel Wayne, "Using Formal Methods at Work", 11/03/2019. https://hillelwayne.com/post/using-formal-methods/
- P1 Hypothesis, "Introduction to Hypothesis" (tài liệu chính thức). https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html
- F1 Logic for Systems, "Transitions, Traces, and Verification". https://forge-fm.github.io/book/2026/chapters/ttt/ttt_games.html
- F2 Logic for Systems, "Counterexamples to Induction". https://forge-fm.github.io/book/2026/chapters/inductive/bsearch.html
- F3 Logic for Systems, "Liveness and Lassos". https://forge-fm.github.io/book/2026/chapters/temporal/liveness_and_lassos.html
- T1 Learn TLA+, "Conceptual Overview". https://learntla.com/intro/conceptual-overview.html
- T2 Learn TLA+, mục lục phần Core. https://learntla.com/core/index.html
- T3 Learn TLA+, "Writing an Invariant". https://learntla.com/core/invariants.html
- T4 Learn TLA+, "Concurrency". https://learntla.com/core/concurrency.html
- T5 Learn TLA+, "Temporal Properties". https://learntla.com/core/temporal-logic.html
- T6 Hillel Wayne, "Safety and Liveness Properties", 30/11/2020. https://buttondown.com/hillelwayne/archive/safety-and-liveness-properties/
- S1 Logic for Systems, "Satisfiability Modulo Theories (SMT)". https://forge-fm.github.io/book/2026/chapters/solvers/smt.html
- S2 Z3 Guide. https://microsoft.github.io/z3guide/docs/logic/intro
- B1 Joshua Bloch, "Nearly All Binary Searches and Mergesorts are Broken", 02/06/2006. https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/
- D1 "Getting Started with Dafny: A Guide" (hướng dẫn chính thức). https://dafny.org/dafny/OnlineTutorial/guide
- L1 "Theorem Proving in Lean 4", Introduction. https://lean-lang.org/theorem_proving_in_lean4/Introduction.html
- L2 "Learning Lean 4", trang gợi ý tài liệu cho người mới. https://leanprover-community.github.io/learn
- A1 ✔ Leslie Lamport, bản rút gọn của "How Amazon Web Services Uses Formal Methods" (Newcombe và cộng sự, CACM 04/2015). https://lamport.azurewebsites.net/tla/amazon-excerpt.html
- A2 Marc Brooker, Ankush Desai, "Systems Correctness Practices at AWS", ACM Queue 22(6). https://queue.acm.org/detail.cfm?id=3712057
- K1 Martin Kleppmann, "Prediction: AI will make formal verification go mainstream", 08/12/2025. https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html
- W1 The Pragmatic Engineer, "Formal methods with Hillel Wayne", 29/07/2026 (phần ghi chú của tập podcast; chưa nghe, chưa đọc bản chép lời). https://newsletter.pragmaticengineer.com/p/formal-methods-with-hillel-wayne

## Quy tắc viết cho loạt bài

Áp dụng thêm vào các quy tắc của mục AI Coding trong `CLAUDE.md`.

1. **Người đọc là người mới hoàn toàn.** Biết lập trình cơ bản, chưa từng nghe các thuật ngữ này, và không còn nhớ nhiều toán.
2. **Chuyện đời thường trước, thuật ngữ sau.** Mở bằng một tình huống cụ thể, để người đọc thấy vấn đề rồi mới đặt tên cho nó.
3. **Mỗi thuật ngữ được giải thích ngay lần đầu xuất hiện trong bài**, kể cả khi bài trước đã nói (nhắc lại nửa câu kèm link tới bài đó).
4. **Mỗi bài tối đa ba, bốn khái niệm mới.** Nhiều hơn thì cắt bớt. Không nhắc tên công cụ chưa học trừ khi thật cần.
5. **Ký hiệu chỉ dùng từ bài 4**, và luôn có câu đọc thành lời ngay bên cạnh.
6. **Một ví dụ nhỏ làm trọn từ đầu tới cuối.** Ưu tiên dùng lại ví dụ của các bài trước khi học công cụ mới, để chỉ có một thứ lạ.
7. **Code phải được chạy thật.** Kết quả in ra trong bài là kết quả thật. Nếu lần viết đó không cài được công cụ thì dùng ví dụ đã chạy sẵn trong `notes/formal-methods-vi-du/`, hoặc nói rõ trong bài là chưa chạy. Không bịa kết quả.
8. **Nói rõ mặt trái.** Mỗi bài có một đoạn: cách này không bảo đảm điều gì.
9. **Một đoạn ngắn nối với coding agent**, chỉ dùng điều vừa học.
10. **Cuối bài, theo thứ tự:** `## Tóm lại` (3 ý), `## Tự kiểm tra` (3 câu kèm đáp án ngắn), `## Checklist thực hành`.
11. **Không giả định người đọc đã xem bài 27/12** "Cho agent viết chứng minh hình thức". Chỉ dẫn tới nó ở bài 16.
12. **Đọc lại lần cuối như người chưa từng nghe gì:** gạch chân mọi từ lạ, từ nào chưa được giải thích trước đó thì giải thích hoặc bỏ.

### Đặt tên và front matter
- Tiêu đề: `Formal methods từ đầu, bài N: <tên>`. Giữ đúng từng chữ phần đầu, vì trang danh sách cắt phần đó đi để hiện tên bài.
- File: `_thucchien/YYYY-MM-DD-formal-methods-bai-N-<slug>.md`.
- Ngoài front matter thường của mục, thêm đúng hai dòng: `series: "Formal methods từ đầu"` và `series_order: N` (số, không có ngoặc kép).
- Có hai dòng đó thì blog tự nối bài trước, bài sau theo số, và tự thêm bài vào khung "Đọc theo thứ tự" ở đầu trang `/ai-coding/`. Không cần viết link bài trước, bài sau bằng tay.
- Ở `sources`, nguồn đầu tiên là nguồn chính. Chỉ ghi nguồn thật sự đã dùng trong bài.

## Ví dụ đã chạy sẵn

- Ví dụ của các bài 1, 3, 5 đến 9 và 11 đến 14 đã chạy thật ngày 2026-12-27. Code, kết quả, phiên bản và lệnh chạy ở `notes/formal-methods-vi-du/` (đọc `README.md` trong đó trước).
- Lượt viết hằng ngày **không cần cài gì**: chép code và kết quả từ thư mục đó. Đổi ví dụ mà không chạy lại được thì đừng đưa vào bài.
- Phần "cài đặt" trong bài 8, 12, 14: đọc trang cài đặt chính thức vào hôm viết rồi tóm lại, vì cách cài thay đổi theo phiên bản.
- Bài 2, 4, 10, 15, 16 không có file sẵn. Bài 2, 4 chỉ cần Python thường, chạy được ngay trong lượt viết.
