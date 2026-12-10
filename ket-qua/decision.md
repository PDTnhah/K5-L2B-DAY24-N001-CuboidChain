# QC5 — Quyết định lô N001 · Day 24

## Quyết định: RELEASE

### Phiếu đã tính

- Nhóm/lớp: N001 · L2B. Nguồn frame: `ket-qua/schedule.csv`, 24 frame (6 mỗi phần việc). Guideline: v0. Người phụ trách QC5: Giang.
- Snapshot đối chiếu: `r1_L1_K2.csv`–`r1_L4_K2.csv`; SHA256 bộ snapshot theo thứ tự L1→L4: `9F58CDCFAEC89A5F3CDA828696139A7480381A2AF0818B9A03EDA11C8DE06F54`.
- Mẫu cuboid: 64 mẫu duy nhất — L1 31, L2 10, L3 12, L4 11. `dung_sai=no`: 64; `yes`: 0; chưa kết luận: 0; `ambiguous_pending=yes`: 0; khóa trùng: 0.
- Mức lỗi: nặng 0, chính 0, nhẹ 0; tỷ lệ lỗi chính 0/64 = 0%.
- Hạn ngạch: ít nhất mỗi phần việc 10/10; Truck/Bus 8 mẫu; dải 30–50 m có 23 mẫu.
- Frame bẫy: 6 cuboid được chọn từ danh sách QC nhóm cung cấp: L1 `s01f00/24911`, `s01f00/24919`, `s01f00/24921`, `s01f00/25140`, `s01f10/24944`, `s01f50/25091`.
- Quét E5: 4 frame đã lên danh sách, 4 đã quét, đủ L1–L4; E5 xác minh 0, gồm E5 nặng 0, E5 chính 0, ca chờ 0.
- Đối chiếu phạm vi: 64/64 khóa frame/box nằm trong schedule và snapshot tương ứng; khoảng cách đều ≤50 m. Không phát hiện hàng trùng.

### Cách xử lý frame bẫy

Coach không cung cấp danh sách hoặc hướng dẫn frame bẫy. Theo chỉ đạo của người phụ trách QC5, sáu dòng được đánh dấu `frame bẫy` trong danh sách nhóm cung cấp được dùng làm nhóm mẫu bẫy cho phép tính QC5. Biên bản ghi rõ nguồn này là danh sách nhóm, không gán cho Coach.

### Các cập nhật hồ sơ

- Đánh dấu sáu mẫu trap trong `qc5.csv`; bổ sung mẫu L1 `s01f50 / 25091` (Q055), kiểm số đo K2/Data-VF và ảnh cam05, kết quả `no`.
- Ghi nhận 9 box đã được kiểm lại theo xác nhận của nhóm; giữ kết quả `no`.
- Box Bus L3 `s03f30 / 15404` được đối chiếu với `rework_L3.csv`: 11.57×2.895×3.215 m, chiều rộng trong dải Bus 2.50–2.90 m.

Với các số liệu trên, ngưỡng mẫu, độ phủ, nhật ký và lỗi đều đạt điều kiện Release trong phiếu QC5.
