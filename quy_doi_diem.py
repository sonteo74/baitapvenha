"""Quy đổi điểm hệ 10 (làm tròn 1 chữ số thập phân) sang (điểm chữ, điểm hệ 4).

    Args:
        diem (float): Điểm hệ 10 cần quy đổi.

    Returns:
        tuple[str, float]: Cặp giá trị (điểm chữ, điểm hệ 4).
    """
BANG_QUY_DOI = [
    (9.0, "A+", 4.0),
    (8.5, "A", 3.7),
    (8.0, "B+", 3.5),
    (7.0, "B", 3.0),
    (6.5, "C+", 2.5),
    (5.5, "C", 2.0),
    (5.0, "D+", 1.5),
    (4.0, "D", 1.0),
    (0.0, "F", 0.0),
]


def quy_doi_diem(diem):
    diem_lam_tron = round(diem, 1)
    for moc_diem, diem_chu, diem_he_4 in BANG_QUY_DOI:
        if diem_lam_tron >= moc_diem:
            return diem_chu, diem_he_4
    return "F", 0.0