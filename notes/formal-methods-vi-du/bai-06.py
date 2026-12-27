"""Bài 5 và 6: đơn hàng là máy trạng thái, và một model checker nhỏ (chỉ dùng thư viện chuẩn).

Trạng thái: (đã trả tiền?, đã giao?, đã huỷ?)
Luật phải giữ: không bao giờ có đơn đã giao mà tiền không còn ở shop.
"""
from collections import deque

SUA = False                     # True: bản đã sửa


def buoc_tiep(tt):
    tra, giao, huy = tt
    if not tra and not huy:
        yield "trả tiền", (True, giao, huy)
    if tra and not giao and (not huy or not SUA):
        yield "giao hàng", (tra, True, huy)          # lỗi: quên xem đơn đã huỷ chưa
    if not huy and not giao:
        yield "huỷ và hoàn tiền", (tra, giao, True)


def luat(tt):
    tra, giao, huy = tt
    return not (giao and (huy or not tra))


def kiem(dau):
    hang, da_gap = deque([(dau, [])]), {dau}
    while hang:
        tt, duong = hang.popleft()
        if not luat(tt):
            return duong, len(da_gap)
        for ten, moi in buoc_tiep(tt):
            if moi not in da_gap:
                da_gap.add(moi)
                hang.append((moi, duong + [ten]))
    return None, len(da_gap)


for SUA in (False, True):
    duong, so = kiem((False, False, False))
    print("Bản đã sửa:" if SUA else "Bản đầu:", " -> ".join(duong) if duong else f"luật luôn giữ, đã duyệt {so} trạng thái")
