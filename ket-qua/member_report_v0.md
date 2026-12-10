# Báo cáo Điểm yếu, Hành động & Mục tiêu Vòng 3 (`member_report_v0.md`)

- **Nhóm:** `03096-vtv24h` (`K5-L23`)
- **Phụ trách tổng hợp (Audit Lead):** Bùi Thảo Linh (`Linh`, `2A202603093`)
- **Nguồn số liệu:** [`audit_log_self.csv`](audit_log_self.csv) (`198` dòng Self-Review cả 3 thành viên), [`audit_log_r1.csv`](audit_log_r1.csv) (**`111` dòng kiểm chéo Vòng 2** đầy đủ cả `L1, L2, L3` × `K1, K2`), và [`audit_report_r1.json`](audit_report_r1.json) xuất trực tiếp từ `scripts/audit_report.py`.
- **Trạng thái dữ liệu:** Đã khóa **100% Vòng 1–2** cho cả 3 phần việc **`L1` (`T → K1 → K2`)**, **`L2` (`T → K1 → K2`)**, và **`L3` (`T → K1 → K2`)**, đạt xanh `python -m labkit --checkpoint round-1` (báo cáo phản hồi kỹ thuật, không xếp hạng cá nhân).

---

## 1. Tổng hợp lỗi theo Tác giả (`T`) & Người kiểm (`K1`)

### 1.1 Lỗi tồn sau kiểm chéo theo Tác giả (`audit_report_r1.json` → `loi_tac_gia`, ghi chú thêm `PL`)

| Tác giả (`T`) | Phần việc | Số hộp `≤ 50 m` | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng lỗi (`T`) | Mật độ `T` (lỗi / 10 hộp) | Phạm vi hiện có |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Dang` | `L1` | `79` | `0` | `13` | `16` | `4` | `0` | `0` | `0` | `15` | **`48`** | **`6,08`** | Hoàn tất `K1 (Hai)` + `K2 (Linh)` |
| `Hai` | `L2` | `73` | `0` | `3` | `2` | `2` | `0` | `1` | `0` | `8` | **`16`** | **`2,19`** | Hoàn tất `K1 (Linh)` + `K2 (Dang)` |
| `Linh` | `L3` | `75` | `0` *(+4 PL)* | `6` *(+1 PL)* | `2` *(+1 PL)* | `0` *(+1 PL)* | `9` | `0` | `0` | `21` | **`38`** *(45 cả PL)* | **`5,07`** *(6,00 cả PL)* | Hoàn tất `K1 (Dang)` + `K2 (Hai)` |

### 1.2 Lỗi bỏ lọt (`luot = 3`, `nguon_loi ∈ {T, PL}`) & Lỗi gây thêm (`nguon_loi = K1`)

| Người kiểm (`K1`) | Phần kiểm | Số hộp `≤ 50 m` | `E1` | `E2` | `E3` | `E4` | `E5` | `E8` | Tổng bỏ lọt | Mật độ bỏ lọt / 10 hộp | Gây thêm (`nguon_loi = K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Hai` | `L1` | `79` | `0` | `4` | `4` | `0` | `0` | `5` | **`13`** | **`1,65`** | **`0`** (`0/25` hộp đã chỉnh) |
| `Linh` | `L2` | `72` *(sau K1)* | `0` | `2` | `1` | `0` | `0` | `3` | **`6`** | **`0,83`** | **`0`** (`0/8` chỉnh+xóa ở K1) |
| `Dang` | `L3` | `79` *(sau K1)* | `4` | `2` | `2` | `1` | `5` | `9` | **`23`** | **`2,91`** | **`2`** (`2 E8` trên `#6848, #6850` mới thêm ở K1) |

### 1.3 So sánh cơ cấu lỗi từ Self-Review (`audit_log_self.csv`)

| Thành viên | Phần việc | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng tự sửa | Tỷ trọng `E2 + E3` | Tỷ trọng `E8` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Dang` | `L1` | `1` | `18` | `17` | `2` | `0` | `0` | `0` | `5` | `43` | `81,4%` (`35/43`) | `11,6%` (`5/43`) |
| `Hai` | `L2` | `4` | `31` | `23` | `2` | `2` | `0` | `0` | `21` | `83` | `65,1%` (`54/83`) | `25,3%` (`21/83`) |
| `Linh` | `L3` | `0` | `27` | `27` | `1` | `1` | `0` | `1` | `15` | `72` | `75,0%` (`54/72`) | `20,8%` (`15/72`) |
| **Toàn nhóm** | **18 frame** | **`5`** | **`76`** | **`67`** | **`5`** | **`3`** | **`0`** | **`1`** | **`41`** | **`198`** | **`72,2%` (`143/198`)** | **`20,7%` (`41/198`)** |

---

## 2. Phân tích Điểm yếu, Hành động đo được & Mục tiêu Vòng 3 (theo `RUBRIC.md`)

Mọi chỉ số theo dõi được cố định đơn vị **số lỗi / 10 hộp** để đo cùng công thức ở Vòng 3 (`member_report_v1.md`):
$$\text{Tỷ lệ đạt} = \text{clip}\left(\frac{\text{Số Vòng 3} - \text{Số Vòng 2}}{\text{Mục tiêu} - \text{Số Vòng 2}},\, 0,\, 1\right)$$

### 2.1 Vũ Văn Đằng (`Dang` · `2A202603046` · `L1`)
- **Điểm yếu có số liệu:**
  1. Hình học đáy & kích thước (`E2 + E3`): còn **`29/48` (`60,4%`)** tổng lỗi sau K2 trên `79` hộp `L1` (**`3,67` lỗi `E2+E3` / 10 hộp**: `13 E2` + `16 E3`), tập trung vào nhóm hộp `Pedestrian` thừa nóc (`#6464, #6465, #6479–#6481`) và `Car` lơ lửng cận biên `+0,15..+0,20 m` (`#3391, #3396, #3410`) mà `checks_starter.py` (`> 0,30 m`) không báo.
  2. Thuộc tính che khuất (`E8`): **`15/48` (`31,3%`)** tổng lỗi (`1,90` lỗi / 10 hộp), chủ yếu trên các xe đi nối đuôi ở `cam09` và xe sau dải cây/rào (`#3396, #3418, #3420, #3434, #3450`).
  3. Ranh giới `Car/Truck` (`E4`): `4` ca (`#6491, #6500, #6506, #6514`), đều liên quan xe van chở hàng thùng kín không cửa kính sau.
  4. Khi làm `K1` trên `L3` (chốt sau `K2 = Hai`): bỏ lọt **`23` lỗi / `79` hộp bàn giao (`2,91` lỗi bỏ lọt / 10 hộp)** — nổi bật `4 E1` ngược đầu `180°` tồn từ `r0_L3` (`s01f59 #6701, #6705, #6706, #6707`), `1` xe van/cứu thương cao `2,45 m` (`s01f59 #6709`, `E2+E3+E4`), `5 E5` xe nối đuôi (`4` ca `≤ 30 m`) và `9 E8`; phát sinh **`2` lỗi gây thêm (`nguon_loi = K1`)** do đặt `occluded=0` trên `2/4` hộp `E5` mới thêm (`s01f59 #6848, #6850`).
- **Hành động đo được ở Vòng 3:**
  - Chạy bắt buộc `python ket-qua/checks.py ket-qua/snapshots/r2_L1_T.csv --data-vf Data-VF` trước khi bàn giao cho `K1` (`Linh`), hạ sạch `100%` cờ `R_DAY_STRICT` (`≤ 0,15 m`), `R_HEADROOM` (`≤ 0,38 m`) và `R_CLASS_SIZE_CONFLICT`.
  - Khi làm `K1 (L2)` và `K2 (L3)`: kiểm đèn pha vs đèn hậu theo từng làn cho `100%` hộp (chặn `E1` ngược `180°`) và mở riêng `cam09` + `cam01` rà cột `occluded ≥ 20%` (`R-03096-05`) kể cả các hộp `E5` mới thêm.
- **Chỉ số theo dõi & Mục tiêu Vòng 3:**
  - Chỉ số: **Mật độ lỗi `E2 + E3` / 10 hộp trên `L1` sau `K2`**.
  - Số Vòng 2: **`3,67` lỗi / 10 hộp** (`29/79`).
  - Mục tiêu Vòng 3: **`≤ 1,50` lỗi / 10 hộp** (giảm `≥ 59%`, tương đương `≤ 11` lỗi trên `79` hộp).

### 2.2 Đinh Hồng Hải (`Hai` · `2A202603096` · `L2`)
- **Điểm yếu có số liệu:**
  1. Khi làm `K1` trên `L1`: bỏ lọt **`13` lỗi** (`1,65` lỗi bỏ lọt / 10 hộp trên `79` hộp `L1`), gồm `5 E8` (xe khuất trên `cam09`), `4 E2` (trong đó `#3410` lệch `+0,168 m` bị `R_DAY_STRICT` cờ nhưng chưa sửa trước khi lưu `r1_L1_K1`, và `3` ca cận biên `#3391, #3396, #3400`), và `4 E3` (`#3412` bị `R_HEADROOM` cờ). Điểm mạnh: **`0` lỗi gây thêm (`nguon_loi = K1`)** trên toàn bộ `25` hộp đã chỉnh.
  2. Khi làm `T` trên `L2` (chốt sau `K1 = Linh` & `K2 = Dang`): có **`16` lỗi / `73` hộp ban đầu (`2,19` lỗi / 10 hộp)** — gồm `8 E8` (`5` do `K1`, `3` do `K2` bổ sung ở `cam01/05/09`), `3 E2` (`#3320` + `#3301 Bus` + `#3309 Car`), `2 E3` (`#3320` + `#3301 Bus` dư `+0,27 m`), `2 E4` (`#3302, #3366`) và `1 E6` (`#3311`).
- **Hành động đo được ở Vòng 3:**
  - Khi làm `K1` (`L3`) và `K2` (`L1`): chạy cổng QC `checks.py` **trước khi xuất snapshot K1/K2**, không để lọt bất kỳ cờ `R_DAY_STRICT` hay `R_HEADROOM` thật nào.
  - Bổ sung bước rà `cam09` và hàng rào vàng/trắng cho 100% xe làn ngược chiều để giảm bỏ lọt `E8`.
- **Chỉ số theo dõi & Mục tiêu Vòng 3:**
  - Chỉ số: **Mật độ lỗi bị bỏ lọt khi làm `K1` / 10 hộp** (đo từ `audit_report.py` → `loi_con_ton_sau_k1`).
  - Số Vòng 2: **`1,65` lỗi bỏ lọt / 10 hộp** (`13/79` trên `L1`).
  - Mục tiêu Vòng 3: **`≤ 0,70` lỗi bỏ lọt / 10 hộp** (giảm `≥ 58%`, tương đương `≤ 5` lỗi trên `75` hộp `L3`).

### 2.3 Bùi Thảo Linh (`Linh` · `2A202603093` · `L3`)
- **Điểm yếu có số liệu (chốt đủ sau `L3 K1 = Dang` + `L3 K2 = Hai` & `L2 K1 / L1 K2`):**
  1. Ở Self-Review `L3` (`r0_L3 → r1_L3_T`), lỗi `E2 + E3` chiếm `54/72` (`75,0%`); sau đủ **`K1 (Dang)` + `K2 (Hai)`**, `L3` ghi nhận **`38` lỗi `nguon_loi = T` (`5,07` lỗi `T` / 10 hộp trên `75` hộp ban đầu)** gồm `21 E8`, `9 E5` (`4` người đi bộ rìa vạch qua đường + `5` xe nối đuôi có `4` ca `≤ 30 m`), `6 E2`, `2 E3` — cùng **`7` lỗi tồn từ pre-label (`nguon_loi = PL`)** gồm `4 E1` ngược đầu `180°` ở `s01f59` (`#6701, #6705, #6706, #6707`) và `s01f59 #6709` (`E2+E3+E4`).
  2. Điểm mạnh khi làm kiểm chéo `L2 K1` & `L1 K2`: hạ `R_DAY_STRICT`/`R_CLASS_SIZE_CONFLICT`/`R_PTS` về **`0` cờ**, chỉ bỏ lọt **`6` lỗi / `72` hộp (`0,83` lỗi bỏ lọt / 10 hộp)** sau `K2 = Dang` (`2 E2`, `1 E3`, `3 E8`) và **`0` lỗi gây thêm (`0/8` hộp sửa/xóa)**.
- **Hành động đo được ở Vòng 3:**
  - Duy trì cổng QC `checks.py` bắt buộc (`0` cờ lỗi thật ở cả 6 luật mới) trước khi lưu cả 3 lượt `r2_L3_T`, `r2_L1_K1` và `r2_L2_K2`.
  - Kiểm bắt buộc **đèn pha vs đèn hậu theo chiều làn** cho 100% hộp (chặn `E1` ngược `180°` từ pre-label), quét cụm điểm `≤ 50 m` cả xe nối đuôi lẫn rìa vỉa hè cho `E5`, và bật `occluded ≥ 20%` sau xe trước/hàng rào.
- **Chỉ số theo dõi & Mục tiêu Vòng 3:**
  - Chỉ số: **Mật độ lỗi `T` / 10 hộp trên `L3` sau `K2`** (và song song theo dõi mật độ lỗi bỏ lọt khi làm `K1`).
  - Số Vòng 2 (đã chốt đủ K2): **`5,07` lỗi `T` / 10 hộp** (`38/75`; tính cả `PL` là `6,00` / 10 hộp); khi làm `K1 (L2)` đạt **`0,83` lỗi bỏ lọt / 10 hộp** (`6/72`).
  - Mục tiêu Vòng 3: **`≤ 1,50` lỗi `T` / 10 hộp** sau `K2` trên `L3` (giảm `≥ 70%`) và **`≤ 0,70` lỗi bỏ lọt / 10 hộp** khi làm `K1`.

---

## 3. Tóm tắt Bảng Chốt nhanh trước Vòng 3

| Thành viên | Vai Vòng 3 (`schedule_r2.csv`) | Chỉ số đo thống nhất | Số Vòng 2 | Mục tiêu Vòng 3 | Cổng kiểm bắt buộc |
| --- | --- | --- | ---: | ---: | --- |
| `Dang` (`2A202603046`) | `T (L1)`, `K1 (L2)`, `K2 (L3)` | Lỗi `E2+E3` / 10 hộp (`L1` sau `K2`) | `3,67` | `≤ 1,50` | `checks.py` (0 cờ thật) + rà `E1` làn & `E8` |
| `Hai` (`2A202603096`) | `T (L2)`, `K1 (L3)`, `K2 (L1)` | Lỗi bỏ lọt `K1` / 10 hộp | `1,65` | `≤ 0,70` | Chạy `checks.py` trước khi lưu `K1` |
| `Linh` (`2A202603093`) | `T (L3)`, `K1 (L1)`, `K2 (L2)` | Lỗi `T` (`L3` sau `K2`) / 10 hộp | `5,07` *(K1 L2: `0,83`)* | `≤ 1,50` (`T`) / `≤ 0,70` (`K1`) | `checks.py` (0 cờ 6 luật) + rà `E1` làn & `E5` |
