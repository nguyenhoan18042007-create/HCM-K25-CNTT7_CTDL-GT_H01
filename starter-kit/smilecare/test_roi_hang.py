"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục smilecare: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("HS-1")
    q.enqueue("HS-2")
    q.enqueue("HS-3")

    assert q.roi_hang("HS-3") is True
    q.enqueue("HS-4")

    assert q.to_list() == ["HS-1", "HS-2", "HS-4"]


def test_roi_benh_nhan_dau_hang():
    q = LinkedQueue()
    q.enqueue("HS-1")
    q.enqueue("HS-2")

    assert q.roi_hang("HS-1") is True
    assert q.dequeue() == "HS-2"
