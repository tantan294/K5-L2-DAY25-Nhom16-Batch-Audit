# Kế hoạch kiểm định · Nhóm N16

Dữ liệu được xem trước khi khóa kế hoạch: chỉ số box theo class và số frame (`python check_setup.py --data data --counts`).

| Lô | Frame | Car | Cyclist | Pedestrian | Truck | Bus |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 6 | 142 | 69 | 9 | 0 | 0 |
| lo2 | 6 | 82 | 34 | 14 | 11 | 4 |
| lo3 | 6 | 138 | 38 | 7 | 0 | 0 |
| lo4 | 6 | 135 | 30 | 5 | 0 | 0 |
| lo5 | 6 | 123 | 49 | 10 | 0 | 0 |
| lo6 | 6 | 128 | 59 | 5 | 0 | 0 |

Car có ≥ 82 box ở mọi lô nên là class chính để so lô với lô. Cyclist dùng cho L-YAW. Pedestrian, Truck, Bus quá ít box (≤ 14) nên chỉ dùng làm bằng chứng phụ, không kết luận lỗi cả lô dựa riêng trên các class này.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

Mọi giả thuyết so một lô với **trung vị của 5 lô còn lại** (cùng model PointPillars) và với giá trị tham chiếu trong README. Lệch giống nhau ở mọi lô thì đó là lỗi của model, không phải lỗi cả lô.

- **H1 · `L-Z`:** Có ít nhất một lô có đáy box Car bị nâng hoặc hạ đều, vì một độ lệch z cố định trong quy trình xuất pre-label sẽ dịch mọi box như nhau.
  - Chỉ số: trung vị (z − h/2 − `ground_z`) của Car.
  - Cảnh báo khi |trung vị| > 0,3 m **và** lệch > 0,2 m so với trung vị của 5 lô còn lại.
  - **Bác bỏ nếu** cả 6 lô có |trung vị đáy − mặt đất| ≤ 0,15 m và chênh nhau ≤ 0,1 m.
- **H2 · `L-SIZE`:** Có ít nhất một lô có kích thước Car bị nhân một hệ số chung, vì đây là kiểu lỗi khi đổi đơn vị hoặc đổi thứ tự trục l/w/h.
  - Chỉ số: tỉ số trung vị dài, rộng, cao của Car trong lô so với trung vị 5 lô còn lại; tỉ lệ box Car nằm trong Bảng 4.3.
  - Cảnh báo khi một tỉ số nằm ngoài [0,92; 1,08] **hoặc** tỉ lệ trong Bảng 4.3 thấp hơn các lô khác ≥ 20 điểm %.
  - **Bác bỏ nếu** mọi tỉ số của mọi lô nằm trong [0,95; 1,05] và tỉ lệ trong Bảng 4.3 chênh nhau < 10 điểm %.
- **H3 · `L-XY`:** Có ít nhất một lô có tâm box lệch đều trên mặt bằng, vì sai calib LiDAR hoặc sai gốc tọa độ khi xuất sẽ đẩy mọi box cùng một hướng.
  - Chỉ số: vector trung vị (tâm box − tâm các điểm LiDAR trong box) theo x và y, chỉ tính box Car có ≥ 20 điểm.
  - Cảnh báo khi độ dài vector trung vị > 0,3 m **và** ≥ 60% box lệch cùng hướng (±45°).
  - **Bác bỏ nếu** độ dài vector trung vị ≤ 0,15 m ở mọi lô.
- **H4 · `L-YAW`:** Có ít nhất một lô có Cyclist bị quay ngược đầu hàng loạt, vì Cyclist ít điểm LiDAR nên model dễ nhầm đầu và đuôi, và lỗi xử lý yaw (cộng π) sẽ làm điều này xảy ra trên cả class.
  - Chỉ số: tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m (`ctx.neighbors`).
  - Cảnh báo khi tỉ lệ này cao hơn trung vị 5 lô còn lại ≥ 25 điểm % và lô có ≥ 20 Cyclist có Car lân cận.
  - Đây chỉ là dấu hiệu: phải xem ảnh camera ít nhất 2 box để xác nhận hướng đi thật.
  - **Bác bỏ nếu** tỉ lệ ngược của mọi lô chênh trung vị chung ≤ 15 điểm %.
- **H5 · `L-NONE`:** Ít nhất một lô không có lỗi cả lô. Lô nào không vượt ngưỡng nào ở H1–H4 thì mặc định là `L-NONE`, không cảnh báo, vì báo nhầm lỗi cả lô bị trừ điểm.
  - **Bác bỏ nếu** cả 6 lô đều vượt ít nhất một ngưỡng trên và việc mở box xác nhận đúng.

## 2. Thống kê sẽ tính (script)

Mỗi chỉ số tính theo từng class trong từng lô, chỉ lấy box trong bán kính ngang 50 m.

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car (chính), Cyclist, Pedestrian | đáy tham chiếu trong README (Car −1,74 m) và `ctx.ground_z` | \|đáy − mặt đất\| > 0,3 m và lệch > 0,2 m so với 5 lô còn lại → `L-Z` |
| Trung vị dài / rộng / cao | Car (chính), Cyclist | trung vị cùng class của 5 lô còn lại; Car điển hình 4,42 × 1,80 × 1,55 m | tỉ số ngoài [0,92; 1,08] → `L-SIZE` |
| Tỉ lệ box nằm trong Bảng 4.3 | Car, Cyclist, Pedestrian | 5 lô còn lại | thấp hơn ≥ 20 điểm % → `L-SIZE` |
| Vector trung vị (tâm box − tâm điểm LiDAR) theo x, y | Car có ≥ 20 điểm | 0 m và 5 lô còn lại | độ dài > 0,3 m và ≥ 60% box cùng hướng → `L-XY` |
| Tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | Cyclist | trung vị 5 lô còn lại | cao hơn ≥ 25 điểm % → `L-YAW` (cần camera xác nhận) |
| Tỉ lệ box bị cảnh báo theo từng mã E1–E8 | mọi class | 5 lô còn lại | cao gấp ≥ 2 lần trung vị → mở box xem `L-OTHER` |
| Số box ít điểm LiDAR (< 5 điểm) | mọi class | 5 lô còn lại | chỉ ghi vào phiếu lỗi (E6 box ma), không kết luận lỗi cả lô |

Sau khi sửa, chạy lại script với `--fixed ket-qua`. Phép sửa được giữ khi chỉ số của lô về trong ngưỡng **bác bỏ** ở mục 1 và không làm xấu chỉ số khác.

## 3. Ngân sách 40 lần mở box

T1 dùng một frame Day 24, không thuộc 6 lô, nên không tốn lượt.

- **Vòng 2:** tối đa 3 box để xác nhận cảnh báo trước khi sửa.
- **Vòng 3:** ≥ 2 box *khác* để xác minh sau khi sửa.
- **Dự phòng:** P1 (Lead) giữ và cấp khi có lý do ghi trong `audit_log.csv`.

lo1, lo2, lo3 và lo5 được thêm dự phòng vì nhiều Cyclist (H4 cần xem camera) hoặc nhiều class (lo2 có Truck và Bus).

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 2 | 7 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách rút box:

- **Lô có cảnh báo:**
  - Vòng 2 mở 2 box bị cảnh báo nặng nhất (độ lệch lớn nhất ở chỉ số gây cảnh báo), ở 2 frame khác nhau.
  - Vòng 2 mở thêm 1 box ngẫu nhiên cùng class (seed = `N16`), để xem lỗi có lặp trên box "bình thường" không.
  - Vòng 3 mở 2 box chưa mở, ở frame khác, để xác minh bản đã sửa.
- **Lô không có cảnh báo:**
  - Vòng 2 mở 2 box ngẫu nhiên (seed = `N16`), gồm 1 Car gần (< 25 m) và 1 Cyclist, để tránh bỏ sót.
  - Lượt còn lại chuyển về dự phòng.
- Mỗi lần mở ghi một dòng `opened=Y` trong `audit_log.csv`, cột `reviewer` ghi mã vai P1–P5. P3 cập nhật tổng số lượt sau mỗi vòng.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:**
  - Mở tối đa 3 box và xem góc nhìn bên cùng camera để xác nhận trước khi sửa cả batch.
  - Với `L-YAW`, phải xem ảnh camera ở ít nhất 2 box.
  - Nếu 3 box không cho thấy cùng một lỗi thì dừng mở, ghi **Hold** cho cảnh báo đó và không sửa cả lô.
- **Coi batch không có lỗi hàng loạt khi:**
  - Không chỉ số nào vượt ngưỡng ở mục 2.
  - Hoặc độ lệch giống với ≥ 4 lô khác. Khi đó là lỗi chung của model: ghi vào `model_defect_report.md`, lô vẫn **Release**.
  - Vẫn mở ngẫu nhiên 2 box để tránh bỏ sót.
- **Kết luận là lỗi hàng loạt khi** cả ba điều sau đều đúng:
  1. Chỉ số của một class có ≥ 20 box vượt ngưỡng.
  2. Lệch rõ so với 5 lô còn lại.
  3. ≥ 2 trong 3 box mở ra thấy cùng một lỗi, cùng chiều, cùng cỡ.
- **Sửa:**
  - Dùng tham số đo được từ chỉ số (ví dụ `--dz` = −trung vị độ lệch đáy), áp cho cả class bị lỗi.
  - Chạy lại script: chỉ số phải về trong ngưỡng bác bỏ, và 2 box xác minh ở vòng 3 phải đúng.
  - Nếu chỉ số xấu đi thì hoàn tác.
- **Dừng mở box của một lô khi:**
  - Đã có kết luận kèm 2 box xác minh sau sửa.
  - Hoặc đã dùng hết phần ngân sách của lô đó. Muốn thêm thì xin dự phòng từ P1, kèm lý do.
- **Quyết định** theo bảng Release / Hold / Rework trong README, áp cho tệp cuối (`final_file`). Hold và Rework ghi `root_cause`.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi (ghi bổ sung 12/12 14:54, sau giờ khóa; thay đổi thực hiện ở T3 ngày 11/12): `L-SIZE` thêm điều kiện đối chiếu Bảng 4.3 để tránh báo nhầm lo2; `L-XY` thêm phép dịch thử theo số điểm trong box vì tâm điểm không đủ nhạy khi lệch lớn; `L-YAW` xét cả trường hợp 15–19 cặp kèm chiều làn vì lo3 chỉ có 17 cặp (xem script_note.md).
- thay đổi (ghi bổ sung 12/12 14:54): lo3 mở 4 box, hơn mức 3 của vòng 2, dùng 1 lượt dự phòng vì box pp_id 957 không rõ hướng.
