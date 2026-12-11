# TEAM · Day 25

- Mã nhóm: N16
- Lớp: L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603304 | Bùi Thanh Tân | P1 | Lead, phụ trách hướng dẫn: kế hoạch (`audit_plan.md`), mã lỗi, luật quyết định, nguyên nhân gốc, `diagnosis.json`; giữ máy chung (đủ 6 lô) và task lo1, lo2 |
| 2A202603177 | Trịnh Đức Hưng | P2 | Script (`src/batch_checks.py`, `batch_report.json`, `script_note.md`, `fix_lot.py`, `batch_report_sau_sua.json`); giữ task `lo3` (`http://localhost:8080/tasks/47/jobs/47`) |
| 2A202603316 | Nguyễn Khải Hưng | P3 | Nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi; giữ task lo4 |
| 2A202603341 | Dương Trí Dũng | P4 | Phụ trách QC: đo mốc T1 (`prelabel_report.md`), QC ≥ 60 box, `qc.csv`, `decision.md`  ; giữ task lo5 |
| 2A202603323 | Bùi Sỹ Tùng | P5 | Thứ 5: nhắc giờ, đổi vòng, kiểm tên tệp, `present.pdf`, `group_report.md`; giữ task lo6 |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Bùi Thanh Tân |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Trịnh Đức Hưng |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Nguyễn Khải Hưng |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Dương Trí Dũng |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P5 · Bùi Sỹ Tùng |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
