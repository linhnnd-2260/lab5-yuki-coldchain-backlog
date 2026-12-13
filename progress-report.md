# Báo cáo tiến độ — Sprint 1 (giả lập) · 14/12/2026 – 25/12/2026

Iteration trên Project: **Sprint 1**, 10 ngày làm việc.
Đây là sprint **giả lập**. Trạng thái, ngày xong và số giờ thực tế do nhóm đặt ra để luyện cách báo cáo, không phải kết quả làm thật.
Script mô phỏng đã ghi các trạng thái này lên Project [LAB-5 Yuki Cold Chain — Backlog & Sprint](https://github.com/users/linhnnd-2260/projects/1). Lọc `Sprint = Sprint 1` để xem.

Cam kết đầu sprint: **23 issue, 84 SWP, 226 giờ kế hoạch**.

## 1. Trạng thái cuối sprint

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---:|---:|---|
| Done | 14 | 49 | Đã đóng issue. Có cả khung engine 拘束時間 #83 và quy tắc giờ dịch vụ #90 |
| In Review | 2 | 7 | #27 bảng quyền phê duyệt. #87 quy tắc lái liên tục: người review thấy thiếu một ca biên (lần nghỉ kết thúc đúng mốc 4 giờ) |
| In Progress | 3 | 14 | #31 màn YK_USER_ADMIN, làm song song với #27 đang review. #33 test ma trận quyền. #106 test case hệ thống, đã viết khoảng 60% số ca |
| Blocked | 1 | 3 | #104 OPS-LAW-01. Câu hỏi gửi khách ngày 16/12, chưa có trả lời |
| Todo | 3 | 11 | #77 màn audit, #79 quyền điều xe, #107 e2e API. Chưa bắt đầu, chuyển sang Sprint 2 |
| **Tổng** | **23** | **84** | Hoàn thành 49/84 SWP, tức **58%** |

Theo giờ kế hoạch, phần Done là 113 trên 226 giờ.
Phần chuyển sang Sprint 2 gồm 9 issue, 35 SWP, 113 giờ kế hoạch. Số giờ này chưa trừ phần đã làm của các issue In Progress và In Review.

## 2. Burndown

![Burndown Sprint 1](progress/sprint1-burndown.svg)

Bảng số liệu của biểu đồ: SWP còn lại cuối mỗi ngày, chỉ trừ issue Done.

| Ngày | 14/12 | 15/12 | 16/12 | 17/12 | 18/12 | 21/12 | 22/12 | 23/12 | 24/12 | 25/12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lý tưởng | 75,6 | 67,2 | 58,8 | 50,4 | 42,0 | 33,6 | 25,2 | 16,8 | 8,4 | 0 |
| Thực tế | 84 | 81 | 78 | 68 | 52 | 44 | 36 | 35 | 35 | 35 |

Thực tế lệch kế hoạch ở ba chỗ:

- **Ngày đầu không có issue nào xong.** Ngày 14/12 cả nhóm dựng môi trường và chạy migration lần đầu.
- **Migration tách schema #19 xong chậm 1 ngày.** Kế hoạch là 12 giờ, xong ngày 16/12. Thực tế mất khoảng 20 giờ, xong ngày 17/12. Lý do: các bảng của LAB-2 có khóa ngoại trỏ lẫn nhau, phải sắp lại thứ tự file migration. #20, #24 và RBAC #26 phụ thuộc #19, nên cùng xong vào 18/12.
- **Đường thực tế đi ngang từ 24/12.** Ba ngày cuối, nhóm làm các issue lớn: #87 (23 giờ kế hoạch), #31 và #106. Chưa issue nào trong số này được duyệt xong. #104 vẫn chờ khách.

Cuối sprint còn 35 SWP, cách đường lý tưởng 35 SWP.

**Tải Sprint 2 sau khi nhận phần chuyển sang** (giờ kế hoạch):

| Người phụ trách | Đã xếp cho Sprint 2 | Chuyển từ Sprint 1 | Tổng | Năng lực |
|---|---:|---:|---:|---:|
| Dev-A | 50 | 31 | **81** | 54 |
| Dev-B | 51 | 12 | **63** | 54 |
| Dev-C | 16 | 20 | 36 | 54 |
| Dev-D | 53 | 0 | 53 | 54 |
| QA | 0 | 40 | 40 | 54 |
| BrSE | 6 | 10 | 16 | 16 |
| **Tổng** | **176** | **113** | **289** | **286** |

Dev-A và Dev-B vượt năng lực. Dev-C và QA còn trống. Cách cân lại nằm ở rủi ro 4.

## 3. Rủi ro trễ

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| 1. Khách chưa trả lời câu hỏi đối chiếu 13 tham số quy tắc tài xế (OPS-LAW-01). Hạn trả lời là 21/12, đã quá hạn. Khi chưa có kết quả, production không có phiên bản `driver_rule` và thiết kế điều xe chưa đóng băng | #104, #105 | Publish route #94 ở Sprint 4 (01/02–12/02/2027) chạy theo cách hiểu tạm. Nếu khách trả lời khác, phải làm #105 ở Sprint 5 (từ 15/02/2027). Khi đó có thể chạm mốc xong build và test 28/03/2027 | BrSE nhắc khách và xin một buổi họp ngắn. Dev-A tiếp tục làm engine theo cách hiểu tạm và test fixture. Giữ #105 làm task dự phòng 15 giờ | BrSE: gửi nhắc ngày 25/12/2026; họp trong tuần 04/01–08/01/2027 |
| 2. Quy tắc engine 拘束時間 có thể khó hơn ước lượng. Review #87 đã phát hiện thêm ca biên. #85, #86, #87 có SWP thấp so với giờ (8–20 giờ gốc) | #85, #86, #87, #88, #89, #91 | Sprint 2–3 (04/01–29/01/2027). API kiểm tra #93 và publish #94 ở Sprint 4 | Dev-A đóng #87 trong 2 ngày đầu Sprint 2. QA viết unit test ca biên cho #85, #86 ngay trong Sprint 2. Bộ ca biên đầy đủ #92 làm ở Sprint 3 | Dev-A: 04/01–05/01/2027. QA: từ 04/01/2027 |
| 3. Migration và nền tảng chậm (#19 vượt 8 giờ). Migration order_lines #54 có rủi ro tương tự | #19, #54 | #54 (16 giờ) ở Sprint 3 (18/01–29/01/2027). Các API đơn hàng phụ thuộc #54 | Dev-D chạy thử #54 trên bản sao dữ liệu LAB-2 ngay ngày đầu Sprint 3, trước khi làm việc khác | Dev-D: 18/01/2027 |
| 4. Sprint 2 cần 289 giờ, năng lực 286 giờ. Dev-A cần 81/54 giờ, Dev-B cần 63/54 giờ (bảng ở mục 2) | #79, #29, #85, #86 | Sprint 2 kết thúc 15/01/2027 | Chuyển #79 (8 giờ) từ Dev-A sang Dev-C. Dời #29 (8 giờ) của Dev-B sang Sprint 3. QA nhận viết test ca biên cho #85, #86 (khoảng 10 giờ của Dev-A). Sau đó Dev-B còn vượt 1 giờ, chấp nhận được. Dev-A vẫn vượt khoảng 9 giờ, nên #86 có thể trễ 1–2 ngày sang đầu Sprint 3. Không giảm giờ dự phòng 25% của issue 🚚 | BrSE điều phối, chốt trong buổi lập kế hoạch Sprint 2 ngày 04/01/2027 |
