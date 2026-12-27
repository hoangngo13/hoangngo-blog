"""Bài 11: để SMT solver đi tìm trường hợp sai. Cần: python3 -m pip install z3-solver"""
from z3 import And, BitVec, If, Int, Not, Solver, ULE, unsat

b, k = Int("bat_dau"), Int("ket_thuc")


def dung_spec(so_gio):
    return And(0 <= so_gio, so_gio <= 23, (b + so_gio) % 24 == k)


def thu(ten, so_gio):
    s = Solver()
    s.add(0 <= b, b <= 23, 0 <= k, k <= 23)
    s.add(Not(dung_spec(so_gio)))           # hỏi: có ca nào làm spec SAI không?
    if s.check() == unsat:
        print(ten, "không có ca nào sai")
    else:
        m = s.model()
        print(ten, "sai ở ca", m.eval(b, True), "->", m.eval(k, True))


thu("abs:", If(k >= b, k - b, b - k))
thu("chia lấy dư:", (k - b) % 24)

# Bug tìm kiếm nhị phân (Joshua Bloch, 2006): low + high tràn số 32 bit
low, high = BitVec("low", 32), BitVec("high", 32)
for ten, mid in (("(low + high) / 2:", (low + high) / 2), ("low + (high - low) / 2:", low + (high - low) / 2)):
    s = Solver()
    s.add(0 <= low, low <= high)            # so sánh có dấu, như int trong Java
    s.add(Not(And(low <= mid, mid <= high)))
    if s.check() == unsat:
        print(ten, "luôn nằm giữa low và high")
    else:
        m = s.model()
        print(ten, "sai khi low =", m[low].as_signed_long(), "high =", m[high].as_signed_long())
