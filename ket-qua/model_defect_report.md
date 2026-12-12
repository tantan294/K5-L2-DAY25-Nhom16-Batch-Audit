# Báo cáo lỗi model · Nhóm N16

## 1. Tóm tắt

Bốn lô có lỗi cả lô: lo1 lệch vị trí (L-XY), lo3 Cyclist ngược hướng (L-YAW), lo4 Car bị nhỏ (L-SIZE), lo6 box đặt cao 0,5 m (L-Z). lo2 và lo5 không có lỗi cả lô. Nhóm đã sửa bốn lô bằng phép dịch, xoay, co giãn; chạy lại script thì cả 6 lô là L-NONE. Lỗi lẻ vẫn còn; các lỗi lẻ đã xem ở lo2 ghi trong TK-4.

## 2. Lỗi theo class × khoảng cách × batch

Mỗi ô: số box bị ít nhất một cờ E2, E3 hoặc E6 / tổng box. Cờ script chỉ là nghi ngờ, và không bắt được lỗi hướng hay vị trí (xem lo1, lo3 ở mục 3).

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 | 22/55 | 24/57 | script, pre-label gốc |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 | script, pre-label gốc |
| lo2 | Car | 1/17 | 3/17 | 4/27 | script, pre-label gốc |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | script, pre-label gốc |
| lo3 | Car | 4/31 | 6/43 | 23/64 | script, pre-label gốc |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | script, pre-label gốc |
| lo4 | Car | 17/28 | 24/51 | 24/56 | script, pre-label gốc |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | script, pre-label gốc |
| lo5 | Car | 8/29 | 17/36 | 16/58 | script, pre-label gốc |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | script, pre-label gốc |
| lo6 | Car | 29/32 | 32/51 | 32/45 | script, pre-label gốc |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 | script, pre-label gốc |

## 3. Nguyên nhân gốc

Các nguyên nhân dưới đây là suy luận của nhóm từ dạng lỗi, chưa kiểm được trực tiếp.

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | quy trình (hoặc cảm biến: calib) | dịch chung (−0,4; +0,4) m làm điểm trong box Car tăng 25088 → 35626; chỉ lô này |
| lo3 | quy trình | Cyclist ngược 7/17 → 3/17 sau khi xoay 180°; Car không bị |
| lo4 | quy trình | chỉ Car nhỏ 0,85 lần; Cyclist cùng lô vẫn đúng (97% trong Bảng 4.3) |
| lo6 | quy trình (hoặc cảm biến: calib) | mọi class cùng cao khoảng 0,5 m; sau dz −0,5 còn 0,018 m |

## 4. So với Day 24

Số Day 24 lấy từ `member_report_v0.md` và `cr_form.csv` của nhóm (audit vòng 1: 9 lỗi tìm thấy sau lượt 3).

- **Điểm yếu 1, kích thước box (E3).** Day 24 có E3 nhiều nhất: 5 lần, trong đó 4 lần do pre-label, ví dụ Car bị ngắn (l ≈ 3,65 m). Day 25 gặp lại cùng kiểu lỗi ở lo4, nhưng là lỗi cả lô: cả 135 Car nhỏ khoảng 0,85 lần, sửa được bằng một phép co giãn thay vì sửa từng box. lo2 còn E3 lẻ ở 4 Cyclist.
- **Điểm yếu 2, lệch tâm box (E7).** Day 24 có 3 lần E7 lẻ từng box (lệch 1,15; 0,80; 0,59 m), phải kiểm từng box ở Top view. Day 25, lo1 lệch đều khoảng (+0,4; −0,4) m trên mọi class: nhìn một box khó thấy, đo cả lô mới ra. lo2 vẫn có 1 Car E7 lẻ.
- **Bài học về xóa box.** Day 24, người kiểm xóa 2 box mà người sau phải thêm lại, nên nhóm đề xuất chỉ xóa khi đã đối chiếu camera và đếm điểm (ĐX-03). Day 25 nhóm xóa 4 box; lý do của 3 box lo5 chưa ghi mã lỗi, là chỗ còn chưa theo đúng đề xuất này.

## 5. Chưa xem

Pedestrian, Truck, Bus gần như chưa được mở trong CVAT vì số box ít. Đã mở 18/40 box (xem audit_log.csv). 3 box lo5 đã xóa chưa ghi mã lỗi. Chưa xác minh bằng mắt box khác sau sửa (cột rechecked của fix_log.csv để trống). Lỗi E4, E5, E8 script không đo được.
