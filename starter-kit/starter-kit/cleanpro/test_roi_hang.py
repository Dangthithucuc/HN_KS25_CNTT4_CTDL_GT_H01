"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    assert q.roi_hang("C") is True
    assert q.to_list() == ["A", "B"]

    q.enqueue("D")
    assert q.to_list() == ["A", "B", "D"]

def test_roi_don_giat_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")

    assert q.roi_hang("A") is True
    assert q.to_list() == ["B"]

    assert q.dequeue() == "B"
    assert q.to_list() == []