# Guideline v1 · 3D Cuboid · Nhóm N001

Bản v1 giữ nguyên v0, chỉ đổi các ý ghi trong mục 6 (changelog). Áp dụng cho vòng 2 và QC 5.

Cuboid **Shape** trên từng frame, vật trong **≤ 50 m** (ưu tiên ≤ 30 m). Kiểm trên Top, Side, Front rồi đối chiếu ảnh camera. Mỗi dòng nhật ký ghi `ghi_chu` kèm Rule ID và số đo, ví dụ `R-N001-03: đáy cao 0,45 m ở Side view`.

## 1. Năm class, không thêm, không đổi tên

| Class | Gồm | Không gồm |
|---|---|---|
| **Car** | Xe chủ yếu chở người: sedan, hatchback, wagon, van, minivan, SUV, jeep; taxi, xe cảnh sát, cấp cứu thân xe con | Xe bán tải, xe chở hàng (→ Truck) |
| **Truck** | Xe chở hàng hoặc xe chuyên dụng cỡ lớn: **bán tải**, xe tải, xe ben, đầu kéo, van chở hàng, xe công trình. Rơ-moóc cũng là Truck, **vẽ cuboid riêng** tách khỏi đầu kéo | |
| **Bus** | Xe buýt thường, xe buýt nối toa, xe khách lớn, minibus chở khách | |
| **Pedestrian** | Người đi bộ ở mọi tư thế; **người dắt xe đạp, xe máy** | Người đang lái hoặc ngồi trên xe hai bánh (→ Cyclist), người trong xe, mannequin, tượng |
| **Cyclist** | Xe đạp, xe đạp điện, xe máy, xe tay ga, xe ba bánh **có người lái**. Cuboid gồm cả xe và người | Xe hai bánh dựng bên đường, không có người (không vẽ) |

## 2. Quy tắc cuboid

| Rule ID | Quy tắc và tiêu chí đo | Mã lỗi |
|---|---|---|
| R-N001-01 | **Hình dạng:** mỗi vật một cuboid riêng, bao trọn điểm LiDAR của vật, gồm phần chìa ra (gương, thùng) và phần bị che suy luận được. Tâm hộp lệch tâm cụm điểm **≤ 0,3 m** trên Top view | E6, E7 |
| R-N001-02 | **Hướng:** vạch đỏ `+X` theo hướng di chuyển, hoặc về đầu xe nếu đứng yên (xác định đầu, đuôi bằng ảnh camera). Người: theo hướng đi hoặc hướng mặt. Yaw lệch **≤ 30°** | E1 |
| R-N001-03 | **Đáy:** chạm mặt đường; khoảng hở hoặc độ chìm **≤ 0,3 m** | E2 |
| R-N001-04 | **Kích thước:** sai số trên ba view: Car, Bus, Truck **±5%**; Pedestrian, Cyclist **±10%**; nằm trong khoảng Bảng 4.3 | E3 |
| R-N001-05 | **Vật thưa điểm:** thấy **≥ 15%** thể tích hộp thì vẽ. Ít hơn chỉ vẽ khi ảnh camera rõ, không thì bỏ qua và ghi `ghi_chu`. **Hộp có dưới 5 điểm LiDAR chỉ giữ khi ảnh camera thấy rõ vật** | E5, E6 |
| R-N001-06 | **Occluded:** bật khi vật bị vật khác che một phần; hộp vẫn bao trọn phần suy luận được | E8 |
| R-N001-07 | **Car/Truck:** bán tải, van chở hàng, xe có thùng hàng → Truck; van, minivan, SUV chở người → Car. **Van không có cửa kính hông ở hàng sau (thùng kín) → Truck.** Đối chiếu dải kích thước Bảng 4.3 | E4 |
| R-N001-08 | **Pedestrian/Cyclist:** dắt xe → Pedestrian; ngồi hoặc lái xe → Cyclist, hộp gồm cả người và xe | E4 (nặng) |

## 3. Bảng 4.3 — kích thước tham chiếu (mét)

| Loại | Class | Dài | Rộng | Cao |
|---|---|---|---|---|
| Sedan, hatchback | Car | 3,8 – 5,0 | 1,70 – 1,90 | 1,40 – 1,60 |
| SUV, minivan, van chở người | Car | 4,4 – 5,3 | 1,80 – 2,10 | 1,65 – 2,10 |
| Bán tải | Truck | 5,2 – 6,2 | 1,85 – 2,10 | 1,80 – 2,00 |
| Xe tải hộp, xe tải nhẹ | Truck | 5,5 – 9,0 | 2,00 – 2,55 | 2,40 – 3,50 |
| Xe tải nặng, đầu kéo | Truck | 6,0 – 12,0 | 2,40 – 2,60 | 3,00 – 4,00 |
| Rơ-moóc sau đầu kéo | Truck | 8,0 – 16,0 | 2,50 – 2,60 | 3,50 – 4,10 |
| Rơ-moóc nhỏ (sau xe con) | Truck | 2,0 – 5,0 | 1,50 – 2,20 | 0,80 – 2,50 |
| Máy xúc, cần cẩu, xe lu | Truck | 4,0 – 12,0 | 2,00 – 3,20 | 2,50 – 4,00 |
| Xe buýt thường | Bus | 10,0 – 12,5 | **2,50 – 2,90** | 3,00 – 3,50 |
| Xe buýt nối toa | Bus | 17,0 – 18,5 | **2,50 – 2,90** | 3,00 – 3,40 |
| Người lớn | Pedestrian | 0,4 – 0,9 | 0,5 – 0,9 | 1,50 – 1,95 |
| Trẻ em | Pedestrian | 0,3 – 0,6 | 0,3 – 0,6 | 0,90 – 1,40 |
| Xe đạp có người | Cyclist | 1,6 – 1,9 | 0,50 – 0,70 | 1,60 – 1,90 |
| Xe máy có người | Cyclist | 1,8 – 2,3 | 0,70 – 0,95 | 1,40 – 1,80 |
| Xe ba bánh có người | Cyclist | 2,5 – 3,5 | 1,00 – 1,50 | 1,50 – 2,00 |

## 4. Mã lỗi

| Mã | Lỗi | Cách nhận ra | Mức |
|---|---|---|---|
| E1 | Sai hướng | Lệch > 90° (ngược đầu); lệch 30°–90° | nặng; chính |
| E2 | Sai đáy | Đáy lơ lửng hoặc chìm > 0,3 m | chính |
| E3 | Sai kích thước | Một chiều lệch > 15% so với vật, hoặc ngoài Bảng 4.3 | chính |
| E4 | Sai lớp | Car/Truck, Bus/Truck sai; Pedestrian ↔ Cyclist | chính; nặng |
| E5 | Thiếu vật | Vật đủ điểm hoặc rõ trên camera trong 50 m mà không có hộp | nặng nếu ≤ 30 m, còn lại chính |
| E6 | Hộp ma | Hộp không có vật thật (mặt đất, tường, cây) | chính |
| E7 | Lệch tâm | Tâm lệch > 0,3 m so với cụm điểm | chính |
| E8 | Sai occluded | Bật hoặc tắt sai theo R-N001-06 | nhẹ |

## 5. Khi không chắc

Không đoán cho xong. Ghi frame, box_id và loại nghi vấn vào `ghi_chu`, rồi hỏi Coach: **UNCERTAIN_CLASS** (Car/Truck, Bus/Truck, Pedestrian/Cyclist), **UNCERTAIN_SCOPE** (quanh 50 m, quá thưa điểm), **ATTRIBUTE_CHECK** (không chắc occluded), **LOW_VISIBILITY** (đêm, mưa, ngược sáng, quá xa).

## 6. Changelog v0 → v1

| # | Rule ID | Thay đổi | Mã đề xuất | Trạng thái |
|---|---|---|---|---|
| 1 | R-N001-04 (Bảng 4.3) | Bus: nới chiều rộng lên 2,90 m | ĐX-01 | cho_duyet |
| 2 | R-N001-05 | Hộp dưới 5 điểm LiDAR chỉ giữ khi ảnh camera thấy rõ vật | ĐX-02 | cho_duyet |
| 3 | R-N001-07 | Van thùng kín, không có cửa kính hông hàng sau → Truck | ĐX-03 | cho_duyet |

Chỉ thay đổi ở trạng thái `da_duyet` mới có hiệu lực. Đề xuất `tu_choi` thì xoá khỏi v1 và giữ câu chữ v0.
