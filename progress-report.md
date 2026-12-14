# Báo cáo tiến độ — Sprint 1 (giả lập) · 14/12/2026 – 25/12/2026

Iteration trên Project: **Sprint 1**, 10 ngày làm việc.
Đây là sprint **giả lập**. Trạng thái, ngày xong và số giờ thực tế do nhóm đặt ra để luyện cách báo cáo, không phải kết quả làm thật.
Script mô phỏng đã ghi các trạng thái này lên Project [LAB-5 Yuki Cold Chain — Backlog & Sprint](https://github.com/users/linhnnd-2260/projects/1). Lọc `Sprint = Sprint 1` để xem.

Cam kết đầu sprint: **23 issue, 84 SWP, 226 giờ kế hoạch**.

## 1. Trạng thái cuối sprint

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---:|---:|---|
| Done | 11 | 40 | Đã đóng issue. Có cả khung engine 拘束時間 #83, quy tắc giờ dịch vụ #90 và RBAC #26 |
| In Review | 2 | 5 | #28 phiên JWT. #87 quy tắc lái liên tục: người review thấy thiếu một ca biên (lần nghỉ kết thúc đúng mốc 4 giờ) |
| In Progress | 5 | 23 | #27 bảng quyền phê duyệt, bắt đầu sau khi #26 xong. #33 test ma trận quyền. #34 migration policy. #104 OPS-LAW-01: khách đã trả lời một phần ngày 22/12, còn chờ vài tham số. #106 test case hệ thống, đã viết khoảng 60% số ca |
| Todo | 5 | 16 | #31 màn YK_USER_ADMIN (chờ #27), #40 seed fixture (chờ #34), #77 màn audit, #79 quyền điều xe, #107 e2e API. Chưa bắt đầu, chuyển sang Sprint 2 |
| **Tổng** | **23** | **84** | Hoàn thành 40/84 SWP, tức **48%** |

Theo giờ kế hoạch, phần Done là 91 trên 226 giờ.
Phần chuyển sang Sprint 2 gồm 12 issue, 44 SWP, 135 giờ kế hoạch. Số giờ này chưa trừ phần đã làm của các issue In Progress và In Review.

## 2. Burndown

![Burndown Sprint 1](progress/sprint1-burndown.svg)

Bảng số liệu của biểu đồ: SWP còn lại cuối mỗi ngày, chỉ trừ issue Done.

| Ngày | 14/12 | 15/12 | 16/12 | 17/12 | 18/12 | 21/12 | 22/12 | 23/12 | 24/12 | 25/12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lý tưởng | 75,6 | 67,2 | 58,8 | 50,4 | 42,0 | 33,6 | 25,2 | 16,8 | 8,4 | 0 |
| Thực tế | 84 | 81 | 78 | 68 | 58 | 53 | 49 | 44 | 44 | 44 |

Thực tế lệch kế hoạch ở bốn chỗ:

- **Ngày đầu không có issue nào xong.** Ngày 14/12 cả nhóm dựng môi trường và chạy migration lần đầu.
- **Migration tách schema #19 xong chậm 1 ngày.** Kế hoạch là 12 giờ, xong ngày 16/12. Thực tế mất khoảng 20 giờ, xong ngày 17/12. Lý do: các bảng của LAB-2 có khóa ngoại trỏ lẫn nhau, phải sắp lại thứ tự file migration. #20 và #24 phụ thuộc #19, nên xong vào 18/12. Audit #23 dời tới 23/12, migration policy #34 chưa xong.
- **RBAC #26 xong ngày 21/12, muộn 3 ngày.** Dev-B làm khoảng 5 giờ/ngày, không kịp như kế hoạch. Các việc phụ thuộc #26 dồn về cuối sprint: menu #32 xong 22/12, #28 còn review, #27 đang làm, #31 chưa bắt đầu.
- **Đường thực tế đi ngang từ 23/12.** Ba ngày cuối, nhóm làm các issue lớn: #87 (23 giờ kế hoạch), #27 và #106. Chưa issue nào trong số này được duyệt xong.

Cuối sprint còn 44 SWP, cách đường lý tưởng 44 SWP.

**Tải Sprint 2 sau khi nhận phần chuyển sang** (giờ kế hoạch):

| Người phụ trách | Đã xếp cho Sprint 2 | Chuyển từ Sprint 1 | Tổng | Năng lực |
|---|---:|---:|---:|---:|
| Dev-A | 50 | 31 | **81** | 54 |
| Dev-B | 51 | 20 | **71** | 54 |
| Dev-C | 16 | 20 | 36 | 54 |
| Dev-D | 53 | 14 | **67** | 54 |
| QA | 0 | 40 | 40 | 54 |
| BrSE | 6 | 10 | 16 | 16 |
| **Tổng** | **176** | **135** | **311** | **286** |

Dev-A, Dev-B và Dev-D vượt năng lực. Dev-C và QA còn trống. Cách cân lại nằm ở rủi ro 4.

## 3. Rủi ro trễ

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| 1. Khách mới trả lời một phần câu hỏi đối chiếu 13 tham số quy tắc tài xế (OPS-LAW-01), ngày 22/12, quá hạn 21/12. Khi chưa đủ kết quả, production không có phiên bản `driver_rule` và thiết kế điều xe chưa đóng băng | #104, #105 | Publish route #94 ở Sprint 4 (01/02–12/02/2027) chạy theo cách hiểu tạm cho các tham số còn thiếu. Nếu khách trả lời khác, phải làm #105 ở Sprint 5 (từ 15/02/2027). Khi đó có thể chạm mốc xong build và test 28/03/2027 | BrSE đưa các tham số khách đã trả lời vào bảng đối chiếu, nhắc khách phần còn lại và xin một buổi họp ngắn. Dev-A tiếp tục làm engine theo cách hiểu tạm và test fixture. Giữ #105 làm task dự phòng 15 giờ | BrSE: gửi nhắc ngày 25/12/2026; họp trong tuần 04/01–08/01/2027 |
| 2. Quy tắc engine 拘束時間 có thể khó hơn ước lượng. Review #87 đã phát hiện thêm ca biên. #85, #86, #87 có SWP thấp so với giờ (8–20 giờ gốc) | #85, #86, #87, #88, #89, #91 | Sprint 2–3 (04/01–29/01/2027). API kiểm tra #93 và publish #94 ở Sprint 4 | Dev-A đóng #87 trong 2 ngày đầu Sprint 2. QA viết unit test ca biên cho #85, #86 ngay trong Sprint 2. Bộ ca biên đầy đủ #92 làm ở Sprint 3 | Dev-A: 04/01–05/01/2027. QA: từ 04/01/2027 |
| 3. Migration và nền tảng chậm (#19 vượt 8 giờ). Migration order_lines #54 có rủi ro tương tự | #19, #54 | #54 (16 giờ) ở Sprint 3 (18/01–29/01/2027). Các API đơn hàng phụ thuộc #54 | Dev-D chạy thử #54 trên bản sao dữ liệu LAB-2 ngay ngày đầu Sprint 3, trước khi làm việc khác | Dev-D: 18/01/2027 |
| 4. Sprint 2 cần 311 giờ, năng lực 286 giờ. Dev-A cần 81/54 giờ, Dev-B 71/54 giờ, Dev-D 67/54 giờ (bảng ở mục 2) | #79, #29, #111, #110, #85, #86 | Sprint 2 kết thúc 15/01/2027 | Chuyển #79 (8 giờ) từ Dev-A và #111 (12 giờ) từ Dev-B sang Dev-C; Dev-B review code #111. Dời #29 (8 giờ) của Dev-B và #110 (10 giờ) của Dev-D sang Sprint 3; Sprint 3 khi đó Dev-B 54/54 giờ, Dev-D 58/54 giờ. QA nhận viết test ca biên cho #85, #86 (khoảng 10 giờ của Dev-A). Sau đó Dev-B còn 51 giờ, Dev-C 56 giờ, Dev-D 57 giờ; phần vượt nhỏ bù bằng phần đã làm của #27, #34. Dev-A vẫn vượt khoảng 9 giờ, nên #86 có thể trễ 1–2 ngày sang đầu Sprint 3. Không giảm giờ dự phòng 25% của issue 🚚 | BrSE điều phối, chốt trong buổi lập kế hoạch Sprint 2 ngày 04/01/2027 |
