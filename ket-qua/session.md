# Hồ sơ phiên làm việc · Day 24 (`session.md`)

- **Mã nhóm:** `03096-vtv24h` (Lớp `K5-L23`)
- **Số thành viên (`N`):** `3` (tổng `6 × 3 = 18` frame, chia `3` phần việc `L1–L3`, mỗi phần `6` frame)
- **Nguồn dữ liệu:** `Data-VF/` (5 sequences `sequence_01`..`sequence_05`, mỗi sequence 60 frame LiDAR `.bin` + 7 camera `cam01, cam03, cam05–cam09`, tổng `300` frame hợp lệ)
- **Phương pháp lấy mẫu ngẫu nhiên:** `random.Random(202624).sample(all_300_frames, 18)`
- **SEED:** `202624`
- **Tệp danh sách frame (local, không commit):** `local/frames.txt`
- **SHA256 danh sách frame (từ `scripts/session.py`):** `b4aef23bdddd576614edc2a9cb2cadf9913a4d02f0dc4629fa1e0f5a83ed5c43`
- **Tỷ lệ phân bố trên 5 sequence:** `s01: 6 frame`, `s02: 4 frame`, `s03: 3 frame`, `s04: 2 frame`, `s05: 3 frame`

## 1. Thành viên và vai phụ trách

| STT | Bí danh | Họ và tên | Mã học viên | Phần việc T | Vai phụ trách cố định |
| --- | --- | --- | --- | --- | --- |
| 1 | `Dang` | Vũ Văn Đằng | `2A202603046` | `L1` | **Guideline Owner & Điều phối** (`guideline_v0.md`, `guideline_v1.md`, `cr_form.csv`, lịch & tên file) |
| 2 | `Hai` | Đinh Hồng Hải | `2A202603096` | `L2` | **Script Lead & Cổng QC** (`checks.py`, `script_eval.py`, `bev_viz.py`, `script_report.md`) |
| 3 | `Linh` | Bùi Thảo Linh | `2A202603093` | `L3` | **Audit Lead & QA Lead QC5** (`audit_log_*.csv`, `audit_report.py`, `member_report_v0/v1.md`, `qc5*.csv`, `decision.md`) |

## 2. Bảng phân công 18 frame theo phần việc & lịch 3 vòng review

| Phần việc | Danh sách 6 frame (`sSSfII`) | Tác giả (`T`) | Vòng 1 · Tự review (`Self`) | Vòng 2 · Kiểm chéo 1 (`schedule.csv`) | Vòng 3 · Kiểm chéo 2 có cổng QC (`schedule_r2.csv`) |
| --- | --- | --- | --- | --- | --- |
| `L1` | `s04f50 s04f20 s03f24 s01f22 s01f06 s02f25` | `Dang` | `Dang` tự review `L1` | `K1 = Hai`, `K2 = Linh` | `K1 = Linh`, `K2 = Hai` |
| `L2` | `s03f09 s05f49 s03f47 s02f27 s02f40 s05f02` | `Hai` | `Hai` tự review `L2` | `K1 = Linh`, `K2 = Dang` | `K1 = Dang`, `K2 = Linh` |
| `L3` | `s05f14 s01f43 s01f57 s02f11 s01f45 s01f27` | `Linh` | `Linh` tự review `L3` | `K1 = Dang`, `K2 = Hai` | `K1 = Hai`, `K2 = Dang` |

## 3. Ánh xạ tệp snapshot & nhật ký qua 3 vòng review

| Vòng | Tên vòng | Đầu vào | Thao tác bắt buộc & kiểm tra | Snapshot đầu ra | Nhật ký & Báo cáo |
| --- | --- | --- | --- | --- | --- |
| **Vòng 1** | **Tự review chính mình (Self-Review)** | Pre-label PointPillars `r0_L<n>.csv` | Tác giả sửa `r0` theo `guideline_v0.md`, sau đó **tự review lại 100% 6 frame** bằng 4 view LiDAR + 7 camera + `checks_starter.py`, sửa hết lỗi cơ bản trước khi bàn giao | `r1_L1_T.csv`, `r1_L2_T.csv`, `r1_L3_T.csv` | `audit_log_self.csv` + `report_vong_1_self_review.md` |
| **Vòng 2** | **Kiểm chéo 1 (`K1 → K2`) & Sprint Script** | `r1_L<n>_T.csv` + `schedule.csv` | `K1` kiểm `T` (`luot=2`); `K2` kiểm `T` và `K1` (`luot=3`, bắt cả `nguon_loi=K1`). Tiếp theo: viết `checks.py` (≥ 6 luật), chạy `script_eval.py`, `audit_report.py`, lập `member_report_v0.md` & `cr_form.csv` → `guideline_v1.md` | `r1_L<n>_K1.csv`, `r1_L<n>_K2.csv` | `audit_log_r1.csv` + `report_vong_2_cross_review.md` |
| **Vòng 3** | **Kiểm chéo 2 có cổng QC (`K1↔K2`) & QC5** | `r1_L<n>_K2.csv` + `schedule_r2.csv` + `guideline_v1.md` | Đổi chỗ `K1 ↔ K2`, giữ nguyên `T` và frame. Chạy `checks.py` làm cổng QC trước mỗi lượt chuyền `T → K1 → K2`. Rút mẫu `≥ 60 cuboid` + quét frame E5, ký QC5 và chốt bộ v1 cho T8/T9 | `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv` | `audit_log_r2.csv` + `report_vong_3_qc_final.md` + `qc5.csv` / `qc5-frames.csv` / `decision.md` |

## 4. Lệnh tạo lịch đã chạy

```sh
python scripts/session.py local/frames.txt Dang Hai Linh --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt Dang Hai Linh --round 2 --out ket-qua/schedule_r2.csv
```
