"""Bài 3: property-based testing. Cần: python3 -m pip install hypothesis"""
from hypothesis import given, strategies as st


def sap_xep(ds):
    return sorted(set(ds))      # lỗi cố ý: set() làm mất số trùng nhau


def test_vi_du():               # test thường: xanh
    assert sap_xep([3, 1, 2]) == [1, 2, 3]


@given(st.lists(st.integers()))
def test_tinh_chat(ds):         # hai tính chất đúng với MỌI danh sách
    kq = sap_xep(ds)
    assert all(kq[i] <= kq[i + 1] for i in range(len(kq) - 1))
    assert len(kq) == len(ds)


if __name__ == "__main__":
    test_vi_du()
    print("Test ví dụ: qua")
    try:
        test_tinh_chat()
    except AssertionError as e:
        print("Test tính chất: hỏng.", *getattr(e, "__notes__", []))
