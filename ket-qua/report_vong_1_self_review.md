# Report Vòng 1 · Tự Review Chính Mình (Self-Review)

- **Nhóm:** `03096-vtv24h` (`K5-L23`) · **Nguồn frame:** `15 frame Day 14 (D14-A/B) + 3 frame Day 13 (D13)` · **SHA256:** `9be02ac13ac85ea0546717214eef43633bb6af1a3f619443b1a707e4cd61e6ec`
- **Mục tiêu Vòng 1:** Mỗi tác giả rà soát lại bộ nhãn nền `r0_L<n>.csv` (kế thừa từ các task Day 13/14 trên CVAT của `Dang`, vốn chưa qua rà theo chuẩn siết chặt của Day 24 và có thể còn sót đối tượng/lỗi đáy-kích thước) theo [guideline_v0.md](guideline_v0.md), **tự review lại 100% 6 frame của mình** qua 4 view LiDAR + 7 camera + `checks_starter.py`, ghi các lỗi tự phát hiện vào [audit_log_self.csv](audit_log_self.csv) và khóa snapshot `r1_L<n>_T.csv` trước khi chuyển sang Vòng 2 (kiểm chéo `K1`).

---

## 1. Phân công Vòng 1 (Tác giả tự kiểm chính mình)

| Phần việc | Thành viên (`Bí danh` · `MSSV`) | 6 frame được giao | Đầu vào | Đầu ra bắt buộc sau Self-Review |
| --- | --- | --- | --- | --- |
| `L1` | Vũ Văn Đằng (`Dang` · `2A202603046`) | `s01f02 s02f01 s03f08 s04f41 s05f35 s05f19` | `r0_L1.csv` | `snapshots/r1_L1_T.csv` + các dòng `L1` trong `audit_log_self.csv` |
| `L2` | Đinh Hồng Hải (`Hai` · `2A202603096`) | `s01f20 s01f33 s02f28 s03f32 s04f08 s05f43` | `r0_L2.csv` | `snapshots/r1_L2_T.csv` + các dòng `L2` trong `audit_log_self.csv` |
| `L3` | Bùi Thảo Linh (`Linh` · `2A202603093`) | `s01f59 s02f55 s03f16 s03f51 s04f28 s04f53` | `r0_L3.csv` | `snapshots/r1_L3_T.csv` + các dòng `L3` trong `audit_log_self.csv` |

---

## 2. Kiểm kê dữ liệu thật & Cảnh báo bẫy (Đã kiểm tra trực tiếp trên `Data-VF`)

Các thông số điểm LiDAR (`total`, `in_50m`, `z_p5`) được đo trực tiếp từ file `.bin`, cùng số hộp `r0` lấy từ Day 13/14 và cờ `checks_starter.py` ghi nhận ngay ở đầu vào:

| Phần việc | Frame | Nguồn `r0` | Tổng điểm LiDAR | Điểm `≤ 50 m` | `z_p5` (m) | Hộp `r0` (≤50m) & Cờ starter | Đối tượng & Bẫy cần lưu ý khi Self-Review (quan sát từ `cam01–cam09` + BEV) |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| `L1` (`Dang`) | `s01f02` | `D14-B` | 63.959 | 53.417 | -1,82 | 30 (30) · 9 cờ (`6 E2, 3 E3`) | Ngã tư đông: đủ 5 lớp (`15 Car, 9 Ped, 4 Cyc, 1 Truck, 1 Bus`); rà hộp `Truck/Car` sát xe trắng `cam01/03`, `Pedestrian` & `Cyclist` trên `cam05/07/08/09` |
| `L1` (`Dang`) | `s02f01` | `D14-B` | 60.864 | 57.237 | -1,78 | 7 (7) · 0 cờ | `Bus` lớn sát mép trái (`cam01/03/05/06`), `5 Car`, `1 Truck` xa (`cam09`); kiểm tra `Cyclist` chạy làn phải trên `cam03` xem có sót `E5` |
| `L1` (`Dang`) | `s03f08` | `D14-B` | 66.325 | 64.436 | -1,76 | 14 (14) · 5 cờ (`4 E2, 1 E3`) | **Bẫy `Car/Truck`**: van chở hàng trắng (`cam01/03`) + tải nhỏ phía trước; `2 Cyclist` vỉa hè phải (`cam01/07`); rà 4 hộp bị cờ `E2` |
| `L1` (`Dang`) | `s04f41` | `D14-A` | 61.397 | 56.359 | -1,97 | 12 (9) · 1 cờ (`E2`) | Sedan đỏ phía trước (`cam01/03`), SUV trắng sát hông (`cam07/08`); kiểm tra hộp `Cyclist` (`5369`, cờ `E2`) gần xe đỏ và các xe xa `cam05` |
| `L1` (`Dang`) | `s05f35` | `D14-A` | 68.300 | 65.562 | -1,76 | 8 (6) · 1 cờ (`E3`) | **Bẫy `Car/Truck/Bus` (`ĐX-02`)**: 2 hộp gắn `Bus` trên xe van/minibus (`cam03/05/09`, cờ `E3` ở `5374`); kiểm tra cả xe phía sau `cam08/09` |
| `L1` (`Dang`) | `s05f19` | `D13` | 68.251 | 66.330 | -1,75 | 13 (13) · 10 cờ (`6 E2, 4 E3`) | Nhãn Day 13 nhiều lỗi đáy & kích thước: 2 `Truck` phía sau (`cam05/09`) bị cờ `E2+E3`, SUV đen sau bụi cây trái (`cam01`), `Pedestrian` `E2+E3` |
| `L2` (`Hai`) | `s01f20` | `D14-A` | 66.257 | 62.767 | -1,83 | 14 (14) · 3 cờ (`2 E2, 1 E6`) | Sedan trắng cắt sát mép trái (`cam01/05/06`), `Bus` trái, `Pedestrian` sau bụi cây (`cam07/08`), hộp `5296` bị cờ `E6` `<5` điểm |
| `L2` (`Hai`) | `s01f33` | `D14-B` | 66.215 | 61.696 | -1,79 | 6 (6) · 2 cờ (`1 E2, 1 E6`) | **Bẫy xe đạp dựng trống**: dãy hàng chục xe đạp vàng/xanh vỉa hè (`cam01/07/08`), `Pedestrian` `5542` bị cờ `E2+E6` tại góc vỉa hè |
| `L2` (`Hai`) | `s02f28` | `D14-B` | 68.249 | 64.379 | -1,90 | 9 (9) · 1 cờ (`E3`) | Đường hai chiều qua hàng rào trắng, `9 Car`, rà hướng `yaw` xe ngược chiều và hộp bị cờ `E3` (`5548`) |
| `L2` (`Hai`) | `s03f32` | `D14-B` | 66.845 | 62.367 | -1,76 | 5 (5) · 1 cờ (`E3`) | Frame thưa (`5` hộp): SUV trắng mép phải (`cam01/07`), `Cyclist` + `Pedestrian` (`cam03`), `Bus` tại trạm phía sau (`cam08/09`); rà kỹ `E5` |
| `L2` (`Hai`) | `s04f08` | `D14-B` | 62.588 | 58.077 | -1,84 | 17 (17) · 4 cờ (`3 E2, 1 E3`) | MPV đen mép phải (`cam08/09`), `Bus` + `Truck` làn ngược chiều qua rào vàng (`cam05/06/09`); rà kích thước `Bus` (`5560`) & đáy 3 `Car` |
| `L2` (`Hai`) | `s05f43` | `D13` | 62.279 | 48.887 | -1,98 | 22 (20) · 21 cờ (`9 E2, 12 E3`) | **Trọng điểm lỗi Day 13**: van xanh (`Car`?), xe tải ben xanh lá (`Truck`), minibus trắng (`Bus`?), cụm hộp chồng/lệch quanh xe đỏ `cam05/06/09` |
| `L3` (`Linh`) | `s01f59` | `D14-B` | 65.604 | 61.373 | -1,80 | 18 (18) · 2 cờ (`2 E2`) | Giao lộ nhiều `Car` + sedan trắng sát trái (`cam05/06`) + **hàng xe đạp dựng trống vỉa hè phải** (`cam01/07`) + `Cyclist/Pedestrian` |
| `L3` (`Linh`) | `s02f55` | `D14-B` | 69.865 | 67.364 | -2,07 | 8 (7) · 1 cờ (`E2`) | Xe chạy qua dải phân cách trắng (`cam01/05/06`), ít vật thể; rà xe bị cây/rào che và `1` cờ `E2` (`5440`) |
| `L3` (`Linh`) | `s03f16` | `D13` | 65.731 | 63.189 | -1,69 | 17 (17) · 7 cờ (`4 E2, 2 E3, 1 E6`) | **Đa bẫy**: `Truck` thùng hở sát trái (`cam05/06`), minivan bạc phía sau (`cam09` đang gắn `Car`), đám đông `Pedestrian/Cyclist` (`cam01/03/07`) |
| `L3` (`Linh`) | `s03f51` | `D14-B` | 66.290 | 62.284 | -1,77 | 9 (8) · 1 cờ (`E2`) | `Bus` xa làn trái (`cam01/03/06`), `Cyclist` sau hàng rào trắng bên phải (`cam07/08`), Audi trắng phía sau (`cam09`) |
| `L3` (`Linh`) | `s04f28` | `D14-B` | 60.173 | 54.911 | -1,76 | 15 (15) · 2 cờ (`2 E2`) | `Bus` ngược chiều (`cam01/03/06`), nhiều `Car` dọc rào vàng (`cam05/06`), xe máy (`Cyclist`) phía sau (`cam08/09`) |
| `L3` (`Linh`) | `s04f53` | `D14-B` | 61.264 | 56.823 | -1,80 | 9 (9) · 1 cờ (`E2`) | SUV trắng mép phải (`cam07/08`), sedan đỏ (`cam01/03`), **bảo vệ mặc áo phản quang đứng ở cổng phải `cam07`** (kiểm tra `E5` nếu trong 50 m) |

---

## 3. Checklist bắt buộc khi Tự Review (trước khi xuất `r1_L<n>_T.csv`)

1. **Hướng đầu (`R-03096-01`):** Đối chiếu ảnh camera (`cam01/03/05–09`) cho mọi xe đang đỗ, quay đầu, xe van/tải hai đầu gần vuông — bảo đảm mũi tên chỉ đúng đầu vật lý (`sai số ≤ 15°`).
2. **Đáy hộp (`R-03096-03`):** Kiểm view `Side`, hạ **cả khối hộp** sát mặt tiếp xúc (`|z_đáy − z_nền| ≤ 0,15 m`).
3. **Kích thước & Tâm (`R-03096-04`, `R-03096-07`):** Kiểm view `Top` & `Front`, ôm sát cụm điểm, không nhầm `Car` vs `Truck` ở các xe van/minivan/tải nhỏ.
4. **Xe hai bánh & Ca mơ hồ (`R-03096-02`, Mục 2 Guideline v0):** Loại bỏ hộp ma trên xe đạp/xe máy dựng trống (`s01f33, s01f59, s03f16...`) nếu có. Với mọi ca khó, gắn rõ nhãn quyết định trong cột `ghi_chu` của nhật ký: `allow_guess` (che khuất rõ lớp / hướng Pedestrian xa), `need_review` (cắt mép `cam01` / che khuất `1–4` điểm / người đứng cạnh xe đạp / van mờ), `E9_pending` (dắt xe đạp `ĐX-01` / minibus `ĐX-02`), hoặc `low_lidar_skip` (`0` điểm LiDAR `> 35 m`).
5. **Chạy kiểm tự động trước khi bàn giao:**
   ```sh
   python scripts/checks_starter.py ket-qua/snapshots/r1_L<n>_T.csv --data-vf Data-VF
   python scripts/prelabel.py cost ket-qua/snapshots/r0_L<n>.csv ket-qua/snapshots/r1_L<n>_T.csv
   ```

---

## 4. Kết quả Tự Review Vòng 1 (Điền số liệu thật sau khi hoàn thành CVAT trên từng máy)

### 4.1 Thống kê sửa đổi từ Pre-label (`r0_L<n>` → `r1_L<n>_T`)

| Phần việc | Tác giả (Self) | Hộp `r0` | Hộp `r1_T` | Kept | Edited | Deleted | Added | Chi phí sửa | Tiết kiệm | Cờ `checks_starter.py` còn lại |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `L1` | `Dang` | `84` (79 ≤50m) | `84` (79 ≤50m) | `67` | `15` *(22 hộp tinh chỉnh; `#6539, #6545` tính 2 del + 2 add trong `prelabel cost`)* | `2` | `2` | `10.1` | `88,0%` | `4` (giảm từ `26`; 4 cờ còn lại đều là false alarm) |
| `L2` | `Hai` | `73` (71 ≤50m) | `75` (73 ≤50m) | `32` | `36` *(46 hộp tinh chỉnh + thêm 2 xe `E5`; 5 hộp thu gọn mạnh ở `s05f43` tính 5 del + 5 add trong `prelabel cost`)* | `5` | `7` | `26.5` | `64,7%` | `1` (giảm từ `32`; chỉ còn `#3311` `s01f33` `need_review`) |
| `L3` | `Linh` | `76` (74 ≤50m) | `77` (75 ≤50m) | `57` | `17` *(35 hộp tinh chỉnh + thêm 1 `Pedestrian E5` `#6697`; `#6658` nới cỡ & `#6662` dời tâm 0,76 m tính 2 del + 2 add trong `prelabel cost`)* | `2` | `3` | `12.1` | `84,3%` | `2` (giảm từ `14`; 2 cờ `R_DAY` còn lại đều là false alarm bụi cây giữa đường `#6629, #6671`) |
| **Tổng** | **3 thành viên** | **`233`** (224 ≤50m) | **`236`** (227 ≤50m) | **`156`** | **`68`** *(103 hộp tinh chỉnh + 3 `E5`)* | **`9`** | **`12`** | **`48.7`** | **`79,4%`** | **`7`** (giảm từ `72`, **`-90,3%`**; `6/7` là false alarm `R_DAY` + `1` ca `need_review`) |

### 4.2 Bảng lỗi tự phát hiện & tự sửa trong Self-Review (từ `audit_log_self.csv`)

| Thành viên | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | `E9` | Tổng lỗi tự bắt | Ca mơ hồ bàn giao cho `K1` lưu ý |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Dang` (`L1`) | `1` | `18` | `17` | `2` | `0` | `0` | `0` | `5` | `0` | `43` (22 hộp) | Đã xử lý sạch toàn bộ lỗi thực trong `24` cờ `E2/E3`; chỉ giữ nguyên `4` cờ false alarm đã xác minh cho `K1` (`Hai`) đối chiếu: `s01f02 #6466` (`ground_z` 5% dính nhiễu `-2,37 m`), `s01f02 #6487` (xe trước che đáy nên `ground_z` dính thân xe `-1,06 m`), `s03f08 #6505` (`Cyclist` trên làn xe đạp cao `-1,43 m`, cao hơn lòng đường `-1,73 m`), `s05f19 #6538` (SUV sau bụi hoa đổ `ground_z` `-0,74 m`, thân thực chạm mặt đường `-1,47 m`) |
| `Hai` (`L2`) | `4` | `31` | `23` | `2` | `2` | `0` | `0` | `21` | `0` | `83` (46 hộp + 2 `E5`) | Đã xử lý sạch toàn bộ `31/32` cờ starter (`0` cờ `R_DAY/R_SIZE`), sửa 3 ca ngược đầu `E1` nặng (`s01f20 #3299/#3307`, `s05f43 #3369`) + 1 lệch hướng (`s03f32 #3329`), thêm 2 xe thiếu `E5` (`s04f08` xe bạc sau `#3335`, `s05f43` xe xanh trước Bus `#3354`); bàn giao 2 ca `need_review` cho `K1` (`Linh`): `s01f33 #3311` (`Pedestrian` sau bồn hoa `26,3 m` chỉ còn 4 điểm `R_PTS`) và `s05f43 #3366` (van cao nóc đen `h=2,30 m`, ranh giới `Car/Truck`) |
| `Linh` (`L3`) | `0` | `27` | `27` | `1` | `1` | `0` | `1` | `15` | `0` | `72` (35 hộp + 1 `E5`) | Đã xử lý sạch **`45/47`** cờ của bộ 9 luật `checks.py` (`0` cờ từ 6 luật mới; giảm `14 → 2` cờ starter), bắt thêm `1` lỗi `E5` nặng `≤ 30 m` (`s04f53 #6697` bảo vệ áo phản quang tại cổng phải `cam07`, `d=12,0 m`, `170` điểm phi-mặt-đất), sửa `E4` (`s03f16 #6648` xe van giao hàng thùng kín `Car → Truck`), sửa `E7` lệch tâm `0,76 m` (`s03f16 #6662` từ `0 → 12` điểm). Bàn giao `K1` (`Dang`) lưu ý: 2 cờ giả `R_DAY` do bụi cây giữa đường (`s01f59 #6629`, `s03f51 #6671`) và 2 ca `need_review` người đứng sát dãy xe đạp vàng dựng trống (`s01f59 #6635, #6636`, liên quan `ĐX-01`) |

### 4.3 Kết luận chuyển giao sang Vòng 2
- **Trạng thái Vòng 1:** **Hoàn thành 100% cả 3 phần việc (`L1`, `L2`, `L3`)** trên 18 frame thật (`SHA256 = 9be02ac1...`): `Dang` (`r1_L1_T.csv`, `43` lỗi tự sửa), `Hai` (`r1_L2_T.csv`, `83` lỗi tự sửa), `Linh` (`r1_L3_T.csv`, `72` lỗi tự sửa; tổng cộng **`198` lỗi tự phát hiện & sửa** trong `audit_log_self.csv`, giảm cờ starter toàn nhóm từ `72 → 7`, `-90,3%`). Cả 3 snapshot `r1_L1_T`, `r1_L2_T`, `r1_L3_T` đã khóa và bàn giao sang Vòng 2 kiểm chéo (`schedule.csv`).
