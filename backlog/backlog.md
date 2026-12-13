# Backlog LAB-5 — Product B (Yuki Cold Chain)

Sinh từ `backlog/backlog.csv` bằng `tools/build-backlog-markdown.py`. Giờ KH = giờ gốc; task 🚚 (ràng buộc giờ làm tài xế 2024) cộng 25% giờ dự phòng, làm tròn lên theo từng task. SWP của issue thêm sau lần chấm nằm ở `backlog/swp-additions.json`.

## Tổng hợp theo epic

| Epic | Issue | Số task | SWP | Giờ gốc | Giờ KH |
|---|---|---:|---:|---:|---:|
| E00 — Nền tảng & chuyển đổi từ LAB-2 | #1 | 9 | 38 | 86 | 86 |
| E01 — Phân quyền & đăng nhập | #2 | 9 | 35 | 79 | 79 |
| E02 — Master & phiên bản chính sách | #3 | 9 | 28 | 97 | 101 |
| E03 — Nhập hàng | #4 | 5 | 18 | 72 | 72 |
| E04 — Tồn kho & lot | #5 | 6 | 22 | 66 | 66 |
| E05 — Đơn hàng, phân bổ, xuất, POD | #6 | 15 | 66 | 184 | 184 |
| E06 — Nhiệt độ & deviation | #7 | 6 | 23 | 92 | 92 |
| E07 — Truy xuất | #8 | 2 | 4 | 12 | 12 |
| E08 — Tổng quan & audit | #9 | 3 | 6 | 16 | 18 |
| E09 — Điều xe & giới hạn giờ làm tài xế 2024 (拘束時間) | #10 | 29 | 107 | 358 | 451 |
| E10 — Kiểm thử hệ thống | #11 | 2 | 10 | 32 | 32 |
| **Tổng** | | **95** | **357** | **1094** | **1193** |

## E00 — Nền tảng & chuyển đổi từ LAB-2 (#1)

Spec nguồn: ADR-001, 002, 004, 009, 010; PREMISE §4

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #19 | — | T-001 Tách schema.sql thành migration đánh số, chạy được trên Supabase | db | Dev-D | 6 | 12 | 12 | S1 | — |
| #20 | — | T-002 Tạo role kết nối DB không sở hữu bảng, đổi DATABASE_URL trên Vercel | infra | Dev-D | 5 | 6 | 6 | S1 | #19 |
| #21 | — | T-003 Format lỗi errors[] với mã M_xxx dùng chung trong http.ts | be | Dev-B | 4 | 12 | 12 | S1 | — |
| #22 | — | T-004 Hàm lấy ngày JST dùng chung, bỏ giờ mặc định trong rules.ts | be | Dev-B | 3 | 6 | 6 | S1 | — |
| #23 | — | T-005 Audit: thêm actor_user_id, trigger BEFORE TRUNCATE, đưa 5 lời gọi ngoài transaction vào sql.begin | db | Dev-D | 5 | 12 | 12 | S1 | #19 |
| #24 | — | T-006 Sinh mã lot bằng sequence thay cho max()+1 | db | Dev-D | 3 | 4 | 4 | S1 | #19 |
| #25 | — | T-007 Seed demo LAB-4: tài khoản 8 vai trò, xe, tài xế, route, phiên bản chính sách | db | Dev-D | 4 | 12 | 12 | S3 | #34, #78 |
| #109 | — | T-008 Dựng môi trường dev, test, UAT, prod: Supabase gói trả phí có PITR, biến môi trường, quyền truy cập | infra | Dev-D | 4 | 12 | 12 | S2 | #20 |
| #110 | — | T-009 route(): lock_timeout 5 giây, chạy lại transaction một lần khi deadlock hoặc hết khóa, trả 409 M_043 | be | Dev-D | 4 | 10 | 10 | S2 | #21 |

## E01 — Phân quyền & đăng nhập (#2)

Spec nguồn: SPEC-YK-001, 013, 112; ADR-003, 011

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #26 | — | T-011 RBAC 8 vai trò: type Role, CHECK, ma trận, 6 perm mới | be | Dev-B | 5 | 12 | 12 | S1 | #19 |
| #27 | — | T-012 Bảng user_approval_grants và helper kiểm tra người tạo ≠ người duyệt | be | Dev-B | 5 | 12 | 12 | S1 | #26 |
| #28 | — | T-013 Phiên: thêm user_id vào JWT, đọc vai trò từ DB, chặn ngay khi active=false | be | Dev-B | 3 | 8 | 8 | S1 | #26 |
| #29 | — | T-014 Khóa tài khoản sau nhiều lần đăng nhập sai | be | Dev-B | 5 | 8 | 8 | S2 | #28 |
| #30 | — | T-015 YK_LOGIN: hiển thị thông báo lỗi theo mã M_xxx | fe | Dev-C | 3 | 3 | 3 | S1 | #21 |
| #31 | — | T-016 YK_USER_ADMIN: 8 vai trò, gán quyền phê duyệt (API-USR-01..03) | fe | Dev-C | 4 | 12 | 12 | S1 | #27 |
| #32 | — | T-017 Menu lọc theo quyền (Shell.tsx) | fe | Dev-C | 1 | 4 | 4 | S1 | #26 |
| #33 | — | T-018 Test ma trận quyền, sửa e2e chuyển 出荷前チェック sang center_worker | test | QA | 4 | 8 | 8 | S1 | #26 |
| #111 | — | T-019 API-AUTH-03, API-USR-01..03: approval_grants, shared_device_session, phiên ngắn cho thiết bị dùng chung | be | Dev-B | 5 | 12 | 12 | S2 | #27, #28 |

## E02 — Master & phiên bản chính sách (#3)

Spec nguồn: SPEC-YK-011, 015, 111, 208; ADR-007

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #34 | — | T-021 Migration policy_versions, temperature_band_thresholds, driver_rule_params; seed ngưỡng nhiệt v1 | db | Dev-D | 5 | 10 | 10 | S1 | #19 |
| #35 | — | T-022 resolvePolicy(type, at) và unit test biên effective_from | be | Dev-B | 2 | 12 | 12 | S2 | #34 |
| #36 | — | T-023 API-MST-03/04: danh sách và tạo bản nháp (display_status tính khi đọc) | be | Dev-B | 3 | 10 | 10 | S4 | #35 |
| #37 | — | T-024 API-MST-05: kích hoạt maker-checker (người tạo ≠ người kích hoạt) | be | Dev-B | 4 | 18 | 18 | S4 | #27, #36 |
| #38 | — | T-025 YK_POLICY_VERSION: tab ngưỡng 3 dải nhiệt | fe | Dev-C | 3 | 12 | 12 | S4 | #36 |
| #39 | — | 🚚 T-026 YK_POLICY_VERSION: tab quy tắc tài xế, form 13 tham số kèm đơn vị và kiểm tra key bắt buộc | fe | Dev-C | 3 | 12 | 15 | S5 | #36 |
| #40 | — | 🚚 T-027 Seed fixture driver_rule chỉ cho dev/demo (không vào migration production) | db | Dev-D | 1 | 3 | 4 | S1 | #34 |
| #41 | — | T-028 YK_MASTER: thêm xe, tài xế (API-MST-01) | fe | Dev-C | 4 | 12 | 12 | S2 | #78 |
| #42 | — | T-029 Test maker-checker và resolve theo thời điểm | test | QA | 3 | 8 | 8 | S4 | #37 |

## E03 — Nhập hàng (#4)

Spec nguồn: SPEC-YK-003, 101, 201

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #43 | — | T-031 API-REC-02: lưu policy_version_id, expiry_type, trường gạo/bò, trace_missing_declared | be | Dev-A | 5 | 20 | 20 | S5 | #35 |
| #44 | — | T-032 Chặn vị trí khác dải SKU: 409 M_040 và mở deviation receipt_blocked | be | Dev-B | 3 | 10 | 10 | S6 | #43 |
| #45 | — | T-033 Dải nhiệt tạm thời: API-REC-03/04 | be | Dev-B | 3 | 12 | 12 | S6 | #27 |
| #46 | — | T-034 YK_RECEIVING: tab dải tạm thời, trường truy xuất, thông báo M_xxx | fe | Dev-C | 4 | 20 | 20 | S6 | #43, #45 |
| #47 | — | T-035 Test kiểm nhận ca biên: hạn, lệch nhiệt, mã bò 10 số | test | QA | 3 | 10 | 10 | S6 | #44 |

## E04 — Tồn kho & lot (#5)

Spec nguồn: SPEC-YK-004, 005, 102

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #48 | — | T-041 API-INV-01/02: lọc mở rộng, allowed_actions | be | Dev-D | 3 | 10 | 10 | S5 | #21 |
| #49 | — | T-042 API-INV-03 disposition: M_041/M_042, remeasured_temp_c | be | Dev-D | 3 | 12 | 12 | S5 | #48 |
| #50 | — | T-043 API-INV-04: bổ sung trường truy xuất còn trống (không ghi đè) | be | Dev-D | 3 | 8 | 8 | S5 | #49 |
| #51 | — | T-044 API-INV-05: release mọi lot của một deviation | be | Dev-D | 5 | 10 | 10 | S5 | #49, #70 |
| #52 | — | T-045 YK_LOT_LIST và YK_LOT_DETAIL: lọc mới, nút theo allowed_actions | fe | Dev-A | 4 | 18 | 18 | S6 | #48 |
| #53 | — | T-046 Test chuyển trạng thái lot | test | QA | 4 | 8 | 8 | S5 | #50 |

## E05 — Đơn hàng, phân bổ, xuất, POD (#6)

Spec nguồn: SPEC-YK-006, 007, 008, 103–106, 202–205; ADR-005, 006, 012

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #54 | — | T-051 Migration order_lines: mở rộng → bù dữ liệu → thu hẹp | db | Dev-D | 10 | 16 | 16 | S3 | #19 |
| #55 | — | T-052 API-ORD-02: nhập đơn nhiều dòng, kiểm hợp đồng từng dòng (M_009) | be | Dev-B | 4 | 10 | 10 | S4 | #54 |
| #56 | — | T-053 alloc.ts: phân bổ theo dòng, khóa lot theo lot_id trong một câu | be | Dev-B | 6 | 20 | 20 | S5 | #54 |
| #57 | — | T-054 Ghi expiry_exceptions append-only kèm trigger | db | Dev-B | 3 | 8 | 8 | S5 | #56 |
| #58 | — | T-055 API-ORD-08: trả lại phân bổ | be | Dev-B | 5 | 10 | 10 | S5 | #56 |
| #59 | — | T-056 API-ORD-05 出荷前チェック: center_worker, ngưỡng theo phiên bản, deviation, chặn not_on_route | be | Dev-B | 5 | 18 | 18 | S6 | #35, #94 |
| #60 | — | T-057 API-ORD-06 POD: captured_at/synced_at, kiểm đơn thuộc route của tài xế | be | Dev-B | 5 | 12 | 12 | S4 | #94 |
| #61 | — | T-058 API-ORD-07 日付逆転: ngày JST, index mới | be | Dev-B | 3 | 6 | 6 | S2 | #22 |
| #62 | — | T-059 YK_ORDER_LIST: form nhập đơn nhiều dòng | fe | Dev-C | 3 | 12 | 12 | S5 | #55 |
| #63 | — | T-060 YK_ORDER_DETAIL: tab phân bổ và ngoại lệ 消費期限 | fe | Dev-C | 4 | 18 | 18 | S5 | #56, #112 |
| #64 | — | T-061 YK_ORDER_DETAIL: tab 出荷前チェック, POD, timeline | fe | Dev-C | 4 | 18 | 18 | S6 | #59, #60, #112 |
| #65 | — | T-062 YK_DATE_CHECK: ngày mặc định JST | fe | Dev-C | 3 | 4 | 4 | S2 | #61 |
| #66 | — | T-063 Test phân bổ đồng thời và mốc 日付逆転 khi đơn dispatched chưa POD | test | QA | 3 | 12 | 12 | S5 | #56 |
| #108 | — | T-064 Upload ảnh, chữ ký POD lên Storage riêng tư, server cấp URL ký có hạn | be | Dev-B | 5 | 12 | 12 | S5 | #60 |
| #112 | — | T-065 API-ORD-03 chi tiết đơn: thêm lines[], timeline[], expiry_exceptions[] | be | Dev-A | 3 | 8 | 8 | S5 | #54, #57 |

## E06 — Nhiệt độ & deviation (#7)

Spec nguồn: SPEC-YK-009, 107, 108, 206, 207

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #67 | — | T-071 API-TMP-02: đánh giá theo phiên bản tại event_time, lưu file gốc lên Storage | be | Dev-D | 5 | 20 | 20 | S4 | #35 |
| #68 | — | T-072 Gắn số đo alarm vào deviation đang mở của zone; CSV đến trễ thì tính lại | be | Dev-D | 5 | 18 | 18 | S4 | #67 |
| #69 | — | T-073 Tìm lot bị ảnh hưởng [t-15 phút, t] và cách ly | be | Dev-D | 3 | 12 | 12 | S4 | #68 |
| #70 | — | T-074 API-TMP-07: severity, khóa trường sau investigated, đóng case 2 người | be | Dev-D | 3 | 12 | 12 | S5 | #27 |
| #71 | — | T-075 YK_TEMPERATURE: phiên bản ngưỡng, deviation, release theo deviation | fe | Dev-A | 4 | 20 | 20 | S6 | #67, #70 |
| #72 | — | T-076 Test import trùng hash, sai thứ tự thời gian, số đo legacy | test | QA | 3 | 10 | 10 | S4 | #68 |

## E07 — Truy xuất (#8)

Spec nguồn: SPEC-YK-010

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #73 | — | T-081 API-TRC-01: thêm disposed, unreconciled, trace_complete, elapsed_ms | be | Dev-D | 3 | 8 | 8 | S6 | #21 |
| #74 | — | T-082 YK_TRACE: hiển thị đối chiếu số lượng | fe | Dev-C | 1 | 4 | 4 | S6 | #73 |

## E08 — Tổng quan & audit (#9)

Spec nguồn: SPEC-YK-002, 012

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #75 | — | 🚚 T-091 API-DSH-01: thêm số route vi phạm 拘束時間 | be | Dev-A | 1 | 4 | 5 | S5 | #93 |
| #76 | — | 🚚 T-092 YK_DASHBOARD: ô số route vi phạm 拘束時間 | fe | Dev-C | 1 | 4 | 5 | S5 | #75 |
| #77 | — | T-093 API-AUD-01 lọc from/to/entity_type và màn YK_AUDIT_LOG | fe | Dev-C | 4 | 8 | 8 | S1 | #23 |

## E09 — Điều xe & giới hạn giờ làm tài xế 2024 (拘束時間) (#10)

Spec nguồn: SPEC-YK-014, 109, 110, 209, 210; ADR-008; PREMISE §3.4

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #78 | S9.1 (#12) | 🚚 T-101 Migration 9 bảng điều xe kèm RLS và trigger append-only cho objective_events | db | Dev-D | 8 | 18 | 23 | S2 | #19 |
| #79 | S9.1 (#12) | 🚚 T-102 Quyền route.plan, objective_event.create; tài xế chỉ thấy đơn của route được gán | be | Dev-A | 3 | 6 | 8 | S1 | #26 |
| #80 | S9.2 (#13) | 🚚 T-103 API-SCH-01: bảng điều xe theo ngày (đơn chưa gán, xe, tài xế, route) | be | Dev-B | 4 | 10 | 13 | S2 | #78 |
| #81 | S9.2 (#13) | 🚚 T-104 API-SCH-02: lưu route nháp, khóa lạc quan (M_038), 1 tài xế 1 route/ngày, tính giờ dự kiến từng điểm | be | Dev-B | 5 | 18 | 23 | S3 | #78 |
| #82 | S9.2 (#13) | 🚚 T-105 Map adapter IF-MAP-01: cache, timeout, nhập tay (travel_source=manual), chặn ước tính > 24h | be | Dev-B | 6 | 18 | 23 | S3 | #81 |
| #83 | S9.3 (#14) | 🚚 T-110 Khung engine: dựng đoạn drive/service/break, tổng duty/drive/labor, đổi tham số về phút | be | Dev-A | 3 | 12 | 15 | S1 | — |
| #84 | S9.3 (#14) | 🚚 T-111 Đọc lịch sử giờ: dòng planned và opening, khoảng D-13…cuối năm, ca liền trước/sau | be | Dev-A | 3 | 12 | 15 | S2 | #78 |
| #85 | S9.3 (#14) | 🚚 T-112 Quy tắc duty_day: 2 cửa sổ 24 giờ (ca D và ca trước), khoảng cảnh báo / vi phạm | be | Dev-A | 2 | 20 | 25 | S2 | #83, #84 |
| #86 | S9.3 (#14) | 🚚 T-113 Quy tắc rest_before / rest_after (ca chồng nhau → measured = 0) | be | Dev-A | 1 | 8 | 10 | S2 | #84 |
| #87 | S9.3 (#14) | 🚚 T-114 Quy tắc continuous_drive: acc_drive/acc_break, nghỉ tối thiểu mỗi lần, nội suy thời điểm vượt, nhiều khoảng | be | Dev-A | 2 | 18 | 23 | S1 | #83 |
| #88 | S9.3 (#14) | 🚚 T-115 Quy tắc drive_avg_2d (cả hai cặp) và drive_avg_2w (14 cửa sổ) | be | Dev-A | 3 | 12 | 15 | S3 | #84 |
| #89 | S9.3 (#14) | 🚚 T-116 Quy tắc duty_month / duty_year / overtime_year (cộng số dư đầu kỳ, kỳ dương lịch JST) | be | Dev-A | 3 | 12 | 15 | S3 | #84 |
| #90 | S9.3 (#14) | 🚚 T-117 Quy tắc service_window 05:00–23:00 và route_estimate_24h | be | Dev-A | 2 | 4 | 5 | S1 | #83 |
| #91 | S9.3 (#14) | 🚚 T-118 Xếp kết quả và gợi ý điểm nghỉ (insert_break lặp, split_leg) | be | Dev-A | 3 | 18 | 23 | S3 | #87 |
| #92 | S9.3 (#14) | 🚚 T-119 Unit test ca biên theo ví dụ số §5 (13/15 giờ, 9/11 giờ, 4 giờ, bằng giới hạn = đạt) | test | QA | 4 | 12 | 15 | S3 | #85, #89 |
| #93 | S9.4 (#15) | 🚚 T-120 API-SCH-03 duty-check: M_051 khi chưa có driver_rule, M_035 dải nhiệt xe, lưu kết quả và audit | be | Dev-A | 5 | 12 | 15 | S4 | #85, #91 |
| #94 | S9.4 (#15) | 🚚 T-121 API-SCH-04 publish: khóa drivers, chạy lại engine theo phiên bản lúc publish, lý do cảnh báo (M_037), snapshot, ghi giờ planned | be | Dev-A | 6 | 20 | 25 | S4 | #93 |
| #95 | S9.4 (#15) | 🚚 T-122 Đổi route sau publish: lý do bắt buộc, phiên bản mới, API-SCH-05 lịch sử | be | Dev-A | 4 | 10 | 13 | S4 | #94 |
| #96 | S9.4 (#15) | 🚚 T-123 API-SCH-06: giờ tích lũy tài xế theo ngày/tuần/tháng/năm | be | Dev-D | 3 | 8 | 10 | S3 | #84 |
| #97 | S9.4 (#15) | 🚚 T-124 API-SCH-08: ghi sự kiện khách quan, không sửa kết quả tuân thủ | be | Dev-D | 3 | 6 | 8 | S2 | #78 |
| #98 | S9.4 (#15) | 🚚 T-125 Script nạp số dư đầu kỳ (opening) một lần cho từng tài xế, chặn nạp trùng | db | Dev-D | 3 | 8 | 10 | S3 | #78 |
| #99 | S9.5 (#16) | 🚚 T-126 YK_DISPATCH_BOARD: đơn chưa gán, xe, tài xế, xếp điểm dừng và điểm nghỉ | fe | Dev-C | 5 | 20 | 25 | S3 | #80, #81 |
| #100 | S9.5 (#16) | 🚚 T-127 YK_DISPATCH_BOARD: panel kết quả 拘束時間 (timeline tô khoảng vi phạm, 11 quy tắc, áp gợi ý nghỉ) | fe | Dev-C | 5 | 20 | 25 | S4 | #93, #99 |
| #101 | S9.5 (#16) | 🚚 T-128 YK_DISPATCH_BOARD: modal publish có lý do cảnh báo, đổi sau publish, sự kiện khách quan | fe | Dev-C | 5 | 12 | 15 | S4 | #94, #100 |
| #102 | S9.6 (#17) | 🚚 T-129 Test tích hợp: 2 route cùng tài xế publish đồng thời | test | QA | 4 | 8 | 10 | S4 | #94 |
| #103 | S9.6 (#17) | 🚚 T-130 E2E ACC-SCH-01 (通常 / 実行不可能) trên bảng điều xe | test | QA | 4 | 10 | 13 | S4 | #101 |
| #104 | S9.7 (#18) | 🚚 T-131 [BrSE] OPS-LAW-01: đối chiếu 13 tham số với 改善基準告示 bản chính thức, chốt 3 tham số chưa có số với khách | doc | BrSE | 3 | 8 | 10 | S1 | — |
| #105 | S9.7 (#18) | 🚚 T-132 Sửa engine theo kết quả OPS-LAW-01 (task dự phòng, chỉ làm nếu cách hiểu khác ADR-008) | be | Dev-A | 3 | 12 | 15 | S5 | #104, #92 |
| #113 | S9.2 (#13) | T-133 [BrSE] Khung giờ nhận hàng theo khách: xác nhận phạm vi và quy tắc với khách | doc | BrSE | 2 | 6 | 6 | S2 | — |

## E10 — Kiểm thử hệ thống (#11)

Spec nguồn: 15 screen spec SPEC-YK-001..015

| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |
|---|---|---|---|---|---:|---:|---:|---|---|
| #106 | — | T-141 Test case hệ thống cho 15 màn LAB-4 | test | QA | 6 | 20 | 20 | S1 | — |
| #107 | — | T-142 Cập nhật e2e-api.mjs theo format lỗi mới và 8 vai trò | test | QA | 4 | 12 | 12 | S1 | #21, #26 |
