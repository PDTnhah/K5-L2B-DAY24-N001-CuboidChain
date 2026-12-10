# Session · Day 24 · Nhóm N001

## Danh sách frame Coach giao

- Tệp: `local/frames.txt` (24 frame, 6 frame mỗi phần việc)
- SHA256 danh sách frame: `dc642721581575eaf0b0daadd85654300408f34c7d4fc99934dd6f13ba6109fa`
- Sinh lịch: `python scripts/session.py local/frames.txt Thái Thanh Giang Đức --out ket-qua/schedule.csv`

## Vai trò vòng 1

| Phần việc | Frame | T | K1 | K2 |
| --- | --- | --- | --- | --- |
| L1 | s01f00 s01f10 s01f20 s01f30 s01f40 s01f50 | Thái | Thanh | Giang |
| L2 | s02f00 s02f10 s02f20 s02f30 s02f40 s02f50 | Thanh | Giang | Đức |
| L3 | s03f00 s03f10 s03f20 s03f30 s03f40 s03f50 | Giang | Đức | Thái |
| L4 | s04f00 s04f10 s04f20 s04f30 s04f40 s04f50 | Đức | Thái | Thanh |

## Snapshot vòng 1

| Phần việc | r0 (pre-label) | r1_T | r1_K1 | r1_K2 |
| --- | --- | --- | --- | --- |
| L1 | r0_L1.csv | r1_L1_T.csv | r1_L1_K1.csv | r1_L1_K2.csv |
| L2 | r0_L2.csv | r1_L2_T.csv | r1_L2_K1.csv | r1_L2_K2.csv |
| L3 | r0_L3.csv | r1_L3_T.csv | r1_L3_K1.csv | r1_L3_K2.csv |
| L4 | r0_L4.csv | r1_L4_T.csv | r1_L4_K1.csv | r1_L4_K2.csv |

## Chi phí sửa vòng 1 (r0 pre-label → r1_K2)

Lệnh: `python scripts/prelabel.py cost ket-qua/snapshots/r0_L<n>.csv ket-qua/snapshots/r1_L<n>_K2.csv`

| Phần việc | Pre-label | Cuối | Giữ | Sửa | Xóa | Thêm | Chi phí sửa | Vẽ tay | Tiết kiệm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | 214 | 91 | 50 | 25 | 139 | 16 | 70,2 | 91 | 22,9% |
| L2 | 197 | 69 | 47 | 14 | 136 | 8 | 55,8 | 69 | 19,1% |
| L3 | 186 | 91 | 55 | 18 | 113 | 18 | 60,9 | 91 | 33,1% |
| L4 | 94 | 124 | 67 | 16 | 11 | 41 | 52,3 | 124 | 57,8% |

Chi phí sửa = 0,3 × xóa + 1 × thêm + 0,5 × sửa.

Ghi chú: với L2 và L4, `scripts/prelabel.py cost` gặp `ZeroDivisionError` trong hàm `cross()` (cạnh hộp song song với cạnh clip). Số liệu trên lấy từ `local/cost_safe.py`, một wrapper coi trường hợp suy biến đó là điểm cuối `q` thay vì chia cho 0; phần còn lại của script giữ nguyên.

## Nhật ký vòng 1

`ket-qua/audit_log_r1.csv` (141 dòng) dựng tự động từ diff T → K1 → K2 của cả bốn phần việc:
hộp bị xóa ghi E6, hộp được thêm ghi E5 (mức theo khoảng cách), hộp bị sửa ghi mã theo thay đổi
thực tế (E1/E2/E3/E4/E7/E8). Đây là bản nháp máy sinh: người kiểm cần đọc lại từng dòng
và sửa `ma_loi`, `muc`, `ghi_chu` nếu cần trước khi nộp.
