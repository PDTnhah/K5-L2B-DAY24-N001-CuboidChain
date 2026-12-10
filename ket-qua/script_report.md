# Báo cáo sprint script · Nhóm N001

Script lead: Nguyễn Ngọc Đức. Tệp: `ket-qua/checks.py`.
Đo bằng `scripts/script_eval.py` trên 8 snapshot `r1_L1..L4_T` (đối chiếu audit lượt 2) và `r1_L1..L4_K1` (đối chiếu audit lượt 3). Không đo trên `_K2`.
Nguồn số: `ket-qua/script_eval_r1.json`, `ket-qua/flags_eval_r1.csv`.
Precision trong báo cáo là **cận dưới** (`precision_toi_thieu`): người kiểm cũng bỏ sót, nên một cờ không khớp audit chưa chắc là cờ nhầm.

## 1. Các luật

| Luật | Mã lỗi | Bắt gì | Ngưỡng |
| --- | --- | --- | --- |
| R_DAY | E2 | Đáy hộp lệch mặt đường | > 0,3 m |
| R_SIZE | E3 | Dài/rộng/cao ngoài Bảng 4.3 | ± 15% |
| R_PTS | E6 | Quá ít điểm LiDAR trong hộp | < 5 điểm |
| R_OVERLAP (mới) | E6 | Hai hộp trùng nhau, cờ hộp có ít điểm hơn | BEV-IoU > 0,30 |
| R_AXIS (mới) | E1 | Trục hộp lệch trục chính của cụm điểm xe | > 30°, cần ≥ 30 điểm và cụm đủ dài |
| R_REVERSE (mới) | E1 | Xe ngược đầu so với các xe cùng làn | ≥ 2 xe ngược chiều, 0 xe cùng chiều, trong 15 m, lệch ngang ≤ 1,5 m |
| R_SPILL (mới) | E7 | Điểm của vật tràn sát ngoài mép hộp (lệch tâm hoặc hộp hụt) | ≥ 10 điểm và ≥ 10% số điểm trong hộp |
| R_OCCL (mới, thêm sau lần đo 1) | E8 | Cờ `occluded` không khớp số tia nhìn bị chặn từ LiDAR tới hộp | `occluded=0` mà ≥ 2/5 tia bị chặn; `occluded=1` mà 0/5 tia bị chặn |

## 2. Lần đo 1 · 7 luật · theo mã lỗi

| Mã lỗi | Recall (khớp / audit) | Precision (khớp / cờ) |
| --- | --- | --- |
| E1 | 1/3 = 0,333 | 1/17 = 0,059 |
| E2 | 2/3 = 0,667 | 2/90 = 0,022 |
| E3 | 1/8 = 0,125 | 1/27 = 0,037 |
| E4 | 0/4 = 0 (không có luật) | `null`: 0 cờ |
| E6 | 2/21 = 0,095 | 2/31 = 0,065 |
| E7 | 2/5 = 0,400 | 2/61 = 0,033 |
| E8 | 0/52 = 0 (không có luật) | `null`: 0 cờ |
| **Tổng** | **8/96 = 0,083** | **8/226 = 0,035** |

Ngoài mẫu đối chiếu: 45 dòng audit (E5: 44, E8: 1). E5 là vật bị thiếu nên không có hộp và ID để nối với cờ. Các dòng này không tính vào mẫu số.
`null` ở precision của E4 và E8 nghĩa là không có cờ nào để tính, không phải precision bằng 0.

## 3. Lần đo 1 · theo luật

| Luật | Cờ | Khớp | Precision | Nhận xét |
| --- | ---: | ---: | --- | --- |
| R_DAY | 90 | 2 | 2/90 = 0,022 | Chiếm 40% tổng cờ (90/226), trong khi audit chỉ có 3 dòng E2. Cần mở mẫu cờ để biết lỗi ở ước lượng mặt đường hay ở người kiểm (mục 6) |
| R_SPILL | 61 | 2 | 2/61 = 0,033 | Quá nhạy ở ngưỡng 10%, nhưng bắt được 2/5 lỗi E7 |
| R_SIZE | 27 | 1 | 1/27 = 0,037 | Lỗi E3 thường nằm trong dải kích thước của lớp, nên luật dải khó bắt (recall 1/8) |
| R_OVERLAP | 16 | 0 | 0/16 = 0 | Chưa khớp ca nào. Cần xem có phải nhóm người đứng sát nhau không |
| R_PTS | 15 | 2 | 2/15 = 0,133 | Precision cao nhất trong 7 luật |
| R_AXIS | 14 | 1 | 1/14 = 0,071 | Bắt được 1/3 lỗi E1 |
| R_REVERSE | 3 | 0 | 0/3 = 0 | Quá ít cờ để kết luận. Mở cả 3 ca để xem |

Tổng cờ theo luật bằng tổng cờ theo mã lỗi: E1 = 14 + 3 = 17 và E6 = 16 + 15 = 31, khớp với bảng ở mục 2.

## 4. Ví dụ từ dữ liệu thật

Nguồn: `flags_eval_r1.csv` (lần đo 2, 8 luật). Có 58 cờ khớp audit: 50 của R_OCCL và 8 của các luật khác.

Cờ đúng (khớp audit):
1. `s02f10 #4632` · R_DAY · E2 · snapshot `r1_L2_T`. Audit lượt 2 cũng ghi E2 cho hộp này.
2. `s04f00 #3472` · R_SPILL · E7 · snapshot `r1_L4_T`. Audit ghi E7. Sau lượt K1, hộp này vẫn còn cờ R_SIZE (E3) và R_SPILL, nên cần xem lại ở `r1_L4_K2`.
3. `s01f00 #24940` · R_PTS · E6 · snapshot `r1_L1_T`. Audit ghi E6 (hộp ma); hộp không còn ở lượt K1.

Cờ chưa khớp audit, ứng viên cờ nhầm (precision là cận dưới nên chưa kết luận là nhầm khi chưa mở `bev_viz.py`):
1. `s04f30 #3570` · R_OVERLAP · E6 · snapshot `r1_L4_K1`. Hộp thuộc nhóm ID 3558–3596 chỉ xuất hiện sau lượt K1 (mục 6, ý 5). Nếu đúng là hộp trùng thì đây là cờ đúng mà nhật ký lượt 3 bỏ sót, không phải cờ nhầm.
2. `s03f20 #15272` · R_DAY · E2 · snapshot `r1_L3_T`. Frame này có 14 cờ R_DAY, nhiều nhất trong bộ. Cờ dồn cả frame gợi ý mặt đường dốc làm ước lượng đáy sai, tức nhiều khả năng là cờ nhầm do luật.
Trạng thái: chưa mở `bev_viz.py`. Lệnh kiểm: `python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L4_K1.csv --data-vf "<DATA_VF>" --checks ket-qua/checks.py --out ket-qua/bev/r1_L4_K1` (đổi snapshot thành `r1_L3_T` cho ca 2).

## 5. Ca tự tạo minh họa luật mới (ghi riêng, không tính vào số đo)

Số ca thật khớp audit của từng luật mới: R_OCCL 50, R_SPILL 2, R_AXIS 1, R_OVERLAP 0, R_REVERSE 0. Vì R_OVERLAP và R_REVERSE chưa có ca thật nào khớp audit, nhóm dùng các ca tự tạo dưới đây để minh họa.

Cảnh giả lập: mặt đường phẳng, xe là khối điểm đặc.

| Ca | Tình huống tạo ra | Luật bắt | Kết quả |
| --- | --- | --- | --- |
| 1 | Hộp đúng | — | Không cờ |
| 2 | Hộp trùng với ca 1 (dời 0,3 m) | R_OVERLAP | E6, đúng |
| 3 | Hộp xoay 45° so với xe | R_AXIS, R_SPILL | E1, E7, đúng |
| 4 | Ba xe cùng làn, hộp giữa quay 180° | R_REVERSE | E1 chỉ ở hộp giữa, đúng |
| 5 | Hộp dời tâm 0,8 m | R_SPILL | E7, đúng |
| 6 | Xe bị xe phía trước che, `occluded=0` | R_OCCL | E8, đúng |
| 7 | Xe đứng trống, `occluded=1` | R_OCCL | E8, đúng |
| 8 | Xe chỉ thấy hai mặt (hình chữ L, như LiDAR thật), hộp đúng | — | Không cờ |

## 6. Nhận xét

1. **Recall thấp chủ yếu vì phần lớn lỗi không có luật nào bắt.** E8 chiếm 52/96 dòng (54%) và E4 chiếm 4/96. Chỉ tính các mã có luật (E1, E2, E3, E6, E7) thì recall là 8/40 = 20%. Vì vậy nhóm thêm R_OCCL cho E8 (mục 7).
2. **Hai luật tạo phần lớn cờ nhầm.** R_DAY và R_SPILL ra 151/226 cờ (67%) nhưng chỉ khớp 4. Một hộp giữ nguyên qua hai lượt sẽ bị cờ cả ở `_T` lẫn `_K1`, nên số hộp riêng biệt bị cờ ít hơn số cờ.
3. **R_DAY: 90 cờ trong khi người kiểm chỉ ghi 3 lỗi E2.** Có hai khả năng, cần mở khoảng 5 cờ bằng `bev_viz.py` để phân biệt:
   - Phần lớn cờ là đúng: người kiểm đang bỏ qua lỗi đáy. Đây là phát hiện quan trọng, vì sai đáy bị trừ điểm khi so gold. Hành động: thêm bước kiểm view Side vào guideline.
   - Phần lớn cờ là nhầm (mặt đường dốc, lề đường): đề xuất nới ngưỡng hoặc đổi cách ước lượng mặt đường.

   Cờ R_DAY dồn vào vài frame: `s03f20` 14 cờ, `s04f20` 10 cờ, `s01f10` và `s03f10` mỗi frame 8 cờ. Cờ dồn theo frame thường là dấu hiệu mặt đường dốc, nên mở các frame này trước.
4. **R_SPILL quá nhạy.** Đề xuất nâng `SPILL_RATIO` từ 0,10 lên 0,25 và `SPILL_MIN_POINTS` từ 10 lên 20. Cách đổi: gửi qua form đề xuất, chỉ áp dụng khi đã được duyệt.
5. **Cờ E6 tập trung ở một chỗ.** 30/31 cờ E6 (R_OVERLAP 16/16 và R_PTS 14/15) nằm trong `r1_L4_K1`, ở frame `s04f30` (18 cờ) và `s04f40` (12 cờ). Tất cả rơi vào 36 hộp có ID 3558–3596, các ID này chỉ xuất hiện sau lượt K1. Có dấu hiệu lượt K1 đã thêm nhiều hộp chồng nhau hoặc ít điểm. Không cờ nào khớp audit lượt 3. Cần so số hộp của hai frame này trong `r1_L4_T`, `r1_L4_K1` và `r1_L4_K2`:
   - Hộp vẫn còn ở K2: lỗi bị bỏ lọt qua lượt 3. Ghi `nguon_loi=K1` khi bổ sung nhật ký.
   - Hộp đã bị xóa ở K2 nhưng audit không có dòng nào: nhật ký lượt 3 đang thiếu.
   Đây là ví dụ cho bài học "người kiểm cũng có thể tạo lỗi"; ghi như phản hồi về quy trình, không dùng để xếp hạng người.
6. **Có hộp được sửa mà không có dòng nhật ký.** 15 hộp bị cờ ở `r1_L1_T` không còn bị cờ ở `r1_L1_K1`, ví dụ `s01f50 #25132–25138` (cờ R_DAY và R_SIZE). Chỉ 2 hộp trong số đó (#24929, #24940) khớp dòng audit. Cần soát xem nhật ký lượt 2 của L1 có thiếu dòng cho các hộp đã sửa hay xóa không.
7. **R_REVERSE 0/3:** quá ít cờ để kết luận, mở cả 3 ca (`s03f00 #15213` ở T và K1, `s04f30 #3576`).
8. **E5 có 44 dòng ngoài mẫu: cả nhóm đang thiếu nhiều vật.** Script không bắt được lỗi E5. QA lead cần quét kỹ các frame cho QC5, vì một E5 nặng đã xác minh trong 30 m là đủ khiến cả lô Rework.
9. **Giới hạn đã biết.** R_AXIS không phân biệt đầu/đuôi (ngược đầu 180° để R_REVERSE bắt). R_REVERSE cần ít nhất 2 xe cùng làn. R_OCCL chỉ xấp xỉ quy tắc che khuất 15–20% bằng 5 tia nhìn. Nếu hộp đặt lệch, điểm của chính vật nằm ngoài hộp có thể bị tính là vật cản.

## 7. Lần đo 2 · 8 luật (thêm R_OCCL) · vòng 1

Chạy lại `script_eval.py` với cùng audit và snapshot vòng 1. 7 luật cũ giữ nguyên ngưỡng và cho đúng số cờ như lần đo 1, chỉ thêm R_OCCL.

| Chỉ số | Lần đo 1 (7 luật) | Lần đo 2 (8 luật) |
| --- | --- | --- |
| Recall E8 | 0/52 = 0 | 50/52 = 0,962 |
| Precision R_OCCL | — | 50/543 = 0,092 |
| Recall tổng | 8/96 = 0,083 | 58/96 = 0,604 |
| Precision tổng | 8/226 = 0,035 | 58/769 = 0,075 |

R_OCCL theo phần việc (cờ khớp / cờ):

| Phần việc | L1 | L2 | L3 | L4 |
| --- | --- | --- | --- | --- |
| R_OCCL | 0/153 | 13/113 | 37/116 | 0/161 |

Đọc kết quả:
- Recall tổng tăng từ 8/96 lên 58/96 nhờ R_OCCL. Recall E8 cao một phần vì luật cờ rất rộng: R_OCCL cờ 313 hộp riêng biệt, tức 313/338 = 93% số hộp bị ít nhất một luật cờ. Một luật cờ gần hết các hộp thì recall cao là điều dễ hiểu, nên phải đọc recall cùng với precision.
- Toàn bộ 50 cờ khớp nằm ở L2 và L3; L1 và L4 có 314 cờ R_OCCL nhưng không có dòng audit E8 nào để đối chiếu. Nghĩa là người kiểm L1 và L4 không ghi lỗi E8, chứ chưa chắc là cờ nhầm. Nhóm cần thống nhất việc kiểm cờ `occluded` trong guideline v1, nếu không precision của R_OCCL sẽ còn bị đánh giá thấp hơn thực tế.
- Đề xuất cho vòng 2: nâng `OCCL_BLOCKED_ON` từ 2 lên 3 để giảm cờ, gửi qua form đề xuất đổi quy tắc.
