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
| **Đinh Hồng Hải (`Hai`)** | **Script Lead + Kiểm chéo (`L1 K1`, `L3 K2`):** hoàn thiện bộ **9 luật** `ket-qua/checks.py`, hoàn thành `r1_L2_T.csv`, kiểm chéo `r1_L1_K1.csv` (`luot=2`) & `r1_L3_K2.csv` (`luot=3`, bắt `4 E1` ngược đầu `180°` từ `PL`, `#6709` `E2/E3/E4`, `5 E5`, `11 E8` gồm `2` ca `nguon_loi=K1`), chạy `script_eval.py` full 6 snapshot & `bev_viz.py`, hoàn thiện `script_report.md` (**Đã xong 100% đầu việc Vòng 1–2 của `Hai`**) | `checks.py`, `flags_eval_r1.csv`, `script_eval_r1.json`, `script_report.md`, `r1_L2_T.csv`, `r1_L1_K1.csv`, `r1_L3_K2.csv`, `audit_log_r1.csv` (`L1 K1`, `L3 K2`) |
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

### 3.1 Bảng 1 · Mã lỗi × Tác giả (`audit_report.py` → `loi_tac_gia` + ghi riêng `nguon_loi = PL`)

*(Đã khóa 100% Vòng 1–2 cho cả 3 phần việc **`L1, L2, L3`** và đạt xanh **`python -m labkit --checkpoint round-1`** với **`111` dòng** trong [`audit_log_r1.csv`](audit_log_r1.csv). Số liệu `T` khớp 100% [`audit_report_r1.json`](audit_report_r1.json); riêng `L3` ghi chú thêm `7` lỗi `nguon_loi = PL` tồn từ pre-label `r0_L3` mà `audit_report.py` tách ra khỏi `loi_tac_gia` nhưng tính vào `loi_con_ton_sau_k1`.)*

| Tác giả (`T`) | Phần việc | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | `E9` | `E10` | Tổng lỗi sau K2 (`T` / `T+PL`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Dang` | `L1` | `0` | `13` | `16` | `4` | `0` | `0` | `0` | `15` | `0` | `0` | **`48`** (`48 T` + `0 PL` trên `79` hộp `≤ 50 m` → **`6,08` lỗi / 10 hộp**) |
| `Hai` | `L2` | `0` | `3` | `2` | `2` | `0` | `1` | `0` | `8` | `0` | `0` | **`16`** (`16 T` + `0 PL` trên `73` hộp `≤ 50 m` ban đầu → **`2,19` lỗi / 10 hộp**) |
| `Linh` | `L3` | `0` *(+4 PL)* | `6` *(+1 PL)* | `2` *(+1 PL)* | `0` *(+1 PL)* | `9` | `0` | `0` | `21` | `0` | `0` | **`38 T`** (**`45 T+PL`** trên `75` hộp `≤ 50 m` ban đầu → **`5,07` lỗi `T` / 10 hộp**, `6,00` tính cả `PL`; chưa gồm `2 E8` `nguon_loi=K1`) |

### 3.2 Bảng 2 · Lỗi bị bỏ lọt & Lỗi gây thêm × Người kiểm (`K1`)

*(Lưu ý: `audit_report.py` tự đếm `luot == 3` với `nguon_loi in {T, PL}` là "bỏ lọt"; cột **Gây thêm (`nguon_loi == K1`)** lọc trực tiếp từ `audit_log_r1.csv`.)*

| Người kiểm (`K1`) | Phần đã kiểm | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng bỏ lọt (`K1` bỏ, `K2` bắt) | Gây thêm (`nguon_loi=K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `Hai` | `L1` | `0` | `4` | `4` | `0` | `0` | `0` | `0` | `5` | **`13`** *(chốt sau `K2=Linh`: mật độ **`1,65`/10 hộp** trên `79` hộp; `4 E2` gồm `#3410` trùng `R_DAY_STRICT`, `4 E3` gồm `#3412` trùng `R_HEADROOM`, `5 E8` trên `cam09`)* | **`0`** *(đối chiếu toàn bộ `25` hộp `Hai` sửa ở `r1_L1_K1`: không phát sinh lỗi mới)* |
| `Linh` | `L2` | `0` | `2` | `1` | `0` | `0` | `0` | `0` | `3` | **`6`** *(chốt sau `K2=Dang`: mật độ **`0,83`/10 hộp** trên `72` hộp; `2 E2` `#3301, #3309`; `1 E3` `#3301` nóc Bus `+0,27 m`; `3 E8` `#3308, #3314, #3338`)* | **`0`** *(đối chiếu toàn bộ `7` hộp sửa + `1` hộp xóa ở `r1_L2_K1`: không phát sinh lỗi mới)* |
| `Dang` | `L3` | `4` | `2` | `2` | `1` | `5` | `0` | `0` | `9` | **`23`** *(chốt sau `K2=Hai`: mật độ **`2,91`/10 hộp** trên `79` hộp bàn giao sau K1; nổi bật `4 E1` ngược đầu `180°` ở `s01f59 #6701/#6705/#6706/#6707` từ `PL`, `#6709` van cứu thương `E2/E3/E4`, `5 E5` xe nối đuôi và `9 E8`)* | **`2`** *(`2 E8` trên `2/4` hộp `E5` mới thêm ở `s01f59 #6848, #6850`: đặt `occluded=0` dù bị bụi cây che ~30–35% trên `cam01/03`)* |

### 3.3 Bảng 3 · Đánh giá Script `checks.py` (chính thức toàn bộ 6 snapshot Vòng 1 từ [`script_eval_r1.json`](script_eval_r1.json); xem chi tiết tại [`script_report.md`](script_report.md))

*(Số đo khóa cuối từ `scripts/script_eval.py` trên `r1_L1_T/K1`, `r1_L2_T/K1`, `r1_L3_T/K1` với `111` dòng `audit_log_r1.csv`: **`102` lỗi so được** + **`9` lỗi `E5` ngoài mẫu** (`4` ở `L3 K1` + `5` ở `L3 K2`). Đối chứng `checks_starter.py` trên cùng 6 snapshot chỉ đạt `1/102` = `1,0%` recall và `1/14` = `7,1%` precision tối thiểu.)*

| Luật / Mã lỗi | Số cờ (`co`) | Số khớp audit (`khop`) | Audit so được (`audit`) | Recall (`khop/audit`) | Precision tối thiểu (`khop/co`) | Giải thích (`null` hoặc cờ `khop_audit=0` mở bằng `bev_viz.py`) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `R_DAY` (`E2`, starter) | `13` | `0` | `23` | `0,0%` (`0/23`) | `0,0%` (`0/13`) | `13/13` cờ giả (`8` ở `L1`, `2` ở `L3_T`, `3` ở `L3_K1`) do `percentile(z,5)` nhạy bụi cây/vỉa hè |
| `R_SIZE` (`E3`, starter) | `0` | `0` | `21` | `0,0%` (`0/21`) | `null` (`0/0`) | Ngưỡng ±15% trên khoảng min–max rộng không bắt được lỗi `E3` nào |
| `R_PTS` (`E6`, starter) | **`1`** | **`1`** | `1` | **`100,0%`** (`1/1`) | **`100,0%`** (`1/1`) | Bắt đúng `s01f33 #3311` (`4` điểm tổng / `0` điểm thân) ở `r1_L2_T` |
| **`R_DAY_STRICT`** (`E2`, mới) | **`11`** | **`10`** | `23` | **`43,5%`** (`10/23`) | **`90,9%`** (`10/11`) | Bắt `8` ca `L1_T`, `1` ca `L1_K1` (`#3410`), `1` ca `L2_T` (`#3320`); cờ thứ 11 (`#6502` ở `L1_T`) chính là `#3410` được `K2` xác nhận (**`11/11 = 100%`** đúng thực tế) |
| **`R_NON_GROUND_PTS`** (`E6`, mới) | **`1`** | **`1`** | `1` | **`100,0%`** (`1/1`) | **`100,0%`** (`1/1`) | Bắt đúng `s01f33 #3311` ở `r1_L2_T` |
| **`R_DUP_IOU`** (`E6`, mới) | `0` | `0` | `1` | `0,0%` (`0/1`) | `null` (`0/0`) | `0` hộp trùng thật trong 6 snapshot; minh họa bằng ca tự tạo `S2_dupA/S3_dupB` |
| **`R_CLASS_SIZE_CONFLICT`** (`E4`, mới) | **`6`** | **`4`** | `7` | **`57,1%`** (`4/7`) | **`66,7%`** (`4/6`) | Bắt đúng `#6500, #6506` (`L1_T`) và `#3302, #3366` (`L2_T`); `2` cờ còn lại (`#6534, #6535`) là `Car` lỗi `E3` thật (`h=2,20 m`) |
| **`R_YAW_PCA`** (`E1`, mới) | `8` | `0` | `4` | `0,0%` (`0/4`) | `0,0%` (`0/8`) | `4` lỗi `E1` thật ở `s01f59` đều là ngược đầu `180°` (bất biến dưới 2D PCA `mod 180°`); `8` cờ là `4` xe lộ 1 mặt cản ở `r1_L2_T` lặp lại trên `r1_L2_K1` |
| **`R_HEADROOM`** (`E3`, mới) | **`8`** | **`5`** | `21` | **`23,8%`** (`5/21`) | **`62,5%`** (`5/8`) | Bắt `4` hộp `L1_T` + `1` hộp `L1_K1` (`#3412`); `1` cờ không khớp ở `L1_T` (`#6504`) sau được `K2` xác nhận ở `#3412` |
| **Toàn bộ `checks.py` (9 luật)** | **`47`** | **`20`** | **`102`** | **`19,6%`** (`20/102`) | **`42,6%`** (`20/47`) | **`35,7%` (`20/56`)** trên lỗi hình học/lớp/hộp ma (`E1–E4, E6`); riêng `6` luật mới đạt **`20/34 = 58,8%`** precision tối thiểu (`audit_ngoai_mau = {"E5": 9}`) |

### 3.4 Bảng 4 · Chốt Điểm yếu, Hành động & Mục tiêu trước Vòng 3 (theo `RUBRIC.md`, chi tiết xem [`member_report_v0.md`](member_report_v0.md))

| Thành viên | Điểm yếu chính Vòng 2 (có số liệu trên 10 hộp / % lỗi) | Hành động đo được ở Vòng 3 | Chỉ số Vòng 2 | Mục tiêu Vòng 3 |
| --- | --- | --- | ---: | ---: |
| `Dang` (`2A202603046`) | Lỗi hình học `E2+E3` khi làm `T` trên `L1` (`29/48 = 60,4%`; **`3,67` lỗi `E2+E3` / 10 hộp** trên `79` hộp); khi làm `K1 (L3)` bỏ lọt **`23` lỗi (`2,91`/10 hộp)** gồm `4 E1` ngược đầu `180°` từ `PL` & `5 E5`, và gây thêm **`2 E8`** (`#6848, #6850`) | Chạy bắt buộc `ket-qua/checks.py` làm cổng QC (`0` cờ thật), rà đèn pha/đèn hậu theo từng làn cho `E1` trên `cam01/03/05/06`, và kiểm `occluded ≥ 20%` trên mọi hộp kể cả hộp `E5` mới thêm | `3,67` lỗi `E2+E3` / 10 hộp *(tổng `L1`: `6,08`; bỏ lọt `K1 L3`: `2,91`)* | `≤ 1,50` lỗi `E2+E3` / 10 hộp *(giảm ≥ 59%)* |
| `Hai` (`2A202603096`) | Khi làm `K1` trên `L1` bỏ lọt **`13` lỗi** (`1,65` lỗi bỏ lọt / 10 hộp, gồm `5 E8`, `4 E2`, `4 E3`; **`0` lỗi gây thêm**); khi làm `T` trên `L2` đạt **`16` lỗi / `73` hộp (`2,19` / 10 hộp)** sau đủ `K1+K2` | Khi làm `K1` (`L3`) & `T` (`L2`) ở Vòng 3: chạy `checks.py` trước khi lưu `K1` để xử lý 100% cờ `R_DAY_STRICT/R_HEADROOM/R_CLASS_SIZE_CONFLICT` và soi riêng `cam05/cam09` + gầm Bus `E2/E3` cho `E8` | `1,65` lỗi bỏ lọt K1 / 10 hộp | `≤ 0,70` lỗi bỏ lọt K1 / 10 hộp *(giảm ≥ 58%)* |
| `Linh` (`2A202603093`) | Ở `L3` sau đủ `K1+K2` có **`38` lỗi `T` (`45` tính cả `7 PL`) / `75` hộp (`5,07` lỗi `T` / 10 hộp)**: `21 E8`, `9 E5`, `6 E2 (+1 PL)`, `2 E3 (+1 PL)`, cộng `4 E1 (PL)` ngược đầu `s01f59` và `1 E4 (PL)` `#6709`; điểm mạnh khi làm `K1 (L2)`: chỉ bỏ lọt **`6/72` (`0,83`/10 hộp)** và **`0` lỗi gây thêm** | Duy trì cổng QC `checks.py` (`0` cờ 6 luật mới) + rà bắt buộc **hướng đầu đèn pha/hậu 100% làn xe** để chặn `E1` ngược `180°` từ pre-label, quét cụm điểm xe nối đuôi/rìa đường cho `E5` và bật `occluded ≥ 20%` sau xe trước/hàng rào | `5,07` lỗi `T` / 10 hộp (`L3` sau K2) *(và `0,83` bỏ lọt K1 `L2`)* | `≤ 1,50` lỗi `T` / 10 hộp *(giảm ≥ 70%)* & `≤ 0,70` (`K1`) |

---

## 4. Đề xuất đổi quy tắc (`cr_form.csv`) chuẩn bị sẵn chờ Coach duyệt

Nhóm đã điền sẵn 4 đề xuất `ĐX-01..ĐX-04` trong [cr_form.csv](cr_form.csv) ở trạng thái `cho_duyet` (xử lý các bất hợp lý từ hướng dẫn BTC: người dắt xe đạp, ranh giới `Car/Truck/Bus`, đồng bộ `E1 ≤ 15°` / `E2 ≤ 0,15 m`, và `rule_non_ground_pts` / `0` điểm LiDAR ở `> 35 m`). **Chỉ những đề xuất có trạng thái `da_duyet` từ Coach mới được đưa vào `guideline_v1.md` cho Vòng 3** (theo `RULES.md`).
