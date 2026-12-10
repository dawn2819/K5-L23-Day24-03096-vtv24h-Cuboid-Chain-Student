# Report Vòng 3 · Kiểm Chéo Có Cổng QC (`K1↔K2`) & Nghiệm Thu QC 5

- **Nhóm:** `03096-vtv24h` (`K5-L23`) · **Lịch áp dụng:** [schedule_r2.csv](schedule_r2.csv) (`--round 2` trong `scripts/session.py`)
- **Đầu vào:** Bộ `r1_L<n>_K2.csv` làm nền xuất phát, [guideline_v1.md](guideline_v1.md) *(0/4 CR được duyệt nên giữ nguyên quy tắc `v0` + cổng QC)*, và cổng QC `ket-qua/checks.py`.
- **Trạng thái Vòng 3 hiện tại:** `Dang` đã hoàn tất [guideline_v1.md](guideline_v1.md) và lượt Tác giả `L1` ([r2_L1_T.csv](snapshots/r2_L1_T.csv): `85` cuboid / `80` hộp `≤ 50 m`; nâng/hạ chuẩn `6` hộp `E2/E3`, bật `4 E8`, thêm `1 E5` `s03f08 #6936`, **`0` cờ lỗi thật** ở cổng QC `checks.py`). Đang chờ `Hai` hoàn tất `r1_L3_K2.csv` & `r2_L2_T.csv` và `Linh` nhận `L1 K1` (`r2_L1_K1.csv`), `L3 T` (`r2_L3_T.csv`), sau đó mới có đầu vào cho `Dang` kiểm `L2 K1` / `L3 K2` và `Linh` chốt QC 5.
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

## 3. Khung Báo cáo Kết quả Vòng 3 (Cập nhật sau khi hoàn thành QC 5)

### 3.1 Cổng QC & Đối chiếu Script Vòng 3 (`script_eval_r2.json`)

| Chỉ số đo | Vòng 2 (`r1`) | Vòng 3 (`r2`) | Chênh lệch / Nhận xét |
| --- | ---: | ---: | --- |
| Tổng số cờ `checks.py` trước K2 | _[TBD]_ | _[TBD]_ | _[Cờ còn lại & lý do giữ]_ |
| Recall script so với audit người (`khop/audit`) | _[TBD]_ | _[TBD]_ | _[Ghi rõ tử số / mẫu số]_ |
| Precision tối thiểu script (`khop/co`) | _[TBD]_ | _[TBD]_ | _[Số lỗi do script bắt giúp trước khi K1/K2 soi]_ |
| Tỷ lệ lỗi trong `audit_log_r2.csv` có `co_bi_script_co=co` | _N/A_ | _[TBD]_ | _[Đánh giá hiệu quả cổng QC]_ |

### 3.2 Đánh giá Mức đạt Mục tiêu Cải thiện Cá nhân (`member_report_v1.md` & `RUBRIC.md`)

Công thức chuẩn từ `RUBRIC.md`:
$$\text{Tỷ lệ đạt} = \text{clip}\left(\frac{\text{Số Vòng 3} - \text{Số Vòng 2}}{\text{Mục tiêu} - \text{Số Vòng 2}},\, 0,\, 1\right)$$

| Thành viên | Chỉ số theo dõi (cùng đơn vị) | Số Vòng 2 | Mục tiêu | Số Vòng 3 | Tỷ lệ đạt (0–1) | Nhận xét & bằng chứng |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Dang` (`2A202603046`) | _[VD: lỗi E.../10 hộp]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `Hai` (`2A202603096`) | _[VD: lỗi E.../10 hộp]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `Linh` (`2A202603093`) | _[VD: lỗi E.../10 hộp]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| **Điểm cải thiện dự kiến** | **`7 × trung bình tỷ lệ`** | — | — | — | _[TBD]_ | — |

### 3.3 Tổng hợp QC 5 & Quyết định Lô (`decision.md` / `qc5.html`)

| Hạng mục QC 5 | Giá trị thực tế | Điều kiện ngưỡng (`qc5.html`) |
| --- | ---: | --- |
| Số cuboid duy nhất đã kiểm (`boxes`) | _[TBD]_ | `≥ 60` (`≥ 20` mỗi phần `L1/L2/L3`, `≥ 6` frame bẫy) |
| Lỗi nặng trong mẫu (`severeBoxes`) | _[TBD]_ | `> 0` → **Rework** |
| Lỗi chính trong mẫu (`majorBoxes`) | _[TBD]_ | `> 5%` (`≥ 4/60`) → **Rework**; `≤ 3/60` kèm khoảng tin cậy Wilson 95% |
| Ca chờ phân xử (`pendingBoxes + pendingE5`) | _[TBD]_ | `> 0` → **Hold** |
| Số frame đã quét / kế hoạch (`scanned / planned`) | _[TBD / 6]_ | `≥ 1` frame/phần việc (`frameCoverage=yes`) |
| Frame có E5 xác minh / E5 nặng `≤ 30 m` | _[TBD]_ | `severeE5 > 0` → **Rework** |
| **Quyết định cuối cùng của lô** | **`[HOLD / REWORK / RELEASE]`** | Khớp `docs/qc5.html` và người ký `Linh` (QA Lead) |

### 3.4 Kiểm tra bàn giao & Đối chiếu Gold (T8–T9)

```sh
python -m labkit --checkpoint qc
python -m labkit --checkpoint submit
```
- Sau khi Coach mở Gold ở T8, điền `gold_report.md` từ chính bộ `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`, phân tích 3 nội dung: lỗi còn sót sau v1, thao tác kiểm dễ gây thêm lỗi, và ca pre-label sai mà cả 3 lượt cùng giữ nguyên.
- Hoàn thiện `present.pdf` đủ 5 slide (chỉ dùng bảng/biểu đồ/sơ đồ, tuyệt đối không chèn ảnh camera/BEV/CVAT theo `RULES.md`).
