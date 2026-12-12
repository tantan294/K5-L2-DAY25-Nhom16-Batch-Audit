# Báo cáo cá nhân · Day 25

- MSSV: 2A202603341
- Họ và tên: Dương Trí Dũng
- Nhóm: N16 · Mã vai: P4
- Phần việc: `prelabel_report.md` (T1), QC ≥ 60 box, `qc.csv`, `decision.md`, lô lo5

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (s01f02) | Sửa pre-label rẻ hơn vẽ mới; vị trí và hướng Car ổn, kích thước cần kiểm | Xem p1–p10: sửa 3/26 box, công 1,5; tâm lệch ≤ 0,24 m, yaw lệch ≤ 2° | Mới xem 10/26 box, chưa kiểm Cyclist và Pedestrian |
| Lô của tôi ở vòng 1 (lo6) | Script báo `L-Z` | Đáy Car cách mặt đất +0,518 m (5 lô kia 0,079 m), Cyclist +0,555 m; E2 70,3% | Mở box ở góc bên để xác nhận, sau đó dịch z và chạy lại script |
| Lô của tôi ở vòng 2 (lo5) | `L-NONE`, tạm đề xuất Release | Đáy Car +0,143 m; tỉ số kích thước Car 1,024/1,008/1,006; lệch tâm Car 0,014 m; Cyclist ngược 3/23 | Soi s01f40 p35 (Car) và p21 (Cyclist); Pedestrian 7/10 box bị E2 cần ghi phiếu lỗi |
| Lô của tôi ở vòng 3 (lo3, lo4) | Chưa xác minh | Script báo lo3 `L-YAW` (7/17 Cyclist ngược), lo4 `L-SIZE` (Car khoảng 0,85×) | Xác minh bản đã sửa; lo3 phải xem ảnh camera ít nhất 2 box |
| Một cảnh báo của script mà tôi cho là nhầm | `L-SIZE` của lo2 ở lượt chạy đầu (đã được script loại) | Car 4,39 × 1,83 × 1,56 m, sát Car điển hình 4,42 × 1,80 × 1,55 m; đáy Car −1,75 m | So với Bảng 4.3, không chỉ so với 5 lô còn lại |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | s01f02 p2 (Car, score 0,93) | Dài 4,89 m, sửa còn 4,44 m; `checks.py` không gắn cờ | Không bỏ qua kích thước dù score cao |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Sau phản biện, tôi giữ Release cho lo6 vì script sau sửa hết `L-Z` và đáy Car về `+0,018 m`; tôi vẫn phân vân vì P4 chưa mở box khác sau sửa để xác minh bằng mắt. Các box mắt trong nhật ký thuộc lượt xác minh của P5.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào?**

Lỗi cả lô là cùng một sai lệch, cùng chiều và cỡ tương tự, lặp trên rất nhiều box của một class, và khác rõ so với các lô còn lại. Nó thường sửa được bằng một phép biến đổi chung. Lỗi một box chỉ xảy ra ở từng trường hợp riêng. Ví dụ `L-Z` ở lo6: trung vị (đáy box Car − mặt đất) là +0,518 m trên 117 box, trong khi trung vị của 5 lô còn lại là 0,079 m. Người khác xác minh được bằng cách chạy `python src/batch_checks.py data` và mở vài box ở góc nhìn bên.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác?**

Giữ khi chỉ số gây cảnh báo về trong ngưỡng, không chỉ số nào khác xấu đi, và các box khác (chưa dùng để chọn tham số) cũng đúng. Ngược lại thì hoàn tác. Ví dụ với lo6, đáy Car cách mặt đất trước sửa là `+0,518 m`; sau sửa là `+0,018 m`, nằm trong ngưỡng `≤ 0,15 m`, và script báo `L-NONE`. P4 chưa mở box khác sau sửa để xác minh bằng mắt; nhật ký ghi P5 mới mở `s04f47 p14` và `s01f43 p5`.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Xem hết 7 box và chọn **Hold**. Trong `ket-qua/diagnosis.json`, ghi `verdict` là Hold, kèm `root_cause` và `qc_shortfall` (ví dụ "Còn 7 box trong bán kính 50 m sau sửa"). Ghi quyết định và lý do vào `ket-qua/decision.md`. Giữ Hold đến lúc nộp.
