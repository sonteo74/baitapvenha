# Phân công Nhiệm vụ: Người 1 (Nhập liệu & Quy đổi Điểm)

Người 1 chịu trách nhiệm xây dựng tầng thu thập dữ liệu đầu vào và tầng quy đổi điểm nền tảng (4 file đầu tiên).

## 1. Danh sách file phụ trách

| STT | Tên file | Hàm cần viết | Tham số & Đầu ra |
| :-: | :--- | :--- | :--- |
| 1 | `nhap_va_loc_diem.py` | `nhap_va_loc_diem()` | Không tham số $\rightarrow$ Trả về `list[float]` |
| 2 | `quy_doi_diem.py` | `quy_doi_diem(diem)` | `diem: float` $\rightarrow$ Trả về `tuple[str, float]` |
| 3 | `tinh_diem_chu.py` | `tinh_diem_chu(diem)` | `diem: float` $\rightarrow$ Trả về `str` |
| 4 | `tinh_diem_he_4.py` | `tinh_diem_he_4(diem)` | `diem: float` $\rightarrow$ Trả về `float` |

## 2. Yêu cầu chi tiết từng file
* **`nhap_va_loc_diem.py`:**
  * Dùng vòng lặp `while True` liên tục hỏi điểm hệ `10` (nhiều số cách nhau bởi dấu cách) hoặc `'thoat'`.
  * Làm sạch chuỗi bằng `.strip().lower()`, bỏ qua dòng trống.
  * Dùng **List Comprehension** + quy tắc **Transaction** để chặn chữ cái (`ValueError`), số ngoài `[0.0, 10.0]`, `nan` và `inf` — sai 1 số hủy cả dòng.
* **`quy_doi_diem.py`:**
  * Khai báo hằng số `BANG_QUY_DOI` (9 bậc từ `A+` đến `F`).
  * Làm tròn `diem` đến 1 chữ số thập phân (`round(diem, 1)`) trước khi đối chiếu và trả về `(diem_chu, diem_he_4)`.
* **`tinh_diem_chu.py`:**
  * `from quy_doi_diem import quy_doi_diem` và tách lấy riêng phần tử `diem_chu`.
* **`tinh_diem_he_4.py`:**
  * `from quy_doi_diem import quy_doi_diem` và tách lấy riêng phần tử `diem_he_4`.

## 3. Checklist Git & Nghiệm thu (Commit theo quy tắc 2 bước)
* [ ] **Commit 1:** Tạo đủ 4 file `.py` chứa khung hàm (`def`) và **docstring** (`Args`, `Returns`).
* [ ] **Commit 2:** Hoàn thiện code xử lý bên trong cả 4 hàm và tự kiểm thử.
* [ ] Đã kiểm tra các ca biên: `0.0` (`F`, `0.0`), `4.0` (`D`, `1.0`), `8.96` (`A+`, `4.0`), `10.0` (`A+`, `4.0`), `nan`, `inf`, `abc`.
* [ ] Thông báo rõ cho Người 2 ngay khi hoàn thành để ghép `import`.