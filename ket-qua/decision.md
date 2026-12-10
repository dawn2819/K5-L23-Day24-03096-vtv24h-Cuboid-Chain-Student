# Quyết Định Nghiệm Thu QC 5 · Lô `03096-vtv24h`

## 1. Thông tin Lô đã khóa (`docs/qc5.html`)

- **Mã lô & nhóm:** `DAY24-03096-L1..L3` · Nhóm `03096-vtv24h` (`K5-L23`, `18` frame thật: `15` Day 14 + `3` Day 13)
- **Task/job & manifest:** CVAT local `http://localhost:8080` Task `#51` (`DAY24-03096-L1`), `#52` (`DAY24-03096-L2`), `#53` (`DAY24-03096-L3`) · `local/cvat_tasks.json`
- **Mã băm bộ snapshot v1 đã khóa (SHA-256 rút gọn):**
  - `ket-qua/snapshots/r2_L1_K2.csv`: `5f9c756a46fb` (`85` cuboid / `80` trong `50 m`, `0` cờ 6 luật mới)
  - `ket-qua/snapshots/r2_L2_K2.csv`: `d6e35558920b` (`77` cuboid / `75` trong `50 m`, `0` cờ thật; `4` cờ giả `R_YAW_PCA` xe 1 mặt cản đã xác minh)
  - `ket-qua/snapshots/r2_L3_K2.csv`: `e477e14340cb` (`82` cuboid / `80` trong `50 m`, `0` cờ 6 luật mới)
- **Phiên bản guideline:** `guideline_v1.md` (`0/4` CR `da_duyet`; giữ quy chuẩn baseline `v0` + cổng QC `checks.py` + `ambiguous_pending=yes` cho ca mơ hồ thuộc `ĐX-01..ĐX-04`)
- **Người ký & thời điểm:** Thực hiện trực tiếp bởi Vũ Văn Đằng (`Dang` · `2A202603046`, thay vai QA Lead `Linh` trên CVAT local #51–#53 trước hạn `23:59` ngày `10/12/2026` theo lịch `22:50–23:30 UTC+7` — lịch sử Git ghi nhận dưới tài khoản `dawn2819`)
- **Tổng số frame trong lô (`lotFrames`):** `18` (`6` frame/phần việc)
- **Đã đối chiếu đúng phiên bản & phạm vi (`scope`):** `yes` (Đã đối chiếu)

---

## 2. Kết quả Tổng hợp từ `qc5.csv` & `qc5-frames.csv` (`SEED = 20261210`)

| Chỉ tiêu (`docs/qc5.html`) | Giá trị | Điều kiện ngưỡng | Trạng thái |
| --- | ---: | --- | --- |
| Số cuboid duy nhất đã kiểm (`boxes`) | **`62`** | `≥ 60` (`L1=21`, `L2=20`, `L3=21`) | Đạt |
| Phần việc ít mẫu nhất (`minPart`) | **`20`** | `≥ 10` (`L2=20`) | Đạt |
| Cuboid ở frame bẫy (`traps`) | **`39`** | `≥ 6` (`s01f02, s05f19, s01f33, s05f43, s03f16, s04f53`) | Đạt |
| Phủ `Truck/Bus` & `30–50 m` (`coverage`) | **`13` `Truck/Bus`, `28` hộp `30–50 m`** | Có đủ trên cả 3 phần việc (`yes`) | Đạt |
| Lỗi nặng trong mẫu (`severeBoxes`) | **`0`** | `> 0` → `Rework` | Đạt |
| Lỗi chính trong mẫu (`majorBoxes`) | **`0/62 (0,0%)`** | `≤ 5%` · Wilson 95%: **`0,0%–5,8%`** | Đạt |
| Lỗi nhẹ trong mẫu (`minorBoxes`) | **`0`** | Không bắt `Rework` | Đạt |
| **Cuboid chờ phân xử (`pendingBoxes`)** | **`1`** | `s01f59 #6711` (`ĐX-01 cho_duyet` — `ambiguous_pending=yes`) | **Kích hoạt Hold** |
| Số frame đã quét / kế hoạch (`scanned / planned`) | **`6 / 6`** | `L1: s01f02,s05f19`; `L2: s01f33,s05f43`; `L3: s03f16,s04f53` | Đạt |
| Độ phủ frame (`frameCoverage`) & khớp log (`logs`) | **`yes` / `yes`** | `2` frame/phần việc (`≥ 1`), đối chiếu `Data-VF` 7 camera | Đạt |
| Frame có `E5` / `E5` nặng / `E5` chính / chờ (`e5Frames / severeE5 / majorE5 / pendingE5`) | **`0 / 0 / 0 / 0`** | `severeE5 > 0` → `Rework` | Đạt |

---

## 3. Quyết định Cuối cùng & Căn cứ (`qc5.html` & `lab-day24.html` §8.5)

- **QUYẾT ĐỊNH CHÍNH THỨC:** **`HOLD · Có ca chờ phân xử.`** (`pendingBoxes = 1 > 0`).
- **Căn cứ chi tiết:**
  1. Toàn bộ **`62` cuboid** bốc ngẫu nhiên theo tầng (`SEED = 20261210`) và **`6/6` frame** quét `E5` trên bộ snapshot v1 (`r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`) đều đạt chuẩn hình học/thuộc tính/bỏ sót (`0` lỗi nặng, `0/62` lỗi chính, khoảng tin cậy Wilson 95% **`0,0%–5,8%`**, `0` `E5` mới).
  2. Tuy nhiên, mẫu **`QC5-42`** (`s01f59 #6711`, `Pedestrian`, `d = 13,6 m`) nằm trong danh mục mơ hồ của đề xuất **`ĐX-01`** (`R-03096-02` đang `cho_duyet` trong `cr_form.csv`): người đứng tiếp xúc sát hàng xe đạp vàng (`≤ 0,3 m`), giữ nhãn `Pedestrian` theo baseline `v0` và bắt buộc gắn `ambiguous_pending=yes` theo `guideline_v1.md` Mục 1 và `docs/lab-day24.html` Mục 8.4.
  3. Theo đúng thứ tự luật quyết định ở `qc5.html` (bước 5: `pendingBoxes > 0 || pendingE5 > 0` → `Hold`), lô phải giữ trạng thái **`Hold`** chờ Coach phân xử `ĐX-01` (`cho_duyet` → `da_duyet` hoặc `tu_choi`).
- **Hành động tiếp theo:**
  - Nếu Coach giữ baseline BTC (`tu_choi ĐX-01`): bỏ trạng thái pending cho `#6711`, quyết định chuyển thành **`Release`** ngay lập tức mà không phải gán lại hộp nào.
  - Nếu Coach duyệt `ĐX-01` (`da_duyet`): hợp nhất cụm người + xe đạp `#6711` thành `Cyclist` theo `ĐX-01` trên Task `#53`, xuất lại `r2_L3_K2.csv` và kiểm lại QC 5.
