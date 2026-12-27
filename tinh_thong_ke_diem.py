def tinh_thong_ke_diem(danh_sach_diem):
    """Tính thống kê điểm số hệ 10, danh sách điểm chữ và điểm hệ 4 từng môn.

    Args:
        danh_sach_diem (list[float]): Danh sách điểm hợp lệ hệ 10.

    Returns:
        dict: Từ điển chứa các chỉ số thống kê và danh sách điểm đã quy đổi.
    """
    diem_lam_tron = [round(diem, 1) for diem in danh_sach_diem]
    diem_chu = [tinh_diem_chu(diem) for diem in diem_lam_tron]
    diem_he_4 = [tinh_diem_he_4(diem) for diem in diem_lam_tron]

    return {
        "so_luong": len(diem_lam_tron),
        "danh_sach_he_10": diem_lam_tron,
        "danh_sach_diem_chu": diem_chu,
        "danh_sach_he_4": diem_he_4,
        "cao_nhat": max(diem_lam_tron),
        "thap_nhat": min(diem_lam_tron),
        "diem_tb_he_10": round(sum(diem_lam_tron) / len(diem_lam_tron), 2),
    }
    
