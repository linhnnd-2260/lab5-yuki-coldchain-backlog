# PREMISE — Tiền đề bổ sung của LAB-5

Backlog LAB-5 dựng trên bộ thiết kế chi tiết LAB-4 (Product B — Yuki Cold Chain, bản nộp 13/12/2026).
File này chỉ ghi phần LAB-5 thêm vào. Các tiền đề của LAB-4 giữ nguyên.

## 1. Spec thêm, bỏ, sửa

Không thêm, bỏ hay sửa spec nào của LAB-4.

| Spec | Thêm/Bỏ/Sửa | Trước → sau | Vì sao | Issue bị ảnh hưởng |
|---|---|---|---|---|
| — | — | — | Khi chia việc không thấy chỗ nào trong thiết kế phải đổi. Chỗ hở tìm thấy đều xử lý bằng giả định ở mục 2 hoặc bằng issue (xem `task-breakdown.md` mục 4) | — |

## 2. Giả định bổ sung

Các giả định dưới đây chỉ lấp chỗ LAB-4 để ngỏ. Không giả định nào thay đổi yêu cầu của RFP.

| # | Giả định | Chỗ spec/RFP để ngỏ | Ảnh hưởng |
|---|---|---|---|
| A1 | Adapter bản đồ IF-MAP-01 được làm và test với một nhà cung cấp giả (trả thời gian di chuyển cố định). Nhà cung cấp thật gắn vào khi Yuki chọn | LAB-4 PREMISE §1 chỉ chốt adapter có cache, timeout và nhập tay; không nêu nhà cung cấp | #82. Gắn nhà cung cấp thật sẽ là issue mới, chưa có trong 339 SWP |
| A2 | Đội dự án: Dev-A (engine 拘束時間), Dev-B (backend nghiệp vụ), Dev-C (frontend), Dev-D (DB, hạ tầng), 1 QA, BrSE dành 16 giờ mỗi sprint. Tên trên Project là vai trò giả định, không phải người thật | Thiết kế không nêu nhân sự | Field `Phụ trách (giả định)` trên Project; năng lực sprint |
| A3 | Mỗi người làm 6 giờ thực mỗi ngày, tính 90% cho họp và hỗ trợ → 54 giờ mỗi sprint 2 tuần | Thiết kế không nêu năng lực | Xếp 90 issue vào 6 sprint |
| A4 | 6 sprint 2 tuần, từ 14/12/2026 đến 12/03/2027. Kết thúc trước mốc xong build & test 28/03/2027 trong lịch LAB-1 | Thiết kế không có lịch làm | Field `Sprint` (Iteration) trên Project |
| A5 | Task ràng buộc giờ làm tài xế 2024 cộng 25% giờ | Cách hiểu quy tắc còn chờ đối chiếu (OPS-LAW-01) | 32 issue nhãn `constraint:2024-driver-hours`, thêm 99 giờ |
| A6 | Khách trả lời câu hỏi OPS-LAW-01 trong 3 ngày làm việc, như giả định phản hồi của LAB-1 (sheet `6a_Assumptions`). Nghỉ cuối năm nên hạn trả lời là 08/01/2027 | LAB-4 chỉ nêu đóng băng thiết kế điều xe sau OPS-LAW-01, không nêu hạn | #104, #105; rủi ro trong `progress-report.md` |
| A7 | Số dư đầu kỳ (giờ 拘束 và 時間外 trước go-live) do Yuki cung cấp một lần, mỗi tài xế một dòng theo năm và tháng go-live | LAB-4 PREMISE mục 21 nêu nạp một lần nhưng không nêu ai cung cấp và dạng dữ liệu | #98 |
| A8 | Quy đổi 1 MD = 8 giờ khi so với LAB-1 | LAB-1 ước lượng bằng MD | `estimate.md` mục 4 |

## 3. Hướng đã chốt

| Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|
| Làm engine 拘束時間 khi OPS-LAW-01 chưa có kết quả | LAB-4 chốt cách hiểu quy tắc tạm (ADR-008, PREMISE 17b) và chỉ đóng băng thiết kế điều xe sau OPS-LAW-01. Hai cách làm: chờ kết quả rồi mới code, hoặc code theo cách hiểu tạm | Code theo cách hiểu tạm, dùng test fixture. Thêm task dự phòng #105, chỉ mở khi khách trả lời khác cách hiểu | Engine nằm trên đường găng của 28 issue E09. Chờ thì mất ít nhất 1 sprint. Giá trị tham số nằm trong phiên bản `driver_rule`, đổi số không phải sửa code; chỉ đổi cách hiểu mới cần #105 |
| Tách phần ràng buộc 2024 khi ước lượng | LAB-1 gộp trong feature FT-SCH-03, FT-SCH-04, không tách riêng | Mỗi quy tắc một issue (#83–#92), gắn nhãn `constraint:2024-driver-hours`, cộng 25% giờ, thêm câu hỏi BrSE #104 | Nhìn được riêng phần việc và phần rủi ro do luật 2024 trên Project. Lọc theo nhãn ra ngay tổng SWP và giờ |
| Seed quy tắc tài xế ở production | LAB-4 xét seed giá trị RFP lúc go-live hoặc không seed; LAB-4 chốt không seed | Giữ như LAB-4. #40 chỉ seed fixture cho dev và demo. Production trả M_051 tới khi có phiên bản đầu tiên qua YK_POLICY_VERSION | Seed sẵn ở production sẽ đi trước kết quả OPS-LAW-01 |
| Thời gian di chuyển khi lập route | LAB-4 chốt adapter IF-MAP-01 có cache, timeout; quá thời gian chờ thì nhập tay | Giữ như LAB-4, thêm giả định A1 về nhà cung cấp giả | Không chặn việc làm adapter khi chưa chọn nhà cung cấp |
