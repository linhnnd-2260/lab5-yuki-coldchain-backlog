# Báo cáo tiến độ — Sprint 1 (giả lập) · 14/12/2026 – 25/12/2026

Iteration trên Project: **Sprint 1**. 10 ngày làm việc.
Đây là sprint **giả lập**: trạng thái và ngày xong do nhóm đặt ra để luyện cách báo cáo, không phải kết quả làm thật.
Số liệu lấy từ Project [LAB-5 Yuki Cold Chain — Backlog & Sprint](https://github.com/users/linhnnd-2260/projects/1), lọc `Sprint = Sprint 1`.

Cam kết đầu sprint: **23 issue, 84 SWP, 226 giờ kế hoạch**.

## 1. Trạng thái cuối sprint

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---:|---:|---|
| Done | 14 | 49 | Đã đóng issue. Gồm cả khung engine 拘束時間 #83 và quy tắc service_window #90 |
| In Review | 2 | 7 | #27 bảng quyền phê duyệt; #87 quy tắc continuous_drive (review phát hiện thêm ca biên: nghỉ kết thúc đúng mốc 4 giờ) |
| In Progress | 3 | 14 | #31 màn YK_USER_ADMIN, #33 test ma trận quyền, #106 test case hệ thống (khoảng 60%) |
| Blocked | 1 | 3 | #104 OPS-LAW-01: đã gửi câu hỏi cho khách ngày 16/12, chưa có trả lời |
| Todo | 3 | 11 | #77 màn audit, #79 quyền điều xe, #107 e2e API — chưa bắt đầu, chuyển sang Sprint 2 |
| **Tổng** | **23** | **84** | Hoàn thành 49/84 SWP = **58%** |

Theo giờ kế hoạch: Done 113 giờ / 226 giờ.
Phần chuyển sang Sprint 2: 9 issue, 35 SWP, 113 giờ kế hoạch (giờ chưa trừ phần đã làm của các issue In Progress và In Review).

## 2. Burndown

![Burndown Sprint 1](progress/sprint1-burndown.svg)

Bảng số liệu của biểu đồ (SWP còn lại cuối mỗi ngày, chỉ trừ issue Done):

| Ngày | 14/12 | 15/12 | 16/12 | 17/12 | 18/12 | 21/12 | 22/12 | 23/12 | 24/12 | 25/12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lý tưởng | 75.6 | 67.2 | 58.8 | 50.4 | 42.0 | 33.6 | 25.2 | 16.8 | 8.4 | 0 |
| Thực tế | 84 | 81 | 78 | 68 | 52 | 44 | 36 | 35 | 35 | 35 |

Thực tế lệch kế hoạch ở ba chỗ:

- **Ngày đầu không có issue nào xong.** Ngày 14/12 cả nhóm dựng môi trường và chạy migration lần đầu.
- **Migration tách schema (#19) tốn khoảng 20 giờ, ước lượng 12 giờ.** Schema LAB-2 có ràng buộc giữa các bảng phải xếp lại thứ tự. Dev-D xong #19 ngày 17/12 thay vì 16/12. RBAC #26 và các issue nền tảng #20, #24 phụ thuộc #19 nên dồn về 18/12.
- **Đường thực tế đi ngang từ 23/12.** Ba ngày cuối nhóm làm các issue lớn (#87 18 giờ, #31, #106) nhưng chưa issue nào qua review. #104 bị chặn vì chờ khách.

Khoảng cách với đường lý tưởng rộng nhất ở ngày cuối: còn 35 SWP.

## 3. Rủi ro trễ

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| Khách chưa trả lời câu hỏi đối chiếu 13 tham số quy tắc tài xế (OPS-LAW-01). Chưa có kết quả thì production không có phiên bản `driver_rule`, thiết kế điều xe chưa đóng băng | #104, #105 | Publish route (#94) ở Sprint 4 (01/02/2027); mốc xong build & test 28/03/2027 | Nhắc khách kèm hạn trả lời 08/01/2027. Engine tiếp tục làm theo cách hiểu hiện tại và test fixture. Giữ #105 làm task dự phòng 15 giờ | BrSE, gửi nhắc 05/01/2027; họp với khách nếu quá 08/01 |
| Quy tắc engine 拘束時間 có thể khó hơn ước lượng: #87 phát sinh ca biên khi review; SWP của nhóm quy tắc chấm thấp (2–3 SWP) so với 18–20 giờ | #85, #87, #88, #89, #91 | Sprint 2–3 (04/01–29/01/2027); API duty-check #93 và publish #94 ở Sprint 4 | Dev-A ưu tiên đóng #87 trong 2 ngày đầu Sprint 2. Viết unit test ca biên theo ví dụ số §5 (#92) song song từng quy tắc, không để dồn cuối | Dev-A, 04/01–06/01/2027; QA viết ca biên từ 04/01 |
| Migration và nền tảng trễ (#19 vượt 8 giờ) | #19, #54 | Migration order_lines #54 (16 giờ) ở Sprint 3 (18/01–29/01/2027); các API đơn hàng phụ thuộc #54 | Dev-D chạy thử #54 trên bản sao dữ liệu LAB-2 ngay trong Sprint 2, trước khi vào Sprint 3 | Dev-D, 11/01–15/01/2027 |
| Sprint 2 nhận thêm 113 giờ chuyển sang, cộng phần đã xếp sẵn | 9 issue chuyển sang | Sprint 2 kết thúc 15/01/2027 | Lập lại Sprint 2: giữ issue nằm trên chuỗi phụ thuộc của engine và RBAC, dời issue không có ai chờ sang Sprint 3. Không giảm buffer 25% của task 🚚 | Nhóm, họp lập kế hoạch 04/01/2027 |
