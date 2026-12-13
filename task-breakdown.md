# Chia việc — epic → issue → sub-issue

Danh sách đầy đủ 90 issue: [`backlog/backlog.md`](backlog/backlog.md) (sinh từ `backlog/backlog.csv`).
Mã `T-xxx` là mã task trong CSV; số `#n` là số issue trên GitHub.

## 1. Nguyên tắc chia

**Độ mịn**
- Một issue làm xong trong tối đa 20 giờ (khoảng 2–3 ngày của một người) và giao cho một người.
- Một issue đi theo một đơn vị thiết kế: một API, một quy tắc engine, một tab màn hình, một migration, hoặc một bộ test.
- Việc trên 20 giờ thì chia theo bước có thể review riêng. Ví dụ engine 拘束時間 chia theo từng quy tắc của SCH_DUTY_CHECK §4.3.

**Khi nào có tầng sub-issue**
- Epic có hơn 15 issue và có nhiều mạch việc độc lập thì thêm tầng story ở giữa. Chỉ E09 (28 issue) cần tầng này: S9.1…S9.7 (#12–#18).
- Các epic khác: issue là sub-issue trực tiếp của epic.

**Định nghĩa xong (DoD)**, ghi trong body mỗi issue:
- Code và unit test chạy xanh; một người review.
- Lỗi trả đúng mã M_xxx theo bảng mã lỗi LAB-4.
- Thao tác ghi dữ liệu có audit.
- Chỗ nào làm khác thiết kế thì cập nhật spec.

**Cách dùng trên Project**
- Epic `[E09] Epic: …` (nhãn `epic`) → story `[E09][S9.3] …` (nhãn `story`) → issue `[E09][T-112] …` (nhãn `task`), nối bằng sub-issue của GitHub.
- Field trên Project: `Status`, `Sprint` (Iteration), `Phụ trách (giả định)`, `SWP`, `Giờ ước lượng`. Epic và story mang tổng SWP và tổng giờ của issue con.
- Phụ thuộc ghi trong body issue (mục "Phụ thuộc", dạng `#n`). Khi xếp sprint, issue không vào sprint sớm hơn issue nó phụ thuộc.

## 2. Spec → issue

| Spec | Epic | Issue/sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| SPEC-YK-300 System Design (COLDCHAIN_DESIGN) và ADR-001, 002, 004, 009, 010 | E00 | #19, #20, #21, #22, #23, #24, #25, #107 | Tích hợp ERP (IF-ERP-01), mail (IF-MAIL-01), lưu trữ (IF-ARCH-01) và OIDC production (IF-IDP-01): không thuộc 15 màn LAB-4; OIDC còn chờ IdP của khách |
| SPEC-YK-400 Database (COLDCHAIN_DB) | E02, E09 | #34, #78 (migration mới); #54 (order_lines) | — |
| SPEC-YK-001 ログイン, SPEC-YK-112 đăng nhập/RBAC, ADR-003, ADR-011 | E01 | #26, #27, #28, #29, #30, #32, #33 | — |
| SPEC-YK-013 ユーザー管理 | E01 | #31 | — |
| SPEC-YK-011 マスタ | E02 | #41 | Tạo, sửa SKU, khách, nhà cung cấp, vị trí, thiết bị: LAB-4 để ngoài 15 màn |
| SPEC-YK-015 ポリシー版管理, SPEC-YK-111, SPEC-YK-208, ADR-007 | E02 | #34, #35, #36, #37, #38, #39, #40, #42 | — |
| SPEC-YK-003 入荷検品, SPEC-YK-101, SPEC-YK-201 | E03 | #43, #44, #45, #46, #47 | — |
| SPEC-YK-004 在庫・ロット, SPEC-YK-005 ロット詳細, SPEC-YK-102 | E04 | #48, #49, #50, #51, #52, #53 | — |
| SPEC-YK-006 受注一覧, SPEC-YK-007 受注詳細, ADR-012 | E05 | #54, #55, #62, #63, #64 | — |
| SPEC-YK-103, SPEC-YK-202 phân bổ, ADR-005 | E05 | #56, #57, #58, #66 | — |
| SPEC-YK-008 日付逆転チェック, SPEC-YK-104, SPEC-YK-205, ADR-006 | E05 | #61, #65, #66 | — |
| SPEC-YK-105, SPEC-YK-203 出荷前チェック | E05 | #59, #64 | — |
| SPEC-YK-106, SPEC-YK-204 POD | E05 | #60, #108 | Hàng đợi offline PWA (LAB-4 PREMISE 16a): nằm ngoài 15 màn LAB-4 |
| SPEC-YK-009 温度・HACCP, SPEC-YK-107, SPEC-YK-206 | E06 | #67, #68, #69, #71, #72 | — |
| SPEC-YK-108, SPEC-YK-207 deviation | E06 | #70 | Gỡ `API-TMP-05` của LAB-2: nhỏ, làm cùng #70 (xem mục 4) |
| SPEC-YK-010 トレース | E07 | #73, #74 | Mở recall case (SCR-076 phần còn lại): LAB-4 chỉ thiết kế phần đối chiếu số lượng |
| SPEC-YK-002 ホーム | E08 | #75, #76 | — |
| SPEC-YK-012 監査ログ | E08 | #77 | — |
| SPEC-YK-014 配車ボード・拘束時間チェック | E09 / S9.1, S9.2, S9.5 | #78, #79, #80, #81, #82, #99, #100, #101 | Khung giờ nhận hàng theo từng khách: LAB-4 PREMISE 2.1 để sang đợt sau. Biểu đồ giờ theo ngày/tuần (SCR-060): LAB-4 chỉ có số tích lũy |
| SPEC-YK-109 Engine 拘束時間 (SCH_DUTY_CHECK) | E09 / S9.3 | #83, #84, #85, #86, #87, #88, #89, #90, #91, #92 | — |
| SPEC-YK-110, SPEC-YK-209, SPEC-YK-210 kiểm tra và publish | E09 / S9.4 | #93, #94, #95, #96, #97, #98 | Ghi giờ chạy thực tế (`actual`): LAB-4 để ngoài phạm vi |
| ADR-008 và ví dụ số SCH_DUTY_CHECK §5 | E09 / S9.6, S9.7 | #102, #103, #104, #105 | — |
| 15 screen spec (kiểm thử hệ thống) | E10 | #106, #107 | — |

## 3. Issue ràng buộc giờ làm tài xế 2024 (拘束時間)

32 issue mang nhãn `constraint:2024-driver-hours` (🚚 trong `backlog/backlog.md`). Cộng 25% giờ (xem `estimate.md` mục 2).

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| Bảng 13 tham số quy tắc tài xế, có phiên bản và maker-checker | #39 (tab quy tắc tài xế), #40 (seed fixture dev/demo) | Giá trị chờ đối chiếu luật. Tách để khi đổi giá trị chỉ đụng dữ liệu, không đụng engine |
| 拘束時間 mỗi ngày 13/15 giờ | #85 | Hai cửa sổ 24 giờ và ca qua đêm là phần khó nhất; cần review riêng |
| Nghỉ giữa hai ca 11/9 giờ | #86 | Ca chồng nhau phải ra `measured = 0`; ca biên riêng |
| Lái liên tục tối đa 4 giờ, nghỉ đủ mới tính lại | #87 | Phụ thuộc 2 tham số còn là fixture (`break_reset_total_min`, `break_segment_min_min`) |
| Lái trung bình 2 ngày và 2 tuần | #88 | Cửa sổ trượt, cần dữ liệu lịch sử 14 ngày |
| Giới hạn tháng, năm và 時間外 năm | #89 | Cộng số dư đầu kỳ; phụ thuộc tham số `overtime_base_h_day` còn là fixture |
| Giờ dịch vụ 05:00–23:00, ước tính route quá 24 giờ | #90 | Quy tắc đơn giản, làm sớm để thử khung engine |
| Khung engine, đọc lịch sử, gợi ý điểm nghỉ, test ca biên | #83, #84, #91, #92 | Dùng chung cho mọi quy tắc trên |
| Chặn publish khi vi phạm; giờ tích lũy; sự kiện khách quan | #93, #94, #95, #96, #97, #98 | Đây là chỗ ràng buộc 2024 thành chặn thật trong nghiệp vụ |
| Màn điều xe hiện kết quả 拘束時間 | #99, #100, #101 | Người điều phối thấy vi phạm và gợi ý nghỉ trước khi publish |
| Dữ liệu và quyền điều xe | #78, #79, #80, #81, #82 | Nền cho engine; giờ di chuyển từ bản đồ là đầu vào của mọi quy tắc |
| Test tích hợp và E2E điều xe | #102, #103 | Hai route cùng tài xế publish cùng lúc; ACC-SCH-01 |
| Đối chiếu luật OPS-LAW-01 và sửa theo kết quả | #104 (BrSE), #105 (dự phòng) | Kết quả từ khách quyết định cách hiểu quy tắc; tách để theo dõi trạng thái Blocked |
| Số route vi phạm trên trang chủ | #75, #76 | Hiện ở màn khác E09 nhưng đọc kết quả engine |

## 4. Chỗ hở và mâu thuẫn trong spec

| Spec | Chỗ hở/mâu thuẫn | Xử lý |
|---|---|---|
| ADR-002 §5, SPEC-YK-106 | Thiết kế yêu cầu lưu ảnh và chữ ký POD ở Storage riêng tư, nhưng bảng "Task LAB-5" của ADR-002 không có task upload | Tạo issue #108 (thiếu task, thiết kế không phải sửa) |
| SPEC-YK-109 bảng P | 3 tham số bắt buộc (`break_reset_total_min`, `break_segment_min_min`, `overtime_base_h_day`) RFP không cho số | Giả định: test fixture theo LAB-4 PREMISE 17a. Tạo issue làm rõ #104 |
| ADR-008, LAB-4 PREMISE 17b | Cách hiểu quy tắc engine chưa đối chiếu với văn bản luật chính thức | Tạo issue làm rõ #104; task dự phòng #105 |
| SPEC-YK-300, ADR-008 §4 (IF-MAP-01) | Không nêu nhà cung cấp bản đồ | Giả định: PREMISE.md mục 2, dòng A1 |
| LAB-4 PREMISE mục 21, ADR-008 | Nạp số dư đầu kỳ một lần, nhưng không nêu ai cung cấp và dạng dữ liệu | Giả định: PREMISE.md mục 2, dòng A7 |
| SPEC-YK-014 | Lập route chưa xét khung giờ nhận hàng của từng khách | Để mở: LAB-4 PREMISE 2.1 đã dời sang đợt sau; route lập theo giờ dịch vụ 05:00–23:00 |
| api-list (API-TMP-05), TMP_DEVIATION_MANAGE | LAB-4 bỏ endpoint mở deviation tay, nhưng endpoint này có trong LAB-2 và chưa có issue gỡ | Để mở: chỉ xóa route, ước dưới 2 giờ; làm cùng #70. Nếu lớn hơn sẽ tách issue |
