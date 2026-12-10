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
| **Đinh Hồng Hải (`Hai`)** | **Script Lead:** giữ `ket-qua/checks.py`, hoàn thiện bộ **9 luật** (`3` luật starter + `6` luật mới: `R_DAY_STRICT`, `R_NON_GROUND_PTS`, `R_DUP_IOU`, `R_CLASS_SIZE_CONFLICT`, `R_YAW_PCA`, `R_HEADROOM`), chạy đánh giá trên `r1_L1_T.csv`, kiểm chứng `bev_viz.py` (`21` ảnh) và viết `script_report.md` (**Đã xong bản đầu trên `L1`, sẵn sàng chạy lại `script_eval.py` khi đủ `L2/L3`**) | `checks.py`, `script_report.md`, `r1_L1_K1.csv`, `audit_log_r1.csv` (`L1 K1`) |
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

*(Cập nhật tiến độ: đã có số liệu `L1` sau `K1` từ [`audit_report_r1.json`](audit_report_r1.json); cột `L1 K2` cùng `L2`, `L3` sẽ cập nhật cộng dồn khi `Linh` và `Dang` đẩy các lượt kiểm còn lại.)*

| Tác giả (`T`) | Phần việc | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | `E9` | `E10` | Tổng lỗi (trạng thái) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Dang` | `L1` | `0` | `9` | `12` | `4` | `0` | `0` | `0` | `10` | `0` | `0` | **`35`** *(sau `K1 = Hai` trên `79` hộp `≤ 50 m`; chờ `K2 = Linh`)* |
| `Hai` | `L2` | _[Chờ `K1=Linh`]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Đã xong `r1_L2_T.csv`, chờ `K1=Linh` & `K2=Dang`]_ |
| `Linh` | `L3` | _[Chờ `T=Linh`]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Chờ `r1_L3_T`, `K1=Dang`, `K2=Hai`]_ |

### 3.2 Bảng 2 · Lỗi bị bỏ lọt & Lỗi gây thêm × Người kiểm (`K1`)

*(Lưu ý: `audit_report.py` chỉ tự đếm `luot == 3` với `nguon_loi in {T, PL}` là "bỏ lọt"; cột **Gây thêm (`nguon_loi == K1`)** được Audit Lead lọc bổ sung trực tiếp từ `audit_log_r1.csv` để không bỏ sót lỗi kiểm quá tay.)*

| Người kiểm (`K1`) | Phần đã kiểm | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng bỏ lọt (`K1` bỏ, `K2` bắt) | Gây thêm (`nguon_loi=K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `Hai` | `L1` | _[Chờ `K2=Linh`]_ | _[Chờ `K2` — lưu ý `s03f08 #6502` phát hiện qua `bev_viz.py`]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Chờ `K2=Linh`]_ | _[Chờ `K2=Linh`]_ |
| `Linh` | `L2` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Chờ `K1=Linh` & `K2=Dang`]_ | _[TBD]_ |
| `Dang` | `L3` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Chờ `K1=Dang` & `K2=Hai`]_ | _[TBD]_ |

### 3.3 Bảng 3 · Đánh giá Script `checks.py` (đã đo trên `r1_L1_T.csv` vs `audit_log_r1.csv`; xem chi tiết tại [`script_report.md`](script_report.md))

*(Số đo hiện tại trên `79` cuboid `≤ 50 m` và `35` lỗi `luot=2` của `L1`, `audit_ngoai_mau = 0`. Sẽ chạy lại `script_eval.py` cho đủ 6 snapshot khi có `L2 K1` và `L3 T/K1`.)*

| Luật / Mã lỗi | Số cờ (`co`) | Số khớp audit (`khop`) | Audit so được (`audit`) | Recall (`khop/audit`) | Precision tối thiểu (`khop/co`) | Giải thích (`null` hoặc cờ `khop_audit=0` mở bằng `bev_viz.py`) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `R_DAY` (`E2`, starter) | `4` | `0` | `9` | `0,0%` (`0/9`) | `0,0%` (`0/4`) | `4/4` cờ giả (`#6466, #6487, #6505, #6538`) do `percentile(z,5)` nhạy nhiễu/bụi cây |
| `R_SIZE` (`E3`, starter) | `0` | `0` | `12` | `0,0%` (`0/12`) | `null` (`0/0`) | Ngưỡng ±15% trên khoảng min–max rộng không bắt được lỗi `E3` trong `r1_L1_T` |
| `R_PTS` (`E6`, starter) | `0` | `0` | `0` | `null` (`0/0`) | `null` (`0/0`) | Không có hộp `< 5` điểm trong `r1_L1_T` |
| **`R_DAY_STRICT`** (`E2`, mới) | **`9`** | **`8`** | `9` | **`88,9%`** (`8/9`) | **`88,9%`** (`8/9`) | Triệt `4/4` cờ giả của `R_DAY`; cờ thứ 9 (`s03f08 #6502`) mở bằng `bev_viz.py` xác nhận đáy lơ lửng `+0,165 m` là lỗi `E2` thật `K1` bỏ sót |
| **`R_NON_GROUND_PTS`** (`E6`, mới) | `0` | `0` | `0` | `null` (`0/0`) | `null` (`0/0`) | `0` hộp ma trong `r1_L1_T`; đã kiểm chứng trên `r0_L2` (`2` cờ), `r1_L2_T` (`1` cờ `#3311`) & ca tự tạo `S1_ghost` |
| **`R_DUP_IOU`** (`E6`, mới) | `0` | `0` | `0` | `null` (`0/0`) | `null` (`0/0`) | `0` hộp trùng trong `r1_L1_T`; đã kiểm chứng trên cặp tự tạo `S2_dupA/S3_dupB` (`BEV-IoU = 0,68`) |
| **`R_CLASS_SIZE_CONFLICT`** (`E4`, mới) | **`4`** | **`2`** | `4` | **`50,0%`** (`2/4`) | **`50,0%`** (`2/4`) | Bắt đúng `#6500` (`Truck→Car`) và `#6506` (`Car→Truck`); `2` cờ còn lại (`#6534, #6535`) là `Car` sai kích thước `E3` thật (`h=2,20 m`) |
| **`R_YAW_PCA`** (`E1`, mới) | `0` | `0` | `0` | `null` (`0/0`) | `null` (`0/0`) | `0` lỗi `E1` trong `r1_L1_T`, `0` cờ giả; đã kiểm chứng trên ca tự tạo `S4_yaw45` (`45°`) và `r0_L1`/`r0_L2` |
| **`R_HEADROOM`** (`E3`, mới) | **`6`** | **`4`** | `12` | **`33,3%`** (`4/12`) | **`66,7%`** (`4/6`) | Bắt `4` hộp thừa chiều cao (`#6464, #6479, #6481, #6534`); `2` cờ giả (`#6504, #6524`) do LiDAR thưa ở xa `33,9–47,9 m` |
| **Toàn bộ `checks.py` (9 luật)** | **`23`** | **`14`** | **`35`** | **`40,0%`** (`14/35`) | **`60,9%`** (`14/23`) | **`56,0%` (`14/25`)** trên nhóm lỗi hình học/lớp `E2+E3+E4` (loại `10` ca `E8` camera); riêng `6` luật mới đạt **`73,7%` (`14/19`)** precision tối thiểu |

### 3.4 Bảng 4 · Chốt Điểm yếu, Hành động & Mục tiêu trước Vòng 3 (theo `RUBRIC.md`)

| Thành viên | Điểm yếu chính Vòng 2 (có số liệu trên 10 hộp / % lỗi) | Hành động đo được ở Vòng 3 | Chỉ số Vòng 2 | Mục tiêu Vòng 3 |
| --- | --- | --- | ---: | ---: |
| `Dang` (`2A202603046`) | _[Điền từ Bảng 1–2 sau Vòng 2]_ | _[Hành động thao tác cụ thể trước khi lưu/bàn giao]_ | _[TBD]_ | _[Giảm ≥ 50%]_ |
| `Hai` (`2A202603096`) | _[Điền từ Bảng 1–2 sau Vòng 2]_ | _[Hành động thao tác cụ thể trước khi lưu/bàn giao]_ | _[TBD]_ | _[Giảm ≥ 50%]_ |
| `Linh` (`2A202603093`) | _[Điền từ Bảng 1–2 sau Vòng 2]_ | _[Hành động thao tác cụ thể trước khi lưu/bàn giao]_ | _[TBD]_ | _[Giảm ≥ 50%]_ |

---

## 4. Đề xuất đổi quy tắc (`cr_form.csv`) chuẩn bị sẵn chờ Coach duyệt

Nhóm đã điền sẵn 4 đề xuất `ĐX-01..ĐX-04` trong [cr_form.csv](cr_form.csv) ở trạng thái `cho_duyet` (xử lý các bất hợp lý từ hướng dẫn BTC: người dắt xe đạp, ranh giới `Car/Truck/Bus`, đồng bộ `E1 ≤ 15°` / `E2 ≤ 0,15 m`, và `rule_non_ground_pts` / `0` điểm LiDAR ở `> 35 m`). **Chỉ những đề xuất có trạng thái `da_duyet` từ Coach mới được đưa vào `guideline_v1.md` cho Vòng 3** (theo `RULES.md`).
