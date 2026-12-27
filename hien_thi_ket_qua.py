def hien_thi_ket_qua(ket_qua):
    """In báo cáo kết quả học tập ra màn hình theo định dạng bảng dễ đọc.

    Args:
        ket_qua (dict): Kết quả tổng hợp từ hàm tong_hop_ket_qua().
    """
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

