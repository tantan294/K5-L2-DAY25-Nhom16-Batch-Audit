# Pre-label có tiết kiệm công không · Nhóm N16

Frame Day 24 đã đo: s01f02 · bản CSV sau khi sửa: `local/t1_final.csv` · lệnh: `python scripts/prelabel.py cost <trước>.csv <sau>.csv --frame s01f02`

| So sánh                 | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
| ----------------------- | ---------: | --: | --: | ---: | ------------------------------------: |
| pre-label → bản bạn sửa |         23 |   3 |   0 |    0 |                                   1,5 |
| pre-label → Day 24 v1   |         15 |   2 |   9 |    6 |                                   9,7 |
| bản bạn sửa → Day 24 v1 |         12 |   5 |   9 |    6 |                                  11,2 |

Vẽ mới toàn bộ tốn 1 × số box. Sửa pre-label tiết kiệm được: 26 − 1,5 = 24,5 (94,2%). Con số này là cận trên vì chỉ 10/26 box (p1–p10) được xem. So với Day 24 v1 (23 box, công 9,7), mức tiết kiệm là 57,8%.

Giới hạn: Day 24 v1 lấy từ `r1_L1_T.csv`; các box p1–p13 trong đó trùng tọa độ và kích thước với pre-label, nên đây không phải nhãn đối chiếu độc lập.

Một lỗi `checks.py` bắt được: một Cyclist cách đó 1,4 m, còn model ghi là Car · Một lỗi nó bỏ sót: p2 (Car), dài 4,89 m được sửa còn 4,44 m (−0,45 m) nhưng không có cờ nào. `checks.py` gắn cờ 12/26 box (E1: 6, E2: 4, E7: 2).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s01f02 | p1 | Car | 0,97 | Chỉnh dưới ngưỡng tính là sửa: tâm 0,11 m, cạnh ≤ 0,13 m, yaw 0° |
| s01f02 | p4 | Car | 0,90 | Tâm lệch 0,09 m, cạnh ≤ 0,17 m, yaw 0° |
| s01f02 | p7 | Car | 0,87 | Tâm lệch 0,06 m, cạnh ≤ 0,11 m, yaw 0° |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s01f02 | p2 | Car | 0,93 | Dài dư 0,45 m dù điểm tin cậy cao |
| s01f02 | p10 | Car | 0,81 | Thấp hơn bản sửa 0,24 m |
| s01f02 | p8 | Car | 0,85 | Thấp hơn bản sửa 0,21 m |

Tôi tin model ở vị trí và hướng của Car trong bán kính khoảng 39 m vì cả 10 box đã xem có tâm lệch ≤ 0,24 m và yaw lệch ≤ 2°. Kích thước thì cần kiểm lại: 3/10 box phải sửa một cạnh hơn 0,2 m. Mẫu chỉ gồm 1 frame, không có Cyclist hay Pedestrian nên chưa kết luận cho hai class này.
