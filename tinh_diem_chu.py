"""Trả về điểm chữ tương ứng với điểm hệ 10.

    Args:
        diem (float): Điểm hệ 10.

    Returns:
        str: Điểm chữ (A+, A, B+, B, C+, C, D+, D hoặc F).
    """
from quy_doi_diem import quy_doi_diem


def tinh_diem_chu(diem):
    diem_chu, _ = quy_doi_diem(diem)
    return diem_chu