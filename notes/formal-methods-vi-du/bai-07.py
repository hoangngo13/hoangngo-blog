"""Bài 7: hai lệnh rút tiền cùng lúc. Mỗi lệnh có hai bước: xem số dư, rồi trừ tiền.
Duyệt mọi thứ tự xen kẽ. Luật: số dư không bao giờ âm. Chỉ dùng thư viện chuẩn."""
from collections import deque

RUT = (3, 4)                    # hai lệnh rút, tài khoản có 6


def buoc_tiep(tt, mot_buoc):
    so_du, viec = tt
    for i, tien in enumerate(RUT):
        def doi(moi_viec, moi_du):
            v = list(viec)
            v[i] = moi_viec
            return moi_du, tuple(v)
        if viec[i] == "xem":
            if so_du < tien:
                yield f"lệnh {i+1} xem số dư: không đủ, dừng", doi("xong", so_du)
            elif mot_buoc:
                yield f"lệnh {i+1} xem và trừ {tien} trong một bước", doi("xong", so_du - tien)
            else:
                yield f"lệnh {i+1} xem số dư: thấy đủ", doi("trừ", so_du)
        elif viec[i] == "trừ":
            yield f"lệnh {i+1} trừ {tien}, còn {so_du - tien}", doi("xong", so_du - tien)


def kiem(mot_buoc):
    dau = (6, ("xem", "xem"))
    hang, da_gap = deque([(dau, [])]), {dau}
    while hang:
        tt, duong = hang.popleft()
        if tt[0] < 0:
            return duong, len(da_gap)
        for ten, moi in buoc_tiep(tt, mot_buoc):
            if moi not in da_gap:
                da_gap.add(moi)
                hang.append((moi, duong + [ten]))
    return None, len(da_gap)


for mot_buoc in (False, True):
    duong, so = kiem(mot_buoc)
    print("Một bước liền:" if mot_buoc else "Hai bước rời:", *(duong or [f"luật luôn giữ, đã duyệt {so} trạng thái"]), sep="\n  ")
