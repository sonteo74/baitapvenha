# Nhóm Module Nhập liệu & Quy đổi Điểm

Tập hợp 4 module Python nền tảng phụ trách thu thập điểm hệ 10 từ bàn phím (có kiểm tra tính hợp lệ) và quy đổi sang điểm chữ, điểm hệ 4.0 theo thang 9 bậc.

## 1. Danh sách file & Chức năng

| STT | File | Hàm chính | Mô tả |
| :-: | :--- | :--- | :--- |
| 1 | `nhap_va_loc_diem.py` | `nhap_va_loc_diem()` | Nhập liên tục điểm hệ 10 từ bàn phím, lọc bỏ dữ liệu sai theo từng dòng (Transaction) cho đến khi gõ `thoat`. |
| 2 | `quy_doi_diem.py` | `quy_doi_diem(diem)` | Chứa hằng số `BANG_QUY_DOI` và quy đổi điểm hệ 10 (làm tròn 1 chữ số thập phân) sang cặp `(điểm chữ, điểm hệ 4)`. |
| 3 | `tinh_diem_chu.py` | `tinh_diem_chu(diem)` | Gọi `quy_doi_diem(diem)` để trả về riêng **điểm chữ** (`A+` đến `F`). |
| 4 | `tinh_diem_he_4.py` | `tinh_diem_he_4(diem)` | Gọi `quy_doi_diem(diem)` để trả về riêng **điểm hệ 4.0** (`0.0` đến `4.0`). |

## 2. Bảng quy đổi điểm (9 bậc)

| Điểm hệ 10 | Điểm chữ | Điểm hệ 4 |
| :--- | :---: | :---: |
| `9.0 – 10.0` | `A+` | `4.0` |
| `8.5 – 8.9` | `A` | `3.7` |
| `8.0 – 8.4` | `B+` | `3.5` |
| `7.0 – 7.9` | `B` | `3.0` |
| `6.5 – 6.9` | `C+` | `2.5` |
| `5.5 – 6.4` | `C` | `2.0` |
| `5.0 – 5.4` | `D+` | `1.5` |
| `4.0 – 4.9` | `D` | `1.0` |
| `< 4.0` | `F` | `0.0` |

## 3. Lưu ý phụ thuộc (Dependencies)

* `nhap_va_loc_diem.py` và `quy_doi_diem.py` chạy độc lập.
* `tinh_diem_chu.py` và `tinh_diem_he_4.py` đều `import` từ `quy_doi_diem.py`, nên cần đặt **cùng thư mục** khi sử dụng.

## 4. Cách kiểm thử nhanh

```python
from nhap_va_loc_diem import nhap_va_loc_diem
from tinh_diem_chu import tinh_diem_chu
from tinh_diem_he_4 import tinh_diem_he_4

diem_da_nhap = nhap_va_loc_diem()
for diem in diem_da_nhap:
    print(f"{diem} -> {tinh_diem_chu(diem)} ({tinh_diem_he_4(diem)})")
```
