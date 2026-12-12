# Báo cáo cá nhân · Nguyễn Khải Hưng · 2A202603316 · P3

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Tôi không tự đo; đây là số của nhóm (frame s01f02). Sửa pre-label rẻ hơn vẽ mới. | pre-label → bản sửa: giữ 23, sửa 3, công 1,5 (mới xem 10/26 box); pre-label → Day 24 v1: công 9,7. | Cần xem thêm Cyclist và Pedestrian. |
| Lô của tôi ở vòng 1 (lo4) | Nghi lỗi cả lô `L-SIZE` trên Car: box bị nhỏ. Chưa mở box nên chưa xác nhận. | Trung vị Car 3,54 × 1,49 × 1,27 m, bằng 0,877 / 0,856 / 0,852 lần 5 lô còn lại (ngưỡng 0,92–1,08); 0/135 Car nằm trong Bảng 4.3 (5 lô kia 57%). Cyclist bình thường (97% trong bảng). | Mở tối đa 3 Car ở frame khác nhau, xem góc nhìn bên và camera. Nếu đúng thì phóng to Car khoảng 1,17 lần, giữ đáy box (`--keep-base`), rồi đo lại. |
| Lô của tôi ở vòng 2 (lo3) | Lỗi cả lô `L-YAW` trên Cyclist, đã xác nhận bằng camera. | 7/17 Cyclist (41,2%) lệch yaw > 135° so với Car gần nhất trong 8 m, trung vị các lô khác 20%. Camera: 3 box ngược 180° (s03f14 p25, s03f45 p2, s04f59 p14), s03f45 p3 không rõ. | Xoay Cyclist 180°, đo lại, xác minh trên box khác ở frame khác. |
| Lô của tôi ở vòng 3 (lo1, lo2) | lo1 hết cảnh báo sau sửa theo script; tôi chưa ghi kết quả xác minh bằng mắt. lo2 không sửa cả lô. | lo1: median_xy_mag_cyclist 0,277 → 0,023 m; điểm trong box Car 25088 → 35626. | Mở 2 box lo1 khác (pp_id 64, 46) trên bản đã sửa. |
| Một cảnh báo của script mà tôi cho là nhầm | `L-SIZE` trên lo2 ở lượt chạy đầu (đã được bỏ). | Car lo2 4,39 × 1,83 × 1,56 m, gần xe điển hình 4,42 × 1,80 × 1,55 m; lệch +9,1% chiều dài so với 5 lô kia vì các lô đó dự đoán Car ngắn hơn. | Giữ điều kiện đối chiếu Bảng 4.3 trước khi báo `L-SIZE`. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Không có box riêng mà P3 quyết định giữ rồi phải sửa riêng | Hai box lo4 đều là bằng chứng xác nhận lỗi kích thước cả lô, sau đó phóng cả class Car `1,14/1,168/1,174` | Không ghi một quyết định box không có trong nhật ký; giữ cách sửa cả lô và ghi kết quả script |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Tôi còn phân vân ở lo3 vì sau khi xoay vẫn còn 3/17 Cyclist lệch ngược, box s03f45 p3 không rõ hướng, và chưa mở box khác để xác minh.

## Phần việc đã làm

- Vai P3: giữ nhật ký mở box và sửa, đếm ngân sách, báo cáo lỗi model, phiếu lỗi.
- Vòng 1: đọc kết quả script của lo4.
- Vòng 2: mở 2 box lo4 (pp_id 156, 405); cùng P2 kiểm lo3 và ghi nhật ký, fix_log.

## Exit ticket

1. Lỗi một box chỉ làm sai riêng box đó. Lỗi cả lô là cùng một sai lệch lặp trên cả một class của lô, nên đo bằng thống kê và thường sửa được bằng một phép biến đổi chung. Ví dụ `L-SIZE` ở lo4: trung vị Car 3,54 × 1,49 × 1,27 m, bằng 0,877 / 0,856 / 0,852 lần 5 lô còn lại, và 0/135 Car nằm trong Bảng 4.3.
2. Giữ phép sửa khi chạy lại script thì chỉ số gây cảnh báo về trong ngưỡng, không chỉ số nào xấu đi, và box khác (chưa dùng để chọn phép sửa) cũng đúng; ngược lại thì hoàn tác. Ví dụ lo3: tỉ lệ Cyclist ngược hướng giảm từ 41,2% (7/17) xuống 17,6% (3/17). Cách xác minh là mở 2 Cyclist chưa mở, ở frame khác, và xem camera; nhóm chưa làm bước này.
3. Chọn **Hold**, vì lô dưới 8 box không đủ mẫu để kết luận. Ghi `verdict: "Hold"` cùng `qc_shortfall` (còn bao nhiêu box đủ điều kiện) và `root_cause` cho lô đó trong `ket-qua/diagnosis.json`.
