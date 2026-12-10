# TEAM · Day 24

- Mã nhóm: `03096-vtv24h`
- Lớp: `K5-L23`
- Nguồn chọn 18 frame: `15 frame Day 14 (D14-2A202603046-A/B) + 3 frame Day 13 (D13-2A202603046)` (nhãn nền `r0` kế thừa từ CVAT Day 13/14 để review theo chuẩn Day 24)

Dùng bí danh hoặc mã vai trong CSV/audit log; bảng dưới ánh xạ đầy đủ bí danh ↔ họ tên ↔ mã học viên và vai trò qua **3 vòng review** (Vòng 1 tự review chính mình → Vòng 2 kiểm chéo `schedule.csv` → Vòng 3 kiểm chéo đảo cặp có cổng QC `schedule_r2.csv`).

## Thành viên & Vai trò cố định

| Bí danh (CSV/CLI) | Họ và tên | Mã học viên | Phần việc T (6 frame) | Vai phụ trách cố định |
| --- | --- | --- | --- | --- |
| `Dang` | Vũ Văn Đằng | `2A202603046` | `L1` | **Guideline Owner & Điều phối chuyền tay** (`guideline_v0.md`, `guideline_v1.md`, `cr_form.csv`, canh giờ & tên file) |
| `Hai` | Đinh Hồng Hải | `2A202603096` | `L2` | **Script Lead & Cổng QC** (`checks.py`, `script_eval.py`, `bev_viz.py`, `script_report.md`) |
| `Linh` | Bùi Thảo Linh | `2A202603093` | `L3` | **Audit Lead & QA Lead QC5** (`audit_log_*.csv`, `audit_report.py`, `member_report_v0/v1.md`, `qc5.csv`, `qc5-frames.csv`, `decision.md`) |

## Ma trận chuyền tay qua 3 vòng review

| Phần việc | 6 frame được giao | Vòng 1 · Tự review chính mình (`T → Self`) | Vòng 2 · Kiểm chéo 1 (`schedule.csv`) | Vòng 3 · Kiểm chéo 2 có cổng QC (`schedule_r2.csv`) |
| --- | --- | --- | --- | --- |
| `L1` | `s01f02 s02f01 s03f08 s04f41 s05f35 s05f19` | `Dang` (T) tự kiểm `r0_L1 → r1_L1_T` | `Hai` (K1) → `Linh` (K2) | `Linh` (K1) → `Hai` (K2) |
| `L2` | `s01f20 s01f33 s02f28 s03f32 s04f08 s05f43` | `Hai` (T) tự kiểm `r0_L2 → r1_L2_T` | `Linh` (K1) → `Dang` (K2) | `Dang` (K1) → `Linh` (K2) |
| `L3` | `s01f59 s02f55 s03f16 s03f51 s04f28 s04f53` | `Linh` (T) tự kiểm `r0_L3 → r1_L3_T` | `Dang` (K1) → `Hai` (K2) | `Hai` (K1) → `Dang` (K2) |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | Vũ Văn Đằng (`Dang` · `2A202603046`) |
| Gom audit và snapshot | Bùi Thảo Linh (`Linh` · `2A202603093`) |
| Sprint script | Đinh Hồng Hải (`Hai` · `2A202603096`) |
| Nghiệm thu QC 5 | Bùi Thảo Linh (`Linh` · `2A202603093`) |
| Điều phối lịch & đồng hồ | Vũ Văn Đằng (`Dang` · `2A202603046`) |

## Cam kết cải thiện cá nhân (cập nhật sau Vòng 2 vào báo cáo nhóm)

- `Dang` (`2A202603046`): Hoàn thành Self-Review `L1` (`26 → 4` cờ giả starter), viết `rule_class_size_conflict` + `cr_form.csv` (`ĐX-01..ĐX-04`), hoàn thành kiểm chéo `L3 K1` (`22` lỗi: `5 E2`, `1 E3`, `4 E5`, `12 E8`; hạ `47 → 2 → 3` cờ `R_DAY` giả & `0` cờ 6 luật mới) và `L2 K2` (`6` lỗi `T` sót sau K1: `2 E2`, `1 E3`, `3 E8`; `0` lỗi do K1 gây thêm). Thay đổi định lượng thử ở Vòng 3: chạy cổng QC `checks.py` (0 cờ thật `R_DAY_STRICT`/`R_HEADROOM`/`R_CLASS_SIZE_CONFLICT`) kết hợp rà `cam01/cam09` theo ngưỡng `occluded ≥ 20%` trên 100% hộp để giảm mật độ `E2+E3` trên `L1` từ `3,67` xuống `≤ 1,50` lỗi / 10 hộp.
- `Hai` (`2A202603096`): Hoàn thành Self-Review `L2` (`83` lỗi tự sửa: `4 E1`, `31 E2`, `23 E3`, `2 E4`, `2 E5`, `21 E8`; hạ `32 → 1` cờ starter), kiểm chéo `L1 K1` (`35` lỗi, giảm `23 → 7` cờ `checks.py`, bỏ lọt `13` lỗi / `79` hộp = `1,65` lỗi bỏ lọt / 10 hộp, `0` lỗi gây thêm), viết `checks.py` (`9` luật) + `script_report.md` (`21` ảnh `bev_viz.py` + `7` ca tự tạo). Thay đổi định lượng thử ở Vòng 3: chạy cổng QC `checks.py` trước khi lưu mọi snapshot và rà `cam05/cam09` + gầm `Bus`/`Truck` để giảm mật độ bỏ lọt `K1` từ `1,65` xuống `≤ 0,70` lỗi / 10 hộp.
- `Linh` (`2A202603093`): Hoàn thành Self-Review `L3` (`72` lỗi tự sửa trên `35` hộp + thêm `1 E5` bảo vệ `#6697`, giảm `47 → 2` cờ `checks.py` / `0` cờ 6 luật mới), kiểm chéo `L2 K1` (`10` lỗi, giảm `9 → 4` cờ) và `L1 K2` (`13` lỗi, giảm `7 → 5` cờ). Thay đổi định lượng thử ở Vòng 3: chạy cổng QC `checks.py` (0 cờ 6 luật mới) kết hợp checklist riêng cho bộ 3 lỗi `E2/E3/E8` trên 100% hộp `cam01/07/09`, đặt mục tiêu `≤ 0,80` lỗi / 10 hộp sau `K2` (giảm ≥ 60% lỗi `E2+E3` từ nền tự rà) và `≤ 0,70` lỗi bỏ lọt khi làm `K1 (L1)`.

> **Minh bạch thực hiện cuối giờ (`22:50–23:35 UTC+7`):** Sau khi `Hai` đẩy Vòng 1–2 (`8a48204`), `Linh` đẩy Vòng 1–2 (`aea1de2`) và `Dang` hoàn tất Vòng 2 + Vòng 3 `L1 T` (`00acee4`, `5ee0f5b`), đến sát hạn nộp `23:59` hai thành viên `Hai` & `Linh` chưa kịp cập nhật phần còn lại (`r1_L3_K2`, các lượt Vòng 3 còn lại và `QC 5`). Để kịp hoàn chỉnh hồ sơ nhóm theo đúng dữ liệu `Data-VF` trên CVAT local `#51–#53`, `Dang` (`2A202603046` / Git `dawn2819`) đã thực hiện trực tiếp các lượt còn lại cho đúng vai phụ trách trong lịch, ghi rõ điều này trong `ghi_chu`, `decision.md` và `member_report_v1.md` (Coach có thể đối chiếu đóng góp từng thành viên qua lịch sử Git theo `RUBRIC.md`).
