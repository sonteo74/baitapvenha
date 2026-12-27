def tong_hop_ket_qua(danh_sach_diem):
    """Tổng hợp toàn bộ điểm số, điểm chữ, GPA, xếp loại và kết quả cuối cùng.

    Args:
        danh_sach_diem (list[float]): Danh sách điểm hợp lệ hệ 10.

    Returns:
        dict: Báo cáo tổng hợp kết quả học tập.
    """
    if not danh_sach_diem:
        return {
            "trang_thai": "trong",
            "so_luong": 0,
        }

    thong_ke = tinh_thong_ke_diem(danh_sach_diem)
    gpa = tinh_gpa(thong_ke["danh_sach_he_10"])
    xep_loai = xep_loai_hoc_luc(gpa)

    so_mon_truot = thong_ke["danh_sach_diem_chu"].count("F")
    so_mon_dat = thong_ke["so_luong"] - so_mon_truot

    if gpa < 2.0 and so_mon_truot > 0:
        ket_qua_cuoi_cung = f"Chưa đạt (GPA dưới 2.0, cần học lại {so_mon_truot} môn điểm F)"
    elif gpa < 2.0:
        ket_qua_cuoi_cung = "Chưa đạt (GPA dưới 2.0 - cần cải thiện điểm)"
    elif so_mon_truot > 0:
        ket_qua_cuoi_cung = f"Đạt học lực nhưng cần học lại {so_mon_truot} môn điểm F"
    else:
        ket_qua_cuoi_cung = "Đạt toàn bộ học phần"

    return {
        "trang_thai": "thanh_cong",
        **thong_ke,
        "gpa": gpa,
        "so_mon_dat": so_mon_dat,
        "so_mon_truot": so_mon_truot,
        "xep_loai": xep_loai,
        "ket_qua_cuoi_cung": ket_qua_cuoi_cung,
    }
