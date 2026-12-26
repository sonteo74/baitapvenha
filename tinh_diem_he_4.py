"""Trả về điểm số hệ 4 tương ứng với điểm hệ 10.

    Args:
        diem (float): Điểm hệ 10.

    Returns:
        float: Điểm hệ 4.0 tương ứng.
    """
from quy_doi_diem import quy_doi_diem


def tinh_diem_he_4(diem):
   
    _, diem_he_4 = quy_doi_diem(diem)
    return diem_he_4