# QC5 — Quyết định lô N001 · Day 24

## Quyết định hiện tại: HOLD

Chưa đủ căn cứ để Release. Cần hoàn thành ba việc nêu dưới đây rồi cập nhật lại phiếu.

### Bộ dữ liệu đối chiếu

- Nhóm/lớp: N001 · L2B. Guideline: `ket-qua/guideline_v0.md`. QA lead: Giang.
- Snapshot chuẩn đối chiếu: `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`, `r2_L4_K2.csv`.
- SHA-256: L1 `4987E0C08F940EF2A6C19BA04254BBC227006223D5AD09ADC15083753524CEBE`; L2 `524F69222E055793A1CFD517A553F56CD10AF27FD62D0343BE7C00DA29F6F5F8`; L3 `273A4AED1FD5A5F407F60F9E6A45EEFD75D6F00E10F81C78F15302A6F09DD7D5`; L4 `6E7BB9E3E0A53C6253CC8951D0716EA4ACB2D3C570A473FF0A32D19AF0223C22`.
- `qc5.csv`: 64 mẫu duy nhất; L1 31, L2 10, L3 12, L4 11. Đã kiểm khóa frame/box với K2; mẫu L4 `s04f30/3575` bị xóa dưới dạng hộp trùng và được ánh xạ sang hộp còn lại `s04f30/3527`.
- Kết quả QC đang lưu: `no` 64, `yes` 0, chờ 0. Kết luận đã lưu từ lượt QC trước được giữ; lớp và khoảng cách được đồng bộ theo K2. Việc đồng bộ dữ liệu không có nghĩa toàn bộ 64 mẫu đã được xem lại trực quan sau K2.
- Phân tầng mẫu hiện có: Truck/Bus 8; khoảng cách >30–50 m: 23. Mẫu đủ ≥60 và ≥10 cho mỗi phần việc.
- Frame khó do Coach chỉ định: 0 đủ điều kiện. Coach không cung cấp danh sách frame bẫy; các dòng từng ghi “frame bẫy” được phân loại ngẫu nhiên/chưa rõ, không tính vào hạn ngạch Coach.

### Quét E5 theo frame

- L1 `s01f40`: giữ kết quả quét trước; danh sách box không đổi giữa R1 K2 và R2 K2; 14 box.
- L2 `s02f50`: giữ kết quả quét trước; danh sách box không đổi giữa R1 K2 và R2 K2; 6 box.
- L3 `s03f20`: giữ kết quả quét trước; 36 box; không có phát hiện E5 mới trong biên bản hiện có.
- L4 `s04f30`: **chờ quét lại**. R1 K2 có 37 box, R2 K2 có 19 box. CVAT local hiện chỉ có task L3 `D14-DAY24-N001-L3-A`, không có task L4 để xác nhận camera và BEV trên bộ K2. Chưa kết luận E5 cho frame này.

### Cổng script trên K2

- `flags.csv` được thay bằng hợp nhất cờ từ bốn snapshot K2: 285 cờ — L1 84, L2 43, L3 62, L4 96.
- Theo mã lỗi: E1 8, E2 22, E3 7, E7 30, E8 218. Đây là cờ cần xem xét, không phải lỗi QC đã xác minh.
- `audit_log_r2.csv`: 17 dòng có lỗi được ghi; đối chiếu chính xác frame/box/mã lỗi với cờ hiện hành cho kết quả `co_bi_script_co=khong` ở 17/17 dòng. Các lỗi đã sửa nên không còn cờ trên snapshot K2.
- Hai dòng xóa hộp L4 (`s04f30/3562`, `s04f40/3591`) vẫn ghi chú người kiểm chưa duyệt; cần người kiểm xác nhận trước khi khóa hồ sơ.

### Điều kiện để xét lại

1. Có ít nhất 6 mẫu thuộc frame khó do Coach chỉ định, hoặc được Coach/lab chấp thuận rõ ràng một cách xử lý thay thế.
2. Quét lại L4 `s04f30` bằng task/dữ liệu R2 K2 và ghi kết quả cùng bằng chứng vào `qc5-frames.csv`.
3. Người kiểm xác nhận hai thao tác xóa L4 trong `audit_log_r2.csv`; sau đó đối chiếu lại nhật ký và quyết định.

Không phát hiện lỗi nặng hay lỗi chính trong 64 kết quả QC hiện đang lưu. Tuy nhiên, các điều kiện hạn ngạch và quét frame chưa hoàn thành nên chưa thể Release.