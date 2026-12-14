# Ước lượng — SWP và giờ

Báo cáo HTML của skill chấm SWP: [`swp-report/report.html`](swp-report/report.html). Tải về rồi mở bằng trình duyệt, không cần mạng.
Báo cáo HTML chấm 90 issue. 5 issue thêm sau vòng review (#109–#113) được chấm bằng cùng ma trận, ghi ở [`backlog/swp-additions.json`](backlog/swp-additions.json). Người duyệt đã xem từng issue trong 5 issue này và giữ nguyên điểm.

**Cách chấm**
- Mỗi issue được chấm trên 2 trục: **Scope** (độ rộng: 1, 2, 3, 5, 8, 13) và **Complexity** (độ khó: 0, 1, 2, 3, 5, 8).
- SWP tra từ ma trận: `SWP = Scope × hệ số Complexity`, làm tròn. Hệ số lần lượt là ×1; ×1,25; ×1,5; ×2; ×3; ×5.
- Epic và story không chấm trực tiếp. SWP của chúng bằng tổng SWP của các issue con.

## 1. Issue mẫu

Năm dòng đầu là 5 issue đại diện do skill tự chọn: nhỏ nhất, gần trung vị, lớn nhất, ngoại lệ, và độ tin cậy thấp nhất. Người duyệt chấm từng issue qua 2 vòng: chọn mức khó, rồi chọn điểm.
Hai dòng cuối là issue mà SWP thấp so với giờ. Phần chốt ở hai dòng này do AI đề xuất. Người duyệt đã xem lại riêng và giữ nguyên SWP lẫn giờ.

| Issue | Skill chấm (Scope × Complexity → SWP) | Người duyệt chốt | Lý do |
|---|---|---|---|
| #32 T-017 Menu lọc theo quyền | S1 × C1 → 1 | 1 SWP (rất dễ) | Chỉ sửa component `Shell.tsx`. Quyền đã có sẵn trong phiên |
| #21 T-003 Format lỗi `errors[]` mã M_xxx | S3 × C1 → 4 | 4 SWP (dễ) | Viết một helper chung, rồi sửa khoảng 25 route theo cùng một mẫu. Việc rộng nhưng lặp lại |
| #54 T-051 Migration order_lines | S5 × C3 → 10 | 10 SWP (vừa) | Ba bước: mở rộng, bù dữ liệu, thu hẹp. Phải giữ nguyên đơn cũ một SKU. Đây là issue lớn nhất backlog |
| #78 T-101 Migration 9 bảng điều xe | S5 × C2 → 8 | 8 SWP (vừa) | Chín bảng mới kèm RLS và trigger append-only, nhưng không phải chuyển dữ liệu cũ |
| #104 T-131 [BrSE] OPS-LAW-01 | S2 × C1 → 3 | 3 SWP (dễ) | Việc tài liệu và câu hỏi cho khách. Thời gian chờ khách trả lời không tính vào điểm |
| #85 T-112 Quy tắc duty_day | S1 × C2 → 2 | Giữ 2 SWP; giờ ước lượng 20 (25 giờ kế hoạch) — AI đề xuất, người duyệt đồng ý | Skill coi đây là một quy tắc nhỏ. Thực tế phải xét 2 cửa sổ 24 giờ, ca qua đêm và khoảng cảnh báo. Nhóm quy tắc này không có issue đại diện, nên không hiệu chỉnh được; bù bằng giờ |
| #87 T-114 Quy tắc continuous_drive | S1 × C2 → 2 | Giữ 2 SWP; giờ ước lượng 18 (23 giờ kế hoạch) — AI đề xuất, người duyệt đồng ý | Cùng lý do với #85: cộng dồn giờ lái và giờ nghỉ, nghỉ tối thiểu mỗi lần, ca biên đúng mốc 4 giờ |

**Kết quả hiệu chỉnh:** người duyệt giữ nguyên cả 5 issue đại diện, nên không issue nào bị đổi điểm theo nhóm.

**Kiểm chéo bằng người chấm thứ 2** (model khác, chấm độc lập trên cùng mô tả issue):
- Người chấm thứ 2 chấm lại nhóm engine #83–#92, ra 25 SWP; lần chấm đầu ra 26 SWP. Không có chênh lệch lớn.
- Kết quả này không chứng minh SWP của nhóm engine là đúng. Hai bên đọc cùng một mô tả ngắn, không có số giờ, nên có thể cùng chấm thấp. Chỉ giờ thực tế khi làm mới kiểm được.

**Tổng:** 95 issue, **357 SWP**.

| SWP | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Số issue | 6 | 5 | 35 | 22 | 20 | 5 | 1 | 1 |

## 2. Cách ra giờ

1. **Giờ gốc ước lượng trực tiếp từ thiết kế chi tiết LAB-4.** Với mỗi issue, nhóm đọc lại spec nguồn (cột `source` trong CSV) và đếm việc cụ thể: số bảng, số API, số quy tắc, số ca test. Một issue không quá 20 giờ.
2. **Đối chiếu với SWP.** Tỷ lệ chung là 1094 giờ / 357 SWP ≈ 3,1 giờ/SWP (trung vị 3,0). Nếu giờ lớn hơn 2 lần hoặc nhỏ hơn một nửa `SWP × 3`, nhóm xem lại issue đó. Có 7 issue như vậy:
   - #20 T-002 (5 SWP, 6 giờ), #24 T-006 (3 SWP, 4 giờ), #30 T-015 (3 SWP, 3 giờ), #65 T-062 (3 SWP, 4 giờ): giữ giờ. SWP cao vì việc đụng quyền DB, mã lot hoặc nhiều mã lỗi; nhưng code sửa ít.
   - #85 T-112 (2 SWP, 20 giờ), #86 T-113 (1 SWP, 8 giờ), #87 T-114 (2 SWP, 18 giờ): giữ giờ. Đây là quy tắc engine 拘束時間, SWP chấm thấp (xem mục 1).
   - Hai issue đã sửa giờ trong lần xem lại: T-051 tăng từ 12 lên 16 giờ, T-082 giảm từ 8 xuống 4 giờ.
3. **Cộng 25% giờ dự phòng cho issue ràng buộc giờ làm tài xế 2024** (nhãn `constraint:2024-driver-hours`, 32 issue). Lý do: cách hiểu quy tắc còn chờ khách đối chiếu (OPS-LAW-01), và ca biên nhiều. Giờ kế hoạch = giờ gốc × 1,25, làm tròn lên theo từng issue.
4. **Giờ trên Project** (field `Giờ ước lượng`) là giờ kế hoạch. Epic và story mang tổng giờ của issue con.
5. **Năng lực mỗi sprint**: 2 tuần, 10 ngày, 6 giờ mỗi ngày. Trừ 10% cho họp và hỗ trợ, còn 54 giờ mỗi người. BrSE có 16 giờ mỗi sprint vì chỉ dành một phần thời gian cho dự án này.

## 3. Tổng theo epic

| Epic | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---:|---:|---:|---|
| E00 Nền tảng & chuyển đổi từ LAB-2 | 9 | 38 | 86 | Migration, role DB, format lỗi, audit; dựng môi trường #109; khóa và thử lại #110 |
| E01 Phân quyền & đăng nhập | 9 | 35 | 79 | 8 vai trò, quyền phê duyệt, phiên thiết bị dùng chung #111 |
| E02 Master & phiên bản chính sách | 9 | 28 | 101 | Có 2 issue 🚚 (tab quy tắc tài xế, seed fixture): 97 giờ gốc + 4 giờ dự phòng |
| E03 Nhập hàng | 5 | 18 | 72 | |
| E04 Tồn kho & lot | 6 | 22 | 66 | |
| E05 Đơn hàng, phân bổ, xuất, POD | 15 | 66 | 184 | Lớn thứ hai, sau E09. Có thêm #108 (upload ảnh, chữ ký POD) và #112 (API chi tiết đơn) |
| E06 Nhiệt độ & deviation | 6 | 23 | 92 | |
| E07 Truy xuất | 2 | 4 | 12 | |
| E08 Tổng quan & audit | 3 | 6 | 18 | Có 2 issue 🚚 (ô số route vi phạm 拘束時間) |
| E09 Điều xe & giới hạn giờ làm tài xế 2024 | 29 | 107 | 451 | 28 issue 🚚 và issue làm rõ #113. 358 giờ gốc + 93 giờ dự phòng. Riêng engine (S9.3) 161 giờ |
| E10 Kiểm thử hệ thống | 2 | 10 | 32 | |
| **Tổng** | **95** | **357** | **1193** | 1094 giờ gốc + 99 giờ dự phòng cho 32 issue 🚚 |

Phần ràng buộc 2024 gồm 32 issue, 111 SWP và 474 giờ kế hoạch, tức 40% tổng giờ.

## 4. So sánh với LAB-1

LAB-1 ước lượng theo feature, đơn vị MD (1 MD = 8 giờ). Bảng dưới chỉ so phần làm code (BE + FE). Không tính thiết kế, kiểm thử và việc tài liệu, ở cả hai bên.

| Phần | LAB-1 | LAB-5 | Chênh | Vì sao |
|---|---|---|---|---|
| Engine 拘束時間 và gợi ý điểm nghỉ (FT-SCH-03, FT-SCH-04, phần BE) | 29 MD | S9.3: 16 MD gốc, 20 MD kế hoạch | Ít hơn 9–13 MD | LAB-1 tính "10 giới hạn × 1,5 MD" vì chưa có thiết kế. LAB-4 đã chốt 11 quy tắc, bảng 13 tham số và ví dụ số, nên LAB-5 chia và ước lượng được từng quy tắc |
| Nhóm điều xe (FT-SCH-01…08) | 88 MD | E09, không tính test và việc BrSE: 39 MD gốc, 50 MD kế hoạch | Ít hơn 38–49 MD | LAB-4 chỉ thiết kế 1 màn điều xe (YK_DISPATCH_BOARD). Các màn điều xe khác của LAB-1 và khung giờ nhận hàng chưa có thiết kế chi tiết. LAB-1 tính FE theo từng màn |
| Toàn bộ phần làm code | 846 MD (98 feature, 95 màn) | 120 MD gốc, 131 MD kế hoạch (15 màn) | Không so trực tiếp | 15 màn của LAB-4 gộp chức năng của 41 màn LAB-1. LAB-1 còn gồm tích hợp ERP, mail, lưu trữ, OIDC production và chuyển dữ liệu |
| Giờ dự phòng cho ràng buộc 2024 | Không tách riêng | +25% cho 32 issue (99 giờ) | +99 giờ | LAB-5 tách các issue 拘束時間 ra riêng và cộng giờ dự phòng, vì OPS-LAW-01 chưa có kết quả |
