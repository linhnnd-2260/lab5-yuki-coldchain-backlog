# Báo cáo dùng AI — LAB-5

Công cụ chính: **Claude Code** (model Claude Opus 5.5) chạy trong VS Code, gọi GitHub qua `gh` CLI.
Skill dùng: `tkm:estimate-swp` (chấm SWP), `tkm:confidence` (mức tin cậy khi chấm), `dataviz` (vẽ burndown).
Script tự viết nằm trong [`tools/`](tools/). Skill cá nhân cài ở máy, không đưa vào repo.

## 1. Skill và prompt theo từng bước

| Bước | Skill / công cụ | Prompt và đầu vào | Đầu ra |
|---|---|---|---|
| Đọc đề, chọn sản phẩm | Claude Code | "Đọc đề bài LAB 5"; chọn Product B, tài liệu LAB-1…4 ở máy | Hiểu yêu cầu, danh sách tài liệu cần đọc |
| Chia việc | Claude Code (không dùng skill riêng) | Đọc bảng "Task LAB-5" ở mục 5 của ADR-001…012, `api-list.md`, `SCH_DUTY_CHECK_TECH.md` §3–5, PREMISE LAB-4. Yêu cầu: issue ≤ 20 giờ, một issue một đơn vị thiết kế, tách riêng phần 拘束時間 | `backlog/backlog.csv`: 11 epic, 7 story, 90 issue, có cột nguồn spec và phụ thuộc |
| Đưa lên GitHub | `tools/create-github-backlog.py` (AI viết, chạy bằng `gh`) | `plan` xếp sprint theo phụ thuộc và năng lực; `issues` tạo issue và nối sub-issue; `project` tạo Project và field | 108 issue (#1–#108), Project 1 có Status, Sprint, Phụ trách |
| Chấm SWP | `tkm:estimate-swp`, mức `medium` | Skill đọc 108 item của Project, chọn 90 issue lá để chấm (epic, story chỉ cộng tổng). Chia 5 lô, mỗi lô một agent con (model Sonnet) chấm Scope và Complexity theo rubric của skill, trả JSON. Agent chính kiểm từng dòng, chọn 5 issue đại diện | `swp-report/report.html`, 339 SWP |
| Duyệt đại diện | `tkm:estimate-swp` hỏi người duyệt | Mỗi issue 2 câu hỏi: chọn mức khó (rất dễ…rất khó), rồi chọn điểm trong khoảng của mức đó | Giữ nguyên 5/5 issue; không hiệu chỉnh nhóm |
| Ghi SWP lên Project | `tools/apply-estimates-and-simulate-sprint1.py` | Skill `estimate-swp` chỉ đọc, không ghi tracker. Script đọc payload đã duyệt và đã validate của skill, ghi field `SWP` và `Giờ ước lượng` bằng GraphQL `updateProjectV2ItemFieldValue` (25 thay đổi một request). Epic, story nhận tổng của issue con | 108 item có SWP và giờ; kiểm lại bằng `gh project item-list`: tổng issue lá = 339 |
| Ra giờ | Claude Code | Ước lượng giờ trực tiếp từ spec, rồi đối chiếu `SWP × 3`; lệch quá 2 lần thì xem lại từng issue | Giờ gốc 1046, giờ kế hoạch 1145 |
| Báo cáo tiến độ | Claude Code, `dataviz` | Kịch bản Sprint 1 giả lập (ai xong ngày nào, cái gì bị chặn). Script đặt Status, đóng issue Done, tính burndown, vẽ SVG theo quy tắc của `dataviz` (một trục, nét 2px, chữ màu trung tính, có bảng số liệu đi kèm) | `progress-report.md`, `progress/sprint1-burndown.svg` |
| Viết tài liệu | Claude Code | Theo đúng thứ tự mục của đề; số liệu lấy từ payload SWP và CSV, không gõ tay | 6 file Markdown ở gốc repo |

## 2. Cách kiểm tra đầu ra AI

**Bước có người duyệt**
- Chọn sản phẩm, nguồn tài liệu, thứ tự làm, mã học viên.
- 5 issue đại diện của SWP: người duyệt chấm từng issue.

**Bước AI tự kiểm bằng script** (không cần đọc bằng mắt)
- Mỗi dòng chấm của agent con được validate theo schema của skill. Tổng số issue chấm phải bằng đúng tập đã chọn.
- Báo cáo HTML được kiểm: 90 issue, tổng 339, không có script ngoài.
- Xếp sprint: kiểm mọi issue không nằm trước issue nó phụ thuộc.
- Sau khi ghi Project: đếm lại trạng thái, tổng SWP, item thiếu field, số issue đã đóng.
- Quét repo và báo cáo HTML: không có email, đường dẫn máy, khóa bí mật.

**Vấn đề phát hiện và cách xử lý**

| # | Vấn đề | Phát hiện ở đâu | Xử lý |
|---|---|---|---|
| 1 | Thiếu task upload ảnh, chữ ký POD | Đối chiếu ADR-002 §5 với SPEC-YK-106 khi chia việc | Thêm #108 (T-064) |
| 2 | Quy tắc engine #85, #87 chấm 2 SWP, thấp so với 18–20 giờ. Nhóm này không có issue đại diện nên không hiệu chỉnh được | Đối chiếu SWP với giờ | Giữ SWP, giữ giờ ước lượng trực tiếp, ghi lý do trong `estimate.md` |
| 3 | Agent con gắn #61 là `bugfix` (thực chất là sửa theo thiết kế mới); #104 không xác định được chuyên môn | Đọc báo cáo HTML | Không đổi điểm; ghi lại ở đây để lần sau mô tả issue rõ hơn |
| 4 | Lần xếp sprint đầu đặt RBAC và engine quá muộn | Xem bảng tải theo người | Đổi thứ tự ưu tiên epic, hạ năng lực xuống 90%, bỏ phụ thuộc thừa của #83, chuyển T-011…014 sang Dev-B |
| 5 | Kịch bản giả lập ban đầu cho #26 xong trước #19 mà nó phụ thuộc | Script kiểm phụ thuộc của kịch bản | Dời ngày xong của #26 sang 18/12, vẽ lại burndown |
| 6 | Bản nháp báo cáo ghi sai số issue (#20 thay vì #27, #76 thay vì #77), sai sprint của #54 và #93, sai tổng phần 2024 (113 thay vì 111 SWP) | Đối chiếu từng số với `github-ids.json` và payload | Sửa trước khi đưa lên repo |
| 7 | Hai số giờ lệch xa SWP: T-051 thiếu, T-082 thừa | Đối chiếu `SWP × 3` | T-051 lên 16 giờ, T-082 xuống 4 giờ |

**Điểm lệch so với quy trình chuẩn của skill**: agent con được đọc file lô của mình thay vì nhận dữ liệu trong prompt. Đã ghi trong phần caveat của báo cáo HTML.

## 3. Điều làm tốt và cần cải thiện

**Làm tốt**
- Một nguồn dữ liệu duy nhất (`backlog.csv` + payload SWP đã duyệt). Issue, Project, `backlog.md` và các bảng số đều sinh từ đó, ít chỗ gõ tay.
- Script ghi trạng thái vào file nên chạy lại không tạo trùng issue.
- Tách phần 拘束時間 thành issue riêng có nhãn, lọc trên Project ra ngay khối lượng và rủi ro của luật 2024.

**Cần cải thiện**
- Chấm SWP nên có issue đại diện cho từng nhóm việc lớn (ví dụ nhóm quy tắc engine). Lần này 5 đại diện không phủ nhóm đó nên điểm thấp không được sửa.
- AI viết số vào tài liệu vẫn có lần sai (vấn đề 6). Lần sau sinh luôn các bảng số bằng script như `backlog.md`.
- Kịch bản sprint giả lập nên kiểm phụ thuộc ngay khi viết, không đợi tới lúc vẽ burndown.
- Tài liệu Markdown do AI viết. Người làm bài cần đọc lại toàn bộ trước khi nộp.
