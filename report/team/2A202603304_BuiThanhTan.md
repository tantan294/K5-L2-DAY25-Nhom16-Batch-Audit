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
| T1 · Frame đo mốc đối chiếu | Không làm; P4 phụ trách T1 | Chỉ kiểm kế hoạch, không tự chấm frame `s01f02` | Dùng kết quả T1 của P4 để đối chiếu công sửa |
| Lô của tôi ở vòng 1 | **lo1:** nghi `L-XY` trên Cyclist, bằng chứng chưa đủ, chưa sửa. **lo2:** nghiêng `L-NONE`, nghi vấn kích thước Cyclist | **lo1:** Cyclist (58 box) lệch tâm 0,277 m, 79% cùng hướng, lô khác gần 0 m; dưới ngưỡng 0,3 m. Đáy Cyclist −1,18 m, tham chiếu −1,56 m. Car chỉ chênh 0,13 m, 38% cùng hướng. **lo2:** Z, yaw, XY bình thường. Cyclist (30 box) chỉ 53% trong Bảng 4.3 (lô khác 97%), cao 0,84 lần, rộng 1,13 lần, E3 gấp 8 lần | **lo1:** vòng 2 mở 2 Cyclist lệch nhiều nhất ở 2 frame và 1 Car ngẫu nhiên, xem nhìn từ trên và bên. 2/3 box cùng lỗi mới sửa, không thì Hold. Không dùng phép dịch (−0,4; 0,4) vì nằm ở mép vùng tìm. **lo2:** mở 2 Cyclist ngoài Bảng 4.3, xem camera có đúng xe đạp không. Sai class lẻ thì ghi phiếu E4, lô vẫn Release |
| Lô của tôi ở vòng 2 | Không mở trực tiếp lo6 ở vai P1; P5 là người ghi lần mở trong nhật ký | Script đo lo6: đáy Car `−1,23 → −1,73 m`, script `L-Z → L-NONE` sau `dz=-0,5 m` | Xác minh thêm phải ghi người mở và frame cụ thể; hiện nhật ký do P5 thực hiện |
| Lô của tôi ở vòng 3 | Không mở trực tiếp lo5 ở vai P1; P4 là người ghi 3 box lẻ | lo5 không có cảnh báo cả lô, sau xóa 3 box script vẫn `L-NONE` | Không ghi là P1 đã soi bằng mắt nếu nhật ký thuộc P4 |
| Một cảnh báo của script mà tôi cho là nhầm | `L-SIZE` trên lo2 ở lần chạy đầu | Kích thước Car lo2 `4,39 × 1,83 × 1,56 m`, gần Car điển hình `4,42 × 1,80 × 1,55 m` | Đã điều kiện script đối chiếu Bảng 4.3; kết luận lo2 là `L-NONE` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Không có box riêng được P1 giữ rồi đổi sau | Quyết định được đưa theo script và vòng 2; P1 không ghi một box cá nhân trong nhật ký | Nếu có box đáng nghi, phải ghi `opened=Y`, class, mã vai và lý do vào `audit_log.csv` |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào?** Lỗi một box là sai riêng ở từng vật thể. Lỗi cả lô là sai lệch lặp lại, cùng chiều, trên nhiều box của một class và khác rõ so với các lô còn lại. Ví dụ `L-XY` ở lo1: 79,3% Cyclist lệch tâm cùng hướng; Cyclist có trung vị độ lệch mặt bằng `0,277 m`, trong khi 5 lô còn lại gần `0 m`. Chạy lại `batch_report.json` và kiểm các box Cyclist có trung vị tâm lệch là cách xác minh.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác?** Giữ phép sửa nếu chỉ số mục tiêu trở về ngưỡng bác bỏ, không làm chỉ số khác xấu đi và box chưa dùng để chọn phép sửa cũng hợp lệ. Với lo1, phép dịch `dx = -0,4 m; dy = +0,4 m` làm trung vị độ lệch tâm Cyclist giảm `0,277 m → 0,023 m`; điểm LiDAR trong box Car tăng `25088 → 35626`. Cách xác minh thêm là mở 2 box Cyclist hoặc Car khác ở frame chưa mở và kiểm box có ôm đúng đám điểm LiDAR, không chỉ nhìn theo script.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?** Chọn **Hold** vì mẫu QC dưới 8 box chưa đủ để kết luận Release hay Rework. Ghi `verdict: "Hold"`, `qc_shortfall: "Còn 7 box trong bán kính 50 m sau sửa"` và `root_cause` vào `ket-qua/diagnosis.json`; ghi quyết định và lý do ở `ket-qua/decision.md`.
