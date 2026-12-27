def xep_loai_hoc_luc(gpa):
    """Xếp loại học lực sinh viên dựa trên GPA thang 4.0.

    Args:
        gpa (float): Điểm trung bình tích lũy hệ 4.0.

    Returns:
        str: Mức xếp loại học lực.
    """
    if gpa >= 3.6:
        return "Xuất sắc"
    if gpa >= 3.2:
        return "Giỏi"
    if gpa >= 2.5:
        return "Khá"
    if gpa >= 2.0:
        return "Trung bình"
    if gpa >= 1.0:
        return "Yếu"
    return "Kém"

