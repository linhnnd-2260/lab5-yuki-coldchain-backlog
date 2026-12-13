# Chia việc — epic → issue → sub-issue

Danh sách đầy đủ 95 issue: [`backlog/backlog.md`](backlog/backlog.md), sinh từ `backlog/backlog.csv`.
Mã `T-xxx` là mã task trong CSV. Số `#n` là số issue trên GitHub.

## 1. Nguyên tắc chia

**Độ mịn**
- Một issue phải làm xong trong tối đa 20 giờ, tức khoảng 3–4 ngày làm việc của một người. Mỗi issue giao cho một người.
- Một issue đi theo một đơn vị thiết kế: một API, một quy tắc engine, một tab màn hình, một migration, hoặc một bộ test.
- Khi việc vượt 20 giờ, nhóm chia theo các bước review được riêng. Ví dụ: engine 拘束時間 chia theo từng quy tắc của SCH_DUTY_CHECK §4.3.

**Khi nào có tầng story ở giữa**
- Khi một epic có hơn 15 issue và gồm nhiều mạch việc độc lập, nhóm thêm tầng story. Chỉ E09 (29 issue) cần tầng này: S9.1…S9.7 (#12–#18).
- Ở các epic khác, issue là sub-issue trực tiếp của epic.

**Định nghĩa xong (DoD)**, ghi trong body mỗi issue:
- Code và unit test chạy xanh, một người review.
- Lỗi trả đúng mã M_xxx theo bảng mã lỗi LAB-4.
- Thao tác ghi dữ liệu có audit.
- Nếu code làm khác thiết kế, người làm phải cập nhật spec.

**Cách dùng trên Project**
- Epic `[E09] Epic: …` (nhãn `epic`) → story `[E09][S9.3] …` (nhãn `story`) → issue `[E09][T-112] …` (nhãn `task`). Các tầng nối bằng sub-issue của GitHub.
- Field trên Project: `Status`, `Sprint` (Iteration), `Phụ trách (giả định)`, `SWP`, `Giờ ước lượng`. Epic và story mang tổng SWP và tổng giờ của issue con.
- Phụ thuộc ghi trong body issue, mục "Phụ thuộc", dạng `#n`. Khi xếp sprint, một issue không được xếp vào sprint sớm hơn issue nó phụ thuộc.
- Issue thêm sau khi Sprint 1 bắt đầu (#109–#113) chỉ được xếp từ Sprint 2 (cột `earliest` trong CSV).

## 2. Spec → issue

| Spec | Epic | Issue/sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| SPEC-YK-300 System Design; ADR-001, 002, 004, 009, 010; api-conventions | E00 | #19, #20, #21, #22, #23, #24, #25, #109, #110 | Job ERP, mail, lưu trữ: bỏ khỏi đợt này (PREMISE §1 dòng 1). OIDC production (IF-IDP-01): chờ IdP của khách. Kiểm thử tải 80 người và diễn tập khôi phục PITR: LAB-4 chưa có kịch bản, tạo issue khi lập kế hoạch kiểm thử hệ thống |
| SPEC-YK-400 Database | E00, E01, E02, E05, E09 | #23, #27, #34, #54, #57, #78 | — |
| SPEC-YK-001 ログイン; SPEC-YK-112 đăng nhập, RBAC; ADR-003, ADR-011 | E01, E09 | #26, #27, #28, #29, #30, #32, #33, #79, #111 | — |
| SPEC-YK-013 ユーザー管理 | E01 | #31, #111 | — |
| SPEC-YK-011 マスタ | E02 | #41 | Tạo và sửa SKU, khách, nhà cung cấp, vị trí, thiết bị: LAB-4 để ngoài 15 màn |
| SPEC-YK-015 ポリシー版管理; SPEC-YK-111, SPEC-YK-208; ADR-007 | E02 | #34, #35, #36, #37, #38, #39, #40, #42 | — |
| SPEC-YK-003 入荷検品; SPEC-YK-101, SPEC-YK-201 | E03 | #43, #44, #45, #46, #47 | — |
| SPEC-YK-004 在庫・ロット; SPEC-YK-005 ロット詳細; SPEC-YK-102 | E04 | #48, #49, #50, #51, #52, #53 | — |
| SPEC-YK-006 受注一覧; SPEC-YK-007 受注詳細; ADR-012 | E05 | #54, #55, #62, #63, #64, #112 | — |
| SPEC-YK-103, SPEC-YK-202 phân bổ; ADR-005 | E05 | #56, #57, #58, #66 | — |
| SPEC-YK-008 日付逆転チェック; SPEC-YK-104, SPEC-YK-205; ADR-006 | E05 | #61, #65, #66 | — |
| SPEC-YK-105, SPEC-YK-203 出荷前チェック | E05 | #59, #64 | — |
| SPEC-YK-106, SPEC-YK-204 POD | E05 | #60, #108 | Hàng đợi offline PWA (LAB-4 PREMISE 16a), hash và chuỗi lưu giữ tệp (FT-POD-04): LAB-4 để ngoài 15 màn |
| SPEC-YK-009 温度・HACCP; SPEC-YK-107, SPEC-YK-206 | E06 | #67, #68, #69, #71, #72 | — |
| SPEC-YK-108, SPEC-YK-207 deviation | E06 | #70 | — |
| SPEC-YK-010 トレース | E07 | #73, #74 | Mở recall case (phần còn lại của SCR-076): LAB-4 chỉ thiết kế phần đối chiếu số lượng |
| SPEC-YK-002 ホーム | E08 | #75, #76 | — |
| SPEC-YK-012 監査ログ | E08 | #77 | — |
| SPEC-YK-014 配車ボード・拘束時間チェック | E09 / S9.1, S9.2, S9.5 | #78, #79, #80, #81, #82, #99, #100, #101, #113 | Khung giờ nhận hàng theo khách: chỉ có issue làm rõ #113 (PREMISE §1 dòng 2). Biểu đồ giờ theo ngày, theo tuần (SCR-060): LAB-4 chỉ có số tích lũy |
| SPEC-YK-109 Engine 拘束時間 (SCH_DUTY_CHECK) | E09 / S9.3 | #83, #84, #85, #86, #87, #88, #89, #90, #91, #92 | — |
| SPEC-YK-110, SPEC-YK-209, SPEC-YK-210 kiểm tra và publish | E09 / S9.4 | #93, #94, #95, #96, #97, #98 | Ghi giờ chạy thực tế (`actual`): LAB-4 để ngoài phạm vi |
| ADR-008 và ví dụ số SCH_DUTY_CHECK §5 | E09 / S9.6, S9.7 | #102, #103, #104, #105 | — |
| 15 screen spec (kiểm thử hệ thống) | E10 | #106, #107 | — |

## 3. Issue ràng buộc giờ làm tài xế 2024 (拘束時間)

Có 32 issue mang nhãn `constraint:2024-driver-hours` (đánh dấu 🚚 trong `backlog/backlog.md`). Mỗi issue được cộng thêm 25% giờ dự phòng (xem `estimate.md` mục 2).
Issue #113 thuộc E09 nhưng không mang nhãn này, vì nó hỏi về khung giờ nhận hàng chứ không về giờ làm tài xế.

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| Bảng 13 tham số quy tắc tài xế, có phiên bản và maker-checker | #39 (tab quy tắc tài xế), #40 (seed fixture cho dev và demo) | Giá trị còn chờ đối chiếu với luật. Tách riêng để khi đổi giá trị chỉ đụng dữ liệu, không đụng engine |
| 拘束時間 mỗi ngày 13/15 giờ | #85 | Hai cửa sổ 24 giờ và ca qua đêm là phần khó nhất, cần review riêng |
| Nghỉ giữa hai ca 11/9 giờ | #86 | Khi hai ca chồng nhau, kết quả đo phải bằng 0. Phần này có bộ ca biên riêng |
| Lái liên tục tối đa 4 giờ, nghỉ đủ mới tính lại | #87 | Phụ thuộc 2 tham số còn là fixture (`break_reset_total_min`, `break_segment_min_min`) |
| Lái trung bình 2 ngày và 2 tuần | #88 | Cửa sổ trượt, cần dữ liệu lịch sử 14 ngày |
| Giới hạn tháng, năm và 時間外 năm | #89 | Phải cộng số dư đầu kỳ. Phụ thuộc tham số `overtime_base_h_day` còn là fixture |
| Giờ dịch vụ 05:00–23:00, ước tính route quá 24 giờ | #90 | Quy tắc đơn giản. Làm sớm để thử khung engine |
| Khung engine, đọc lịch sử, gợi ý điểm nghỉ, test ca biên | #83, #84, #91, #92 | Mọi quy tắc ở trên đều dùng chung phần này |
| Chặn publish khi vi phạm; giờ tích lũy; sự kiện khách quan | #93, #94, #95, #96, #97, #98 | Từ các issue này, route vi phạm không publish được |
| Màn điều xe hiện kết quả 拘束時間 | #99, #100, #101 | Người điều phối thấy vi phạm và gợi ý nghỉ trước khi publish |
| Dữ liệu và quyền điều xe | #78, #79, #80, #81, #82 | Nền cho engine. Thời gian di chuyển từ bản đồ là đầu vào của mọi quy tắc |
| Test tích hợp và E2E điều xe | #102, #103 | Hai route cùng tài xế publish cùng lúc; ACC-SCH-01 |
| Đối chiếu luật OPS-LAW-01 và sửa theo kết quả | #104 (BrSE), #105 (dự phòng) | Câu trả lời của khách quyết định cách hiểu quy tắc. Tách riêng để theo dõi trạng thái Blocked |
| Số route vi phạm trên trang chủ | #75, #76 | Nằm ở màn khác E09 nhưng đọc kết quả của engine |

## 4. Chỗ hở và mâu thuẫn trong spec

| Spec | Chỗ hở/mâu thuẫn | Xử lý |
|---|---|---|
| ADR-002 §5 (Storage) và ORD_POD_COMPLETE_TECH dòng 226 | ADR-002 ghi "Thêm upload qua API" là task LAB-5. TECH lại để việc tải tệp POD ngoài 15 màn | Đã sửa thiết kế: PREMISE §1 dòng 3. Tạo #108 |
| ADR-001 §5, ADR-010 | Bảng "Task LAB-5" có job ERP, mail, lưu trữ, nhưng LAB-4 không có API spec hay TECH cho ba job này | Đã sửa thiết kế: PREMISE §1 dòng 1 |
| LAB-4 PREMISE 2.1, SPEC-YK-014 §6.3 | Khung giờ nhận hàng theo khách được giao cho đợt LAB-5, nhưng chưa có thiết kế chi tiết | Đã sửa thiết kế: PREMISE §1 dòng 2. Tạo issue làm rõ #113 |
| SPEC-YK-109 bảng P | RFP không cho số của 3 tham số bắt buộc: `break_reset_total_min`, `break_segment_min_min`, `overtime_base_h_day` | Tạo issue làm rõ #104. Trong lúc chờ, test dùng fixture mà LAB-4 PREMISE 17a đã chốt |
| ADR-008, LAB-4 PREMISE 17b | Cách hiểu quy tắc engine chưa đối chiếu với văn bản luật chính thức | Tạo issue làm rõ #104; task dự phòng #105 |
| SPEC-YK-300, ADR-008 §4 (IF-MAP-01) | Không nêu nhà cung cấp bản đồ | Giả định: PREMISE §2 dòng A1 |
| LAB-4 PREMISE mục 21, ADR-008 | Nạp số dư đầu kỳ một lần, nhưng không nêu ai cung cấp và dạng dữ liệu | Giả định: PREMISE §2 dòng A7 |
| api-list (API-TMP-05), TMP_DEVIATION_MANAGE | LAB-4 bỏ endpoint mở deviation tay. Endpoint này có trong LAB-2 nhưng không bảng "Task LAB-5" nào có việc gỡ | Để mở, không tạo issue riêng: việc gỡ chỉ là xóa một route, đã ghi vào phạm vi #70 |
| SPEC-YK-300 (phi chức năng N1, N3) | Có mục tiêu 80 người dùng đồng thời và RPO 15 phút, nhưng LAB-4 không có kịch bản kiểm thử tải và khôi phục | Để mở: kịch bản thuộc kế hoạch kiểm thử hệ thống, chưa lập ở LAB-5. #109 đã bật PITR |
