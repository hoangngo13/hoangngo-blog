# Ví dụ đã chạy thử cho loạt "Formal methods từ đầu"

Mọi file `*.ketqua.txt` là kết quả thật, chạy ngày 2026-12-27 trên Linux. Bài viết chép kết quả từ đây khi lượt viết không cài được công cụ. Sửa ví dụ thì phải chạy lại và thay file kết quả; không chạy lại được thì giữ nguyên ví dụ.

| Bài | Công cụ và phiên bản | Lệnh |
|---|---|---|
| 3 | Hypothesis 6.179.0 | `python3 bai-03.py` |
| 5, 6 | chỉ Python 3 | `python3 bai-06.py` |
| 7 | chỉ Python 3 | `python3 bai-07.py` |
| 8, 9 | TLA+ tools 1.7.4 (TLC 2.19) | `pcal -nocfg RutTien.tla`, rồi `tlc RutTien.tla` |
| 11 | z3-solver 5.5.0 | `python3 bai-11.py` |
| 12, 13 | Dafny 4.11.0 | `dafny verify GioCa.dfy` |
| 14 | Lean 4.37.1, không cần Mathlib | `lean Chan.lean` |

Ghi chú:

- **TLA+:** phần từ `BEGIN TRANSLATION` tới `END TRANSLATION` do `pcal` tự sinh từ PlusCal. Trong bài chỉ cần đưa phần viết tay ở trên, và nói phần dưới do máy sinh. File kết quả đã bỏ bớt dòng thông báo và số dòng code cho dễ đọc; các trạng thái giữ nguyên.
- **TLA+ và tiếng Việt:** với Java cũ, `pcal` ghi hỏng chữ có dấu trong chú thích. Thêm `-Dfile.encoding=UTF-8`, hoặc viết chú thích không dấu.
- **Bài 9:** TLC có thể đưa ra lệnh 3 hoặc lệnh 4 xong trước, tuỳ lần chạy. Cả hai đều là phản ví dụ đúng.
- **Bài 3, 11:** mỗi lần chạy có thể ra một trường hợp sai khác.
- Trong bài TLA+, `Lenh \in {3, 4}` dùng luôn số tiền làm tên của lệnh rút, nên `self` chính là số tiền.
