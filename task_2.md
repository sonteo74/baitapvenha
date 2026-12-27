# Phân công Nhiệm vụ: Người 2 (Thống kê, Tổng hợp & Hiển thị)

Người 2 chịu trách nhiệm xây dựng tầng xử lý nghiệp vụ, tính GPA, xếp loại, tổng hợp báo cáo và giao diện hiển thị (5 file sau).

## 1. Danh sách file phụ trách

| STT | Tên file | Hàm cần viết | Tham số & Đầu ra |
| :-: | :--- | :--- | :--- |
| 1 | `tinh_gpa.py` | `tinh_gpa(danh_sach_diem)` | `list[float]` $\rightarrow$ Trả về `float` |
| 2 | `xep_loai_hoc_luc.py` | `xep_loai_hoc_luc(gpa)` | `gpa: float` $\rightarrow$ Trả về `str` |
| 3 | `tinh_thong_ke_diem.py` | `tinh_thong_ke_diem(danh_sach_diem)` | `list[float]` $\rightarrow$ Trả về `dict` |
| 4 | `tong_hop_ket_qua.py` | `tong_hop_ket_qua(danh_sach_diem)` | `list[float]` $\rightarrow$ Trả về `dict` |
| 5 | `hien_thi_ket_qua.py` | `hien_thi_ket_qua(ket_qua)` | `ket_qua: dict` $\rightarrow$ In ra màn hình |

## 2. Yêu cầu chi tiết từng file
* **`tinh_gpa.py`:**
  * `from tinh_diem_he_4 import tinh_diem_he_4` (từ Người 1).
  * Trả về `0.0` nếu danh sách rỗng; ngược lại tính trung bình cộng điểm hệ 4, làm tròn 2 chữ số thập phân.
* **`xep_loai_hoc_luc.py`:**
  * Xếp loại độc lập dựa trên `gpa`: `Xuất sắc` (`>= 3.6`), `Giỏi` (`>= 3.2`), `Khá` (`>= 2.5`), `Trung bình` (`>= 2.0`), `Yếu` (`>= 1.0`), `Kém` (`< 1.0`).
* **`tinh_thong_ke_diem.py`:**
  * `from tinh_diem_chu import tinh_diem_chu` và `from tinh_diem_he_4 import tinh_diem_he_4` (từ Người 1).
  * Làm tròn từng điểm đến 1 chữ số thập phân; trả về `dict` gồm: `so_luong`, `danh_sach_he_10`, `danh_sach_diem_chu`, `danh_sach_he_4`, `cao_nhat`, `thap_nhat`, `diem_tb_he_10`.
* **`tong_hop_ket_qua.py`:**
  * Import `tinh_gpa`, `tinh_thong_ke_diem`, `xep_loai_hoc_luc`.
  * Nếu danh sách rỗng trả về `{"trang_thai": "trong", "so_luong": 0}`.
  * Nếu có dữ liệu, đếm `so_mon_truot` (số điểm `"F"`), `so_mon_dat`, xác định `ket_qua_cuoi_cung` và trả về `dict` báo cáo với `"trang_thai": "thanh_cong"`.
* **`hien_thi_ket_qua.py`:**
  * Import `nhap_va_loc_diem` (từ Người 1) và `tong_hop_ket_qua`.
  * Xử lý in đẹp cả 2 trường hợp `"trong"` và `"thanh_cong"` (bảng cột thẳng hàng bằng f-string).
  * Đặt khối `if __name__ == "__main__":` ở cuối file làm điểm khởi chạy toàn bộ chương trình.

## 3. Checklist Git & Nghiệm thu (Commit theo quy tắc 2 bước)
* [ ] **Commit 1:** Tạo đủ 5 file `.py` chứa khung hàm (`def`) và **docstring** (`Args`, `Returns`).
* [ ] **Commit 2:** Hoàn thiện code xử lý bên trong cả 5 hàm và ghép nối với 4 file của Người 1.
* [ ] Đã chạy kiểm thử toàn hệ thống bằng lệnh `python hien_thi_ket_qua.py`.