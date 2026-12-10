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

*(Cập nhật tiến độ: **`L1` đã hoàn thành trọn vẹn `T → K1 (Hai) → K2 (Linh)`**; **`L2` đã xong `T → K1 (Linh)`** chờ `K2 = Dang`; **`L3` đã xong `T (Linh)`** chờ `K1 = Dang` và `K2 = Hai`. Số liệu dưới đây khớp 100% [`audit_report_r1.json`](audit_report_r1.json).)*

| Tác giả (`T`) | Phần việc | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | `E9` | `E10` | Tổng lỗi (trạng thái) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Dang` | `L1` | `0` | `13` | `16` | `4` | `0` | `0` | `0` | `15` | `0` | `0` | **`48`** *(hoàn tất sau `K1=Hai` [35] + `K2=Linh` [13] trên `79` hộp `≤ 50 m` → **`6,08` lỗi / 10 hộp**)* |
| `Hai` | `L2` | `0` | `1` | `1` | `2` | `0` | `1` | `0` | `5` | `0` | `0` | **`10`** *(sau `K1=Linh` trên `73` hộp `≤ 50 m` → **`1,37` lỗi / 10 hộp**; chờ `K2=Dang`)* |
| `Linh` | `L3` | _[Chờ `K1=Dang`]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Đã xong `r1_L3_T.csv` (`75` hộp `≤ 50 m`, `0` cờ 6 luật mới); chờ `K1=Dang` & `K2=Hai`]_ |

### 3.2 Bảng 2 · Lỗi bị bỏ lọt & Lỗi gây thêm × Người kiểm (`K1`)

*(Lưu ý: `audit_report.py` tự đếm `luot == 3` với `nguon_loi in {T, PL}` là "bỏ lọt"; cột **Gây thêm (`nguon_loi == K1`)** được Audit Lead `Linh` lọc trực tiếp từ `audit_log_r1.csv` để không bỏ sót lỗi kiểm quá tay.)*

| Người kiểm (`K1`) | Phần đã kiểm | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng bỏ lọt (`K1` bỏ, `K2` bắt) | Gây thêm (`nguon_loi=K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `Hai` | `L1` | `0` | `4` | `4` | `0` | `0` | `0` | `0` | `5` | **`13`** *(chốt sau `K2=Linh`: `4 E2` gồm `#3410` trùng cờ `R_DAY_STRICT` & 3 ca cận biên `#3391, #3396, #3400`; `4 E3` gồm `#3412` trùng `R_HEADROOM`; `5 E8` bị che trên `cam09`)* | **`0`** *(đối chiếu toàn bộ 25 hộp `Hai` sửa ở `r1_L1_K1`: không phát sinh lỗi mới)* |
| `Linh` | `L2` | _[Chờ `K2=Dang`]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Đã xong `r1_L2_K1.csv` (`10` lỗi bắt, `0` cờ `R_DAY_STRICT/R_CLASS_SIZE_CONFLICT/R_PTS`); chờ `K2=Dang`]_ | _[Chờ `K2=Dang`]_ |
| `Dang` | `L3` | _[Chờ `K1=Dang`]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[Chờ `K1=Dang` & `K2=Hai`]_ | _[Chờ `K2=Hai`]_ |

### 3.3 Bảng 3 · Đánh giá Script `checks.py` (đã đo trên 3 snapshot trước-sửa hoàn thành: `r1_L1_T`, `r1_L1_K1`, `r1_L2_T`; xem chi tiết tại [`script_report.md`](script_report.md))

*(Số đo hiện tại trên `3` snapshot trước-sửa đã có đủ audit tương ứng: `r1_L1_T` (`79` hộp, `35` lỗi `luot=2`), `r1_L1_K1` (`79` hộp, `13` lỗi `luot=3`), `r1_L2_T` (`73` hộp, `10` lỗi `luot=2`) — tổng **`58` lỗi audit so được**, **`audit_ngoai_mau = 0`**. Sẽ chạy lại `scripts/script_eval.py` cho đủ 6 snapshot ngay khi có `r1_L2_K2` và `r1_L3_K1`.)*

| Luật / Mã lỗi | Số cờ (`co`) | Số khớp audit (`khop`) | Audit so được (`audit`) | Recall (`khop/audit`) | Precision tối thiểu (`khop/co`) | Giải thích (`null` hoặc cờ `khop_audit=0` mở bằng `bev_viz.py`) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `R_DAY` (`E2`, starter) | `8` | `0` | `14` | `0,0%` (`0/14`) | `0,0%` (`0/8`) | `8/8` cờ giả (`4` ở `L1_T` + `4` ở `L1_K1`: `#6466/#3374, #6487/#3395, #6505/#3413, #6538/#3446`) do `percentile(z,5)` nhạy nhiễu/bụi cây |
| `R_SIZE` (`E3`, starter) | `0` | `0` | `17` | `0,0%` (`0/17`) | `null` (`0/0`) | Ngưỡng ±15% trên khoảng min–max rộng không bắt được lỗi `E3` nào trong 3 snapshot |
| `R_PTS` (`E6`, starter) | **`1`** | **`1`** | `1` | **`100,0%`** (`1/1`) | **`100,0%`** (`1/1`) | Bắt đúng `s01f33 #3311` (`4` điểm tổng / `0` điểm thân) ở `r1_L2_T` |
| **`R_DAY_STRICT`** (`E2`, mới) | **`11`** | **`10`** | `14` | **`71,4%`** (`10/14`) | **`90,9%`** (`10/11`) | Bắt `8` ca ở `L1_T`, `1` ca `K1` bỏ sót ở `L1_K1` (`#3410`), `1` ca ở `L2_T` (`#3320`); cờ thứ 11 chính là `#6502` ở `L1_T` mà `K2` (`Linh`) đã xác nhận & sửa tại `#3410` (**`11/11 = 100%`** độ đúng thực tế!) |
| **`R_NON_GROUND_PTS`** (`E6`, mới) | **`1`** | **`1`** | `1` | **`100,0%`** (`1/1`) | **`100,0%`** (`1/1`) | Bắt đúng `s01f33 #3311` (`0` điểm phi-mặt-đất) ở `r1_L2_T` và ca tự tạo `S1_ghost` |
| **`R_DUP_IOU`** (`E6`, mới) | `0` | `0` | `1` | `0,0%` (`0/1`) | `null` (`0/0`) | `0` hộp trùng trong 3 snapshot (lỗi `E6` duy nhất là hộp `<5` điểm); đã kiểm chứng trên cặp tự tạo `S2_dupA/S3_dupB` (`BEV-IoU = 0,68`) |
| **`R_CLASS_SIZE_CONFLICT`** (`E4`, mới) | **`6`** | **`4`** | `6` | **`66,7%`** (`4/6`) | **`66,7%`** (`4/6`) | Bắt đúng `#6500, #6506` (`L1_T`) và 2 xe van thùng cao `#3302, #3366` (`L2_T`); `2` cờ còn lại (`#6534, #6535`) là `Car` thừa chiều cao `E3` thật (`h=2,20 m`) |
| **`R_YAW_PCA`** (`E1`, mới) | `4` | `0` | `0` | `null` (`0/0`) | `0,0%` (`0/4`) | `0` lỗi `E1` trong 3 snapshot; `4` cờ trên `r1_L2_T` (`#3310, #3321, #3356, #3358`) đều đã xác minh là xe xa/che chỉ lộ 1 mặt cản |
| **`R_HEADROOM`** (`E3`, mới) | **`8`** | **`5`** | `17` | **`29,4%`** (`5/17`) | **`62,5%`** (`5/8`) | Bắt `4` hộp ở `L1_T` + `1` hộp `K1` bỏ sót ở `L1_K1` (`s03f08 #3412`); `3` cờ còn lại là `s03f08 #6504` (`L1_T`, sửa ở `L1_K2`) và `s04f41 #6524/#3432` ở `47,9 m` (LiDAR thưa) |
| **Toàn bộ `checks.py` (9 luật)** | **`38`** | **`20`** | **`58`** | **`34,5%`** (`20/58`) | **`52,6%`** (`20/38`) | **`52,6%` (`20/38`)** Recall trên nhóm lỗi hình học/lớp `E1–E6` (loại `20` ca `E8` camera); riêng `6` luật mới đạt **`66,7%` (`20/30`)** precision tối thiểu |

### 3.4 Bảng 4 · Chốt Điểm yếu, Hành động & Mục tiêu trước Vòng 3 (theo `RUBRIC.md`, chi tiết xem [`member_report_v0.md`](member_report_v0.md))

| Thành viên | Điểm yếu chính Vòng 2 (có số liệu trên 10 hộp / % lỗi) | Hành động đo được ở Vòng 3 | Chỉ số Vòng 2 | Mục tiêu Vòng 3 |
| --- | --- | --- | ---: | ---: |
| `Dang` (`2A202603046`) | Lỗi hình học `E2+E3` cao (`29/48 = 60,4%` lỗi sau K2; **`3,67` lỗi `E2+E3` / 10 hộp** trên `79` hộp `L1`) và `E8 occluded` (`15` ca, `1,90/10 hộp`) | Chạy bắt buộc `ket-qua/checks.py` làm cổng QC (0 cờ `R_DAY_STRICT/R_HEADROOM`) và rà chéo 7 camera cho `occluded ≥ 20%` trên 100% hộp trước khi xuất `r2_L1_T` | `3,67` lỗi `E2+E3` / 10 hộp *(tổng `6,08` / 10 hộp)* | `≤ 1,50` lỗi `E2+E3` / 10 hộp *(giảm ≥ 59%)* |
| `Hai` (`2A202603096`) | Khi làm `K1` trên `L1` bỏ lọt **`13` lỗi** (`1,65` lỗi bỏ lọt / 10 hộp, gồm `5 E8`, `4 E2`, `4 E3`); khi làm `T` trên `L2` còn `5 E8` và `2 E4` van thùng cao (`1,37` lỗi / 10 hộp sau K1) | Khi làm `K1` (`L3`) & `T` (`L2`) ở Vòng 3: chạy `checks.py` trước khi lưu `K1` để xử lý 100% cờ `R_DAY_STRICT/R_HEADROOM/R_CLASS_SIZE_CONFLICT` và soi riêng `cam09` cho `E8` | `1,65` lỗi bỏ lọt K1 / 10 hộp | `≤ 0,70` lỗi bỏ lọt K1 / 10 hộp *(giảm ≥ 58%)* |
| `Linh` (`2A202603093`) | Ở Self-Review `L3`, `E2+E3` chiếm **`54/72 = 75,0%`** lỗi từ nhãn nền (`7,20` lỗi `E2+E3` / 10 hộp) và `E8` chiếm `15/72 = 20,8%` *(sẽ cập nhật chỉ số sau `K1=Dang` & `K2=Hai` ngay khi có `r1_L3_K1/K2`)* | Chạy cổng QC `checks.py` (duy trì `0` cờ ở cả 6 luật mới) + checklist riêng cho 3 lỗi trọng điểm (`|z_day - z_ground| ≤ 0,15 m`, chiều cao sát `zmax`, bật `occluded=1` theo ngưỡng `20%` trên `cam01/07/09`) ở cả vai `T (L3)`, `K1 (L1)` và `K2 (L2)` | `0,00` cờ 6 luật mới (`r1_L3_T` chờ chốt tỷ lệ sau `K1/K2`; nền Self `E2+E3 = 7,20/10 hộp`) | Duy trì `0` cờ cổng QC & `≤ 0,80` lỗi / 10 hộp sau `K2` ở Vòng 3 |

---

## 4. Đề xuất đổi quy tắc (`cr_form.csv`) chuẩn bị sẵn chờ Coach duyệt

Nhóm đã điền sẵn 4 đề xuất `ĐX-01..ĐX-04` trong [cr_form.csv](cr_form.csv) ở trạng thái `cho_duyet` (xử lý các bất hợp lý từ hướng dẫn BTC: người dắt xe đạp, ranh giới `Car/Truck/Bus`, đồng bộ `E1 ≤ 15°` / `E2 ≤ 0,15 m`, và `rule_non_ground_pts` / `0` điểm LiDAR ở `> 35 m`). **Chỉ những đề xuất có trạng thái `da_duyet` từ Coach mới được đưa vào `guideline_v1.md` cho Vòng 3** (theo `RULES.md`).
