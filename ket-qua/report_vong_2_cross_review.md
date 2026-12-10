# Report Vòng 2 · Kiểm Chéo `K1 → K2`, Sprint Script & Đề xuất Đổi Quy Tắc

- **Nhóm:** `03096-vtv24h` (`K5-L23`) · **Lịch áp dụng:** [schedule.csv](schedule.csv) (`--round 1` trong `scripts/session.py`)
- **Đầu vào:** Ba bản `r1_L1_T.csv`, `r1_L2_T.csv`, `r1_L3_T.csv` đã qua Vòng 1 Self-Review và [guideline_v0.md](guideline_v0.md).
- **Đầu ra:** `audit_log_r1.csv`, các snapshot `r1_L<n>_K1.csv` & `r1_L<n>_K2.csv`, bộ luật `ket-qua/checks.py` (≥ 6 luật) + `script_report.md`, báo cáo điểm yếu `member_report_v0.md`, và `cr_form.csv` → `guideline_v1.md`.

---

## 1. Phân công Kiểm chéo & Nhiệm vụ Kỹ thuật Vòng 2

### 1.1 Ma trận kiểm chéo (`schedule.csv`)

| Phần việc | Tác giả (`T`) | Lượt 2 · Người kiểm 1 (`K1`) | Lượt 3 · Người kiểm 2 (`K2`) | Phạm vi kiểm của `K1` & `K2` |
| --- | --- | --- | --- | --- |
| `L1` | `Dang` | `Hai` (`2A202603096`) | `Linh` (`2A202603093`) | `K1` kiểm `r1_L1_T` (`luot=2`), xuất `r1_L1_K1`; `K2` kiểm `r1_L1_K1` (`luot=3`), bắt cả `nguon_loi=K1`, xuất `r1_L1_K2` |
| `L2` | `Hai` | `Linh` (`2A202603093`) | `Dang` (`2A202603046`) | `K1` kiểm `r1_L2_T` (`luot=2`), xuất `r1_L2_K1`; `K2` kiểm `r1_L2_K1` (`luot=3`), bắt cả `nguon_loi=K1`, xuất `r1_L2_K2` |
| `L3` | `Linh` | `Dang` (`2A202603046`) | `Hai` (`2A202603096`) | `K1` kiểm `r1_L3_T` (`luot=2`), xuất `r1_L3_K1`; `K2` kiểm `r1_L3_K1` (`luot=3`), bắt cả `nguon_loi=K1`, xuất `r1_L3_K2` |

> **Lưu ý từ quy định lab (`RULES.md`):** `K1` và `K2` kiểm trực tiếp trên máy của `T` (không chuyển task CVAT sang máy khác), xuất snapshot ngay sau khi lưu, không dùng tên xếp hạng cá nhân.

### 1.2 Phân công Sprint Script (`checks.py`), Audit & Change Request

| Thành viên | Phụ trách trong giai đoạn tổng hợp Vòng 2 | Sản phẩm cụ thể |
| --- | --- | --- |
| **Đinh Hồng Hải (`Hai`)** | **Script Lead:** giữ `ket-qua/checks.py`, viết luật **`rule_non_ground_pts`** (sửa lỗ hổng `rule_pts` đếm cả điểm đất) + **`rule_dup_iou`** (bắt 2 hộp chồng lấn `BEV-IoU > 0,30` cho `E6`), chạy `script_eval.py` & `bev_viz.py` | `checks.py`, `flags_eval_r1.csv`, `script_eval_r1.json`, `script_report.md` |
| **Vũ Văn Đằng (`Dang`)** | **Guideline Owner + Luật hình học:** viết luật **`rule_class_size_conflict`** (tách vùng chồng lấn `Car/Truck/Bus` cho `E3/E4`), tổng hợp bằng chứng lập `cr_form.csv` (`ĐX-01..ĐX-04`) gửi Coach duyệt và cập nhật `guideline_v1.md` | `checks.py` (1 luật mới), `cr_form.csv`, `guideline_v1.md` |
| **Bùi Thảo Linh (`Linh`)** | **Audit Lead + Luật biên/hướng:** viết luật **`rule_boundary_50m`** (cảnh báo hộp vùng `[49,5; 50,0] m`) hoặc **`rule_yaw_pca`** (kiểm trục chính cụm điểm để gợi ý kiểm `E1`), gom `audit_log_r1.csv`, chạy `audit_report.py` và bổ sung cột `Gây thêm (K1)` | `checks.py` (1 luật mới), `audit_log_r1.csv`, `audit_report_r1.json`, `member_report_v0.md` |

---

## 2. Lệnh chạy chuẩn hóa Vòng 2

```sh
python -m labkit --checkpoint round-1
python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf Data-VF --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L1_T.csv --data-vf Data-VF --checks ket-qua/checks.py --out ket-qua/bev/r1_L1_T
```

---

## 3. Khung Báo cáo Số liệu Vòng 2 (Cập nhật sau khi gom `audit_log_r1.csv`)

### 3.1 Bảng 1 · Mã lỗi × Tác giả (`audit_report.py` → `loi_tac_gia` + `nguon_loi = PL`)

| Tác giả (`T`) | Phần việc | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | `E9` | `E10` | Tổng lỗi sau K2 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Dang` | `L1` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `Hai` | `L2` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `Linh` | `L3` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |

### 3.2 Bảng 2 · Lỗi bị bỏ lọt & Lỗi gây thêm × Người kiểm (`K1`)

*(Lưu ý: `audit_report.py` chỉ tự đếm `luot == 3` với `nguon_loi in {T, PL}` là "bỏ lọt"; cột **Gây thêm (`nguon_loi == K1`)** được Audit Lead lọc bổ sung trực tiếp từ `audit_log_r1.csv` để không bỏ sót lỗi kiểm quá tay.)*

| Người kiểm (`K1`) | Phần đã kiểm | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng bỏ lọt (`K1` bỏ, `K2` bắt) | Gây thêm (`nguon_loi=K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Hai` | `L1` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `Linh` | `L2` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `Dang` | `L3` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |

### 3.3 Bảng 3 · Đánh giá Script `checks.py` (`script_eval_r1.json`)

| Luật / Mã lỗi | Số cờ (`co`) | Số khớp audit (`khop`) | Audit so được (`audit`) | Recall (`khop/audit`) | Precision tối thiểu (`khop/co`) | Giải thích (`null` hoặc cờ `khop_audit=0` mở bằng `bev_viz.py`) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `R_DAY` (`E2`) | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `R_SIZE` (`E3`) | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `R_PTS` (`E6`) | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `R_NON_GROUND_PTS` (`E6`) | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `R_DUP_IOU` (`E6`) | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `R_CLASS_SIZE_CONFLICT` (`E4`) | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| **Toàn bộ `checks.py`** | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Ghi rõ tử số / mẫu số]_ |

### 3.4 Bảng 4 · Chốt Điểm yếu, Hành động & Mục tiêu trước Vòng 3 (theo `RUBRIC.md`)

| Thành viên | Điểm yếu chính Vòng 2 (có số liệu trên 10 hộp / % lỗi) | Hành động đo được ở Vòng 3 | Chỉ số Vòng 2 | Mục tiêu Vòng 3 |
| --- | --- | --- | ---: | ---: |
| `Dang` (`2A202603046`) | _[Điền từ Bảng 1–2 sau Vòng 2]_ | _[Hành động thao tác cụ thể trước khi lưu/bàn giao]_ | _[TBD]_ | _[Giảm ≥ 50%]_ |
| `Hai` (`2A202603096`) | _[Điền từ Bảng 1–2 sau Vòng 2]_ | _[Hành động thao tác cụ thể trước khi lưu/bàn giao]_ | _[TBD]_ | _[Giảm ≥ 50%]_ |
| `Linh` (`2A202603093`) | _[Điền từ Bảng 1–2 sau Vòng 2]_ | _[Hành động thao tác cụ thể trước khi lưu/bàn giao]_ | _[TBD]_ | _[Giảm ≥ 50%]_ |

---

## 4. Đề xuất đổi quy tắc (`cr_form.csv`) chuẩn bị sẵn chờ Coach duyệt

Nhóm đã điền sẵn 4 đề xuất `ĐX-01..ĐX-04` trong [cr_form.csv](cr_form.csv) ở trạng thái `cho_duyet` (xử lý các bất hợp lý từ hướng dẫn BTC: người dắt xe đạp, ranh giới `Car/Truck/Bus`, đồng bộ `E1 ≤ 15°` / `E2 ≤ 0,15 m`, và `rule_non_ground_pts` / `0` điểm LiDAR ở `> 35 m`). **Chỉ những đề xuất có trạng thái `da_duyet` từ Coach mới được đưa vào `guideline_v1.md` cho Vòng 3** (theo `RULES.md`).
