# Báo cáo Sprint Script `checks.py` & Cổng QC · Day 24

- **Nhóm:** `03096-vtv24h` (`K5-L23`)
- **Script Lead:** Đinh Hồng Hải (`Hai`, `2A202603096`) · **Phối hợp:** Vũ Văn Đằng (`Dang`), Bùi Thảo Linh (`Linh`)
- **Mã nguồn script:** [`ket-qua/checks.py`](checks.py) (**9 luật**: 3 luật gốc `checks_starter.py` + 6 luật mới của nhóm)
- **Phạm vi đo thực tế toàn nhóm:**
  - **Vòng 2 (`--round 1`, `6` snapshot `r1_L1_T/K1`, `r1_L2_T/K1`, `r1_L3_T/K1`):** `audit_so_duoc = 83` (+ `5 E5` ngoài mẫu, tổng `88` dòng [`audit_log_r1.csv`](audit_log_r1.csv)), `47` cờ → `20/83 = 24,1%` Recall, `20/47 = 42,6%` Precision tối thiểu (**`20/33 = 60,6%`** riêng 6 luật mới).
  - **Vòng 3 Có Cổng QC (`--round 2`, `6` snapshot `r2_L1_T/K1`, `r2_L2_T/K1`, `r2_L3_T/K1`):** `audit_so_duoc = 13` (+ `2 E5` ngoài mẫu, tổng `15` dòng [`audit_log_r2.csv`](audit_log_r2.csv)), `28` cờ (`18` `R_DAY` giả + `8` `R_YAW_PCA` giả ở `L2` + `2` `R_HEADROOM` trên `#6912`) → **`1/13` (`7,7%`) Recall** (bắt trúng `#6912` `R_HEADROOM`, còn `10 E2` còn lại đều là siết cận biên `0,08–0,13 m ≤ 0,16 m`), chứng minh Cổng QC ở `T` đã chặn sạch 100% lỗi nặng/chính trước khi chuyền!

---

## 1. Thiết kế 9 luật trong `ket-qua/checks.py`

Nhóm giữ nguyên 3 luật cơ sở của `scripts/checks_starter.py` làm đường nền (baseline) để so sánh trực tiếp, đồng thời bổ sung **6 luật mới** khắc phục các lỗ hổng kỹ thuật đã phân tích trong [`phan_tich_guideline_btc.md`](phan_tich_guideline_btc.md) và [`guideline_v0.md`](guideline_v0.md):

| STT | Tên luật | Nguồn | Mã lỗi | Quy tắc & ngưỡng kỹ thuật | Lỗ hổng BTC được khắc phục |
| ---: | --- | --- | --- | --- | --- |
| 1 | `R_DAY` | Starter | `E2` | `|bot - ground_z| > 0,30 m` (dùng `percentile 5%` vành `4 m`) | Đường nền BTC (bộc lộ `0/4` precision do nhiễu điểm/bụi cây) |
| 2 | `R_SIZE` | Starter | `E3` | `l, w, h` ngoài `SIZES[cls] × [0,85; 1,15]` | Đường nền BTC (bỏ lọt mọi `Truck` nhỏ vì `SIZES["Truck"]` bao trùm `Car`) |
| 3 | `R_PTS` | Starter | `E6` | Tổng điểm trong hộp `< 5` (tính cả điểm mặt đường) | Đường nền BTC (hộp ma sát đất vẫn `≥ 5` điểm nên thoát kiểm) |
| 4 | **`R_DAY_STRICT`** | **Nhóm (mới)** | `E2` | Ước lượng nền bền vững `robust_ground_z` (lọc `z ∈ (-2,8; -0,35) m`, `p10` + trung vị dải `[p10-0,12; p10+0,20]`, loại vành bụi cây `med > -1,25 m` cho xe), cờ khi `|bot - robust_ground| > 0,16 m` | Khắc phục lệch pha `0,30 m` vs Gold `0,20 m` (`[R-03096-03]`) và triệt `4/4` cờ giả của `R_DAY` |
| 5 | **`R_NON_GROUND_PTS`** | **Nhóm (mới)** | `E6` | Đếm điểm **phi-mặt-đất** `z > ground + 0,15 m`; cờ khi `< 5` điểm | Bịt lỗ hổng `rule_pts` đếm lẫn điểm mặt đường (`[R-03096-06]`, `ĐX-04`) |
| 6 | **`R_DUP_IOU`** | **Nhóm (mới)** | `E6` | Tính `BEV-IoU` xoay 2D chính xác (Sutherland–Hodgman) với các hộp lân cận trong `12 m`; cờ khi `BEV-IoU > 0,30` | Bắt hộp trùng lặp chồng lấn từ pre-label/thao tác gán (`[R-03096-07]`) |
| 7 | **`R_CLASS_SIZE_CONFLICT`** | **Nhóm (mới)** | `E4` | Phá vùng chồng lấn `SIZES`: `Truck` (`h < 1,85` hoặc `l < 3,8 & h < 1,95`), `Car` (`l > 5,6` hoặc `h > 2,15`), `Bus` (`l < 7,5` hoặc `h < 2,65`), `Pedestrian` (`l/w > 1,15`), `Cyclist` (`l < 1,2 & w < 0,65`) | Khắc phục chồng lấn `Car/Truck/Bus` trong `SIZES` (`[R-03096-04]`, `ĐX-02`) |
| 8 | **`R_YAW_PCA`** | **Nhóm (mới)** | `E1` | 2D PCA điểm thân xe (`z > g+0,25 m`) trong trụ tròn `r = min(0,55l, 6,5 m)` loại trừ hộp lân cận (`n ≥ 40`, `λ₁/λ₂ ≥ 3,0`, dài `≥ 2,5 m`, rộng `≥ 0,6 m`); cờ khi lệch trục chính `> 25°` (mod `180°`) | Gợi ý kiểm `E1` lệch ngang/chéo (`25°–155°`) (`[R-03096-01]`). *Giới hạn vật lý:* PCA đối xứng `180°` nên không tự phân biệt ngược đầu `0° vs 180°` nếu không nhìn camera |
| 9 | **`R_HEADROOM`** | **Nhóm (mới)** | `E3` | Với hộp có `≥ 15` điểm phi-mặt-đất, cờ khi nóc hộp dư khoảng trống `top - zmax > 0,38 m` | Bắt lỗi hộp quá cao (`Pedestrian h > 2,0 m`, `Car/SUV h = 2,2 m`) mà `R_SIZE` bỏ sót do biên ±15% quá rộng |

---

## 2. Kết quả đo trên dữ liệu thật (`r1_L1_T.csv` vs `audit_log_r1.csv`)

Đo bằng `ket-qua/checks.py ket-qua/snapshots/r1_L1_T.csv --data-vf D:\VinAI\day24\Data-VF --audit ket-qua/audit_log_r1.csv --out local/flags_r1_L1_T.csv` (trùng khớp logic đếm `(frame, box_id, ma_loi)` của `scripts/script_eval.py`):

- **Quy mô mẫu:** `79` cuboid `≤ 50 m` (6 frame `L1`), **`audit_so_duoc = 35`**, **`audit_ngoai_mau = 0`**.
- **So sánh nhanh Starter (`3` luật) vs `ket-qua/checks.py` (`9` luật):**
  - `checks_starter.py`: **`0/35` Recall (`0,0%`)**, **`0/4` Precision tối thiểu (`0,0%`)** — cả `4` cờ của starter đều là cờ giả `R_DAY`!
  - `ket-qua/checks.py` (cả 9 luật): **`14/35` Recall (`40,0%`)**, **`14/23` Precision tối thiểu (`60,9%`)**.
  - Nếu tách riêng **25 lỗi hình học & phân lớp** (`E2, E3, E4`, loại trừ `10` lỗi `E8 occluded` chỉ xác định qua camera 2D): Recall đạt **`14/25` (`56,0%`)**.
  - Nếu tính riêng **6 luật mới của nhóm** (bỏ `4` cờ giả từ luật nền `R_DAY` giữ lại để đối chứng): **`14/19` Precision tối thiểu (`73,7%`)**, và sau khi mở kiểm chứng `bev_viz.py` phát hiện thêm 1 lỗi thật `K1` bỏ sót (`s03f08 #6502`) cùng 2 hộp sai `E3` thật (`s05f19 #6534/#6535`), tỷ lệ cờ chỉ vào hộp có lỗi thật đạt **`17/19` (`89,5%`)**.

### 2.1 Bảng Recall & Precision tối thiểu theo mã lỗi (`r1_L1_T.csv`)

| Mã lỗi | Audit so được (`audit`) | Số cờ duy nhất (`co`) | Khớp audit (`khop`) | Recall (`khop/audit`) | Precision tối thiểu (`khop/co`) | Giải thích số liệu & giá trị `null` |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `E1` | `0` | `0` | `0` | `null` (`0/0`) | `null` (`0/0`) | `audit = 0` và `co = 0`: `r1_L1_T` đã được `Dang` chỉnh đúng hướng ở Vòng 1 nên `K1` không ghi `E1`; `R_YAW_PCA` không báo nhầm (`0` FP). Minh họa `R_YAW_PCA` ở Mục 4 |
| `E2` | `9` | `13` | `8` | **`88,9%`** (`8/9`) | `61,5%` (`8/13`) | `R_DAY_STRICT` bắt `8/9` lỗi `E2` (`s03f08 #6502` là cờ thứ 9 cũng là lỗi `E2` thật do `K1` bỏ sót khi mở `bev_viz.py`); `4` cờ còn lại là cờ giả của luật nền `R_DAY` |
| `E3` | `12` | `6` | `4` | **`33,3%`** (`4/12`) | **`66,7%`** (`4/6`) | `R_HEADROOM` bắt `4/4` lỗi thừa chiều cao (`#6464, #6479, #6481, #6534`); `8` ca `E3` không bị cờ là lỗi lệch dài/rộng (`l/w`) hoặc thiếu chiều cao mà điểm vẫn nằm trong khung |
| `E4` | `4` | `4` | `2` | **`50,0%`** (`2/4`) | **`50,0%`** (`2/4`) | Bắt trúng `2/4` ca sai lớp qua ranh giới kích thước (`#6500 Truck→Car`, `#6506 Car→Truck`); `2` cờ `khop_audit=0` (`#6534, #6535`) thực chất là hộp `Car` bị vẽ thừa chiều cao `h=2,20 m` (lỗi `E3` thật); `2` ca `E4` chưa bắt (`#6491`, `#6514`) có kích thước vẫn nằm trong vùng giao thoa `Car/Truck`, bắt buộc nhìn camera |
| `E5` | `0` | `0` | `0` | `null` (`0/0`) | `null` (`0/0`) | `audit = 0` (`L1` không thiếu vật trong `r1_L1_T`), và script kiểm cuboid hiện có không sinh cờ `E5` |
| `E6` | `0` | `0` | `0` | `null` (`0/0`) | `null` (`0/0`) | `audit = 0` (`Dang` đã xóa hết hộp ma ở Vòng 1), `R_PTS`, `R_NON_GROUND_PTS`, `R_DUP_IOU` đều `0/0`. Minh họa ở Mục 4 |
| `E8` | `10` | `0` | `0` | `0,0%` (`0/10`) | `null` (`0/0`) | `co = 0` → Precision là `null`: thuộc tính `occluded` (`≥ 20%` thân vật bị che) phụ thuộc góc nhìn 7 camera 2D, nằm ngoài phạm vi kiểm chỉ bằng đám mây điểm LiDAR |
| **Tổng (`checks.py`)** | **`35`** | **`23`** | **`14`** | **`40,0%`** (`14/35`) | **`60,9%`** (`14/23`) | **`56,0%` (`14/25`)** nếu tính trên nhóm lỗi hình học/lớp `E2+E3+E4` |

### 2.2 Bảng số cờ & Precision tối thiểu theo từng luật (`r1_L1_T.csv`)

| Luật | Loại | Mã lỗi | Số cờ (`co`) | Khớp audit (`khop`) | Precision tối thiểu (`khop/co`) | Nhận xét hiệu quả |
| --- | --- | --- | ---: | ---: | ---: | --- |
| `R_DAY` | Starter | `E2` | `4` | `0` | `0,0%` (`0/4`) | Cả `4/4` là cờ giả (`#6466, #6487, #6505, #6538`) do `percentile(z,5)` nhạy nhiễu/bụi cây; bỏ lọt cả `9/9` lỗi `E2` thật |
| `R_SIZE` | Starter | `E3` | `0` | `0` | `null` (`0/0`) | Quá lỏng (`±15%` trên khoảng min–max rộng) → không bắt được ca nào trong `12` lỗi `E3` của `r1_L1_T` |
| `R_PTS` | Starter | `E6` | `0` | `0` | `null` (`0/0`) | Không có hộp `< 5` điểm trong `r1_L1_T` |
| **`R_DAY_STRICT`** | **Mới** | `E2` | **`9`** | **`8`** | **`88,9%`** (`8/9`) | Luật mạnh nhất: bắt `8/9` lỗi `E2` trong audit, triệt sạch `4/4` cờ giả của `R_DAY`; cờ thứ 9 (`#6502`) xác minh trên `bev_viz.py` là lỗi `E2` thật `K1` bỏ sót (**`9/9 = 100%`** độ đúng thực tế!) |
| **`R_HEADROOM`** | **Mới** | `E3` | **`6`** | **`4`** | **`66,7%`** (`4/6`) | Bắt rất sạch nhóm hộp `Pedestrian/SUV` bị kéo nóc thừa `> 0,38 m`; `2` cờ nhầm (`#6504, #6524`) do tia LiDAR thưa ở xa `33,9–47,9 m` |
| **`R_CLASS_SIZE_CONFLICT`** | **Mới** | `E4` | **`4`** | **`2`** | **`50,0%`** (`2/4`) | Bắt đúng `#6500` (`Truck→Car`) và `#6506` (`Car→Truck`); `2` cờ còn lại (`#6534, #6535`) có `h=2,20 m` là lỗi `E3` thật (hộp `Car` quá cao nên chạm ngưỡng `> 2,15 m`) |
| **`R_NON_GROUND_PTS`** | **Mới** | `E6` | `0` | `0` | `null` (`0/0`) | `0` cờ trên `r1_L1_T` (không có hộp ma). Đã kiểm chứng trên `r0_L2` (`2` cờ), `r1_L2_T` (`1` cờ `#3311`) và ca tự tạo `S1_ghost` (Mục 4) |
| **`R_DUP_IOU`** | **Mới** | `E6` | `0` | `0` | `null` (`0/0`) | `0` cờ trên `r1_L1_T` (không có hộp trùng). Đã kiểm chứng trên cặp tự tạo `S2_dupA`/`S3_dupB` (Mục 4) |
| **`R_YAW_PCA`** | **Mới** | `E1` | `0` | `0` | `null` (`0/0`) | `0` cờ trên `r1_L1_T` (`0` FP). Đã kiểm chứng trên `r0_L1` (`1` cờ), `r0_L2` (`4` cờ) và ca tự tạo `S4_yaw45` (Mục 4) |

---

## 3. Phân tích ví dụ cờ đúng (TP) và cờ không khớp (FP / kiểm chứng `bev_viz.py`)

Tất cả `21` cặp `(frame, box_id)` của `23` cờ trên `r1_L1_T.csv` đã được xuất hình BEV + mặt cắt dọc bằng `scripts/bev_viz.py` vào `ket-qua/bev/r1_L1_T/` (thư mục bị `.gitignore` theo quy định nộp bài) và đối chiếu trực tiếp.

### 3.1 Ba ví dụ cờ đúng (True Positive, `khop_audit = 1`)

1. **`s02f01 #6494` (`Bus`, `d = 6,2 m`, `12,82 × 3,08 × 3,70 m`) — bắt bởi `R_DAY_STRICT` (`E2`):**
   - Trên ảnh `bev_viz.py` mặt cắt dọc (`12.843` điểm), mặt đường phẳng quanh xe ở `-1,81 m` (`robust_ground_z = -1,806 m`), nhưng đáy hộp bị hạ chìm xuống `-2,12 m` (**lệch `-0,314 m`**).
   - Luật nền `R_DAY` tính `ground_z = -1,84 m` (`|bot - g| = 0,280 m ≤ 0,30 m`) nên **bỏ lọt hoàn toàn**, trong khi `R_DAY_STRICT` bắt chính xác ngay lập tức. Sau khi sửa ở `r1_L1_K1`, đáy nâng về `-1,82 m` và cờ biến mất.
2. **`s02f01 #6500` (`Truck`, `d = 36,2 m`, `4,37 × 2,40 × 1,47 m`) — bắt bởi `R_CLASS_SIZE_CONFLICT` (`E4`):**
   - Pre-label và `r1_L1_T` gắn nhãn `Truck` cho một hộp chỉ cao `1,47 m`, dài `4,37 m`. Luật nền `R_SIZE` **bỏ lọt** vì cận dưới `SIZES["Truck"]` cho phép `h ≥ 0,68 m`.
   - `R_CLASS_SIZE_CONFLICT` (`cls == "Truck" and h < 1,85`) phát hiện xung đột lớp–kích thước; đối chiếu `cam09` xác nhận là xe sedan bạc → đổi sang `Car` (`w = 1,85 m`).
3. **`s01f02 #6464` (`Pedestrian`, `d = 32,0 m`, `0,80 × 0,51 × 2,07 m`) — bắt bởi `R_HEADROOM` (`E3`):**
   - Ảnh mặt cắt dọc `bev_viz.py` (`31` điểm, `27` điểm phi-mặt-đất) cho thấy đỉnh đầu người đi bộ kết thúc tại `zmax = -0,60 m`, trong khi nóc hộp kéo cao tới `-0,16 m` (**dư trống `+0,436 m > 0,38 m`**).
   - Luật nền `R_SIZE` **bỏ lọt** vì trần dung sai `Pedestrian` lên tới `1,95 × 1,15 = 2,24 m`. `R_HEADROOM` bắt trúng cả cụm `3` người đi bộ thừa đầu trong frame này (`#6464, #6479, #6481`).

### 3.2 Hai ví dụ cờ nhầm thật sự (False Positive, `khop_audit = 0`) & 1 ca chứng minh cận dưới Precision

1. **`s01f02 #6466` (`Truck`, `d = 30,3 m`) — cờ nhầm của luật nền `R_DAY` (`E2`):**
   - Mở `bev_viz.py` (`349` điểm thân xe tải bị che bởi xe trắng `#6468`): xung quanh hộp rất ít tia chạm đường, `percentile(z,5)` bị kéo tụt xuống `-2,37 m` theo vài điểm thấp xa lề (`bot - g = +0,669 m`) nên `R_DAY` báo sai `E2`.
   - Ngược lại, `R_DAY_STRICT` nhận diện vành nền không đạt chuẩn (`robust_ground_z = None`) và **không phát cờ giả** (loại bỏ trọn vẹn `4/4` cờ giả `#6466, #6487, #6505, #6538` của `R_DAY`).
2. **`s04f41 #6524` (`Car`, `d = 47,9 m`, `4,56 × 1,94 × 1,70 m`) — cờ nhầm của `R_HEADROOM` (`E3`):**
   - Mở `bev_viz.py` (`46` điểm ở khoảng cách `47,9 m`): tia LiDAR chỉ quét tới phần cản trước và nắp capo (`zmax = -0,35 m`), bỏ qua kính chắn gió và nóc xe do góc tia thưa và bề mặt kính hấp thụ tia, làm khoảng trống `top - zmax = 0,471 m > 0,38 m` dù chiều cao hộp `1,70 m` hoàn toàn hợp lý.
   - *Hướng cải tiến cho v2:* nâng ngưỡng `R_HEADROOM` lên `0,50 m` khi khoảng cách `d > 35 m` (đồng thời tránh cờ giả tương tự ở `s03f08 #6504 Cyclist` tại `33,9 m`).
3. **Bằng chứng Precision chỉ là cận dưới — `s03f08 #6502` (`Car`, `d = 4,0 m`, `R_DAY_STRICT`, `khop_audit = 0`):**
   - Khi mở ảnh `bev_viz.py` của `#6502` (`2.330` điểm), mặt đường phẳng lộ rõ ở `-1,76 m` trong khi đáy hộp nằm lơ lửng tại `-1,60 m` (**lệch `+0,165 m > 0,15 m`** theo `[R-03096-03]`). Đây là **lỗi `E2` thật mà `K1` (`Hai`) đã bỏ lọt** — ghi nhận để `K2` (`Linh`) hạ đáy hộp khi kiểm `r1_L1_K1.csv`.
   - Tương tự, hai cờ `khop_audit = 0` của `R_CLASS_SIZE_CONFLICT` tại `s05f19 #6534` và `#6535` (cùng `h = 2,20 m > 2,15 m`) thực chất đều chỉ đúng vào **2 hộp `Car` sai kích thước `E3` thật** (dư chiều cao và chiều rộng `> 20%`), chỉ khác mã lỗi trong audit (`E3` thay vì `E4`).

---

## 4. Minh họa kiểm thử ca tự tạo cho các luật có `0` lỗi trong `L1` (tách riêng khỏi số đo thật)

Vì `r1_L1_T.csv` không chứa hộp ma (`E6`), hộp trùng (`E6`) hay lỗi xoay nặng (`E1`), nhóm xây dựng bộ **7 ca tự tạo độc lập** (chạy kiểm định tự động với `7/7` assertion đạt, **không trộn vào số liệu Recall/Precision ở Mục 2**) để chứng minh mọi luật mới đều hoạt động đúng trong tình huống mục tiêu nơi luật starter bỏ lọt:

| Mã ca tự tạo | Mô tả lỗi được bơm vào | Điểm trong hộp (tất cả / phi-mặt-đất) | Luật starter bắt? | Luật `checks.py` bắt được |
| --- | --- | ---: | --- | --- |
| `S1_ghost` | Hộp ma `Car` đặt sát mặt đường, có `10` điểm đất nhưng `0` điểm thân xe | `10 / 0` | Không (`R_PTS` bỏ lọt vì `10 ≥ 5`) | **`R_NON_GROUND_PTS:E6`** |
| `S2_dupA` + `S3_dupB` | Hai hộp `Car` chồng lấn cùng vật (`BEV-IoU = 0,68 > 0,30`) | `124/120` & `102/99` | Không | **`R_DUP_IOU:E6`** (cả 2 hộp) |
| `S4_yaw45` | `Car` có thân dài dọc trục X (`yaw = 0°`), nhưng hộp xoay lệch `45°` | `90 / 85` | Không | **`R_YAW_PCA:E1`** |
| `S5_float24` | `Car` có đáy lơ lửng `+0,24 m` (vượt Gold `0,20 m` nhưng `< 0,30 m`) | `80 / 80` | Không (`R_DAY` bỏ lọt vì `0,24 ≤ 0,30`) | **`R_DAY_STRICT:E2`** |
| `S6_truck_as_car` | Xe con cao `1,50 m`, dài `4,40 m` bị gán nhầm nhãn `Truck` | `93 / 80` | Không (`R_SIZE` bỏ lọt vì `Truck h ≥ 0,68`) | **`R_CLASS_SIZE_CONFLICT:E4`** |
| `S7_tall_headroom` | `Car` cao `2,10 m`, đỉnh điểm thực ở `zmax = -0,40 m` (nóc dư `+0,50 m`) | `87 / 80` | Không (`R_SIZE` cho phép `Car h ≤ 2,415`) | **`R_HEADROOM:E3`** |

> **Ghi chú kỹ thuật về `R_YAW_PCA` trên dữ liệu thật (`r1_L2_T.csv`):** Khi chạy thử trên `r1_L2_T.csv` (`73` hộp), `R_YAW_PCA` phát `4` cờ trên các xe đỗ bị che chỉ lộ phần cản sau/cản trước (dải điểm ngang rộng ~`1,8 m`, nông ~`0,65 m`, làm trục chính PCA nằm vuông góc với thân xe). Do đó ở cổng QC Vòng 2/3, cờ `R_YAW_PCA` đóng vai trò **cờ gợi ý ưu tiên kiểm trên BEV + camera**, không tự động kết luận `E1` nếu cụm điểm chỉ quét một mặt cản.

---

## 5. Kiểm chứng hiệu quả Cổng QC trên các snapshot đã hoàn thành

Chạy `ket-qua/checks.py` trước và sau các bước chỉnh sửa đã thực hiện cho thấy số cờ giảm mạnh rõ rệt:

| Snapshot | Số hộp `≤ 50 m` | Cờ `checks_starter.py` | Cờ `ket-qua/checks.py` (9 luật) | Chi tiết cờ còn lại & phân loại cổng QC |
| --- | ---: | ---: | ---: | --- |
| `r0_L1.csv` (pre-label) | `79` | `26` | `52` | Trước Vòng 1 |
| `r1_L1_T.csv` (sau `Dang` T) | `79` | `4` | `23` | Trước `K1` (`4` cờ nền `R_DAY` + `19` cờ 6 luật mới) |
| `r1_L1_K1.csv` (sau `Hai` K1) | `79` | `4` | `7` (`-69,6%` so với `r1_L1_T`) | `4` cờ giả `R_DAY` (`#3374, #3395, #3413, #3446`); `2` cờ `R_HEADROOM` (`#3412, #3432`); `1` ca `R_DAY_STRICT` (`#3410`) |
| **`r1_L1_K2.csv` (sau `Linh` K2)** | **`79`** | **`4`** | **`5` (`-78,3%` so với `r1_L1_T`)** | **`0` cờ lỗi thật!** Chỉ còn `4` cờ giả `R_DAY` đã xác minh + `1` cờ LiDAR thưa ở `47,9 m` (`#3432`); đã sửa sạch `#3410` (`R_DAY_STRICT`) và `#3412` (`R_HEADROOM`) |
| `r0_L2.csv` (pre-label) | `71` | `32` | `68` | Trước Vòng 1 Self-Review |
| `r1_L2_T.csv` (sau `Hai` T) | `73` | `1` | `9` (`-86,8%` so với `r0_L2`) | `1` ca `<5` điểm (`#3311`, `R_PTS` + `R_NON_GROUND_PTS`); `4` cờ `R_YAW_PCA`; `2` cờ `R_CLASS_SIZE_CONFLICT` (`#3302, #3366`); `1` cờ `R_DAY_STRICT` (`#3320`) |
| **`r1_L2_K1.csv` (sau `Linh` K1)** | **`72`** | **`0`** | **`4` (`-55,6%` so với `r1_L2_T`)** | **`0` cờ `checks_starter.py`**, **`0` cờ `R_DAY_STRICT / R_CLASS_SIZE_CONFLICT / R_NON_GROUND_PTS`**; chỉ còn `4` cờ giả `R_YAW_PCA` đã xác minh là xe xa lộ 1 mặt cản (`#3310, #3321, #3356, #3358`) |
| **`r1_L2_K2.csv` (sau `Dang` K2)** | **`72`** | **`0`** | **`4`** | **`0` cờ `checks_starter.py`**, giữ nguyên `0` cờ thật trên cả `6` luật mới (`4` cờ `R_YAW_PCA` là false alarm đã xác minh); `K2` chỉnh `#3301` Bus (`-1,90..+1,35 m`), `#3309` Car (`-1,81..-0,22 m`) và bật `3 E8` |
| `r0_L3.csv` (pre-label) | `74` | `14` | `47` | Trước Vòng 1 Self-Review |
| `r1_L3_T.csv` (sau `Linh` T) | `75` | `2` | `2` (`-95,7%` so với `r0_L3`) | **`0` cờ trên toàn bộ 6 luật mới của nhóm!** Chỉ còn `2` cờ giả `R_DAY` do bụi cây giữa đường (`s01f59 #6629`, `s03f51 #6671`) đã xác minh |
| **`r1_L3_K1.csv` (sau `Dang` K1)** | **`79`** | **`3`** | **`3`** | **`0` cờ trên cả 6 luật mới của nhóm!** `2` cờ `R_DAY` giả cũ + `1` cờ `R_DAY` giả trên đảo vỉa hè cho hộp `E5` mới `#6848`; đã bổ sung `4 E5`, sửa `5 E2 / 1 E3`, bật `12 E8` |
| **`r1_L3_K2.csv` (chốt v0)** | **`80`** | **`3`** | **`3`** | **`0` cờ 6 luật mới!** Bổ sung `#6937` Car `44,3 m` (`E5`) + hạ trần `#6768` (`E3`); `3` cờ `R_DAY` đều là false alarm |
| **`r2_L1..L3_K2.csv` (chốt v1 Vòng 3)** | **`235`** | **`9`** | **`13`** | **`0` cờ lỗi thật!** `9` `R_DAY` giả trên vỉa hè/bụi cây (`L1: 5`, `L3: 4`) + `4` `R_YAW_PCA` giả 1 mặt cản (`L2`); `R_DAY_STRICT`, `R_HEADROOM`, `R_CLASS_SIZE_CONFLICT`, `R_NON_GROUND_PTS`, `R_DUP_IOU` đều **`0` cờ** |

> **Chốt kết quả đánh giá toàn nhóm (`scripts/script_eval.py`):**
> - **Vòng 2 (`--round 1`, `88` dòng `audit_log_r1.csv` = `83` so được + `5 E5` ngoài mẫu):** `checks.py` phát `47` cờ, khớp **`20/83 = 24,1%` Recall**, **`20/47 = 42,6%` Precision tối thiểu** (riêng `6` luật mới đạt **`20/33 = 60,6%`**; `R_DAY_STRICT` đạt **`10/11 = 90,9%`**, `R_CLASS_SIZE_CONFLICT` **`4/6 = 66,7%`**, `R_HEADROOM` **`5/8 = 62,5%`**, `R_NON_GROUND_PTS` **`1/1 = 100%`**).
> - **Vòng 3 Có Cổng QC (`--round 2`, `15` dòng `audit_log_r2.csv` = `13` so được + `2 E5` ngoài mẫu):** `checks.py` phát `28` cờ trên `6` snapshot tiền sửa `T/K1`, khớp **`1/13 = 7,7%` Recall**, **`1/28 = 3,6%` Precision tối thiểu** (`R_HEADROOM` bắt đúng `s04f41 #6912` `1/2 = 50%`, giúp `K2` xử lý dứt điểm `co_bi_script_co=co`; `R_DAY_STRICT`, `R_CLASS_SIZE_CONFLICT`, `R_NON_GROUND_PTS`, `R_DUP_IOU` đều **`0/0` (`null`)** vì Cổng QC ở bước `T` đã chặn sạch lỗi trước khi chuyển `K1`).

---

## 6. Lệnh tái hiện toàn nhóm (đã chạy khóa số liệu)

```powershell
python -X utf8 -B scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf Data-VF --round 1 --out local/script_eval_r1.json
python -X utf8 -B scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf Data-VF --round 2 --flags-out local/flags_eval_r2.csv --out local/script_eval_r2.json
```
