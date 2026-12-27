def tinh_gpa(danh_sach_diem):
    """Tính GPA hệ 4.0 (giả định các môn có cùng số tín chỉ).

    Args:
        danh_sach_diem (list[float]): Danh sách điểm hệ 10.

    Returns:
        float: Giá trị GPA làm tròn 2 chữ số thập phân.
    """
    if not danh_sach_diem:
        return 0.0
    danh_sach_he_4 = [tinh_diem_he_4(diem) for diem in danh_sach_diem]
    return round(sum(danh_sach_he_4) / len(danh_sach_he_4), 2)

