# Báo cáo nhóm · Day 25

- Mã nhóm và level: N16 · L2
- Phân công trong [TEAM.md](../../TEAM.md)

## Kết quả 6 lô

| Lô | Chẩn đoán ban đầu | Phép sửa giữ lại | Kết quả QC (số box hợp lệ, lỗi) | Quyết định |
|---|---|---|---|---|
| lo1 | `L-XY`, lệch vị trí | dx −0,4; dy +0,4 m, cả 220 box | 9 box, 0 lỗi; 2 box khác ghi mức lỗi nhưng thiếu mã | Release |
| lo2 | `L-NONE` | không sửa | 10 box, 0 lỗi | Release |
| lo3 | `L-YAW`, Cyclist ngược hướng | xoay 180° 38 Cyclist | 9 box, 0 lỗi | Release |
| lo4 | `L-SIZE`, Car bị nhỏ | phóng Car 1,14 / 1,17 / 1,17, giữ đáy, 135 box | 10 box, 0 lỗi | Release |
| lo5 | `L-NONE` | xóa 3 box lẻ | 9 box, 0 lỗi | Release |
| lo6 | `L-Z`, box cao 0,5 m | dz −0,5 m cả 192 box; xóa 1 box ma, xoay 1 Cyclist | 11 box, 0 lỗi | Release |

QC: seed `N16`, rút 60 box, 58 box có kết quả hợp lệ.

## Số liệu chính

- Ngân sách: đã mở 18/40 box.
- lo1: điểm LiDAR trong box Car tăng 25088 → 35626.
- lo3: Cyclist lệch ngược so với Car gần nhất 7/17 → 3/17.
- lo4: trung vị Car 3,54 × 1,49 × 1,27 → 4,04 × 1,74 × 1,50 m.
- lo6: đáy Car cách mặt đất 0,518 → 0,018 m.
- Chạy lại script sau sửa: cả 6 lô là `L-NONE`.

## Chỗ còn yếu

- Sau khi sửa, chưa mở box khác để xác minh bằng mắt.
- lo1 sửa dựa trên 2 box mở và phép dịch thử của script.
- Nguyên nhân gốc là suy luận từ dạng lỗi, chưa kiểm trực tiếp.

## Dẫn chứng

Trong [thư mục bài nộp](../../ket-qua/): `batch_report.json`, `batch_report_sau_sua.json`, `audit_log.csv`, `fix_log.csv`, `qc.csv`, `decision.md`, `diagnosis.json`, `tickets/`.

## Kết luận sau phản biện và điều nhóm bỏ sót

<nhóm điền: giữ hay đổi quyết định, vì sao, và điều bỏ sót sau khi coach công bố đáp án>
