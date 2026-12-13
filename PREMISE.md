# PREMISE — Tiền đề bổ sung của LAB-5

Backlog LAB-5 dựng trên bộ thiết kế chi tiết LAB-4 của Product B (Yuki Cold Chain): bản nộp ngày 13/12/2026, các spec ở phiên bản 0.1.0–0.1.3.
File này chỉ ghi phần LAB-5 khác hoặc thêm vào. Các tiền đề còn lại của LAB-4 giữ nguyên.

## 1. Spec thêm, bỏ, sửa

| Spec | Thêm/Bỏ/Sửa | Trước → sau | Vì sao | Issue bị ảnh hưởng |
|---|---|---|---|---|
| ADR-001 §5 (dòng "Job theo lịch"), ADR-010 (file ERP) | Bỏ | Bảng "Task LAB-5" có dựng job ERP, mail outbox, archive → backlog LAB-5 không có issue cho ba job này | IF-ERP-01, IF-MAIL-01, IF-ARCH-01 không gắn với màn nào trong 15 màn LAB-4 và chưa có API spec hay TECH chi tiết (`specs/_index.md`). Layout file ERP do Yuki cung cấp trong giai đoạn thiết kế cơ bản (LAB-1, sheet Summary, đầu vào của P1); hiện chưa có | Không có |
| LAB-4 PREMISE 2.1 (khung giờ nhận hàng theo khách) | Sửa | "Thuộc đợt LAB-5 trở đi" → LAB-5 chỉ có issue làm rõ #113. Phần làm thật chờ khách trả lời và có thiết kế chi tiết | LAB-4 chưa thiết kế chi tiết phần này. YK_DISPATCH_BOARD §6.3 vẫn lập route theo giờ dịch vụ 05:00–23:00 và `requested_date`. Không có spec thì không chia được task có giờ | #113; sau khi có câu trả lời sẽ ảnh hưởng #80, #81 |
| ORD_POD_COMPLETE_TECH dòng 226 và ADR-002 §5 (Storage) | Sửa | TECH để việc tải tệp POD ngoài 15 màn; ADR-002 lại ghi "Thêm upload qua API" là task LAB-5 → LAB-5 làm theo ADR-002: upload qua API, lưu bucket riêng tư, server cấp URL ký có hạn. Hash và chuỗi lưu giữ (FT-POD-04) vẫn ngoài phạm vi | Hai tài liệu LAB-4 mâu thuẫn. ADR là quyết định kiến trúc, nên LAB-5 theo ADR | #108 |

## 2. Giả định bổ sung

Các giả định dưới đây chỉ lấp chỗ LAB-4 để ngỏ. Không giả định nào thay đổi yêu cầu của RFP.

| # | Giả định | Chỗ spec/RFP để ngỏ | Ảnh hưởng |
|---|---|---|---|
| A1 | Nhóm làm và test adapter bản đồ IF-MAP-01 với một nhà cung cấp giả, trả thời gian di chuyển cố định. Khi Yuki chọn nhà cung cấp thật, nhóm gắn vào sau | LAB-4 PREMISE §1 chỉ chốt adapter có cache, timeout và nhập tay. Không nêu nhà cung cấp | #82. Gắn nhà cung cấp thật sẽ là issue mới, chưa tính vào tổng SWP |
| A2 | Đội dự án gồm 4 dev, 1 QA và BrSE:<br>- Dev-A làm engine 拘束時間; xong engine thì nhận thêm #43, #52, #71, #112.<br>- Dev-B làm backend nghiệp vụ.<br>- Dev-C làm frontend.<br>- Dev-D làm DB và hạ tầng.<br>- BrSE dành 16 giờ mỗi sprint.<br>Tên trên Project là vai trò giả định, không phải người thật | Thiết kế không nêu nhân sự | Field `Phụ trách (giả định)` trên Project; năng lực từng sprint |
| A3 | Mỗi người làm 6 giờ mỗi ngày. Trừ 10% cho họp và hỗ trợ, còn 54 giờ cho mỗi sprint 2 tuần | Thiết kế không nêu năng lực | Xếp 95 issue vào 6 sprint |
| A4 | Có 6 sprint, mỗi sprint 2 tuần, từ 14/12/2026 đến 12/03/2027. Nghỉ cuối năm từ 28/12/2026 đến 03/01/2027. Sprint 6 kết thúc trước mốc xong build và test 28/03/2027 trong lịch LAB-1 | Thiết kế không có lịch làm | Field `Sprint` trên Project |
| A5 | Mỗi issue ràng buộc giờ làm tài xế 2024 được cộng thêm 25% giờ dự phòng | Cách hiểu quy tắc còn chờ đối chiếu với văn bản luật (OPS-LAW-01) | 32 issue nhãn `constraint:2024-driver-hours`, thêm 99 giờ |
| A6 | Khách trả lời câu hỏi trong 3 ngày làm việc, như giả định phản hồi của LAB-1 (sheet `6a_Assumptions`). Câu hỏi OPS-LAW-01 gửi ngày 16/12/2026, nên hạn trả lời là 21/12/2026 | LAB-4 chỉ nêu thiết kế điều xe đóng băng sau OPS-LAW-01. Không nêu hạn | #104, #105; rủi ro 1 trong `progress-report.md` |
| A7 | Yuki cung cấp số dư đầu kỳ (giờ 拘束 và 時間外 trước go-live) một lần. Mỗi tài xế một dòng, theo năm và tháng go-live | LAB-4 PREMISE mục 21 nêu nạp một lần, nhưng không nêu ai cung cấp và dạng dữ liệu | #98 |
| A8 | Khi so với LAB-1, 1 MD = 8 giờ | LAB-1 ước lượng bằng MD | `estimate.md` mục 4 |

## 3. Hướng đã chốt

| Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|
| Làm engine 拘束時間 khi OPS-LAW-01 chưa có kết quả | LAB-4 chốt cách hiểu quy tắc tạm (ADR-008, PREMISE 17b). Thiết kế điều xe chỉ đóng băng sau OPS-LAW-01. Còn lại hai cách: chờ kết quả rồi mới code, hoặc code theo cách hiểu tạm | Code theo cách hiểu tạm, dùng test fixture. Thêm task dự phòng #105, chỉ mở khi khách trả lời khác cách hiểu | Engine nằm trên chuỗi phụ thuộc của 29 issue E09. Chờ kết quả thì mất ít nhất 1 sprint. Giá trị tham số nằm trong phiên bản `driver_rule`, nên đổi số không phải sửa code. Chỉ khi đổi cách hiểu mới cần #105 |
| Tách phần ràng buộc 2024 khi ước lượng | LAB-4 không tách. LAB-1 gộp trong FT-SCH-03, FT-SCH-04 | Mỗi quy tắc một issue (#85–#90). Khung engine, đọc lịch sử, gợi ý nghỉ, test ca biên tách riêng (#83, #84, #91, #92). Tất cả gắn nhãn `constraint:2024-driver-hours`, cộng 25% giờ dự phòng. Thêm câu hỏi BrSE #104 | Trên Project, lọc theo nhãn là thấy ngay khối lượng và rủi ro do luật 2024 |
| Seed quy tắc tài xế ở production | LAB-4 cân nhắc seed giá trị RFP lúc go-live hoặc không seed. LAB-4 chốt không seed | Giữ như LAB-4. #40 chỉ seed fixture cho dev và demo. Production trả M_051 cho tới khi có phiên bản đầu tiên tạo qua YK_POLICY_VERSION | Nếu seed sẵn ở production, hệ thống sẽ chạy quy tắc khi chưa có kết quả OPS-LAW-01 |
| Thời gian di chuyển khi lập route | LAB-4 chốt adapter IF-MAP-01 có cache và timeout. Quá thời gian chờ thì người điều phối nhập tay | Giữ như LAB-4, thêm giả định A1 về nhà cung cấp giả | Nhóm làm được adapter dù Yuki chưa chọn nhà cung cấp |
