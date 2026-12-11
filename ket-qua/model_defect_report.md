# Báo cáo lỗi model · Nhóm N16

## 1. Tóm tắt

Bốn lô có lỗi cả lô: lo1 lệch vị trí (L-XY), lo3 Cyclist ngược hướng (L-YAW), lo4 Car bị nhỏ (L-SIZE), lo6 box đặt cao 0,5 m (L-Z). lo2 và lo5 không có lỗi cả lô. Nhóm đã sửa bốn lô bằng phép dịch, xoay, co giãn; chạy lại script thì cả 6 lô là L-NONE. Lỗi lẻ vẫn còn và được ghi trong phiếu.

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

<P3 điền: điểm yếu thứ nhất của nhóm ở Day 24, giống hay khác lỗi model>

<P3 điền: điểm yếu thứ hai>

## 5. Chưa xem

Pedestrian, Truck, Bus gần như chưa được mở trong CVAT vì số box ít. Số box đã mở ở từng lô xem trong audit_log.csv; lo5 chưa có dòng nào. Lỗi E4, E5, E8 script không đo được.
