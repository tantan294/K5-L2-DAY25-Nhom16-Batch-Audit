# TK-3 · lo3: Cyclist bị quay ngược đầu

- **Mã:** TK-3
- **Batch:** lo3
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** 7/17 Cyclist (41,2%) lệch hơn 135° so với Car gần nhất, trung vị các lô khác khoảng 20%.
- **Bằng chứng:** batch_report.json (lo3, batch_rule_yaw); audit_log.csv: 3 box camera thấy ngược, 1 box không rõ.
- **Ví dụ:** s03f14 p25 (pp_id 787), s03f45 p2 (pp_id 277), s04f59 p14 (pp_id 817).
- **Tác động:** 38 box Cyclist; sai hướng di chuyển.
- **Đề nghị:** kiểm bước xử lý yaw (cộng π) cho class Cyclist.
- **Đã làm:** xoay 180° 38 Cyclist trong lo3_fixed.json; còn 3/17 lệch, cần xác minh thêm.
