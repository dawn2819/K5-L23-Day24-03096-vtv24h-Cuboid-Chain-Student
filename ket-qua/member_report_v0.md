# Báo cáo Điểm yếu, Hành động & Mục tiêu Vòng 3 (`member_report_v0.md`)

- **Nhóm:** `03096-vtv24h` (`K5-L23`)
- **Phụ trách tổng hợp (Audit Lead):** Bùi Thảo Linh (`Linh`, `2A202603093`)
- **Nguồn số liệu:** [`audit_log_self.csv`](audit_log_self.csv) (`198` dòng Self-Review cả 3 thành viên), [`audit_log_r1.csv`](audit_log_r1.csv) (`58` dòng kiểm chéo Vòng 2 đã hoàn thành: `L1 K1`, `L1 K2`, `L2 K1`), và [`audit_report_r1.json`](audit_report_r1.json) xuất trực tiếp từ `scripts/audit_report.py`.
- **Trạng thái dữ liệu:** Đã khóa đầy đủ `L1` (`T → K1 → K2`), `L2` (`T → K1`) và `L3` (`T`). Sau khi `Dang` (`L3 K1`, `L2 K2`) và `Hai` (`L3 K2`) hoàn tất 3 lượt kiểm còn lại của Vòng 2, Audit Lead sẽ cập nhật bổ sung cột `L2 K2` và `L3 K1/K2` theo cùng công thức chuẩn bên dưới (không xếp hạng cá nhân).

---

## 1. Tổng hợp lỗi theo Tác giả (`T`) & Người kiểm (`K1`)

### 1.1 Lỗi tồn sau kiểm chéo theo Tác giả (`audit_report_r1.json` → `loi_tac_gia`)

| Tác giả (`T`) | Phần việc | Số hộp `≤ 50 m` | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng lỗi | Mật độ (lỗi / 10 hộp) | Phạm vi hiện có |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Dang` | `L1` | `79` | `0` | `13` | `16` | `4` | `0` | `0` | `0` | `15` | **`48`** | **`6,08`** | Hoàn tất `K1 (Hai)` + `K2 (Linh)` |
| `Hai` | `L2` | `73` | `0` | `1` | `1` | `2` | `0` | `1` | `0` | `5` | **`10`** | **`1,37`** | Sau `K1 (Linh)`; chờ `K2 (Dang)` |
| `Linh` | `L3` | `75` | — | — | — | — | — | — | — | — | _[Chờ `K1/K2`]_ | _[Chờ `K1/K2`]_ | Đã xong `r1_L3_T` (`72` lỗi tự rà ở Self-Review, `0` cờ 6 luật mới); chờ `K1 (Dang)` & `K2 (Hai)` |

### 1.2 Lỗi bỏ lọt (`luot = 3`, `nguon_loi ∈ {T, PL}`) & Lỗi gây thêm (`nguon_loi = K1`)

| Người kiểm (`K1`) | Phần kiểm | Số hộp `≤ 50 m` | `E2` bỏ lọt | `E3` bỏ lọt | `E8` bỏ lọt | Tổng bỏ lọt | Mật độ bỏ lọt / 10 hộp | Gây thêm (`nguon_loi = K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Hai` | `L1` | `79` | `4` | `4` | `5` | **`13`** | **`1,65`** | **`0`** (`0/25` hộp đã chỉnh) |
| `Linh` | `L2` | `73` | _[Chờ `K2=Dang`]_ | _[Chờ]_ | _[Chờ]_ | _[Chờ]_ | _[Chờ]_ | _[Chờ `K2=Dang`]_ |
| `Dang` | `L3` | `75` | _[Chờ `K1/K2`]_ | _[Chờ]_ | _[Chờ]_ | _[Chờ]_ | _[Chờ]_ | _[Chờ `K2=Hai`]_ |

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
- **Hành động đo được ở Vòng 3:**
  - Chạy bắt buộc `python ket-qua/checks.py ket-qua/snapshots/r2_L1_T.csv --data-vf Data-VF` trước khi bàn giao cho `K1` (`Linh`), hạ sạch `100%` cờ `R_DAY_STRICT` (`≤ 0,15 m`), `R_HEADROOM` (`≤ 0,38 m`) và `R_CLASS_SIZE_CONFLICT`.
  - Mở riêng `cam09` + `cam01` rà cột `occluded` theo ngưỡng cố định `≥ 20%` (`R-03096-05`) cho 100% hộp nối đuôi hoặc sau hàng rào.
- **Chỉ số theo dõi & Mục tiêu Vòng 3:**
  - Chỉ số: **Mật độ lỗi `E2 + E3` / 10 hộp trên `L1` sau `K2`**.
  - Số Vòng 2: **`3,67` lỗi / 10 hộp** (`29/79`).
  - Mục tiêu Vòng 3: **`≤ 1,50` lỗi / 10 hộp** (giảm `≥ 59%`, tương đương `≤ 11` lỗi trên `79` hộp).

### 2.2 Đinh Hồng Hải (`Hai` · `2A202603096` · `L2`)
- **Điểm yếu có số liệu:**
  1. Khi làm `K1` trên `L1`: bỏ lọt **`13` lỗi** (`1,65` lỗi bỏ lọt / 10 hộp trên `79` hộp `L1`), gồm `5 E8` (xe khuất trên `cam09`), `4 E2` (trong đó `#3410` lệch `+0,168 m` bị `R_DAY_STRICT` cờ nhưng chưa sửa trước khi lưu `r1_L1_K1`, và `3` ca cận biên `#3391, #3396, #3400`), và `4 E3` (`#3412` bị `R_HEADROOM` cờ). Điểm mạnh: **`0` lỗi gây thêm (`nguon_loi = K1`)** trên toàn bộ `25` hộp đã chỉnh.
  2. Khi làm `T` trên `L2` (sau `K1 = Linh`): chỉ còn **`10` lỗi / `73` hộp (`1,37` lỗi / 10 hộp)** — chủ yếu là `5 E8` (hàng rào/xe trước che), `2 E4` xe van nóc cao `h > 2,15 m` (`s01f20 #3302`, `s05f43 #3366`) và `1 E6` hộp `<5` điểm (`s01f33 #3311`, `0` điểm phi-mặt-đất).
- **Hành động đo được ở Vòng 3:**
  - Khi làm `K1` (`L3`) và `K2` (`L1`): chạy cổng QC `checks.py` **trước khi xuất snapshot K1/K2**, không để lọt bất kỳ cờ `R_DAY_STRICT` hay `R_HEADROOM` thật nào.
  - Bổ sung bước rà `cam09` và hàng rào vàng/trắng cho 100% xe làn ngược chiều để giảm bỏ lọt `E8`.
- **Chỉ số theo dõi & Mục tiêu Vòng 3:**
  - Chỉ số: **Mật độ lỗi bị bỏ lọt khi làm `K1` / 10 hộp** (đo từ `audit_report.py` → `loi_con_ton_sau_k1`).
  - Số Vòng 2: **`1,65` lỗi bỏ lọt / 10 hộp** (`13/79` trên `L1`).
  - Mục tiêu Vòng 3: **`≤ 0,70` lỗi bỏ lọt / 10 hộp** (giảm `≥ 58%`, tương đương `≤ 5` lỗi trên `75` hộp `L3`).

### 2.3 Bùi Thảo Linh (`Linh` · `2A202603093` · `L3`)
- **Điểm yếu có số liệu (từ Vòng 1 Self-Review `L3` & kiểm chéo `L2 K1 / L1 K2`):**
  1. Ở Self-Review `L3` (`r0_L3 → r1_L3_T`), lỗi `E2 + E3` chiếm **`54/72` (`75,0%`)** (`27 E2` + `27 E3`, mật độ **`7,20` lỗi / 10 hộp** trên `75` hộp) và `E8` chiếm **`15/72` (`20,8%`)** (`2,00` lỗi / 10 hộp); đồng thời phát hiện `1 E5` nặng `≤ 30 m` (`s04f53 #6697` bảo vệ tại cổng `cam07`, `d = 12,0 m`), `1 E4` (`s03f16 #6648` van giao hàng kín) và `1 E7` lệch tâm `0,76 m` (`s03f16 #6662`).
  2. Điểm mạnh khi làm kiểm chéo: chạy cổng QC 9 luật ngay ở `r1_L3_T` (`47 → 2` cờ, **`0` cờ trên 6 luật mới**), `r1_L2_K1` (`9 → 4` cờ, **`0` cờ starter**), `r1_L1_K2` (`7 → 5` cờ, **`0` cờ lỗi thật**). *(Chỉ số chính thức `L3` sau `K1 = Dang` & `K2 = Hai` và `L2 K1` bỏ lọt sau `K2 = Dang` sẽ được điền khóa ngay khi `Dang/Hai` hoàn tất 3 lượt còn lại của Vòng 2.)*
- **Hành động đo được ở Vòng 3:**
  - Duy trì cổng QC `checks.py` bắt buộc (`0` cờ lỗi thật ở cả 6 luật mới) trước khi lưu cả 3 lượt `r2_L3_T`, `r2_L1_K1` và `r2_L2_K2`.
  - Quét riêng nhóm đối tượng rìa/cổng trên `cam07/cam08` (`s04f53`, `s01f59`, `s03f16`) để không bỏ sót `E5` người đi bộ/xe đạp ở `≤ 30 m`, và kiểm chéo ngưỡng `occluded ≥ 20%` trên `cam01/cam09` cho 100% hộp.
- **Chỉ số theo dõi & Mục tiêu Vòng 3:**
  - Chỉ số: **Tổng mật độ lỗi `T` / 10 hộp trên `L3` sau `K2`** (và song song theo dõi mật độ lỗi bỏ lọt khi làm `K1` trên `L1`).
  - Mốc nền Vòng 1–2: nền Self-Review `L3` có `7,20` lỗi `E2+E3` / 10 hộp (đã hạ sạch về `0` cờ 6 luật mới ở `r1_L3_T`; chờ chốt chỉ số sau `K1=Dang` & `K2=Hai`).
  - Mục tiêu Vòng 3: **`≤ 0,80` lỗi / 10 hộp** sau `K2` trên `L3` (tương đương `≤ 6` lỗi / `75` hộp) và **`≤ 0,70` lỗi bỏ lọt / 10 hộp** khi làm `K1` trên `L1`.

---

## 3. Tóm tắt Bảng Chốt nhanh trước Vòng 3

| Thành viên | Vai Vòng 3 (`schedule_r2.csv`) | Chỉ số đo thống nhất | Số Vòng 2 | Mục tiêu Vòng 3 | Cổng kiểm bắt buộc |
| --- | --- | --- | ---: | ---: | --- |
| `Dang` (`2A202603046`) | `T (L1)`, `K1 (L2)`, `K2 (L3)` | Lỗi `E2+E3` / 10 hộp (`L1` sau `K2`) | `3,67` | `≤ 1,50` | `checks.py` (0 cờ thật) + rà `cam09` `E8` |
| `Hai` (`2A202603096`) | `T (L2)`, `K1 (L3)`, `K2 (L1)` | Lỗi bỏ lọt `K1` / 10 hộp | `1,65` | `≤ 0,70` | Chạy `checks.py` trước khi lưu `K1` |
| `Linh` (`2A202603093`) | `T (L3)`, `K1 (L1)`, `K2 (L2)` | Lỗi `T` / 10 hộp (`L3` sau `K2`) & bỏ lọt `K1` | _[Chờ `K1/K2` `L3`; nền Self `7,20`]_ | `≤ 0,80` (`T`) / `≤ 0,70` (`K1`) | `checks.py` (0 cờ 6 luật mới) + quét `E5` `cam07/08` |
