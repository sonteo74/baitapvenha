# Nhóm Module Thống kê, Tổng hợp & Hiển thị Kết quả

Tập hợp 5 module Python xử lý nghiệp vụ ở tầng cao hơn: tính GPA, xếp loại học lực, thống kê điểm số, tổng hợp báo cáo và in bảng kết quả cuối cùng ra màn hình.

## 1. Danh sách file & Chức năng

| STT | File | Hàm chính | Mô tả |
| :-: | :--- | :--- | :--- |
| 1 | `tinh_gpa.py` | `tinh_gpa(danh_sach_diem)` | Tính GPA hệ 4.0 (trung bình cộng điểm hệ 4, làm tròn 2 chữ số thập phân; giả định các môn cùng số tín chỉ). |
| 2 | `xep_loai_hoc_luc.py` | `xep_loai_hoc_luc(gpa)` | Xếp loại học lực sinh viên dựa trên GPA thang 4.0. |
| 3 | `tinh_thong_ke_diem.py` | `tinh_thong_ke_diem(danh_sach_diem)` | Trả về `dict` thống kê gồm số môn, danh sách điểm hệ 10, điểm chữ, hệ 4, điểm cao nhất, thấp nhất và trung bình hệ 10. |
| 4 | `tong_hop_ket_qua.py` | `tong_hop_ket_qua(danh_sach_diem)` | Kết hợp các hàm thống kê, GPA, xếp loại và đếm số môn đạt/trượt để đưa ra kết luận cuối cùng. |
| 5 | `hien_thi_ket_qua.py` | `hien_thi_ket_qua(ket_qua)` | In bảng báo cáo học tập ra Terminal; chứa khối `if __name__ == "__main__":` làm điểm khởi chạy toàn chương trình. |

## 2. Thang xếp loại học lực (hệ 4.0)

* **Xuất sắc:** `GPA >= 3.6`
* **Giỏi:** `3.2 <= GPA < 3.6`
* **Khá:** `2.5 <= GPA < 3.2`
* **Trung bình:** `2.0 <= GPA < 2.5`
* **Yếu:** `1.0 <= GPA < 2.0`
* **Kém:** `GPA < 1.0`

## 3. Luồng phụ thuộc (Dependencies)

```text
hien_thi_ket_qua.py
 ├── nhap_va_loc_diem.py (nhóm 1)
 └── tong_hop_ket_qua.py
      ├── tinh_thong_ke_diem.py
      │    ├── tinh_diem_chu.py (nhóm 1)
      │    └── tinh_diem_he_4.py (nhóm 1)
      ├── tinh_gpa.py
      │    └── tinh_diem_he_4.py (nhóm 1)
      └── xep_loai_hoc_luc.py
```

## 4. Cách chạy chương trình

Đảm bảo cả **9 file `.py`** nằm trong cùng một thư mục, mở Terminal tại thư mục đó và chạy:

```bash
python hien_thi_ket_qua.py
```
