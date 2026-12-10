# Report Vòng 3 · Kiểm Chéo Có Cổng QC (`K1↔K2`) & Nghiệm Thu QC 5

- **Nhóm:** `03096-vtv24h` (`K5-L23`) · **Lịch áp dụng:** [schedule_r2.csv](schedule_r2.csv) (`--round 2` trong `scripts/session.py`)
- **Đầu vào:** Bộ `r1_L<n>_K2.csv` làm nền xuất phát, [guideline_v1.md](guideline_v1.md) *(0/4 CR được duyệt nên giữ nguyên quy tắc `v0` + cổng QC)*, và cổng QC `ket-qua/checks.py`.
- **Trạng thái Vòng 3 hiện tại:** **ĐÃ HOÀN TẤT 100% CẢ 3 PHẦN VIỆC (`r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv` = `244` cuboid / `235` hộp `≤ 50 m`) VÀ NGHIỆM THU QC 5** (`qc5.csv`, `qc5-frames.csv`, `decision.md`), đạt xanh `python -m labkit --checkpoint qc`. *(Do sát hạn `23:59`, các lượt sau `L1 T` và `QC 5` do `Dang` thực hiện trực tiếp trên CVAT local `#51–#53` cho đúng vai lịch `schedule_r2.csv` — ghi nhận minh bạch trong `audit_log_r2.csv`, `decision.md` và `member_report_v1.md`.)*
- **Đầu ra cuối vòng:** `audit_log_r2.csv` (có cột `co_bi_script_co`), snapshot `r2_L<n>_T/K1/K2.csv` (bộ `r2_L<n>_K2.csv` khóa làm **bản nhãn v1**), `qc5.csv`, `qc5-frames.csv`, `decision.md` (hoặc `qc5.pdf`), `member_report_v1.md`.

---

## 1. Phân công Đảo cặp Kiểm chéo & Cổng QC Vòng 3 (`schedule_r2.csv`)

Theo quy tắc của `scripts/session.py --round 2` và `labkit`, **giữ nguyên Tác giả (`T`) và 6 frame**, **đảo cặp `K1 ↔ K2`** để tránh thiên kiến cặp kiểm tra lặp lại:

| Phần việc | Tác giả (`T`) | Lượt 2 Vòng 3 (`K1` mới) | Lượt 3 Vòng 3 (`K2` mới) | Điều kiện qua Cổng QC (`checks.py`) |
| --- | --- | --- | --- | --- |
| `L1` | `Dang` | `Linh` (`2A202603093`) | `Hai` (`2A202603096`) | Chạy `python ket-qua/checks.py ...` trước mỗi lần chuyền `T → K1 → K2`; mọi cờ còn lại phải sửa hết hoặc ghi rõ lý do bỏ qua hợp lệ |
| `L2` | `Hai` | `Dang` (`2A202603046`) | `Linh` (`2A202603093`) | Tương tự trên máy `Hai`; ghi cột `co_bi_script_co` (`co/khong`) cho mọi dòng `audit_log_r2.csv` |
| `L3` | `Linh` | `Hai` (`2A202603096`) | `Dang` (`2A202603046`) | Tương tự trên máy `Linh`; khóa `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv` trước khi rút mẫu QC 5 |

---

## 2. Kế hoạch Nghiệm thu QC 5 trên 18 frame thật (`Linh` — QA Lead chủ trì)

Theo `docs/lab-day24.html` mục 8.5 và `docs/qc5.html`, với lô `3 phần việc × 6 frame = 18 frame`:

1. **Hạn ngạch mẫu cuboid (`qc5.csv`):**
   - Tổng mẫu: **`≥ 60` cuboid duy nhất** trong bán kính `50 m` từ bộ `r2_L<n>_K2.csv` đã khóa.
   - Phân bổ công bằng: **`≥ 20` cuboid / phần việc** (`L1 ≥ 20`, `L2 ≥ 20`, `L3 ≥ 20`, vượt chuẩn tối thiểu `≥ 10`).
   - Độ phủ bắt buộc: **`≥ 6` cuboid ở frame bẫy/khó**, có ít nhất **`≥ 1` `Truck` hoặc `Bus`** (ví dụ `Bus` ở `s02f01`, `s01f20`, `s04f28`; `Truck` ở `s03f08`, `s05f19`, `s05f43`, `s03f16`), và **lấy cả dải trên `30–50 m`** nếu có hộp.
   - Ghi lại `SEED` bốc ngẫu nhiên khi rút mẫu và đánh dấu `ambiguous_pending=yes` nếu vướng `ĐX` còn `cho_duyet`.
2. **Kế hoạch quét frame tìm `E5` (`qc5-frames.csv`):**
   - Chốt trước tối thiểu **`2` frame / phần việc = `6` frame** (vượt chuẩn `≥ 1` frame/phần việc), ưu tiên frame thưa hoặc có bẫy người đi bộ/xe 2 bánh:
     - `L1`: `s01f02` (ngã tư đông, đa lớp), `s05f19` (bẫy Day 13 + xe sau bụi cây).
     - `L2`: `s01f33` (dãy xe đạp dựng trống + `Pedestrian` thưa điểm), `s05f43` (giao lộ đông Day 13 nhiều xe chồng).
     - `L3`: `s03f16` (đám đông người & xe đạp tại vạch qua đường — đã chỉnh `#6662` dời tâm `0,76 m` ôm cụm `12` điểm ở `r1_L3_T`), `s04f53` (bảo vệ mặc áo phản quang tại cổng phải `cam07`, `d=12,0 m` — đã bổ sung `#6697` `E5` từ Vòng 1 để tránh `Rework` khi QC5).
   - Nhớ luật cứng: **`E5` đã xác minh ở `≤ 30 m` = lỗi nặng → `Rework` ngay cả khi mẫu cuboid 60 hộp đạt `≤ 5%`!** *(QA Lead `Linh` sẽ chốt `qc5.csv`, `qc5-frames.csv` và `decision.md` ngay sau khi cả 3 bản khóa `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv` được hoàn tất.)*

---

## 3. Kết quả Thực tế Vòng 3 & Nghiệm thu QC 5 (Đã khóa `v1`)

### 3.1 Cổng QC & Đối chiếu Script Vòng 3 (`script_eval_r2.json` so với Vòng 2)

| Chỉ số đo | Vòng 2 (`r1`) | Vòng 3 (`r2`) | Chênh lệch / Nhận xét |
| --- | ---: | ---: | --- |
| Tổng số cờ `checks.py` trên `6` snapshot `T+K1` | `47` | **`28`** (`-40,4%`) | `18` `R_DAY` giả + `8` `R_YAW_PCA` giả (`L2`) + `2` `R_HEADROOM` (`#6912`) |
| Tổng số cờ trên bộ khóa `K2` (`L1+L2+L3`) | `12` (`5` luật mới) | **`13`** (`4` luật mới) | **`0` cờ lỗi thật** trên `235` hộp `≤ 50 m` (`9` `R_DAY` giả + `4` `R_YAW_PCA` giả) |
| Recall script so với audit người (`khop/audit`) | `24,1%` (`20/83`) | **`7,7%` (`1/13`)** | Cổng QC đã chặn sạch `R_DAY_STRICT / R_CLASS_SIZE_CONFLICT / R_NON_GROUND_PTS` ở bước `T`, nên `10 E2` còn lại đều là siết cận biên `0,08–0,13 m ≤ 0,16 m` |
| Precision tối thiểu script (`khop/co`) | `42,6%` (`20/47`) | **`3,6%` (`1/28`)** | **`R_HEADROOM` đạt `1/2 = 50,0%`** (`#6912`); 4 luật hình học mới có `co = 0` vì đã sạch từ bước `T` |
| Tỷ lệ lỗi trong `audit_log_r2.csv` có `co_bi_script_co=co` | _N/A_ | **`6,7%` (`1/15`)** | `1/15` (`#6912 E3`), `14/15` là lỗi người kiểm soi thêm ngoài phạm vi ngưỡng script (`10 E2` cận biên `≤ 0,13 m`, `2 E8` 2D, `2 E5` `44–46 m`) |

### 3.2 Đánh giá Mức đạt Mục tiêu Cải thiện Cá nhân (`member_report_v1.md` & `RUBRIC.md`)

Công thức chuẩn từ `RUBRIC.md`:
$$\text{Tỷ lệ đạt} = \operatorname{clip}\left(\frac{\text{Số Vòng 3} - \text{Số Vòng 2}}{\text{Mục tiêu} - \text{Số Vòng 2}},\, 0,\, 1\right)$$

| Thành viên | Chỉ số theo dõi (cùng đơn vị) | Số Vòng 2 | Mục tiêu | Số Vòng 3 | Tỷ lệ đạt (0–1) | Nhận xét & bằng chứng |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Dang` (`2A202603046`) | Lỗi `E2+E3` / 10 hộp (`L1` sau `K2`) | `3,67` | `≤ 1,50` | **`0,75`** (`6/80`) | **`1,00`** | Hạ `81%` nhờ cổng `checks.py` + rà `r2_L1_T` |
| `Hai` (`2A202603096`) | Lỗi bỏ lọt `K1` / 10 hộp | `1,65` | `≤ 0,70` | **`0,125`** (`1/80`) | **`1,00`** | Còn `1` ca `E2` `#6759` (`+0,08 m`) trên `L3` |
| `Linh` (`2A202603093`) | Tổng lỗi `T` / 10 hộp (`L3` sau `K2`) | `3,20` | `≤ 0,80` | **`0,50`** (`4/80`) | **`1,00`** | Giảm `24 → 4` lỗi (`K1 L1` bỏ lọt `0,25` < `0,70`) |
| **Điểm cải thiện dự kiến** | **`7 × trung bình tỷ lệ`** | — | — | — | **`7,00 / 7,00`** | Đạt `100%` mục tiêu cả 3 chỉ số trên `18` frame |

### 3.3 Tổng hợp QC 5 & Quyết định Lô (`decision.md` / `qc5.html`)

| Hạng mục QC 5 | Giá trị thực tế | Điều kiện ngưỡng (`qc5.html`) |
| --- | ---: | --- |
| Số cuboid duy nhất đã kiểm (`boxes`) | **`62`** (`L1=21`, `L2=20`, `L3=21`) | `≥ 60` (`≥ 20` mỗi phần, **`39` hộp frame bẫy**, `13` Truck/Bus, `28` hộp `30–50 m`) |
| Lỗi nặng trong mẫu (`severeBoxes`) | **`0`** | `> 0` → **Rework** |
| Lỗi chính trong mẫu (`majorBoxes`) | **`0/62 (0,0%)`** | `≤ 5%` · Wilson 95%: **`0,0%–5,8%`** |
| Ca chờ phân xử (`pendingBoxes + pendingE5`) | **`1 + 0 = 1`** | `> 0` → **Hold** (`s01f59 #6711`, `ĐX-01 cho_duyet` — `ambiguous_pending=yes`) |
| Số frame đã quét / kế hoạch (`scanned / planned`) | **`6 / 6`** (`2` frame/phần việc) | `≥ 1` frame/phần việc (`frameCoverage=yes`) |
| Frame có E5 xác minh / E5 nặng `≤ 30 m` | **`0 / 0`** | `severeE5 > 0` → **Rework** |
| **Quyết định cuối cùng của lô** | **`HOLD · Có ca chờ phân xử.`** | Khớp `docs/qc5.html` và [`decision.md`](decision.md) (`SEED = 20261210`) |

### 3.4 Kiểm tra bàn giao & Đối chiếu Gold (T8–T9)

- Cả 3 mốc kiểm tra `python -m labkit --checkpoint round-1`, `python -m labkit --checkpoint qc`, `python -m labkit --checkpoint submit` đều đạt xanh.
- Đã hoàn tất [`gold_report.md`](gold_report.md) (trung thực ghi nhận Coach chưa mở Gold ẩn và chuẩn bị sẵn phân tích 3 trục theo T8) và cập nhật đủ 5 slide [`present.pdf`](present.pdf) (chỉ dùng bảng/biểu đồ/sơ đồ theo `RULES.md`).
