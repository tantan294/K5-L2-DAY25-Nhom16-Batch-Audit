# TK-4 · lo2: lỗi lẻ ở Cyclist và một Car lệch vị trí

- **Mã:** TK-4
- **Batch:** lo2
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E3, E7
- **Hiện tượng:** trong 5 box đã mở, 4 Cyclist sai kích thước (E3) và 1 Car lệch khoảng 1 m (E7).
- **Bằng chứng:** audit_log.csv các dòng lo2; batch_report.json (lo2): 53% Cyclist trong Bảng 4.3.
- **Ví dụ:** s03f33 p6 (cao 1,13 m, cắt mất bánh); s05f28 p3 (rộng 1,37 m, trùm đuôi ô tô); s01f05 p3 (cao 1,15 m, sau hàng rào cây); s01f44 p6 (cao 0,92 m, ảnh tối); s01f44 p9 (Car lệch theo chiều sâu).
- **Tác động:** lỗi rải rác từng box, không phải lỗi cả lô nên lo2 vẫn Release. Mẫu QC ghi s01f05 p3 là OK, khác nhật ký, cần xem lại.
- **Đề nghị:** kiểm chiều cao box Cyclist khi vật bị che hoặc là xe máy điện.
- **Đã làm:** không sửa; lo2 giữ pre-label gốc.
