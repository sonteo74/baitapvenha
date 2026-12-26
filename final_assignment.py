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


def nhap_va_loc_diem():
    danh_sach_diem = []

    while True:
        chuoi_nhap = input(
            "Nhập điểm (0 - 10, cách nhau bởi dấu cách) hoặc gõ 'thoat' để dừng: "
        ).strip().lower()

        if chuoi_nhap == "thoat":
            break
        if not chuoi_nhap:
            continue

        try:
            diem_dong = [float(phan_tu) for phan_tu in chuoi_nhap.split()]
            diem_hop_le_dong = [diem for diem in diem_dong if 0.0 <= diem <= 10.0]

            if len(diem_hop_le_dong) == len(diem_dong):
                danh_sach_diem.extend(diem_hop_le_dong)
            else:
                print("Lỗi miền giá trị: Mọi điểm phải là số thực trong đoạn [0.0, 10.0].")
        except ValueError:
            print("Lỗi định dạng: Vui lòng chỉ nhập số hợp lệ hoặc gõ 'thoat'.")

    return danh_sach_diem


def quy_doi_diem(diem):
    diem_lam_tron = round(diem, 1)
    for moc_diem, diem_chu, diem_he_4 in BANG_QUY_DOI:
        if diem_lam_tron >= moc_diem:
            return diem_chu, diem_he_4
    return "F", 0.0


def tinh_diem_chu(diem):
    diem_chu, _ = quy_doi_diem(diem)
    return diem_chu


def tinh_diem_he_4(diem):
    _, diem_he_4 = quy_doi_diem(diem)
    return diem_he_4


def tinh_gpa(danh_sach_diem):
    if not danh_sach_diem:
        return 0.0
    danh_sach_he_4 = [tinh_diem_he_4(diem) for diem in danh_sach_diem]
    return round(sum(danh_sach_he_4) / len(danh_sach_he_4), 2)


def xep_loai_hoc_luc(gpa):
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


def tinh_thong_ke_diem(danh_sach_diem):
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


def tong_hop_ket_qua(danh_sach_diem):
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


def hien_thi_ket_qua(ket_qua):
    print("\n" + "=" * 50)
    print("BẢNG TỔNG HỢP KẾT QUẢ HỌC TẬP SINH VIÊN")
    print("=" * 50)

    if ket_qua["trang_thai"] == "trong":
        print("Chưa có dữ liệu điểm hợp lệ nào được nhập.")
        return

    print(f"{'Môn':<6}{'Điểm hệ 10':>12}{'Điểm chữ':>12}{'Điểm hệ 4':>12}")
    print("-" * 50)
    for stt, (diem_10, chu, diem_4) in enumerate(
        zip(
            ket_qua["danh_sach_he_10"],
            ket_qua["danh_sach_diem_chu"],
            ket_qua["danh_sach_he_4"],
        ),
        start=1,
    ):
        print(f"{stt:<6}{diem_10:>12.1f}{chu:>12}{diem_4:>12.1f}")

    print("-" * 50)
    print(f"{'Tổng số môn học':<23}: {ket_qua['so_luong']} (Đạt: {ket_qua['so_mon_dat']}, Trượt: {ket_qua['so_mon_truot']})")
    print(f"{'Điểm cao nhất (hệ 10)':<23}: {ket_qua['cao_nhat']:.1f}")
    print(f"{'Điểm thấp nhất (hệ 10)':<23}: {ket_qua['thap_nhat']:.1f}")
    print(f"{'Điểm TB hệ 10':<23}: {ket_qua['diem_tb_he_10']:.2f}")
    print(f"{'GPA (hệ 4.0)':<23}: {ket_qua['gpa']:.2f}")
    print(f"{'Xếp loại học lực':<23}: {ket_qua['xep_loai']}")
    print(f"{'Kết quả cuối cùng':<23}: {ket_qua['ket_qua_cuoi_cung']}")
    print("=" * 50)
    print("Lưu ý: GPA giả định các môn có cùng số tín chỉ.")


if __name__ == "__main__":
    diem_da_nhap = nhap_va_loc_diem()
    ket_qua_cuoi = tong_hop_ket_qua(diem_da_nhap)
    hien_thi_ket_qua(ket_qua_cuoi)