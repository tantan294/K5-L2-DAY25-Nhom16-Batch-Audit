# Báo cáo cá nhân · Trịnh Đức Hưng · 2A202603177 · P2

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | `s01f02`: pre-label tiết kiệm `57,8%` công so với Day 24 v1 (công `9,7` trên 23 box); Car gần (< 39 m) khá ổn về tâm/yaw nhưng hay sai kích thước cạnh (`3/10` box sửa > 0,2 m). | `pre-label → bản sửa`: giữ 23, sửa 3, xóa 0, thêm 0 (công `1,5`, cận trên vì mới xem 10/26 box); `pre-label → Day 24 v1`: giữ 15, sửa 2, xóa 9, thêm 6 (công `9,7`). `checks.py` gắn cờ 12/26 box (E1: 6, E2: 4, E7: 2) nhưng bỏ sót `p2` dư dài `0,45 m`. | Chưa có Cyclist/Pedestrian trong 10 box đầu nên cần kiểm kỹ 2 class này trên 6 lô Day 25. |
| Lô của tôi ở vòng 1 (`lo3`) | Xác nhận lỗi cả lô `L-YAW` trên `Cyclist` (các chỉ số `L-Z`, `L-SIZE`, `L-XY` đều sạch). | Script: `Cyclist` (`n = 38`) trong 8 m quanh Car có `7/17 = 41,2%` lệch yaw > 135° (`+21,2 điểm %` so với trung vị 5 lô kia `20,0%`); theo chiều làn `52,6%` ngược vs `13,2%` thuận (6/6 frame). Camera (mở 3 box trên task 47): `787` (`s03f14:p25`) **ngược**, `277` (`s03f45:p2`) **ngược**, `957` (`s03f45:p3`) đánh sai đối tượng → đủ 2/3 box cùng lỗi quay ngược 180°. | Chờ P3 ghi 3 dòng `audit_log.csv` và chốt để P2 chạy `fix_lot.py --class Cyclist --dyaw 3.14159`, đo lại `batch_report_sau_sua.json`, rồi bàn giao Vòng 3 mở xác minh ≥ 2 box Cyclist khác. |
| Lô của tôi ở vòng 2 (`lo1`, `lo2`) | | | |
| Lô của tôi ở vòng 3 (`lo6`) | | | |
| Một cảnh báo của script mà tôi cho là nhầm | `L-SIZE` trên `lo2` ở lượt chạy đầu (đã sửa ngưỡng để bỏ). | Khi chỉ so tỉ số với 5 lô PointPillars, `lo2` có Car dài hơn `+9,1%` (`4,39 × 1,83 × 1,56 m` vs `~4,03 m`) và Cyclist thấp hơn (`1,48 m` vs `1,75 m`). Nhưng `lo2` không có `score` PP (`None`), kích thước Car khớp sát xe điển hình README (`4,42 × 1,80 × 1,55 m`), đáy Car `-1,75 m` (chuẩn `-1,74 m`), `E2 = 13,2%` và `E6 = 0,9%` thấp nhất 6 lô. | Đã thêm điều kiện đối chiếu trung vị với Bảng 4.3 trong `src/batch_checks.py`; mở 2 box ngẫu nhiên (`seed = "N16"`) ở Vòng 2 để xác nhận `lo2` sạch (`L-NONE`). |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

## Phần việc đã làm

- Vai P2 (Script): mở rộng `src/batch_checks.py` đủ 5 `batch_rule_*` (`L-Z`, `L-SIZE`, `L-XY`, `L-YAW`, tỉ lệ cờ E) so từng lô với 5 lô còn lại và Bảng 4.3; xuất `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/script_note.md`, pass `tests/test_tools.py` và `labkit --checkpoint script`.
- Giữ task CVAT `lo3` (`http://localhost:8080/tasks/47/jobs/47`).
- T4 Vòng 1: đọc evidence `lo3` và hỗ trợ soi camera 3 box (`787`, `277`, `957`) xác nhận `L-YAW` trên `Cyclist`.

## Exit ticket

1. Lỗi một box chỉ xảy ra rải rác trên từng vật thể đơn lẻ (ví dụ `pp_id = 957` ở `lo3` bị gắn nhầm đối tượng), không đại diện cho cả lô. Lỗi cả lô là một sai lệch hệ thống lặp đồng nhất trên cả một class hoặc toàn lô, đo được qua thống kê chênh lệch rõ so với 5 lô còn lại và thường sửa được bằng một phép biến đổi chung. Ví dụ `L-Z` ở `lo6`: trung vị `base − ground_z` của Car là `+0,518 m` (lệch `+0,439 m` so với trung vị 5 lô còn lại `0,079 m`), Cyclist `+0,555 m`, và tỉ lệ `E2` toàn lô lên tới `70,3%` (gấp `2,3×` trung vị).
2. *(Điền sau khi chạy `fix_lot.py`, `batch_report_sau_sua.json` và xác minh Vòng 3)*
3. Chọn **Hold**, vì lô dưới 8 box trong bán kính 50 m không đủ mẫu QC để kết luận Release hay Rework. Ghi `"verdict": "Hold"`, chuỗi mô tả `"qc_shortfall"` (ghi rõ số box đủ điều kiện còn lại) và `"root_cause"` vào `ket-qua/diagnosis.json`, đồng thời giữ quyết định Hold đến lúc nộp `submit-d25`.
