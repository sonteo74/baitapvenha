"""Nhập liên tục các điểm hệ 10 từ bàn phím, kiểm tra hợp lệ theo từng dòng.

    Returns:
        list[float]: Danh sách toàn bộ điểm hợp lệ trong đoạn [0.0, 10.0].
    """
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