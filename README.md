# Hệ thống Nhập, Lọc & Tổng hợp Kết quả Học tập Sinh viên

Chương trình Python cho phép nhập liên tục danh sách điểm thi hệ `10.0` từ bàn phím, tự động lọc dữ liệu hợp lệ theo nguyên tắc *Transaction* (sai một số hủy cả dòng), quy đổi sang **điểm chữ** và **điểm hệ 4.0** theo thang 9 bậc, tính **GPA**, **xếp loại học lực** và xuất bảng báo cáo tổng hợp.

---

## 1. Kiến trúc & Danh sách File

Dự án được tách thành **9 module** (mỗi module đảm nhiệm 1 hàm chính, đi kèm docstring mô tả rõ `Args` và `Returns`):

### Nhóm 1 — Nhập liệu & Quy đổi Điểm
| STT | File | Hàm chính | Chức năng |
| :-: | :--- | :--- | :--- |
| 1 | `nhap_va_loc_diem.py` | `nhap_va_loc_diem()` | Nhập liên tục điểm hệ 10 từ bàn phím, lọc bỏ dữ liệu lỗi (`ValueError`, ngoài `[0.0, 10.0]`, `nan`, `inf`) cho đến khi gõ `thoat`. |
| 2 | `quy_doi_diem.py` | `quy_doi_diem(diem)` | Chứa hằng số `BANG_QUY_DOI` và quy đổi điểm hệ 10 (làm tròn 1 chữ số thập phân) sang `(điểm chữ, điểm hệ 4)`. |
| 3 | `tinh_diem_chu.py` | `tinh_diem_chu(diem)` | Gọi `quy_doi_diem(diem)` để trả về riêng **điểm chữ** (`A+` đến `F`). |
| 4 | `tinh_diem_he_4.py` | `tinh_diem_he_4(diem)` | Gọi `quy_doi_diem(diem)` để trả về riêng **điểm hệ 4.0** (`0.0` đến `4.0`). |

### Nhóm 2 — Thống kê, Tổng hợp & Hiển thị
| STT | File | Hàm chính | Chức năng |
| :-: | :--- | :--- | :--- |
| 5 | `tinh_gpa.py` | `tinh_gpa(danh_sach_diem)` | Tính GPA hệ 4.0 (trung bình cộng điểm hệ 4, làm tròn 2 chữ số thập phân; giả định các môn cùng số tín chỉ). |
| 6 | `xep_loai_hoc_luc.py` | `xep_loai_hoc_luc(gpa)` | Xếp loại học lực sinh viên dựa trên GPA thang 4.0. |
| 7 | `tinh_thong_ke_diem.py` | `tinh_thong_ke_diem(danh_sach_diem)` | Trả về `dict` thống kê số môn, các danh sách điểm đã quy đổi, điểm cao nhất, thấp nhất và trung bình hệ 10. |
| 8 | `tong_hop_ket_qua.py` | `tong_hop_ket_qua(danh_sach_diem)` | Kết hợp thống kê, GPA, xếp loại, đếm số môn đạt/trượt (`F`) và đưa ra kết luận cuối cùng. |
| 9 | `hien_thi_ket_qua.py` | `hien_thi_ket_qua(ket_qua)` | In bảng báo cáo học tập ra Terminal; chứa khối `if __name__ == "__main__":` làm điểm khởi chạy toàn chương trình. |

---

## 2. Sơ đồ luồng gọi hàm

```text
hien_thi_ket_qua.py  (if __name__ == "__main__")
 ├── nhap_va_loc_diem.py
 └── tong_hop_ket_qua.py
      ├── tinh_thong_ke_diem.py
      │    ├── tinh_diem_chu.py  ──▶ quy_doi_diem.py
      │    └── tinh_diem_he_4.py ──▶ quy_doi_diem.py
      ├── tinh_gpa.py
      │    └── tinh_diem_he_4.py ──▶ quy_doi_diem.py
      └── xep_loai_hoc_luc.py
```

---

## 3. Bảng quy đổi điểm & Xếp loại học lực

| Điểm hệ 10 | Điểm chữ | Điểm hệ 4 | Xếp loại học lực theo GPA (hệ 4.0) |
| :--- | :---: | :---: | :--- |
| `9.0 – 10.0` | `A+` | `4.0` | `3.60 – 4.00`: Xuất sắc |
| `8.5 – 8.9` | `A` | `3.7` | `3.20 – cận 3.60`: Giỏi |
| `8.0 – 8.4` | `B+` | `3.5` | `2.50 – cận 3.20`: Khá |
| `7.0 – 7.9` | `B` | `3.0` | `2.00 – cận 2.50`: Trung bình |
| `6.5 – 6.9` | `C+` | `2.5` | `1.00 – cận 2.00`: Yếu |
| `5.5 – 6.4` | `C` | `2.0` | `0.00 – cận 1.00`: Kém |
| `5.0 – 5.4` | `D+` | `1.5` | — |
| `4.0 – 4.9` | `D` | `1.0` | — |
| `< 4.0` | `F` | `0.0` | — |

*(Lưu ý: Toàn bộ điểm học phần được làm tròn đến 1 chữ số thập phân trước khi quy đổi. GPA giả định các môn có cùng số tín chỉ.)*

---

## 4. Cách chạy chương trình

Đảm bảo máy đã cài đặt **Python 3.x** và toàn bộ **9 file `.py`** nằm trong cùng một thư mục. Mở Terminal tại thư mục đó và chạy:

```bash
python hien_thi_ket_qua.py
```

### Ví dụ kết quả chạy

```text
Nhập điểm (0 - 10, cách nhau bởi dấu cách) hoặc gõ 'thoat' để dừng: 9.2 8.7 7.5 6.8 3.5
Nhập điểm (0 - 10, cách nhau bởi dấu cách) hoặc gõ 'thoat' để dừng: thoat

==================================================
BẢNG TỔNG HỢP KẾT QUẢ HỌC TẬP SINH VIÊN
==================================================
Môn     Điểm hệ 10    Điểm chữ   Điểm hệ 4
--------------------------------------------------
1              9.2          A+         4.0
2              8.7           A         3.7
3              7.5           B         3.0
4              6.8          C+         2.5
5              3.5           F         0.0
--------------------------------------------------
Tổng số môn học        : 5 (Đạt: 4, Trượt: 1)
Điểm cao nhất (hệ 10)  : 9.2
Điểm thấp nhất (hệ 10) : 3.5
Điểm TB hệ 10          : 7.14
GPA (hệ 4.0)           : 2.64
Xếp loại học lực       : Khá
Kết quả cuối cùng      : Đạt học lực nhưng cần học lại 1 môn điểm F
==================================================
Lưu ý: GPA giả định các môn có cùng số tín chỉ.
```
