# Báo cáo điểm yếu và hành động cải thiện · v1

**Nhóm:** N001 · L2B · Day 24
**Mốc:** Sau vòng 2, đối chiếu bộ snapshot K2 theo guideline v0.
**Nguồn:** `schedule.csv`, `audit_log_r2.csv`, `flags.csv`, `snapshots/r2_L*_K2.csv`, `qc5.csv`, `qc5-frames.csv`.

## Cách đọc số liệu

Số dòng audit là số vấn đề được ghi nhận và sửa trong lượt 2/3, không dùng để quy trách nhiệm cá nhân. Cờ `checks.py` là tín hiệu để mở kiểm tra; cờ không tự xác nhận lỗi. Số cờ K2 không thể so trực tiếp với tỷ lệ vòng 1 vì vòng 1 dùng snapshot và tập đối chiếu khác.

## Kết quả theo phần việc

| Phần việc | Tác giả vòng 2 | Snapshot K2 | Cờ script còn lại | Dòng audit vòng 2 | Nhận xét hành động |
|---|---|---:|---:|---:|---|
| L1 | Thái | 91 box | 84 | 8 | Nhật ký ghi 7 E2 và 1 E3; các box đã sửa không còn trùng cờ cùng mã lỗi ở K2. |
| L2 | Thanh | 69 box | 43 | 7 | Nhật ký ghi 1 E1, 5 E2, 1 E3; box 4723 có hai mã lỗi riêng. K2 không còn cờ khớp các lỗi đã ghi. |
| L3 | Giang | 91 box | 62 | 0 | Không có lỗi trong `audit_log_r2.csv`; đây không đồng nghĩa không có lỗi, cần tiếp tục đọc các cờ và đối chiếu frame. |
| L4 | Đức | 95 box | 96 | 2 | Hai E6 liên quan hộp bị xóa; người kiểm đã xác nhận thao tác xóa. Việc quét lại `s04f30` được bỏ qua theo yêu cầu QA lead, nên độ phủ QC vẫn thiếu. |
| **Tổng** |  | **346 box** | **285** | **17** | 17/17 lỗi audit không còn bị script cờ trên K2. |

Tác giả/kiểm vòng 2 theo lịch: L1 Thái → Giang; L2 Thanh → Đức; L3 Giang → Thái; L4 Đức → Thanh.

## Kết quả cổng script

| Mã lỗi | Cờ K2 |
|---|---:|
| E1 | 8 |
| E2 | 22 |
| E3 | 7 |
| E7 | 30 |
| E8 | 218 |
| **Tổng** | **285** |

R_OCCL/E8 chiếm 218/285 cờ (76,5%), cho thấy luật này vẫn tạo phần lớn tín hiệu cần xem thủ công. Không diễn giải 285 cờ là 285 lỗi. Trong audit 17 dòng, cờ hiện hành khớp chính xác 0; điều này phù hợp với các lỗi đã được sửa và vắng khỏi snapshot K2, nhưng không đo recall trên các lỗi còn bị bỏ sót.

## Kết quả QC5

Bộ QC có 65 mẫu: L1 31, L2 10, L3 13, L4 11; Truck/Bus 8; dải >30–50 m có 24. Có 64 kết quả `no` và một mẫu Cyclist đang chờ kiểm. Khóa mẫu đã được đối chiếu với K2; hộp L4 `3575` bị xóa được ánh xạ sang hộp trùng còn lại `3527`. Các kết luận từ lượt QC trước được giữ lại, không tuyên bố đã xem lại trực quan toàn bộ 64 mẫu sau vòng 2.

Ba frame L1/L2/L3 giữ kết quả quét đã có vì danh sách hộp tại frame QC không đổi. Frame L4 `s04f30` thay đổi từ 37 xuống 19 hộp và QA lead chọn bỏ qua quét lại vì CVAT local chỉ có task L3; độ phủ R2 vẫn chưa đạt. Coach không cung cấp danh sách frame khó. QC lead đề xuất sáu mẫu từ s01f00, s03f20, s03f50 và s03f30; đây chưa phải mẫu Coach chỉ định nên cần Coach/lab chấp thuận cách thay thế. Bus s03f50/15407 ở 59,08 m được giữ ngoài mẫu 50 m. Một Cyclist s03f30/15309 ở 41,18 m được thêm vào mẫu và để chờ kiểm do xa, khuất, ít điểm.

Quyết định QC5 vẫn **HOLD**: hai thao tác xóa L4 đã được xác nhận, nhưng độ phủ frame L4 bị bỏ qua và hạn ngạch 6 mẫu Coach chỉ định chưa được đáp ứng/miễn trừ; mẫu Cyclist mới đang chờ kết luận.

## Hành động tiếp theo

1. Xin Coach/lab xác nhận cách xử lý hạn ngạch 6 mẫu frame khó khi không có danh sách chỉ định.
2. QA lead đã chọn bỏ qua quét L4 vì CVAT local không có task L4; xin Coach/lab chấp thuận cách thay thế cho độ phủ frame hoặc cung cấp task/dữ liệu L4.
3. Người kiểm đã xác nhận hai thao tác xóa L4; nhật ký vòng 2 đã được cập nhật.
4. Mở kiểm các cờ K2, ưu tiên R_OCCL/E8; chỉ bổ sung audit khi đã xác minh, không chuyển cờ script thành lỗi tự động.
5. Sau phản hồi Coach/lab, cập nhật `decision.md` theo cùng bộ hash K2 và quyết định Release/Rework/Hold mới.