# TK-1 · lo6: mọi box đặt cao khoảng 0,5 m

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** đáy Car cao hơn mặt đất quanh box 0,518 m, các lô khác khoảng 0,079 m.
- **Bằng chứng:** batch_report.json (lo6, batch_rule_base): median_base_car −1,23 so với tham chiếu −1,74; audit_log.csv các dòng lo6.
- **Ví dụ:** s01f43 p5 (pp_id 487): đáy −1,56 m sau khi sửa.
- **Tác động:** cả 192 box ở mọi class; nếu Release bản gốc thì mọi box lơ lửng.
- **Đề nghị:** kiểm hiệu chỉnh trục z (calib hoặc bước xuất pre-label).
- **Đã làm:** dz −0,5 trong lo6_fixed.json, đáy Car còn cách mặt đất 0,018 m; xóa 1 box ma, xoay 1 Cyclist.
