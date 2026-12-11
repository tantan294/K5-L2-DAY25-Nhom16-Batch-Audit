# Báo cáo cá nhân · Day 25

- MSSV: 2A202603304
- Họ và tên: Bùi Thanh Tân
- Mã vai: P1 (Lead, phụ trách hướng dẫn)
- Nhóm: N16

## Phần việc

- Viết và push `ket-qua/audit_plan.md` trước 15:00: giả thuyết H1–H5, ngưỡng, chia 40 lượt soi.
- Giữ máy chung (đủ 6 lô) và task lo1, lo2; chạy lại script để đối chiếu `batch_report.json`.
- T4 vòng 1: đọc `evidence` của lo1, lo2 và bàn giao cho P2.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 | **lo1:** nghi `L-XY` trên Cyclist, bằng chứng chưa đủ, chưa sửa. **lo2:** nghiêng `L-NONE`, nghi vấn kích thước Cyclist | **lo1:** Cyclist (58 box) lệch tâm 0,277 m, 79% cùng hướng, lô khác gần 0 m; dưới ngưỡng 0,3 m. Đáy Cyclist −1,18 m, tham chiếu −1,56 m. Car chỉ chênh 0,13 m, 38% cùng hướng. **lo2:** Z, yaw, XY bình thường. Cyclist (30 box) chỉ 53% trong Bảng 4.3 (lô khác 97%), cao 0,84 lần, rộng 1,13 lần, E3 gấp 8 lần | **lo1:** vòng 2 mở 2 Cyclist lệch nhiều nhất ở 2 frame và 1 Car ngẫu nhiên, xem nhìn từ trên và bên. 2/3 box cùng lỗi mới sửa, không thì Hold. Không dùng phép dịch (−0,4; 0,4) vì nằm ở mép vùng tìm. **lo2:** mở 2 Cyclist ngoài Bảng 4.3, xem camera có đúng xe đạp không. Sai class lẻ thì ghi phiếu E4, lô vẫn Release |
| Lô của tôi ở vòng 2 | | | |
| Lô của tôi ở vòng 3 | | | |
| Một cảnh báo của script mà tôi cho là nhầm | | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

## Exit ticket

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?
