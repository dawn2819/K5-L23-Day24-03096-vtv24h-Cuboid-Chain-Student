# Báo cáo Sprint Script `checks.py` & Cổng QC · Day 24

- **Nhóm:** `03096-vtv24h` (`K5-L23`)
- **Script Lead:** Đinh Hồng Hải (`Hai`, `2A202603096`) · **Phối hợp:** Vũ Văn Đằng (`Dang`), Bùi Thảo Linh (`Linh`)
- **Mã nguồn script:** [`ket-qua/checks.py`](checks.py) (**9 luật**: 3 luật gốc `checks_starter.py` + 6 luật mới của nhóm)
- **Phạm vi đo thực tế (chốt 100% Vòng 1):** Toàn bộ **6 snapshot trước lượt kiểm** theo `ket-qua/schedule.csv` (`r1_L1_T.csv`, `r1_L1_K1.csv`, `r1_L2_T.csv`, `r1_L2_K1.csv`, `r1_L3_T.csv`, `r1_L3_K1.csv`) đối chiếu với [`ket-qua/audit_log_r1.csv`](audit_log_r1.csv) (`111` dòng kiểm chéo đã khóa đủ `T → K1 → K2` cho cả `L1, L2, L3`), xuất chính thức ra [`ket-qua/script_eval_r1.json`](script_eval_r1.json) và [`ket-qua/flags_eval_r1.csv`](flags_eval_r1.csv).

---

## 1. Thiết kế 9 luật trong `ket-qua/checks.py`

Nhóm giữ nguyên 3 luật cơ sở của `scripts/checks_starter.py` làm đường nền (baseline) để so sánh trực tiếp, đồng thời bổ sung **6 luật mới** khắc phục các lỗ hổng kỹ thuật đã phân tích trong [`phan_tich_guideline_btc.md`](phan_tich_guideline_btc.md) và [`guideline_v0.md`](guideline_v0.md):

| STT | Tên luật | Nguồn | Mã lỗi | Quy tắc & ngưỡng kỹ thuật | Lỗ hổng BTC được khắc phục |
| ---: | --- | --- | --- | --- | --- |
| 1 | `R_DAY` | Starter | `E2` | `|bot - ground_z| > 0,30 m` (dùng `percentile 5%` vành `4 m`) | Đường nền BTC (`0/13` precision trên bộ 6 snapshot do nhạy nhiễu/bụi cây) |
| 2 | `R_SIZE` | Starter | `E3` | `l, w, h` ngoài `SIZES[cls] × [0,85; 1,15]` | Đường nền BTC (`0` cờ trên toàn bộ `21` lỗi `E3` vì biên quá rộng & `Truck` bao trùm `Car`) |
| 3 | `R_PTS` | Starter | `E6` | Tổng điểm trong hộp `< 5` (tính cả điểm mặt đường) | Đường nền BTC (hộp ma sát đất vẫn `≥ 5` điểm nên thoát kiểm) |
| 4 | **`R_DAY_STRICT`** | **Nhóm (mới)** | `E2` | Ước lượng nền bền vững `robust_ground_z` (lọc `z ∈ (-2,8; -0,35) m`, `p10` + trung vị dải `[p10-0,12; p10+0,20]`, loại vành bụi cây `med > -1,25 m` cho xe), cờ khi `|bot - robust_ground| > 0,16 m` | Khắc phục lệch pha `0,30 m` vs Gold `0,20 m` (`[R-03096-03]`) và triệt sạch `13/13` cờ giả của `R_DAY` |
| 5 | **`R_NON_GROUND_PTS`** | **Nhóm (mới)** | `E6` | Đếm điểm **phi-mặt-đất** `z > ground + 0,15 m`; cờ khi `< 5` điểm | Bịt lỗ hổng `rule_pts` đếm lẫn điểm mặt đường (`[R-03096-06]`, `ĐX-04`) |
| 6 | **`R_DUP_IOU`** | **Nhóm (mới)** | `E6` | Tính `BEV-IoU` xoay 2D chính xác (Sutherland–Hodgman) với các hộp lân cận trong `12 m`; cờ khi `BEV-IoU > 0,30` | Bắt hộp trùng lặp chồng lấn từ pre-label/thao tác gán (`[R-03096-07]`) |
| 7 | **`R_CLASS_SIZE_CONFLICT`** | **Nhóm (mới)** | `E4` | Phá vùng chồng lấn `SIZES`: `Truck` (`h < 1,85` hoặc `l < 3,8 & h < 1,95`), `Car` (`l > 5,6` hoặc `h > 2,15`), `Bus` (`l < 7,5` hoặc `h < 2,65`), `Pedestrian` (`l/w > 1,15`), `Cyclist` (`l < 1,2 & w < 0,65`) | Khắc phục chồng lấn `Car/Truck/Bus` trong `SIZES` (`[R-03096-04]`, `ĐX-02`) |
| 8 | **`R_YAW_PCA`** | **Nhóm (mới)** | `E1` | 2D PCA điểm thân xe (`z > g+0,25 m`) trong trụ tròn `r = min(0,55l, 6,5 m)` loại trừ hộp lân cận (`n ≥ 40`, `λ₁/λ₂ ≥ 3,0`, dài `≥ 2,5 m`, rộng `≥ 0,6 m`); cờ khi lệch trục chính `> 25°` (mod `180°`) | Gợi ý kiểm `E1` lệch ngang/chéo (`25°–155°`) (`[R-03096-01]`). *Giới hạn vật lý:* PCA đối xứng `180°` nên không tự phân biệt ngược đầu `0° vs 180°` |
| 9 | **`R_HEADROOM`** | **Nhóm (mới)** | `E3` | Với hộp có `≥ 15` điểm phi-mặt-đất, cờ khi nóc hộp dư khoảng trống `top - zmax > 0,38 m` | Bắt lỗi hộp quá cao (`Pedestrian h > 2,0 m`, `Car/SUV h = 2,2 m`, `Cyclist`) mà `R_SIZE` bỏ sót |

---

## 2. Kết quả đo chính thức trên toàn bộ 6 snapshot Vòng 1 (`script_eval_r1.json`)

Đo bằng lệnh chuẩn hóa:
```powershell
.venv\Scripts\python.exe scripts\script_eval.py ket-qua\checks.py ket-qua\audit_log_r1.csv --snapshots ket-qua\snapshots --schedule ket-qua\schedule.csv --data-vf D:\VinAI\day24\Data-VF --round 1 --flags-out ket-qua\flags_eval_r1.csv --out ket-qua\script_eval_r1.json
```

- **Quy mô đánh giá:** `6` snapshot (`r1_L1_T`, `r1_L1_K1`, `r1_L2_T`, `r1_L2_K1`, `r1_L3_T`, `r1_L3_K1`), `111` dòng `audit_log_r1.csv` → **`audit_so_duoc = 102`**, **`audit_ngoai_mau = {"E5": 9}`** (`4` hộp `E5` ở `L3 K1` + `5` hộp `E5` ở `L3 K2` chưa tồn tại trong snapshot trước sửa).
- **So sánh trực tiếp Starter (`3` luật) vs `ket-qua/checks.py` (`9` luật) trên cùng 6 snapshot:**
  - `scripts/checks_starter.py`: **`1/102` Recall (`1,0%`)**, **`1/14` Precision tối thiểu (`7,1%`)** — chỉ khớp đúng `1` ca `R_PTS` (`s01f33 #3311`), còn lại `13/13` cờ `R_DAY` là cờ giả (`0,0%`).
  - `ket-qua/checks.py` (cả 9 luật): **`20/102` Recall (`19,6%`)**, **`20/47` Precision tối thiểu (`42,6%`)** — **tăng gấp 20× số lỗi thật bắt được** so với starter (`1 → 20`).
  - Nếu tách riêng **`56` lỗi hình học / phân lớp / hộp ma** (`E1+E2+E3+E4+E6`, loại `46` lỗi `E8 occluded` chỉ xác định qua camera 2D): Recall đạt **`20/56` (`35,7%`)**.
  - Nếu tính riêng **6 luật mới của nhóm** (bỏ `13` cờ giả từ luật nền `R_DAY` giữ lại để đối chứng): **`20/34` Precision tối thiểu (`58,8%`)** (trong đó 3 luật hình học/lớp chủ lực `R_DAY_STRICT + R_HEADROOM + R_CLASS_SIZE_CONFLICT` đạt **`19/25 = 76,0%`** precision tối thiểu, và `22/25 = 88,0%` cờ chỉ đúng vào hộp có lỗi thật sau khi xác minh bằng `bev_viz.py`!).

### 2.1 Bảng Recall & Precision tối thiểu theo mã lỗi (`script_eval_r1.json`)

| Mã lỗi | Audit so được (`audit`) | Số cờ duy nhất (`co`) | Khớp audit (`khop`) | Recall (`khop/audit`) | Precision tối thiểu (`khop/co`) | Giải thích số liệu & giá trị `null` |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `E1` | `4` | `8` | `0` | `0,0%` (`0/4`) | `0,0%` (`0/8`) | Cả `4` lỗi `E1` thật (`s01f59 #6701, #6705, #6706, #6707`) là **ngược đầu đúng `180°`** (`90° vs 270°`), nằm ngoài tính đối xứng `mod 180°` của 2D PCA; `8` cờ `R_YAW_PCA` là `4` xe chỉ lộ 1 mặt cản ở `r1_L2_T` lặp lại trên `r1_L2_K1`. Minh họa `R_YAW_PCA` bắt lệch `45°` ở Mục 4 |
| `E2` | `23` | `24` | `10` | **`43,5%`** (`10/23`) | `41,7%` (`10/24`) | `R_DAY_STRICT` bắt `10/11` (`90,9%`) cờ `E2` (cờ thứ 11 là `s03f08 #6502` ở `L1_T`, thực tế là lỗi `E2` thật đã được `K2` xác nhận thành `#3410` ở `L1_K1`!). `13` cờ còn lại là cờ giả của luật nền `R_DAY` (`0/13`). `13` ca `E2` không bị cờ có biên độ cận ngưỡng `0,14–0,16 m` hoặc thiếu vành điểm nền (`s01f59 #6709`) |
| `E3` | `21` | `8` | `5` | **`23,8%`** (`5/21`) | **`62,5%`** (`5/8`) | `R_HEADROOM` bắt `4` hộp `L1_T` + `1` hộp `L1_K1` (`#3412`); `16` ca `E3` còn lại là sai chiều dài/rộng (`l/w`) hoặc thừa nóc `< 0,38 m` (VD `#3301` Bus thừa `+0,27 m`) |
| `E4` | `7` | `6` | `4` | **`57,1%`** (`4/7`) | **`66,7%`** (`4/6`) | Bắt trúng `4/7` ca sai lớp qua ranh giới kích thước (`#6500, #6506` ở `L1_T`; `#3302, #3366` ở `L2_T`); `2` cờ `khop_audit=0` (`#6534, #6535`) là `Car` sai chiều cao `E3` thật (`h=2,20 m`); `3` ca `E4` chưa bắt (`#6491, #6514, #6709`) có hộp vẽ chưa vượt biên kích thước, bắt buộc nhìn camera |
| `E5` | `0` *(9 ngoài mẫu)* | `0` | `0` | `null` (`0/0`) | `null` (`0/0`) | `9` lỗi `E5` (`4` ở `L3 K1` + `5` ở `L3 K2`) nằm trong `audit_ngoai_mau` vì chưa có hộp ở snapshot trước kiểm; script kiểm cuboid hiện có không sinh cờ `E5` |
| `E6` | `1` | `1` | `1` | **`100,0%`** (`1/1`) | **`100,0%`** (`1/1`) | Cả `R_PTS` và `R_NON_GROUND_PTS` bắt chính xác `s01f33 #3311` (`4` điểm tổng / `0` điểm phi-mặt-đất) ở `r1_L2_T` |
| `E8` | `46` | `0` | `0` | `0,0%` (`0/46`) | `null` (`0/0`) | `co = 0` → Precision là `null`: thuộc tính `occluded ≥ 20%` phụ thuộc góc nhìn 7 camera 2D, nằm ngoài phạm vi kiểm chỉ bằng LiDAR |
| **Tổng (`checks.py`)** | **`102`** | **`47`** | **`20`** | **`19,6%`** (`20/102`) | **`42,6%`** (`20/47`) | **`35,7%` (`20/56`)** trên lỗi hình học/lớp/hộp ma (`E1–E4, E6`); **`58,8%` (`20/34`)** precision tối thiểu cho `6` luật mới |

### 2.2 Bảng số cờ & Precision tối thiểu theo từng luật (`script_eval_r1.json`)

| Luật | Loại | Mã lỗi | Số cờ (`co`) | Khớp audit (`khop`) | Precision tối thiểu (`khop/co`) | Nhận xét hiệu quả |
| --- | --- | --- | ---: | ---: | ---: | --- |
| `R_DAY` | Starter | `E2` | `13` | `0` | `0,0%` (`0/13`) | `13/13` cờ giả (`8` ở `L1`, `2` ở `L3_T`, `3` ở `L3_K1`) do `percentile(z,5)` nhạy nhiễu/bụi cây; bỏ lọt cả `23/23` lỗi `E2` thật |
| `R_SIZE` | Starter | `E3` | `0` | `0` | `null` (`0/0`) | Quá lỏng (`±15%` trên khoảng min–max rộng) → bỏ lọt toàn bộ `21` lỗi `E3` |
| `R_PTS` | Starter | `E6` | `1` | `1` | **`100,0%`** (`1/1`) | Bắt `s01f33 #3311` (`r1_L2_T`), nhưng bỏ lọt hộp ma sát đất (chứng minh ở Mục 4 `S1_ghost`) |
| **`R_DAY_STRICT`** | **Mới** | `E2` | **`11`** | **`10`** | **`90,9%`** (`10/11`) | Luật mạnh nhất: bắt `8` ca `L1_T`, `1` ca `L1_K1` (`#3410`), `1` ca `L2_T` (`#3320`), triệt `13/13` cờ giả `R_DAY`; cờ thứ 11 (`#6502` ở `L1_T`) là chính `#3410` bị `K1` bỏ lọt → **`11/11 = 100%`** độ đúng thực tế! |
| **`R_HEADROOM`** | **Mới** | `E3` | **`8`** | **`5`** | **`62,5%`** (`5/8`) | Bắt `4` hộp `L1_T` + `1` hộp `L1_K1` (`#3412`); `3` cờ không khớp gồm `#6504` (`L1_T`, sau được `K2` xác nhận ở `#3412`) và `#6524`/`#3432` (xe ở `47,9 m` thưa tia nóc) |
| **`R_CLASS_SIZE_CONFLICT`** | **Mới** | `E4` | **`6`** | **`4`** | **`66,7%`** (`4/6`) | Bắt `4/4` ca xung đột kích thước lớp thật (`#6500, #6506` ở `L1_T`; `#3302, #3366` ở `L2_T`); `2` cờ còn lại (`#6534, #6535`) là `Car` sai chiều cao `E3` thật (`h=2,20 m`) |
| **`R_NON_GROUND_PTS`** | **Mới** | `E6` | **`1`** | **`1`** | **`100,0%`** (`1/1`) | Bắt đúng `s01f33 #3311` (`0` điểm phi-mặt-đất) ở `r1_L2_T` và bịt lỗ hổng `R_PTS` (xem `S1_ghost`, Mục 4) |
| **`R_DUP_IOU`** | **Mới** | `E6` | `0` | `0` | `null` (`0/0`) | `0` hộp trùng thật trong 6 snapshot (`0` FP); đã kiểm chứng trên cặp tự tạo `S2_dupA`/`S3_dupB` (`BEV-IoU = 0,68`, Mục 4) |
| **`R_YAW_PCA`** | **Mới** | `E1` | `8` | `0` | `0,0%` (`0/8`) | `4` xe xa chỉ lộ 1 mặt cản ở `r1_L2_T` lặp lại trên `r1_L2_K1` (`#3310, #3321, #3356, #3358`); đã chứng minh bắt đúng lệch `45°` ở `S4_yaw45` (Mục 4) |

---

## 3. Phân tích ví dụ cờ đúng (TP) và cờ không khớp (FP / kiểm chứng `bev_viz.py`)

Tất cả `21` cặp `(frame, box_id)` trên `r1_L1_T.csv` cùng các cờ không khớp trọng điểm từ `flags_eval_r1.csv` đã được mở bằng `scripts/bev_viz.py` (lưu local tại `ket-qua/bev/`, nằm trong `.gitignore` theo `SUBMISSION.md`).

### 3.1 Ba ví dụ cờ đúng (True Positive, `khop_audit = 1`)

1. **`s02f01 #6494` (`Bus`, `L1_T`, `d = 6,2 m`, `12,82 × 3,08 × 3,70 m`) — bắt bởi `R_DAY_STRICT` (`E2`):**
   - Trên ảnh `bev_viz.py` mặt cắt dọc (`12.843` điểm), mặt đường phẳng quanh xe ở `-1,81 m` (`robust_ground_z = -1,806 m`), nhưng đáy hộp chìm xuống `-2,12 m` (**lệch `-0,314 m`**).
   - Luật nền `R_DAY` tính `ground_z = -1,84 m` (`|bot - g| = 0,280 m ≤ 0,30 m`) nên **bỏ lọt**, trong khi `R_DAY_STRICT` bắt chính xác; sau khi sửa ở `r1_L1_K1`, đáy nâng về `-1,82 m` và cờ biến mất.
2. **`s02f01 #6500` (`Truck → Car`, `L1_T`, `d = 36,2 m`, `4,37 × 2,40 × 1,47 m`) — bắt bởi `R_CLASS_SIZE_CONFLICT` (`E4`):**
   - Hộp gắn nhãn `Truck` dù chỉ cao `1,47 m`, dài `4,37 m`. Luật nền `R_SIZE` **bỏ lọt** do cận dưới `SIZES["Truck"]` cho phép `h ≥ 0,68 m`. `R_CLASS_SIZE_CONFLICT` (`cls == "Truck" and h < 1,85`) bắt trúng cả ca này lẫn `s01f20 #3302` và `s05f43 #3366` (`Car → Truck`, `h = 2,26–2,30 m`) ở `L2_T`.
3. **`s01f02 #6464` (`Pedestrian`, `L1_T`, `d = 32,0 m`, `0,80 × 0,51 × 2,07 m`) — bắt bởi `R_HEADROOM` (`E3`):**
   - Ảnh mặt cắt dọc `bev_viz.py` (`31` điểm, `27` điểm phi-mặt-đất) cho thấy đỉnh đầu kết thúc tại `zmax = -0,60 m`, trong khi nóc hộp kéo cao tới `-0,16 m` (**dư trống `+0,436 m > 0,38 m`**). Luật nền `R_SIZE` **bỏ lọt** vì trần dung sai `Pedestrian` là `2,24 m`.

### 3.2 Hai ví dụ cờ nhầm thật sự (False Positive, `khop_audit = 0`) & bằng chứng cận dưới Precision

1. **`s01f02 #6466` (`Truck`, `L1_T/K1`, `d = 30,3 m`) — cờ nhầm của luật nền `R_DAY` (`E2`):**
   - Mở `bev_viz.py` (`349` điểm thân xe tải bị che bởi xe trắng `#6468`): vành `4 m` thiếu tia chạm đường nên `percentile(z,5)` bị kéo tụt xuống `-2,37 m` (`bot - g = +0,669 m`). `R_DAY_STRICT` nhận diện vành nền không đạt chuẩn (`robust_ground_z = None`) và **loại sạch `13/13` cờ giả của `R_DAY`** trên toàn bộ 6 snapshot.
2. **`s04f41 #6524` / `#3432` (`Car`, `L1_T/K1`, `d = 47,9 m`, `4,56 × 1,94 × 1,70 m`) — cờ nhầm của `R_HEADROOM` (`E3`):**
   - Mở `bev_viz.py` (`46` điểm ở `47,9 m`): tia LiDAR ở khoảng cách xa chỉ quét phần cản trước và nắp capo (`zmax = -0,35 m`), không bắt tia trên kính chắn gió và nóc xe nên `top - zmax = 0,471 m > 0,38 m` dù chiều cao `1,70 m` hợp lý. *Hướng cải tiến:* nâng ngưỡng `R_HEADROOM` lên `0,50 m` khi `d > 35 m`.
3. **Bằng chứng thực nghiệm Precision chỉ là cận dưới — `s03f08 #6502` (`L1_T`) → `#3410` (`L1_K1`):**
   - Khi chạy `checks.py` trên `r1_L1_T.csv`, `R_DAY_STRICT` gắn cờ `s03f08 #6502` (`khop_audit = 0` vì `K1 = Hai` đã bỏ lọt). Khi mở `bev_viz.py`, mặt đường phẳng ở `-1,76 m` trong khi đáy hộp lơ lửng tại `-1,60 m` (`+0,165 m > 0,15 m`). Đến lượt `K2`, `Linh` đã xác nhận và hạ đáy đúng hộp này (`#3410` trong `r1_L1_K1.csv`, `khop_audit = 1`)! Tương tự, `s03f08 #6504` (`R_HEADROOM`, `khop_audit = 0` ở `L1_T`) cũng được `Linh` xác nhận sửa `h: 1,77 → 1,54 m` ở `#3412` (`L1_K1`)!

---

## 4. Minh họa kiểm thử ca tự tạo cho luật có `0` lỗi thật (`R_DUP_IOU`, `R_YAW_PCA` lệch chéo, `R_NON_GROUND_PTS` hộp ma sát đất)

Bộ **7 ca tự tạo độc lập** (`7/7` assertion đạt, **tách riêng hoàn toàn khỏi số đo thực tế ở Mục 2**) chứng minh mọi luật mới đều bắt chính xác lỗi mục tiêu nơi luật starter bỏ lọt:

| Mã ca tự tạo | Mô tả lỗi được bơm vào | Điểm trong hộp (tất cả / phi-mặt-đất) | Luật starter bắt? | Luật `checks.py` bắt được |
| --- | --- | ---: | --- | --- |
| `S1_ghost` | Hộp ma `Car` đặt sát mặt đường, có `10` điểm đất nhưng `0` điểm thân xe | `10 / 0` | Không (`R_PTS` bỏ lọt vì `10 ≥ 5`) | **`R_NON_GROUND_PTS:E6`** |
| `S2_dupA` + `S3_dupB` | Hai hộp `Car` chồng lấn cùng vật (`BEV-IoU = 0,68 > 0,30`) | `124/120` & `102/99` | Không | **`R_DUP_IOU:E6`** (cả 2 hộp) |
| `S4_yaw45` | `Car` có thân dài dọc trục X (`yaw = 0°`), nhưng hộp xoay lệch `45°` | `90 / 85` | Không | **`R_YAW_PCA:E1`** |
| `S5_float24` | `Car` có đáy lơ lửng `+0,24 m` (vượt Gold `0,20 m` nhưng `< 0,30 m`) | `80 / 80` | Không (`R_DAY` bỏ lọt vì `0,24 ≤ 0,30`) | **`R_DAY_STRICT:E2`** |
| `S6_truck_as_car` | Xe con cao `1,50 m`, dài `4,40 m` bị gán nhầm nhãn `Truck` | `93 / 80` | Không (`R_SIZE` bỏ lọt vì `Truck h ≥ 0,68`) | **`R_CLASS_SIZE_CONFLICT:E4`** |
| `S7_tall_headroom` | `Car` cao `2,10 m`, đỉnh điểm thực ở `zmax = -0,40 m` (nóc dư `+0,50 m`) | `87 / 80` | Không (`R_SIZE` cho phép `Car h ≤ 2,415`) | **`R_HEADROOM:E3`** |

> **Bài học quan trọng từ `E1` trên `L3` (`s01f59 #6701, #6705, #6706, #6707`):** Cả `4` ca ngược đầu `180°` tồn từ `r0_L3` đều không bị `R_YAW_PCA` cờ vì 2D PCA bất biến dưới phép xoay `180°`. Do đó ở cổng QC Vòng 3, script đảm nhiệm lọc lỗi hình học/đáy/ranh giới lớp, còn **kiểm đèn pha vs đèn hậu trên camera 2D** bắt buộc là bước kiểm tay đối với `E1`.

---

## 5. Hiệu quả Cổng QC qua trọn bộ dây chuyền Vòng 1 (`r0 → T → K1 → K2`)

| Snapshot | Số hộp `≤ 50 m` | Cờ `checks_starter.py` | Cờ `ket-qua/checks.py` (9 luật) | Cờ trên `6` luật mới | Chi tiết cờ còn lại & phân loại cổng QC |
| --- | ---: | ---: | ---: | ---: | --- |
| `r0_L1.csv` | `79` | `26` | `52` | `43` | Pre-label gốc `L1` |
| `r1_L1_T.csv` | `79` | `4` | `23` | `19` | Sau `Dang` T |
| `r1_L1_K1.csv` | `79` | `4` | `7` | `3` | Sau `Hai` K1 (`-84,2%` cờ 6 luật mới) |
| **`r1_L1_K2.csv` (v0 khóa)** | **`79`** | **`4`** | **`5`** | **`1`** | **`0` cờ lỗi thật!** Chỉ còn `4` cờ giả `R_DAY` + `1` cờ LiDAR thưa ở `47,9 m` (`#3432`) |
| `r0_L2.csv` | `71` | `32` | `68` | `63` | Pre-label gốc `L2` |
| `r1_L2_T.csv` | `73` | `1` | `9` | `8` | Sau `Hai` T (`-86,8%` tổng cờ) |
| `r1_L2_K1.csv` | `72` | `0` | `4` | `4` | Sau `Linh` K1 (`0` cờ starter, chỉ còn `4` cờ giả 1 mặt cản `R_YAW_PCA`) |
| **`r1_L2_K2.csv` (v0 khóa)** | **`72`** | **`0`** | **`4`** | **`4`** | **`0` cờ lỗi thật!** Giữ nguyên `0` cờ starter & `0` cờ thật trên 6 luật mới |
| `r0_L3.csv` | `74` | `14` | `47` | `33` | Pre-label gốc `L3` |
| `r1_L3_T.csv` | `75` | `2` | `2` | `0` | Sau `Linh` T (`0` cờ trên cả 6 luật mới) |
| `r1_L3_K1.csv` | `79` | `3` | `3` | `0` | Sau `Dang` K1 (`3` cờ giả `R_DAY`) |
| **`r1_L3_K2.csv` (v0 khóa)** | **`84`** | **`4`** | **`5`** | **`1`** | **`0` cờ lỗi thật!** `4` cờ giả `R_DAY` (`#6705, #6747, #6848, #6853`) + `1` cờ giả `R_DAY_STRICT` trên hộp `E5` mới `#6853` (vành `3 m` toàn thân xe kế bên ở `-1,34 m`, mặt đường thật là `-1,85 m`); đã sửa `4 E1` ngược đầu `180°`, `1` xe cứu thương `#6709` (`E2+E3+E4`), `5 E5` và `11 E8` |

---

## 6. Sẵn sàng Cổng QC cho Vòng 3 (`schedule_r2.csv`)

Sau khi Coach duyệt `cr_form.csv` và nhóm ban hành `guideline_v1.md`, mỗi thành viên bắt buộc chạy cổng QC trước khi xuất mọi snapshot `r2_L<n>_{T,K1,K2}.csv` và đánh giá lại Vòng 3 bằng:

```powershell
.venv\Scripts\python.exe ket-qua\checks.py ket-qua\snapshots\r2_L<n>_<vai>.csv --data-vf D:\VinAI\day24\Data-VF
.venv\Scripts\python.exe scripts\script_eval.py ket-qua\checks.py ket-qua\audit_log_r2.csv --snapshots ket-qua\snapshots --schedule ket-qua\schedule_r2.csv --data-vf D:\VinAI\day24\Data-VF --round 2 --flags-out ket-qua\flags_eval_r2.csv --out ket-qua\script_eval_r2.json
```
