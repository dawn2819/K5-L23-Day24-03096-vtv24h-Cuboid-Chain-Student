# Báo cáo Cải thiện Sau Vòng 3 (`member_report_v1.md`)

- **Nhóm:** `03096-vtv24h` (`K5-L23`) · **Lịch áp dụng:** [`schedule_r2.csv`](schedule_r2.csv) (`guideline_v1.md` + Cổng QC `checks.py`)
- **Nguồn số liệu đối chứng:** [`audit_log_r1.csv`](audit_log_r1.csv) (`88` dòng Vòng 2) & [`audit_report_r1.json`](audit_report_r1.json) so với [`audit_log_r2.csv`](audit_log_r2.csv) (`15` dòng Vòng 3) & [`audit_report_r2.json`](audit_report_r2.json), trên các snapshot `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv` (`244` tổng / `235` hộp `≤ 50 m`).
- **Ghi chú minh bạch vận hành:** Các lượt Vòng 1 & Vòng 2 (`L1 T/K1/K2`, `L2 T/K1/K2`, `L3 T/K1`) được `Hai` (`8a48204`), `Linh` (`aea1de2`) và `Dang` (`00acee4`) hoàn thành độc lập; các lượt cuối giờ trước hạn `23:59` (`L3 K2`, Vòng 3 từ sau `L1 T`, và `QC 5`) do `Dang` (`2A202603046` / `dawn2819`) chạy trực tiếp trên CVAT local `#51–#53` để khóa đủ hồ sơ nhóm (chi tiết đóng góp nằm trong lịch sử Git theo `RUBRIC.md`).

---

## 1. Bảng Tổng hợp Lỗi Tồn sau Kiểm chéo Vòng 3 (`audit_report_r2.json`)

### 1.1 Lỗi tác giả (`T`) Vòng 3 so với Vòng 2 (trên số hộp `≤ 50 m` bàn giao của phần việc)

| Tác giả (`T`) | Phần | Vòng 2 (`r1`, lỗi/hộp → mật độ) | Vòng 3 (`r2`, lỗi/hộp → mật độ) | Cơ cấu lỗi tồn Vòng 3 (`audit_log_r2.csv`) |
| --- | --- | ---: | ---: | --- |
| `Dang` | `L1` | `48 / 79` (**`6,08`** / 10 hộp) | **`7 / 80`** (**`0,88`** / 10 hộp) | `5 E2` (siết cận biên `0,09–0,13 m`), `1 E3` (`#6912`), `1 E8` (`#6925`); **`0 E4/E5/E6`** |
| `Hai` | `L2` | `16 / 73` (**`2,19`** / 10 hộp) | **`2 / 74`** *(+ `2 E5 PL`)* (**`0,27`** lỗi `T` / `0,54` gộp PL) | `1 E2` (`#6830`), `1 E8` (`#6809`), và `2 E5` có nguồn `PL` (`#6939, #6940` ở `44,3–45,6 m`) |
| `Linh` | `L3` | `24 / 75` (**`3,20`** / 10 hộp) | **`4 / 80`** (**`0,50`** / 10 hộp) | `4 E2` nhẹ (siết đáy `0,08–0,10 m`: `#6751, #6759, #6764, #6770`); **`0 E3/E4/E5/E8`** |
| **Toàn nhóm** | **18 frame** | **`88 / 227` (`3,88` / 10 hộp)** | **`15 / 234` (`0,64` / 10 hộp, `-83,5%`)** | Chú trọng siết hình học cận biên `≤ 0,13 m` và xóa sạch `E5/E8` còn sót trước QC 5 |

### 1.2 Lỗi bỏ lọt (`K1`, `luot = 3` & `nguon_loi ∈ {T, PL}`) và Lỗi gây thêm (`nguon_loi = K1`)

| Người kiểm (`K1`) | Phần Vòng 3 | Tổng bỏ lọt (`K1` bỏ, `K2` bắt) | Mật độ bỏ lọt / 10 hộp | Gây thêm (`nguon_loi = K1`) |
| --- | --- | ---: | ---: | ---: |
| `Linh` | `L1` (`80` hộp) | **`2`** (`#6860 E2`, `#6912 E3` có cờ `R_HEADROOM`) | **`0,25`** *(giảm từ `0,83` ở V2)* | **`0`** (`0/5` chỉnh ở `L1 K1`) |
| `Dang` | `L2` (`74` hộp) | **`1`** (`#6940 Cyclist E5` góc phải `44,3 m`, `nguon_loi=PL`) | **`0,14`** *(giảm từ `0,25` ở V2)* | **`0`** (`0/3` chỉnh+thêm ở `L2 K1`) |
| `Hai` | `L3` (`80` hộp) | **`1`** (`#6759 Car E2` siết đáy `+0,08 m`) | **`0,125`** *(giảm từ `1,65` ở V2)* | **`0`** (`0/3` chỉnh ở `L3 K1`) |

---

## 2. Mức đạt Mục tiêu Cải thiện theo Công thức `RUBRIC.md` (`7 điểm`)

$$\text{Tỷ lệ đạt} = \operatorname{clip}\left(\frac{\text{Số Vòng 3} - \text{Số Vòng 2}}{\text{Mục tiêu} - \text{Số Vòng 2}},\, 0,\, 1\right)$$

| Thành viên | Chỉ số theo dõi (đúng định nghĩa Vòng 2 → Vòng 3) | Số Vòng 2 | Mục tiêu | Số Vòng 3 thực tế | Phép tính tỷ lệ | Tỷ lệ đạt |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| **`Dang`** (`2A202603046`) | Mật độ lỗi **`E2 + E3` / 10 hộp** trên `L1` sau `K2` | **`3,67`** (`29/79`) | **`≤ 1,50`** | **`0,75`** (`6/80`: `5 E2 + 1 E3`) | `(0,75 − 3,67) / (1,50 − 3,67) = +1,346` → `clip = 1,00` | **`1,00` (`100%`)** |
| **`Hai`** (`2A202603096`) | Mật độ lỗi **bỏ lọt khi làm `K1` / 10 hộp** (`audit_report.py`) | **`1,65`** (`13/79` trên `L1`) | **`≤ 0,70`** | **`0,125`** (`1/80` trên `L3`) | `(0,125 − 1,65) / (0,70 − 1,65) = +1,605` → `clip = 1,00` | **`1,00` (`100%`)** |
| **`Linh`** (`2A202603093`) | Tổng mật độ lỗi **`T` / 10 hộp trên `L3` sau `K2`** *(phụ: bỏ lọt `K1`)* | **`3,20`** (`24/75`) *(K1: `0,83`)* | **`≤ 0,80`** *(K1: `≤ 0,70`)* | **`0,50`** (`4/80`) *(K1: `0,25`)* | `(0,50 − 3,20) / (0,80 − 3,20) = +1,125` → `clip = 1,00` | **`1,00` (`100%`)** |
| **Tổng điểm cải thiện nhóm** | **`7 × trung bình tỷ lệ 3 thành viên`** | — | — | — | `7 × (1,00 + 1,00 + 1,00) / 3` | **`7,00 / 7,00`** |

- **Lưu ý phân tích theo `RUBRIC.md`:** Cả 3 chỉ số trên đều vượt mục tiêu nhờ Cổng QC `ket-qua/checks.py` chặn 100% lỗi `R_DAY_STRICT`, `R_CLASS_SIZE_CONFLICT`, `R_NON_GROUND_PTS`, `R_DUP_IOU` ngay ở bước `T`, giúp lượt `K1`/`K2` tập trung vào lỗi `E5` khoảng xa (`35–46 m`), `E8` (`occluded`), và tinh chỉnh độ khít đáy `0,08–0,13 m`.

---

## 3. Hiệu suất Thực hành (`docs/lab-day24.html` §9.3)

| Chặng đo | Tổng cuboid / `≤ 50 m` / `≤ 30 m` | Thời gian gán & kiểm ước tính | Hiệu suất (cuboid `v1` / giờ) | Ghi chú |
| --- | ---: | ---: | ---: | --- |
| Bản nền `r0` | `233 / 224 / 138` | — | — | Kế thừa Day 13/14 (`15 D14 + 3 D13`) |
| Vòng 1+2 (`r1_K2`) | `240 / 231 / 139` | `~90` phút (3 lượt × 3 người) | `160` cuboid/giờ | Xử lý `198` Self + `88` Cross |
| Vòng 3 + QC 5 (`r2_K2` = `v1`) | **`244 / 235 / 139`** | **`~150` phút tổng cả 3 vòng** | **`(244 × 60) / 150 = 97,6` cuboid/giờ** | `≤ 30 m` giữ ổn định `138 → 139`; bổ sung `11` vật thật trong `30–50 m` (từ `86 → 96`) & xóa `1` hộp ma `#3311` |
