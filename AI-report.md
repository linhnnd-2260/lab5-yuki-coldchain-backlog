# Báo cáo dùng AI — LAB-5

Công cụ chính: **Claude Code** (model Claude Opus 5.5) chạy trong VS Code. GitHub được gọi qua `gh` CLI.
Skill đã dùng: `tkm:estimate-swp` (chấm SWP), `tkm:confidence` (mức tin cậy khi chấm), `dataviz` (vẽ burndown), cùng 8 skill review liệt kê ở mục 2.
Các script AI viết nằm trong [`tools/`](tools/). Skill cá nhân cài ở máy, không đưa vào repo.

## 1. Skill và prompt theo từng bước

| Bước | Skill / công cụ | Prompt và đầu vào | Đầu ra |
|---|---|---|---|
| Đọc đề, chọn sản phẩm | Claude Code | "Đọc đề bài LAB 5"; người làm bài chọn Product B, tài liệu LAB-1…4 ở máy | Tóm tắt yêu cầu và danh sách tài liệu cần đọc |
| Chia việc | Claude Code, không dùng skill riêng | Đọc bảng "Task LAB-5" ở mục 5 của ADR-001…012, `api-list.md`, `SCH_DUTY_CHECK_TECH.md` §3–5 và PREMISE LAB-4. Yêu cầu: issue không quá 20 giờ, một issue một đơn vị thiết kế, tách riêng phần 拘束時間 | `backlog/backlog.csv`: lần đầu 90 issue; sau vòng review thêm 5 issue, thành 95 |
| Đưa lên GitHub | `tools/create-github-backlog.py` (AI viết, chạy bằng `gh`) | `plan` xếp sprint theo phụ thuộc và năng lực; `issues` tạo issue và nối sub-issue; `project` tạo Project và field | 113 issue (#1–#113). Project 1 có Status, Sprint, Phụ trách |
| Chấm SWP | `tkm:estimate-swp`, mức `medium` | Skill đọc các item của Project và chọn issue lá để chấm; epic và story chỉ cộng tổng. 89 issue chia 5 lô, mỗi lô một agent con (model Sonnet) chấm Scope và Complexity theo rubric của skill, trả JSON. Issue #108 thêm sau được chấm bù riêng. Agent chính kiểm từng dòng theo schema rồi chọn 5 issue đại diện | `swp-report/report.html`: 90 issue, 339 SWP |
| Duyệt đại diện | `tkm:estimate-swp` hỏi người duyệt | Mỗi issue 2 câu hỏi: chọn mức khó (rất dễ…rất khó), rồi chọn điểm trong khoảng của mức đó | Người duyệt giữ nguyên 5/5 issue; không hiệu chỉnh theo nhóm |
| Chấm 5 issue thêm sau review | Claude Code, dùng ma trận của skill | Chấm Scope và Complexity bằng tay, ghi lý do từng issue | `backlog/swp-additions.json`: 18 SWP. Tổng mới 357 SWP. Người duyệt xem từng issue, giữ nguyên 5/5 |
| Ghi SWP lên Project | `tools/apply-estimates-and-simulate-sprint1.py` | Skill `estimate-swp` chỉ đọc, không ghi lên tracker. Script đọc kết quả đã duyệt của skill và `swp-additions.json`, rồi ghi field `SWP` và `Giờ ước lượng` bằng GraphQL `updateProjectV2ItemFieldValue` (mỗi request ghi 25 thay đổi). Epic và story nhận tổng của issue con | 113 item có SWP và giờ. Đọc lại Project bằng `gh project item-list` thì tổng SWP issue lá là 357 |
| Ra giờ | Claude Code | Ước lượng giờ trực tiếp từ spec, rồi đối chiếu với `SWP × 3`. Issue lệch quá 2 lần thì xem lại từng cái | 1094 giờ gốc, 1193 giờ kế hoạch |
| Báo cáo tiến độ | Claude Code, `dataviz` | Kịch bản Sprint 1 giả lập: ai xong ngày nào, việc gì bị chặn. Script đặt Status, đóng issue Done, tính burndown và vẽ SVG theo quy tắc của `dataviz`: một trục, nét 2px, chữ màu trung tính, có bảng số liệu đi kèm | `progress-report.md`, `progress/sprint1-burndown.svg` |
| Viết tài liệu | Claude Code | Viết theo đúng thứ tự mục của đề. AI tự viết số vào 6 file Markdown, rồi đối chiếu lại bằng script với CSV, kết quả SWP và Project | 6 file Markdown ở gốc repo |

## 2. Cách kiểm tra đầu ra AI

**Bước có người duyệt**
- Chọn sản phẩm, nguồn tài liệu, thứ tự làm, mã học viên.
- Chấm 5 issue đại diện của SWP.
- Đọc kết quả review ở cuối mục này và quyết định sửa toàn bộ.
- Yêu cầu kiểm tra thật việc mở repo, Project, issue không cần đăng nhập, thay vì chỉ ghi "đã public" (xem README).
- Sửa kết luận sai của agent review bảo mật: agent cho rằng `linhnnd-2260` là tài khoản cá nhân; người làm bài xác nhận đây là tài khoản công ty.

**Vòng duyệt thứ hai của người làm bài** (sau khi sửa theo 8 skill review). AI đưa từng mục kèm đề xuất và vài mức khác để chọn:
- SWP của 5 issue thêm sau review (#109–#113): mỗi issue một câu hỏi, có điểm AI chấm (Scope × Complexity) và 3 mức khác. Người duyệt giữ nguyên cả 5.
- #85, #87 (2 SWP nhưng 18–20 giờ): chọn giữa giữ SWP và giờ, nâng SWP lên 3 hoặc 4, hoặc giảm giờ. Người duyệt giữ nguyên SWP và giờ.
- Kịch bản Sprint 1: người duyệt chỉ ra 3 chỗ không thực tế. AI sửa kịch bản theo đó (dòng 11 ở bảng dưới).
- Cân tải Sprint 2 (rủi ro 4 của `progress-report.md`): mỗi người vượt năng lực (Dev-A, Dev-B, Dev-D) một câu hỏi, có đề xuất của AI, rủi ro của đề xuất và 2 cách khác. Người duyệt chọn đề xuất của AI cho cả 3, gồm cả việc Dev-B review code #111 sau khi chuyển sang Dev-C.

**Bước AI tự quyết, chưa có người duyệt riêng**
- Giờ ước lượng của các issue không thuộc nhóm đại diện, #85, #87 và #109–#113.

**Bước AI tự kiểm bằng script**
- Mỗi dòng chấm của agent con được kiểm theo schema của skill. Số issue đã chấm phải bằng đúng tập đã chọn.
- Báo cáo HTML được kiểm: đủ 90 issue, tổng 339 SWP, không tải script từ ngoài.
- Xếp sprint: không issue nào nằm ở sprint sớm hơn issue nó phụ thuộc; người nào vượt năng lực thì script cảnh báo.
- Sau khi ghi Project: đếm lại trạng thái, tổng SWP, item thiếu field, số issue đã đóng.

**Vòng review bằng 8 skill** (mỗi skill chạy trong một agent riêng, chỉ đọc):

| Skill | Kiểm gì | Kết quả chính |
|---|---|---|
| `tkm:review-doc` | 6 file Markdown so với nguồn và định dạng của đề | 3 điểm nặng: trích sai ADR-002; bỏ phạm vi khung giờ nhận hàng mà không ghi PREMISE; #107 nằm sai dòng epic |
| `tkm:trace-spec` | Spec LAB-4 → issue | Thiếu issue: dựng môi trường, khóa và thử lại M_043, API-ORD-03, API-USR-01..03 |
| `tkm:git-projects` | Field trên Project so với CSV | 5 issue sai Sprint vì CSV sửa sau lần gán |
| Agent `tkm:delivery-tracker` | Báo cáo tiến độ so với dữ liệu | Sprint 2 quá tải chưa được nêu bằng số; sai sprint của #92, #105 |
| `tkm:estimate-swp` mức `high` | Người chấm thứ 2 (model Opus) chấm độc lập | Không lệch lớn; nhóm engine 25 SWP so với 26 SWP |
| `tkm:audit-security --handover` | Lịch sử git, báo cáo HTML, chép RFP, truy cập không đăng nhập | Không có khóa bí mật, dữ liệu cá nhân, hay văn bản chép từ RFP |
| `tkm:review-code` | 3 script trong `tools/` | Chạy lại `project` sẽ đặt mọi Status về Todo; retry có thể tạo issue trùng |
| `viet-tu-nhien` | Văn phong tiếng Việt | 40 câu cần sửa: thiếu chủ ngữ, câu dài, một từ gọi hai kiểu |

**Vấn đề phát hiện và cách xử lý**

| # | Vấn đề | Phát hiện ở đâu | Xử lý |
|---|---|---|---|
| 1 | Thiếu issue upload ảnh, chữ ký POD. Lần đầu AI ghi nhầm là ADR-002 không có task này. Thực ra ADR-002 có, còn TECH POD lại để ngoài phạm vi | Khi chia việc; câu chữ sai được `review-doc` phát hiện | Thêm #108; ghi đúng mâu thuẫn ở PREMISE §1 |
| 2 | Bỏ sót 4 việc có trong bảng "Task LAB-5" hoặc quy ước API | `trace-spec` | Thêm #109–#112, chấm SWP và xếp từ Sprint 2 |
| 3 | Bỏ job ERP, mail, lưu trữ và chưa làm khung giờ nhận hàng, nhưng không ghi là làm khác LAB-4 | `review-doc`, `trace-spec` | Thêm 2 dòng vào PREMISE §1; tạo issue làm rõ #113 |
| 4 | Quy tắc engine #85, #87 chấm 2 SWP, thấp so với 18–20 giờ. Nhóm này không có issue đại diện nên không hiệu chỉnh được | Đối chiếu SWP với giờ | Giữ SWP và giờ; người chấm thứ 2 cũng không thấy lệch lớn (xem `estimate.md`) |
| 5 | Agent con gắn #61 là `bugfix`, thực chất là sửa theo thiết kế mới; không xác định được chuyên môn của #104 | Đọc báo cáo HTML | Không đổi điểm. Lần sau mô tả issue rõ hơn |
| 6 | Lần xếp sprint đầu đặt RBAC và engine quá muộn. Sau khi thêm 5 issue, Dev-B và Dev-C vượt năng lực ở Sprint 6 | Bảng tải theo người; cảnh báo của script | Đổi thứ tự ưu tiên epic. Chuyển một số issue sang Dev-A sau khi Dev-A xong engine |
| 7 | Kịch bản giả lập ban đầu cho #26 xong trước #19 mà nó phụ thuộc | Script kiểm phụ thuộc của kịch bản | Dời ngày xong của #26 sang 18/12, vẽ lại burndown |
| 8 | Bản nháp ghi sai số issue, sai sprint, sai tổng phần 2024, sai hạn trả lời OPS-LAW-01 | Đối chiếu bằng script; `review-doc`, `delivery-tracker` | Sửa từng số |
| 9 | Script `project` đặt lại mọi Status về Todo; retry khi lỗi 502 có thể tạo issue trùng | `review-code` | Sửa script: chỉ đặt Todo cho item mới; không thử lại lệnh tạo issue mà tìm issue vừa tạo theo tiêu đề |
| 10 | Agent review bảo mật kết luận repo được tạo bằng tài khoản cá nhân | Người làm bài đọc báo cáo review | Người làm bài xác nhận `linhnnd-2260` là tài khoản công ty; bỏ cảnh báo này |
| 11 | Kịch bản Sprint 1 không thực tế ở 3 chỗ: Dev-B làm khoảng 6,3 giờ/ngày trong khi năng lực 5,4 giờ/ngày; #104 chờ khách suốt sprint; 14/23 issue Done là lạc quan cho sprint đầu | Người làm bài duyệt kịch bản | RBAC #26 dời sang 21/12, kéo theo #27, #28, #31, #32. Audit #23 dời sang 23/12; #34, #40 chưa xong. Khách trả lời một phần OPS-LAW-01 ngày 22/12, #104 chuyển sang In Progress. Kết quả: 11 Done, 40/84 SWP. Mở lại #28, #34, #40 trên GitHub, vẽ lại burndown, viết lại tải Sprint 2 và rủi ro |

**Chỗ khác với quy trình chuẩn của skill chấm SWP:** agent con được đọc file lô của mình, thay vì nhận dữ liệu trong prompt. Báo cáo HTML đã ghi điểm này ở phần ghi chú.

## 3. Điều làm tốt và cần cải thiện

**Làm tốt**
- Dữ liệu gốc nằm ở một chỗ: `backlog.csv` và kết quả SWP đã duyệt. Issue, Project và `backlog.md` đều sinh bằng script từ đó.
- Script lưu trạng thái vào file, nên chạy lại không tạo trùng issue.
- Phần 拘束時間 tách thành issue riêng có nhãn. Lọc trên Project là thấy ngay khối lượng và rủi ro của luật 2024.
- Vòng review bằng nhiều skill tìm ra lỗi mà một lần đọc không thấy: issue bị bỏ sót, field Project bị cũ, lỗi trong script.

**Cần cải thiện**
- Nên chạy `trace-spec` ngay sau khi chia việc, trước khi tạo issue. Như vậy không phải thêm issue sau khi sprint đã bắt đầu.
- Khi chấm SWP, nên có issue đại diện cho từng nhóm việc lớn, ví dụ nhóm quy tắc engine.
- Số trong tài liệu Markdown vẫn do AI viết tay. Lần sau nên sinh các bảng số bằng script, như đã làm với `backlog.md`.
- Mô tả issue gửi cho người chấm SWP nên có số quy tắc, số ca biên, để điểm không bị thấp vì thiếu thông tin.
