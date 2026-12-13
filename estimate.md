# Ước lượng — SWP và giờ

Báo cáo HTML của skill chấm SWP: [`swp-report/report.html`](swp-report/report.html) (mở file trong trình duyệt, không cần mạng).
Số liệu trong file này lấy từ báo cáo đó và từ `backlog/backlog.csv`.

Cách chấm: mỗi issue nhận 2 trục **Scope** {1, 2, 3, 5, 8, 13} và **Complexity** {0, 1, 2, 3, 5, 8}.
SWP tra bảng ma trận `SWP = Scope × hệ số Complexity` (×1, ×1.25, ×1.5, ×2, ×3, ×5), làm tròn.
Epic và story không chấm trực tiếp. SWP của chúng là tổng SWP các issue con.

## 1. Issue mẫu

Năm issue đầu là 5 issue đại diện do skill tự chọn (nhỏ nhất, trung vị, lớn nhất, ngoại lệ, độ tin cậy thấp nhất). Người duyệt chấm từng issue qua 2 vòng: chọn mức khó, rồi chọn điểm.
Hai dòng cuối là issue người duyệt thấy chấm lệch khi đối chiếu với giờ.

| Issue | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|
| #32 T-017 Menu lọc theo quyền | S1 × C1 → 1 | 1 SWP (rất dễ) | Sửa một component `Shell.tsx`, lấy quyền có sẵn từ phiên |
| #21 T-003 Format lỗi `errors[]` mã M_xxx | S3 × C1 → 4 | 4 SWP (dễ) | Một helper chung, sau đó sửa khoảng 25 route theo cùng một mẫu. Rộng nhưng lặp lại |
| #54 T-051 Migration order_lines | S5 × C3 → 10 | 10 SWP (vừa) | Ba bước mở rộng → bù dữ liệu → thu hẹp, phải giữ nguyên đơn cũ một SKU. Issue lớn nhất backlog |
| #78 T-101 Migration 9 bảng điều xe | S5 × C2 → 8 | 8 SWP (vừa) | Chín bảng mới kèm RLS và trigger append-only, nhưng không chuyển dữ liệu cũ |
| #104 T-131 [BrSE] OPS-LAW-01 | S2 × C1 → 3 | 3 SWP (dễ) | Việc tài liệu và câu hỏi cho khách. Thời gian chờ khách trả lời không tính vào điểm |
| #85 T-112 Quy tắc duty_day | S1 × C2 → 2 | Giữ 2 SWP, giờ ước lượng 20 (25 giờ kế hoạch) | Skill coi là một quy tắc nhỏ. Thực tế phải xét 2 cửa sổ 24 giờ, ca qua đêm và khoảng cảnh báo. Không có issue đại diện cùng nhóm nên không hiệu chỉnh được; bù bằng giờ |
| #87 T-114 Quy tắc continuous_drive | S1 × C2 → 2 | Giữ 2 SWP, giờ ước lượng 18 (23 giờ kế hoạch) | Cùng lý do với #85: cộng dồn lái và nghỉ, nghỉ tối thiểu mỗi lần, ca biên đúng mốc 4 giờ |

Kết quả hiệu chỉnh: người duyệt giữ nguyên cả 5 issue đại diện. Không có issue nào bị đổi điểm theo nhóm.
Tổng: **90 issue, 339 SWP**. Phân bố: 1 SWP ×6, 2 ×4, 3 ×34, 4 ×20, 5 ×19, 6 ×5, 8 ×1, 10 ×1.

## 2. Cách ra giờ

1. **Giờ gốc ước lượng trực tiếp từ thiết kế chi tiết LAB-4.** Mỗi issue được đọc lại spec nguồn (cột `source` trong CSV), đếm việc cụ thể: số bảng, số API, số quy tắc, số ca test. Một issue không quá 20 giờ.
2. **Đối chiếu với SWP.** Tỷ lệ chung là 1046 giờ / 339 SWP ≈ 3,1 giờ/SWP (trung vị 3,0). Issue nào có giờ lệch quá 2 lần hoặc dưới một nửa so với `SWP × 3` thì xem lại từng cái:
   - Hạ giờ khi SWP hợp lý hơn: T-082 từ 8 xuống 4 giờ.
   - Tăng giờ khi spec có nhiều việc hơn mô tả: T-051 từ 12 lên 16 giờ.
   - Giữ giờ, ghi lý do khi SWP chấm thấp: nhóm quy tắc engine T-112, T-113, T-114 (xem mục 1).
3. **Cộng 25% cho task ràng buộc giờ làm tài xế 2024** (nhãn `constraint:2024-driver-hours`, 32 issue). Lý do: cách hiểu quy tắc còn chờ khách đối chiếu (OPS-LAW-01) và ca biên nhiều. Giờ kế hoạch = làm tròn lên (giờ gốc × 1,25).
4. **Giờ trên Project** (field `Giờ ước lượng`) là giờ kế hoạch. Epic và story mang tổng giờ của issue con.
5. **Năng lực mỗi sprint**: 2 tuần, 10 ngày, 6 giờ làm việc thực/ngày, tính 90% → 54 giờ/người (BrSE 16 giờ vì chỉ dành một phần cho dự án này).

## 3. Tổng theo epic

| Epic | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---:|---:|---:|---|
| E00 Nền tảng & chuyển đổi từ LAB-2 | 7 | 30 | 64 | Migration, role DB, format lỗi, audit |
| E01 Phân quyền & đăng nhập | 8 | 30 | 67 | 8 vai trò, quyền phê duyệt |
| E02 Master & phiên bản chính sách | 9 | 28 | 101 | Gồm 2 issue 🚚 (tab quy tắc tài xế, seed fixture): 97 giờ gốc + 4 |
| E03 Nhập hàng | 5 | 18 | 72 | |
| E04 Tồn kho & lot | 6 | 22 | 66 | |
| E05 Đơn hàng, phân bổ, xuất, POD | 14 | 63 | 176 | Lớn thứ hai. Có thêm #108 upload ảnh, chữ ký POD |
| E06 Nhiệt độ & deviation | 6 | 23 | 92 | |
| E07 Truy xuất | 2 | 4 | 12 | |
| E08 Tổng quan & audit | 3 | 6 | 18 | 2 issue 🚚 (ô số route vi phạm 拘束時間) |
| E09 Điều xe & giới hạn giờ làm tài xế 2024 | 28 | 105 | 445 | Toàn bộ 🚚. 352 giờ gốc + 93 giờ buffer. Riêng engine (S9.3) 161 giờ |
| E10 Kiểm thử hệ thống | 2 | 10 | 32 | |
| **Tổng** | **90** | **339** | **1145** | 1046 giờ gốc + 99 giờ buffer cho 32 issue 🚚 |

Phần ràng buộc 2024 (32 issue) chiếm 111 SWP và 474 giờ kế hoạch, tức 41% tổng giờ.

## 4. So sánh với LAB-1

LAB-1 ước lượng theo feature, đơn vị MD (1 MD = 8 giờ). Bảng dưới chỉ so phần dev (BE + FE), không tính BD, DD, IT, ST.

| Phần | LAB-1 | LAB-5 | Chênh | Vì sao |
|---|---|---|---|---|
| Engine 拘束時間 + gợi ý điểm nghỉ (FT-SCH-03, FT-SCH-04, phần BE) | 29 MD | S9.3: 16 MD gốc, 20 MD kế hoạch | −9 đến −13 MD | LAB-1 tính 10 giới hạn × 1,5 MD vì chưa có thiết kế. LAB-4 đã chốt 11 quy tắc, bảng 13 tham số và ví dụ số, nên LAB-5 chia được theo từng quy tắc |
| Nhóm điều xe (FT-SCH-01…08) | 88 MD | E09 trừ test và BrSE: 39 MD gốc, 50 MD kế hoạch | −38 đến −49 MD | LAB-4 chỉ thiết kế 1 màn điều xe (YK_DISPATCH_BOARD). Các màn điều xe khác của LAB-1 và khung giờ giao của khách để sang đợt sau. LAB-1 tính FE theo từng màn |
| Toàn bộ dev | 846 MD (98 feature, 95 màn) | 131 MD gốc, 143 MD kế hoạch (15 màn) | Không so trực tiếp | LAB-5 chỉ phủ 15 màn của LAB-4, tương ứng 41/95 màn LAB-1. LAB-1 còn gồm tích hợp ERP, mail, lưu trữ, OIDC production, di chuyển dữ liệu |
| Buffer cho ràng buộc 2024 | Không tách riêng | +25% cho 32 issue (99 giờ) | +99 giờ | LAB-5 tách task 拘束時間 ra riêng và cộng buffer vì OPS-LAW-01 chưa có kết quả |
