# Hồ sơ phiên làm việc · Day 24 (`session.md`)

- **Mã nhóm:** `03096-vtv24h` (Lớp `K5-L23`)
- **Số thành viên (`N`):** `3` (tổng `6 × 3 = 18` frame, chia `3` phần việc `L1–L3`, mỗi phần `6` frame)
- **Nguồn dữ liệu:** `Data-VF/` (5 sequences `sequence_01`..`sequence_05`, mỗi sequence 60 frame LiDAR `.bin` + 7 camera `cam01, cam03, cam05–cam09`, tổng `300` frame hợp lệ)
- **Phương pháp chọn 18 frame & nhãn nền `r0`:** Kế thừa **15 frame đã gán nhãn ở Day 14** (`D14-2A202603046-A`: 3 frame; `D14-2A202603046-B`: 12 frame) + **3 frame bổ sung từ Day 13** (`D13-2A202603046`: `s05f19`, `s05f43`, `s03f16`) để rà soát theo chuẩn chặt hơn của Day 24 (`guideline_v0.md`)
- **Tệp danh sách frame (local, không commit):** `local/frames.txt`
- **SHA256 danh sách frame (từ `scripts/session.py`):** `9be02ac13ac85ea0546717214eef43633bb6af1a3f619443b1a707e4cd61e6ec`
- **Tỷ lệ phân bố trên 5 sequence:** `s01: 4 frame`, `s02: 3 frame`, `s03: 4 frame`, `s04: 4 frame`, `s05: 3 frame`

## 1. Thành viên và vai phụ trách

| STT | Bí danh | Họ và tên | Mã học viên | Phần việc T | Vai phụ trách cố định |
| --- | --- | --- | --- | --- | --- |
| 1 | `Dang` | Vũ Văn Đằng | `2A202603046` | `L1` | **Guideline Owner & Điều phối** (`guideline_v0.md`, `guideline_v1.md`, `cr_form.csv`, lịch & tên file) |
| 2 | `Hai` | Đinh Hồng Hải | `2A202603096` | `L2` | **Script Lead & Cổng QC** (`checks.py`, `script_eval.py`, `bev_viz.py`, `script_report.md`) |
| 3 | `Linh` | Bùi Thảo Linh | `2A202603093` | `L3` | **Audit Lead & QA Lead QC5** (`audit_log_*.csv`, `audit_report.py`, `member_report_v0/v1.md`, `qc5*.csv`, `decision.md`) |

## 2. Bảng phân công 18 frame theo phần việc & lịch 3 vòng review

| Phần việc | Danh sách 6 frame (`sSSfII`) | Tác giả (`T`) | Vòng 1 · Tự review (`Self`) | Vòng 2 · Kiểm chéo 1 (`schedule.csv`) | Vòng 3 · Kiểm chéo 2 có cổng QC (`schedule_r2.csv`) |
| --- | --- | --- | --- | --- | --- |
| `L1` | `s01f02 s02f01 s03f08 s04f41 s05f35 s05f19` | `Dang` | `Dang` tự review `L1` | `K1 = Hai`, `K2 = Linh` | `K1 = Linh`, `K2 = Hai` |
| `L2` | `s01f20 s01f33 s02f28 s03f32 s04f08 s05f43` | `Hai` | `Hai` tự review `L2` | `K1 = Linh`, `K2 = Dang` | `K1 = Dang`, `K2 = Linh` |
| `L3` | `s01f59 s02f55 s03f16 s03f51 s04f28 s04f53` | `Linh` | `Linh` tự review `L3` | `K1 = Dang`, `K2 = Hai` | `K1 = Hai`, `K2 = Dang` |

## 3. Ánh xạ tệp snapshot & nhật ký qua 3 vòng review

| Vòng | Tên vòng | Đầu vào | Thao tác bắt buộc & kiểm tra | Snapshot đầu ra | Nhật ký & Báo cáo |
| --- | --- | --- | --- | --- | --- |
| **Vòng 1** | **Tự review chính mình (Self-Review)** | Nhãn nền Day 13/14 `r0_L<n>.csv` | Tác giả sửa `r0` theo `guideline_v0.md` (rá các ca chưa gán hết ở Day 13/14), sau đó **tự review lại 100% 6 frame** bằng 4 view LiDAR + 7 camera + `checks_starter.py`, sửa hết lỗi cơ bản trước khi bàn giao | `r1_L1_T.csv`, `r1_L2_T.csv`, `r1_L3_T.csv` | `audit_log_self.csv` + `report_vong_1_self_review.md` |
| **Vòng 2** | **Kiểm chéo 1 (`K1 → K2`) & Sprint Script** | `r1_L<n>_T.csv` + `schedule.csv` | `K1` kiểm `T` (`luot=2`); `K2` kiểm `T` và `K1` (`luot=3`, bắt cả `nguon_loi=K1`). Tiếp theo: viết `checks.py` (≥ 6 luật), chạy `script_eval.py`, `audit_report.py`, lập `member_report_v0.md` & `cr_form.csv` → `guideline_v1.md` | `r1_L<n>_K1.csv`, `r1_L<n>_K2.csv` | `audit_log_r1.csv` + `report_vong_2_cross_review.md` |
| **Vòng 3** | **Kiểm chéo 2 có cổng QC (`K1↔K2`) & QC5** | `r1_L<n>_K2.csv` + `schedule_r2.csv` + `guideline_v1.md` | Đổi chỗ `K1 ↔ K2`, giữ nguyên `T` và frame. Chạy `checks.py` làm cổng QC trước mỗi lượt chuyền `T → K1 → K2`. Rút mẫu `≥ 60 cuboid` + quét frame E5, ký QC5 và chốt bộ v1 cho T8/T9 | `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv` | `audit_log_r2.csv` + `report_vong_3_qc_final.md` + `qc5.csv` / `qc5-frames.csv` / `decision.md` |

## 4. Lệnh tạo lịch đã chạy

```sh
python scripts/session.py local/frames.txt Dang Hai Linh --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt Dang Hai Linh --round 2 --out ket-qua/schedule_r2.csv
```
