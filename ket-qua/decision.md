# Quyết định cho 6 batch · Nhóm N16

Seed QC: `random.seed("N16")` · lệnh: `python scripts/qc_sample.py draw data --group N16 --fixed ket-qua --out ket-qua/qc.csv` · số box rút: 60 · số box đã chấm: xem `qc.csv`

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | `L-XY`, đã sửa (dx −0,4; dy +0,4) | chưa chốt | chưa chốt | | điểm trong box Car 25088 → 35626; E6 18 → 5 box |
| lo2 | Release | `L-NONE` | chưa chốt | chưa chốt | | đáy Car cách mặt đất 0,079 m |
| lo3 | Release | `L-YAW`, đã sửa (Cyclist xoay π) | chưa chốt | chưa chốt | | Cyclist ngược 7/17 → 3/17 |
| lo4 | Release | `L-SIZE`, đã sửa (Car phóng 1,14/1,168/1,174) | chưa chốt | chưa chốt | | Car 3,54×1,49×1,27 → 4,04×1,74×1,50 m |
| lo5 | Release | `L-NONE`, xóa 3 box lẻ | chưa chốt | chưa chốt | | đáy Car cách mặt đất 0,143 m; lệch tâm Car 0,014 m |
| lo6 | Release | `L-Z`, đã sửa (dz −0,5) | chưa chốt | chưa chốt | | đáy Car cách mặt đất 0,518 → 0,018 m |

Luật quyết định nhóm dùng: giữ luật trong README, áp cho file sau sửa. Sau sửa, `batch_checks.py` không còn cảnh báo cả lô ở lô nào. Quyết định dựa trên số đo của script; cột lỗi QC chỉ điền theo box đã xem thật.
