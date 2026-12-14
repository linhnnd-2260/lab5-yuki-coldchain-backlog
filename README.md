# LAB-5 Yuki Cold Chain — Backlog & Sprint · linhnnd-2260 · Đề B

## Tổng quan

- **Nguồn backlog**: bộ thiết kế chi tiết LAB-4 của Product B (Yuki Cold Chain), bản nộp ngày 13/12/2026, các spec ở phiên bản 0.1.0–0.1.3.
  Bộ này gồm 15 screen spec, 12 function spec, 10 API spec, System Design, Database và ADR-001…012.
- **PREMISE**: có thay đổi so với LAB-4, gồm 3 dòng: bỏ job ERP, mail, lưu trữ khỏi đợt này; khung giờ nhận hàng chỉ có issue làm rõ; upload POD làm theo ADR-002. Thêm 8 giả định về nhân sự, lịch, giờ dự phòng và các chỗ thiết kế để ngỏ (xem [PREMISE.md](PREMISE.md)).
- **Backlog**: 11 epic, 7 story (chỉ epic E09 có tầng story), 95 issue. Tổng **357 SWP**, **1193 giờ kế hoạch**.
- **Ràng buộc giờ làm tài xế 2024 (拘束時間)**: tách thành 32 issue riêng, nhãn `constraint:2024-driver-hours`. Mỗi issue được cộng thêm 25% giờ dự phòng.
- **Sprint giả lập**: Sprint 1 (14/12 – 25/12/2026). Xong 49/84 SWP; 1 issue bị chặn vì chờ khách trả lời OPS-LAW-01.

## Liên kết

| Mục | Link |
|---|---|
| Repo | https://github.com/linhnnd-2260/lab5-yuki-coldchain-backlog |
| GitHub Project | https://github.com/users/linhnnd-2260/projects/1 |
| Báo cáo HTML chấm SWP | [`swp-report/report.html`](swp-report/report.html). Tải về rồi mở bằng trình duyệt |

Repo và Project để public. Ngày 14/12/2026 đã mở thử repo, Project và issue bằng cửa sổ ẩn danh (Edge InPrivate), không đăng nhập: cả ba hiển thị đầy đủ.

## Cấu trúc repo

| File / thư mục | Nội dung |
|---|---|
| `README.md` | File này |
| `PREMISE.md` | Thay đổi so với LAB-4, giả định bổ sung, hướng đã chốt |
| `task-breakdown.md` | Nguyên tắc chia, spec → issue, issue ràng buộc 2024, chỗ hở của spec |
| `estimate.md` | Issue mẫu, cách ra giờ, tổng theo epic, so sánh với LAB-1 |
| `progress-report.md` | Báo cáo Sprint 1: trạng thái, burndown, tải Sprint 2, rủi ro trễ |
| `AI-report.md` | Skill, prompt, cách kiểm tra đầu ra AI |
| `backlog/backlog.csv` | Dữ liệu gốc của 95 issue: epic, story, giờ, phụ thuộc, nguồn spec, người phụ trách |
| `backlog/backlog.md` | Bảng đầy đủ 95 issue kèm số issue GitHub, SWP, giờ, sprint (sinh từ CSV) |
| `backlog/swp-additions.json` | SWP của 5 issue thêm sau vòng review (#109–#113), kèm lý do |
| `swp-report/report.html` | Báo cáo của skill chấm SWP cho 90 issue (một file, mở được không cần mạng) |
| `progress/sprint1-burndown.svg` | Biểu đồ burndown Sprint 1 |
| `tools/create-github-backlog.py` | Xếp sprint, tạo issue và sub-issue, tạo Project và field |
| `tools/apply-estimates-and-simulate-sprint1.py` | Ghi SWP và giờ lên Project, đặt trạng thái Sprint 1 giả lập, vẽ burndown |
| `tools/build-backlog-markdown.py` | Sinh `backlog/backlog.md` |

## Spec → epic

| Spec | Epic #số — tên | Ghi chú |
|---|---|---|
| SPEC-YK-300; ADR-001, 002, 004, 009, 010; api-conventions | #1 — E00 Nền tảng & chuyển đổi từ LAB-2 | Migration, role DB, format lỗi, ngày JST, audit, mã lot, dựng môi trường, khóa và thử lại |
| SPEC-YK-001, 013, 112; ADR-003, 011 | #2 — E01 Phân quyền & đăng nhập | 8 vai trò, quyền phê duyệt, phiên thiết bị dùng chung |
| SPEC-YK-011, 015, 111, 208; ADR-007 | #3 — E02 Master & phiên bản chính sách | Có tab 13 tham số quy tắc tài xế |
| SPEC-YK-003, 101, 201 | #4 — E03 Nhập hàng | |
| SPEC-YK-004, 005, 102 | #5 — E04 Tồn kho & lot | |
| SPEC-YK-006, 007, 008, 103–106, 202–205; ADR-005, 006, 012 | #6 — E05 Đơn hàng, phân bổ, xuất, POD | Lớn thứ hai sau E09 (66 SWP) |
| SPEC-YK-009, 107, 108, 206, 207 | #7 — E06 Nhiệt độ & deviation | |
| SPEC-YK-010 | #8 — E07 Truy xuất | |
| SPEC-YK-002, 012 | #9 — E08 Tổng quan & audit | |
| SPEC-YK-014, 109, 110, 209, 210; ADR-008 | #10 — E09 Điều xe & giới hạn giờ làm tài xế 2024 (拘束時間) | 29 issue, 7 story (#12–#18). 28 issue thuộc ràng buộc 2024 |
| 15 screen spec SPEC-YK-001…015 | #11 — E10 Kiểm thử hệ thống | |
