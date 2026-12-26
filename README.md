Hệ Thống Lọc & Tổng Hợp Điểm Sinh Viên
Chương trình Python cho phép nhập liên tục điểm học phần (hệ 10), tự động kiểm tra tính hợp lệ theo từng dòng (nguyên tắc Transaction), quy đổi sang điểm chữ, điểm hệ 4, tính GPA và xuất báo cáo kết quả học tập hoàn chỉnh.
1. Tính năng chính
Nhập liệu linh hoạt & phòng thủ:
Hỗ trợ nhập nhiều điểm trên cùng một dòng (cách nhau bởi dấu cách).
Tự động bỏ qua dòng trống và xử lý khoảng trắng thừa ở hai đầu lệnh thoát (`thoat`).
Áp dụng cơ chế Transaction: chỉ cần một giá trị sai định dạng (`ValueError`), `nan`, `inf` hoặc nằm ngoài đoạn `[0.0, 10.0]` thì toàn bộ dòng đó sẽ bị hủy để đảm bảo tính toàn vẹn dữ liệu.
Quy đổi & thống kê tự động:
Quy đổi điểm hệ 10 (làm tròn 1 chữ số thập phân) sang điểm chữ và điểm hệ 4.
Tính điểm cao nhất, thấp nhất, điểm trung bình hệ 10 và GPA hệ 4.0 (giả định các môn có cùng số tín chỉ).
Xếp loại học lực và đưa ra kết luận đạt/chưa đạt cuối cùng (kèm số môn điểm `F` cần học lại).
2. Bảng quy đổi thang điểm (9 bậc – ĐH Phenikaa)
Điểm hệ 10	Điểm chữ	Điểm hệ 4	Xếp loại theo GPA (hệ 4.0)
`9.0 – 10.0`	`A+`	`4.0`	`3.60 – 4.00`: Xuất sắc
`8.5 – 8.9`	`A`	`3.7`	`3.20 – cận 3.60`: Giỏi
`8.0 – 8.4`	`B+`	`3.5`	`2.50 – cận 3.20`: Khá
`7.0 – 7.9`	`B`	`3.0`	`2.00 – cận 2.50`: Trung bình
`6.5 – 6.9`	`C+`	`2.5`	`1.00 – cận 2.00`: Yếu
`5.5 – 6.4`	`C`	`2.0`	`0.00 – cận 1.00`: Kém
`5.0 – 5.4`	`D+`	`1.5`	—
`4.0 – 4.9`	`D`	`1.0`	—
`< 4.0`	`F`	`0.0`	—
(Toàn bộ mốc điểm được gom trong hằng số `BANG_QUY_DOI` để dễ dàng chỉnh sửa nếu quy chế thay đổi.)
3. Cách chạy chương trình
Yêu cầu Python 3.x. Mở terminal tại thư mục chứa dự án và chạy:
```bash
python p2.py
```
4. Ví dụ đầu ra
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
