# Đặc tả Nhiệm vụ Toàn bộ Hệ thống (`student_grade_analyzer.py`)

Tài liệu này mô tả đầy đủ các yêu cầu, cấu trúc dữ liệu, quy tắc kiểm tra đầu vào và đầu ra cho chương trình nhập, lọc và tổng hợp kết quả học tập sinh viên (gồm 9 hàm cốt lõi).

## 1. Mục tiêu bài toán
* **Đầu vào (Input):** Các dòng điểm hệ `10.0` do người dùng nhập liên tục từ bàn phím (mỗi dòng có thể chứa 1 hoặc nhiều số thực cách nhau bởi dấu cách), kết thúc khi gõ `'thoat'`.
* **Đầu ra (Output):** Bảng tổng hợp kết quả học tập gồm điểm hệ 10, điểm chữ, điểm hệ 4 của từng môn, các chỉ số thống kê (số môn, cao nhất, thấp nhất, trung bình hệ 10), GPA hệ 4.0, xếp loại học lực và kết luận cuối cùng.

## 2. Yêu cầu kỹ thuật & Bắt lỗi
* **Quy tắc Transaction (Được ăn cả, ngã về không):** Nếu một dòng nhập có bất kỳ giá trị nào sai (chữ cái, ký tự lạ, số ngoài đoạn `[0.0, 10.0]`, `nan` hoặc `inf`), hủy toàn bộ dòng đó và yêu cầu nhập lại.
* **Làm sạch dữ liệu:** Bỏ khoảng trắng thừa hai đầu (`.strip()`), không phân biệt hoa/thường khi gõ `'thoat'` (`.lower()`), và bỏ qua dòng trống.
* **Chuẩn quy đổi 9 bậc (làm tròn 1 chữ số thập phân trước khi quy đổi):**
  * `9.0 – 10.0`: `A+` (`4.0`) | `8.5 – 8.9`: `A` (`3.7`) | `8.0 – 8.4`: `B+` (`3.5`)
  * `7.0 – 7.9`: `B` (`3.0`) | `6.5 – 6.9`: `C+` (`2.5`) | `5.5 – 6.4`: `C` (`2.0`)
  * `5.0 – 5.4`: `D+` (`1.5`) | `4.0 – 4.9`: `D` (`1.0`) | `< 4.0`: `F` (`0.0`)
* **Xếp loại học lực theo GPA hệ 4.0:** Xuất sắc (`>= 3.6`), Giỏi (`>= 3.2`), Khá (`>= 2.5`), Trung bình (`>= 2.0`), Yếu (`>= 1.0`), Kém (`< 1.0`).
* **Docstring:** Mỗi hàm đều phải có docstring ghi rõ mô tả, `Args` và `Returns`.

## 3. Danh sách 9 hàm cần hoàn thiện
1. `nhap_va_loc_diem()` — Thu thập và kiểm tra dữ liệu điểm hợp lệ từ bàn phím.
2. `quy_doi_diem(diem)` — Chứa bảng hằng số `BANG_QUY_DOI`, quy đổi 1 điểm hệ 10 sang `(diem_chu, diem_he_4)`.
3. `tinh_diem_chu(diem)` — Gọi `quy_doi_diem(diem)` để trả về riêng điểm chữ.
4. `tinh_diem_he_4(diem)` — Gọi `quy_doi_diem(diem)` để trả về riêng điểm hệ 4.0.
5. `tinh_gpa(danh_sach_diem)` — Tính GPA hệ 4.0 (làm tròn 2 chữ số thập phân, giả định các môn cùng số tín chỉ).
6. `xep_loai_hoc_luc(gpa)` — Trả về mức xếp loại học lực dựa trên GPA.
7. `tinh_thong_ke_diem(danh_sach_diem)` — Trả về `dict` thống kê số lượng, các danh sách điểm đã quy đổi, `cao_nhat`, `thap_nhat`, `diem_tb_he_10`.
8. `tong_hop_ket_qua(danh_sach_diem)` — Kết hợp thống kê, GPA, xếp loại, đếm môn đạt/trượt (`F`) và đưa ra kết luận cuối cùng.
9. `hien_thi_ket_qua(ket_qua)` — In bảng báo cáo định dạng gọn gàng ra Terminal (và là nơi đặt khối `if __name__ == "__main__":`).

## 4. Tiêu chí nghiệm thu
* [ ] Không sập chương trình khi nhập chữ, dòng trống, `nan`, `inf` hoặc số âm / lớn hơn `10`.
* [ ] Khi gõ `thoat` ngay từ đầu (chưa có điểm nào), trả về trạng thái `"trong"` và in thông báo phù hợp.
* [ ] Tính đúng điểm chữ, điểm hệ 4, GPA và kết luận cả 3 nhánh (GPA `< 2.0`, có môn `F`, đạt toàn bộ).