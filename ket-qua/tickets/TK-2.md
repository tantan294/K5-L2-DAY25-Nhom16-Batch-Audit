# TK-2 · lo4: box Car nhỏ hơn xe thật

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** trung vị Car 3,54 × 1,49 × 1,27 m, khoảng 0,85 lần các lô khác; 0/135 box trong Bảng 4.3.
- **Bằng chứng:** batch_report.json (lo4, batch_rule_size); audit_log.csv các dòng lo4.
- **Ví dụ:** s04f07 p6 (pp_id 156), s04f27 p7 (pp_id 405): box nhỏ hơn xe.
- **Tác động:** 135 box Car; điểm của xe nằm ngoài box.
- **Đề nghị:** kiểm hệ số kích thước hoặc đơn vị ở bước xuất box.
- **Đã làm:** scale 1,14 / 1,17 / 1,17 giữ đáy trong lo4_fixed.json; trung vị còn 4,04 × 1,74 × 1,50 m, 73/135 box trong Bảng 4.3.
