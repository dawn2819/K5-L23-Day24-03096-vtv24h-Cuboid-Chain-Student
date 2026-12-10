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
| **Vũ Văn Đằng (`Dang`)** | **Guideline Owner + Luật hình học + Kiểm chéo (`L3 K1`, `L2 K2`):** hoàn thành `r1_L1_T.csv`, viết luật **`rule_class_size_conflict`** (tách vùng chồng lấn `Car/Truck/Bus` cho `E3/E4`), tổng hợp `cr_form.csv` (`ĐX-01..ĐX-04`), hoàn thành `r1_L3_K1.csv` (`luot=2`) và `r1_L2_K2.csv` (`luot=3`) + nhật ký vào `audit_log_r1.csv` (**Đã xong toàn bộ đầu việc Vòng 1–2 của `Dang`**) | `r1_L1_T.csv`, `r1_L3_K1.csv`, `r1_L2_K2.csv`, `checks.py` (`rule_class_size_conflict`), `cr_form.csv` |
| **Bùi Thảo Linh (`Linh`)** | **Audit Lead + Kiểm chéo (`L2 K1`, `L1 K2`):** hoàn thành `r1_L3_T.csv`, kiểm chéo `r1_L2_K1.csv` (`luot=2`) & `r1_L1_K2.csv` (`luot=3`), gom `audit_log_r1.csv`, chạy `audit_report.py`, bổ sung cột `Gây thêm (K1)` và lập `member_report_v0.md` (**Đã xong toàn bộ đầu việc Vòng 1–2 của `Linh`**) | `r1_L3_T.csv`, `r1_L2_K1.csv`, `r1_L1_K2.csv`, `audit_log_r1.csv`, `audit_report_r1.json`, `member_report_v0.md` |

---

## 2. Lệnh chạy chuẩn hóa Vòng 2

```sh
python -m labkit --checkpoint round-1
python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf Data-VF --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L1_T.csv --data-vf Data-VF --checks ket-qua/checks.py --out ket-qua/bev/r1_L1_T
```

---

## 3. Khung Báo cáo Số liệu Vòng 2 (Cập nhật từ `audit_log_r1.csv` & `audit_report_r1.json`)

### 3.1 Bảng 1 · Mã lỗi × Tác giả (`audit_report.py` → `loi_tac_gia` + `nguon_loi = PL`)

*(Cập nhật tiến độ: **`L1` đã hoàn thành trọn vẹn `T → K1 (Hai) → K2 (Linh)`**; **`L2` đã hoàn thành trọn vẹn `T → K1 (Linh) → K2 (Dang)`**; **`L3` đã xong `T (Linh) → K1 (Dang)`** — chỉ còn **`L3 K2 = Hai`** để chốt đủ `--checkpoint round-1`. Số liệu dưới đây khớp 100% [`audit_report_r1.json`](audit_report_r1.json).)*

| Tác giả (`T`) | Phần việc | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | `E9` | `E10` | Tổng lỗi (trạng thái) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Dang` | `L1` | `0` | `13` | `16` | `4` | `0` | `0` | `0` | `15` | `0` | `0` | **`48`** *(hoàn tất sau `K1=Hai` [35] + `K2=Linh` [13] trên `79` hộp `≤ 50 m` → **`6,08` lỗi / 10 hộp**)* |
| `Hai` | `L2` | `0` | `3` | `2` | `2` | `0` | `1` | `0` | `8` | `0` | `0` | **`16`** *(hoàn tất sau `K1=Linh` [10] + `K2=Dang` [6] trên `73` hộp `≤ 50 m` ban đầu → **`2,19` lỗi / 10 hộp**)* |
| `Linh` | `L3` | `0` | `5` | `1` | `0` | `4` | `0` | `0` | `12` | `0` | `0` | **`22`** *(sau `K1=Dang` trên `75` hộp `≤ 50 m` ban đầu → `2,93` lỗi / 10 hộp; chờ `K2=Hai` chốt cuối)* |

### 3.2 Bảng 2 · Lỗi bị bỏ lọt & Lỗi gây thêm × Người kiểm (`K1`)

*(Lưu ý: `audit_report.py` tự đếm `luot == 3` với `nguon_loi in {T, PL}` là "bỏ lọt"; cột **Gây thêm (`nguon_loi == K1`)** lọc trực tiếp từ `audit_log_r1.csv`.)*

| Người kiểm (`K1`) | Phần đã kiểm | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng bỏ lọt (`K1` bỏ, `K2` bắt) | Gây thêm (`nguon_loi=K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `Hai` | `L1` | `0` | `4` | `4` | `0` | `0` | `0` | `0` | `5` | **`13`** *(chốt sau `K2=Linh`: `4 E2` gồm `#3410` trùng cờ `R_DAY_STRICT` & 3 ca cận biên `#3391, #3396, #3400`; `4 E3` gồm `#3412` trùng `R_HEADROOM`; `5 E8` bị che trên `cam09`)* | **`0`** *(đối chiếu toàn bộ 25 hộp `Hai` sửa ở `r1_L1_K1`: không phát sinh lỗi mới)* |
| `Linh` | `L2` | `0` | `2` | `1` | `0` | `0` | `0` | `0` | `3` | **`6`** *(chốt sau `K2=Dang`: `2 E2` `#3301, #3309`; `1 E3` `#3301` nóc Bus `+0,27 m`; `3 E8` `#3308, #3314, #3338`; mật độ **`0,83`/10 hộp** trên `72` hộp bàn giao)* | **`0`** *(đối chiếu toàn bộ `7` hộp sửa + `1` hộp xóa ở `r1_L2_K1`: không phát sinh lỗi mới)* |
| `Dang` | `L3` | _[Chờ `K2=Hai`]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Đã xuất `r1_L3_K1.csv` (`81` cuboid, `22` lỗi bắt, `0` cờ 6 luật mới); chờ `K2=Hai`]_ | _[Chờ `K2=Hai`]_ |

### 3.3 Bảng 3 · Đánh giá Script `checks.py` (chạy trên 6 snapshot hiện có trong `ket-qua/snapshots`: `r1_L1_T/K1`, `r1_L2_T/K1`, `r1_L3_T/K1`; xem chi tiết tại [`script_report.md`](script_report.md))

*(Số đo từ `scripts/script_eval.py` với `86` dòng `audit_log_r1.csv`: **`82` lỗi so được** + **`4` lỗi `E5` ngoài mẫu** (`r1_L3_T` chưa có hộp). Lưu ý `r1_L3_K1` chưa có `luot=3` từ `Hai` nên `checks.py` mới chỉ đo trên trạng thái trước `K2` của `L3`; khi `Hai` đẩy `r1_L3_K2.csv` và gộp `luot=3` cho `L3`, chạy lại `script_eval.py` để chốt bản cuối.)*

| Luật / Mã lỗi | Số cờ (`co`) | Số khớp audit (`khop`) | Audit so được (`audit`) | Recall (`khop/audit`) | Precision tối thiểu (`khop/co`) | Giải thích (`null` hoặc cờ `khop_audit=0` mở bằng `bev_viz.py`) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `R_DAY` (`E2`, starter) | `13` | `0` | `21` | `0,0%` (`0/21`) | `0,0%` (`0/13`) | `13/13` cờ giả (`8` ở `L1` + `2` ở `L3_T` + `3` ở `L3_K1` gồm `#6848` trên mép đảo cây) do `percentile(z,5)` nhạy bụi cây/vỉa hè |
| `R_SIZE` (`E3`, starter) | `0` | `0` | `19` | `0,0%` (`0/19`) | `null` (`0/0`) | Ngưỡng ±15% trên khoảng min–max rộng không bắt được lỗi `E3` nào |
| `R_PTS` (`E6`, starter) | **`1`** | **`1`** | `1` | **`100,0%`** (`1/1`) | **`100,0%`** (`1/1`) | Bắt đúng `s01f33 #3311` (`4` điểm tổng / `0` điểm thân) ở `r1_L2_T` |
| **`R_DAY_STRICT`** (`E2`, mới) | **`11`** | **`10`** | `21` | **`47,6%`** (`10/21`) | **`90,9%`** (`10/11`) | Bắt `8` ca `L1_T`, `1` ca `L1_K1` (`#3410`), `1` ca `L2_T` (`#3320`), cộng thêm `#6502` (`L1_T` được `K2` xác nhận) |
| **`R_NON_GROUND_PTS`** (`E6`, mới) | **`1`** | **`1`** | `1` | **`100,0%`** (`1/1`) | **`100,0%`** (`1/1`) | Bắt đúng `s01f33 #3311` ở `r1_L2_T` |
| **`R_DUP_IOU`** (`E6`, mới) | `0` | `0` | `1` | `0,0%` (`0/1`) | `null` (`0/0`) | `0` hộp trùng thật trong bộ snapshot |
| **`R_CLASS_SIZE_CONFLICT`** (`E4`, mới) | **`6`** | **`4`** | `6` | **`66,7%`** (`4/6`) | **`66,7%`** (`4/6`) | Bắt đúng `#6500, #6506` (`L1_T`) và `#3302, #3366` (`L2_T`); `2` cờ còn lại (`#6534, #6535`) là `Car` lỗi `E3` thật |
| **`R_YAW_PCA`** (`E1`, mới) | `8` | `0` | `0` | `null` (`0/0`) | `0,0%` (`0/8`) | `4` hộp 1 mặt cản ở `r1_L2_T` (`#3310, #3321, #3356, #3358`) xuất hiện lại trên `r1_L2_K1` (xác minh đều đúng hướng làn) |
| **`R_HEADROOM`** (`E3`, mới) | **`8`** | **`5`** | `19` | **`26,3%`** (`5/19`) | **`62,5%`** (`5/8`) | Bắt `4` hộp `L1_T` + `1` hộp `L1_K1` (`#3412`); `#3301` Bus ở `L2` dư `+0,27 m` nên dưới ngưỡng `0,38 m` |
| **Toàn bộ `checks.py` (9 luật)** | **`47`** | **`20`** | **`82`** | **`24,4%`** (`20/82`) | **`42,6%`** (`20/47`) | Nếu tính `6` luật mới của nhóm: **`20/33 = 60,6%`** precision tối thiểu (`audit_ngoai_mau = {"E5": 4}`) |

### 3.4 Bảng 4 · Chốt Điểm yếu, Hành động & Mục tiêu trước Vòng 3 (theo `RUBRIC.md`, chi tiết xem [`member_report_v0.md`](member_report_v0.md))

| Thành viên | Điểm yếu chính Vòng 2 (có số liệu trên 10 hộp / % lỗi) | Hành động đo được ở Vòng 3 | Chỉ số Vòng 2 | Mục tiêu Vòng 3 |
| --- | --- | --- | ---: | ---: |
| `Dang` (`2A202603046`) | Lỗi hình học `E2+E3` cao (`29/48 = 60,4%` lỗi sau K2; **`3,67` lỗi `E2+E3` / 10 hộp** trên `79` hộp `L1`) và `E8 occluded` (`15` ca, `1,90/10 hộp`) | Chạy bắt buộc `ket-qua/checks.py` làm cổng QC (0 cờ `R_DAY_STRICT/R_HEADROOM`) và rà chéo 7 camera cho `occluded ≥ 20%` trên 100% hộp trước khi xuất `r2_L1_T` | `3,67` lỗi `E2+E3` / 10 hộp *(tổng `6,08` / 10 hộp)* | `≤ 1,50` lỗi `E2+E3` / 10 hộp *(giảm ≥ 59%)* |
| `Hai` (`2A202603096`) | Khi làm `K1` trên `L1` bỏ lọt **`13` lỗi** (`1,65` lỗi bỏ lọt / 10 hộp, gồm `5 E8`, `4 E2`, `4 E3`); khi làm `T` trên `L2` đạt **`16` lỗi / `73` hộp (`2,19` / 10 hộp)** sau đủ `K1+K2` (gồm `8 E8`, `3 E2`, `2 E3`, `2 E4`, `1 E6`) | Khi làm `K1` (`L3`) & `T` (`L2`) ở Vòng 3: chạy `checks.py` trước khi lưu `K1` để xử lý 100% cờ `R_DAY_STRICT/R_HEADROOM/R_CLASS_SIZE_CONFLICT` và soi riêng `cam05/cam09` + gầm Bus `E2/E3` cho `E8` | `1,65` lỗi bỏ lọt K1 / 10 hộp | `≤ 0,70` lỗi bỏ lọt K1 / 10 hộp *(giảm ≥ 58%)* |
| `Linh` (`2A202603093`) | Ở `L3` sau `K1 (Dang)` có **`22` lỗi / `75` hộp (`2,93`/10 hộp)**: `12 E8`, `5 E2`, `1 E3`, `4 E5` người đi bộ rìa vạch qua đường (`s01f59`, `s03f16`); khi làm `K1 (L2)` bỏ lọt **`6` lỗi / `72` hộp (`0,83`/10 hộp)** và **`0` lỗi gây thêm** | Chạy cổng QC `checks.py` (`0` cờ 6 luật mới) + rà chéo cụm điểm `≤ 50 m` rìa giao lộ/vỉa hè cho `E5` và bật `occluded ≥ 20%` sau xe trước/hàng rào vàng | `0,83` bỏ lọt K1 (`L2`); `L3` `2,93` sau K1 *(chờ K2=Hai)* | Duy trì `0` cờ cổng QC, `≤ 0,80` (`T L3`) & `≤ 0,70` (`K1`) |

---

## 4. Đề xuất đổi quy tắc (`cr_form.csv`) chuẩn bị sẵn chờ Coach duyệt

Nhóm đã điền sẵn 4 đề xuất `ĐX-01..ĐX-04` trong [cr_form.csv](cr_form.csv) ở trạng thái `cho_duyet` (xử lý các bất hợp lý từ hướng dẫn BTC: người dắt xe đạp, ranh giới `Car/Truck/Bus`, đồng bộ `E1 ≤ 15°` / `E2 ≤ 0,15 m`, và `rule_non_ground_pts` / `0` điểm LiDAR ở `> 35 m`). **Chỉ những đề xuất có trạng thái `da_duyet` từ Coach mới được đưa vào `guideline_v1.md` cho Vòng 3** (theo `RULES.md`).
