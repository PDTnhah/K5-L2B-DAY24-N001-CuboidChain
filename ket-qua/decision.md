# QC5 — Quyết định lô N001 · Day 24

## Quyết định hiện tại: HOLD

Chưa đủ căn cứ để Release. Cần hoàn thành ba việc nêu dưới đây rồi cập nhật lại phiếu.

### Bộ dữ liệu đối chiếu

- Nhóm/lớp: N001 · L2B. Guideline: `ket-qua/guideline_v0.md`. QA lead: Giang.
- Snapshot chuẩn đối chiếu: `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`, `r2_L4_K2.csv`.
- SHA-256: L1 `4987E0C08F940EF2A6C19BA04254BBC227006223D5AD09ADC15083753524CEBE`; L2 `524F69222E055793A1CFD517A553F56CD10AF27FD62D0343BE7C00DA29F6F5F8`; L3 `273A4AED1FD5A5F407F60F9E6A45EEFD75D6F00E10F81C78F15302A6F09DD7D5`; L4 `6E7BB9E3E0A53C6253CC8951D0716EA4ACB2D3C570A473FF0A32D19AF0223C22`.
- `qc5.csv`: 65 mẫu duy nhất; L1 31, L2 10, L3 13, L4 11. Đã kiểm khóa frame/box với K2; mẫu L4 `s04f30/3575` bị xóa dưới dạng hộp trùng và được ánh xạ sang hộp còn lại `s04f30/3527`.
- Kết quả QC đang lưu: `no` 64, `yes` 0, chờ 1 (Cyclist `s03f30/15309`). Kết luận đã lưu từ lượt QC trước được giữ; lớp và khoảng cách được đồng bộ theo K2. Việc đồng bộ dữ liệu không có nghĩa toàn bộ 64 mẫu đã được xem lại trực quan sau K2.
- Phân tầng mẫu hiện có: Truck/Bus 8; khoảng cách >30–50 m: 24. Mẫu đủ ≥60 và ≥10 cho mỗi phần việc.
- Nhóm QC đề xuất 6 mẫu thuộc bốn frame khó: s01f00 (xe dày, sát nhau), s03f20 (mật độ xe cao), s03f50 (có Bus quá xa để đo) và s03f30 (Cyclist xa, khuất, ít điểm). Đây chưa phải mẫu do Coach chỉ định; Coach/lab chưa xác nhận thay thế hạn ngạch. Bus `s03f50/15407` ở 59,08 m nằm ngoài phạm vi 50 m và không được tính là mẫu cuboid.

### Quét E5 theo frame

- L1 `s01f40`: giữ kết quả quét trước; danh sách box không đổi giữa R1 K2 và R2 K2; 14 box.
- L2 `s02f50`: giữ kết quả quét trước; danh sách box không đổi giữa R1 K2 và R2 K2; 6 box.
- L3 `s03f20`: giữ kết quả quét trước; 36 box; không có phát hiện E5 mới trong biên bản hiện có.
- L4 `s04f30`: QA lead chọn bỏ qua lượt quét lại vì CVAT local chỉ có task L3 `D14-DAY24-N001-L3-A`. R1 K2 có 37 box, R2 K2 có 19 box; chưa có bằng chứng camera/BEV trên K2. Độ phủ QC5 vẫn thiếu và chưa kết luận E5 cho frame này.

### Cổng script trên K2

- `flags.csv` được thay bằng hợp nhất cờ từ bốn snapshot K2: 285 cờ — L1 84, L2 43, L3 62, L4 96.
- Theo mã lỗi: E1 8, E2 22, E3 7, E7 30, E8 218. Đây là cờ cần xem xét, không phải lỗi QC đã xác minh.
- `audit_log_r2.csv`: 17 dòng có lỗi được ghi; đối chiếu chính xác frame/box/mã lỗi với cờ hiện hành cho kết quả `co_bi_script_co=khong` ở 17/17 dòng. Các lỗi đã sửa nên không còn cờ trên snapshot K2.
- Người kiểm Thái đã xác nhận hai thao tác xóa hộp L4 (`s04f30/3562`, `s04f40/3591`); cập nhật xác nhận trong `audit_log_r2.csv`.

### Điều kiện để xét lại

1. Có ít nhất 6 mẫu thuộc frame khó do Coach chỉ định, hoặc có xác nhận rõ của Coach/lab cho cách xử lý thay thế. Phiếu QC5 coi thiếu hạn ngạch này là Hold.
2. Vì QA lead chọn bỏ qua lần quét L4, cần Coach/lab chấp thuận cách thay thế cho độ phủ frame hoặc cung cấp task/dữ liệu L4 để hoàn tất quét. Cho đến khi có một trong hai, chưa đủ điều kiện Release.
Trong 64 mẫu đã kết luận chưa ghi lỗi nặng hoặc lỗi chính; một mẫu mới `s03f30/15309` đang chờ kiểm. Sáu mẫu frame khó hiện do nhóm đề xuất, chưa được Coach/lab xác nhận thay thế hạn ngạch. Độ phủ L4 cũng đã được chọn bỏ qua nhưng chưa có waiver. Vì vậy quyết định vẫn Hold.