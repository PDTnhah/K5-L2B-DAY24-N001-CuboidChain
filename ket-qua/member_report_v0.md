# Báo cáo điểm yếu và hành động cải thiện · v0

**Nhóm:** N001 · L2B · Day 24
**Mốc:** Sau vòng 1, trước khi đo vòng 2
**Nguồn:** `audit_report_r1.json`, `audit_log_r1.csv`, `script_report.md`, `session.md`, `TEAM.md`.

## Cách đọc số liệu

Số lỗi dưới đây là số lỗi được ghi trong audit trên phần việc do từng người làm tác giả; chúng **không phải số lỗi do cá nhân gây ra và không dùng để xếp hạng**. Audit vòng 1 được `session.md` ghi là bản nháp sinh tự động từ diff snapshot T → K1 → K2, nên các dòng cần được người phụ trách audit xác nhận trước khi dùng làm kết luận cuối.

## Điểm yếu và hành động theo thành viên

| Thành viên | Vai trò/vùng audit vòng 1 | Tín hiệu trong audit | Hành động thử ở vòng 2 |
|---|---|---|---|
| **Thái** | T L1; K1 L4; phụ trách gom audit và snapshot | Trên L1 ghi nhận E6=15, E5=6; khi kiểm L4 còn 1 E6 trong báo cáo tồn sau K1. | Với hộp bị xóa/thêm, đối chiếu vật thật trên camera và điểm LiDAR trước khi chốt; kiểm hộp mới thêm có trùng hộp khác không. Ghi đủ box/frame và lý do cho mỗi thay đổi. |
| **Thanh** | T L2; K1 L1; phụ trách guideline và mã lỗi | Trên L2 ghi nhận E8=13, E3=5, E2=3; báo cáo không liệt kê lỗi còn tồn sau K1 ở L1. | Dùng cùng một trình tự kiểm occluded trên camera và LiDAR; ghi số đo kích thước và khe đáy khi gắn E3/E2. Chọn một chỉ số đếm lỗi E8/E3 trên số hộp đã kiểm để so vòng 2. |
| **Giang** | T L3; K1 L2; phụ trách nghiệm thu QC5 | Trên L3 ghi nhận E8=40; khi kiểm L2 còn 13 E8 trong báo cáo tồn sau K1. | Trước khi chốt thuộc tính occluded, đối chiếu ảnh camera với mức che trong LiDAR và ghi căn cứ. Thống nhất cách áp R-N001-06 với người kiểm còn lại. |
| **Đức** | T L4; K1 L3; phụ trách sprint script | Trên L4 ghi nhận E5=37; khi kiểm L3 còn E5=1, E6=1 và E8=5 trong báo cáo tồn sau K1. | Quét vật đủ điều kiện trong 50 m theo từng frame để tìm E5; sau lượt kiểm, rà riêng các hộp vừa thêm/xóa và thuộc tính occluded. Với script, tập trung giảm cờ tràn trước khi đề xuất thay ngưỡng. |

`audit_report_r1.json` ghi tổng cộng 21 lỗi còn tồn sau K1: Giang 13 E8, Thái 1 E6, Đức 1 E5 + 1 E6 + 5 E8; không có dòng tồn sau K1 cho Thanh trong báo cáo này. Đây là thống kê của bản audit hiện có, không phải đánh giá năng lực cá nhân.

## Điểm yếu chung của nhóm

1. **Nhật ký cần được soát với snapshot.** Báo cáo script ghi nhận 15 hộp bị cờ ở `r1_L1_T` không còn bị cờ ở `r1_L1_K1`, nhưng chỉ 2 hộp khớp dòng audit. Cần kiểm tra nhật ký lượt 2 L1 xem thiếu thay đổi nào; lặp lại phép đối chiếu cho các phần việc khác trước khi chốt vòng 2.
2. **E5 cần lượt quét riêng.** Script không phát hiện E5; báo cáo ghi 44 dòng E5 nằm ngoài mẫu đối chiếu. Mỗi phần việc cần quét frame và ghi rõ vật thiếu, khoảng cách, bằng chứng camera/điểm LiDAR.
3. **Luật hình học tạo nhiều cờ cần xem trực tiếp.** Ở lần đo 8 luật, recall là 58/96 = 60,4%, precision tối thiểu là 58/769 = 7,5%. R_DAY khớp 2/90 cờ (2,2%), R_SPILL khớp 2/61 (3,3%). Cờ R_DAY dồn ở `s03f20` (14), `s04f20` (10), `s01f10` và `s03f10` (mỗi frame 8); cần mở một mẫu ở các frame này để phân biệt lỗi đáy với ảnh hưởng mặt đường dốc.
4. **R_OCCL tăng recall nhưng còn quá rộng.** R_OCCL khớp 50/52 E8 (recall 96,2%), đồng thời có 543 cờ; precision tối thiểu 50/543 = 9,2%. Nhóm cần thống nhất tiêu chí nhìn camera và LiDAR trước khi điều chỉnh ngưỡng. Chỉ áp dụng đề xuất ngưỡng qua quy trình duyệt guideline.

## Cam kết đo ở vòng 2

- Mỗi thành viên chọn một chỉ số gắn với hành động ở bảng trên và ghi mục tiêu trước khi bắt đầu vòng 2.
- Dùng cùng định nghĩa và mẫu số ở hai vòng; báo số lỗi cùng số hộp đã kiểm, không chỉ ghi phần trăm.
- So snapshot với audit sau mỗi lượt để ghi đủ thay đổi và xác định lỗi còn tồn.
- Đối chiếu chỉ số vòng 2 với gold do Coach cung cấp; giữ phần báo cáo v0 này làm mốc ban đầu, không sửa ngược số liệu vòng 1.
