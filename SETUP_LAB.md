# Setup Lab Nhóm `03096-vtv24h` · Tự cài 3 Task & 2 Lượt Review bằng `.zip`

Hướng dẫn này giúp cả 3 thành viên (**Vũ Văn Đằng** `L1`, **Đinh Hồng Hải** `L2`, **Bùi Thảo Linh** `L3`) cài đặt **đầy đủ cả 3 task (`L1, L2, L3`) kèm pre-label trên CVAT local (`http://localhost:8080`) của máy mình** thông qua việc tự import file `.zip` do 2 thành viên còn lại cung cấp sau khi pre-label xong, phục vụ trọn vẹn **3 vòng review** (Vòng 1 Tự review → Vòng 2 Kiểm chéo `K1 → K2` → Vòng 3 Kiểm chéo đảo cặp `K1 ↔ K2` có cổng QC).

> [!IMPORTANT]
> **Không commit file `.zip` hoặc dữ liệu `Data-VF/` lên Git.** File `.zip` chứa ảnh camera & point cloud nên luôn đặt trong `local/zips/` (đã nằm trong `.gitignore`) và chia sẻ nội bộ qua Google Drive / Discord / USB.

---

## Bước 0 · Cài môi trường & tách danh sách frame trên mỗi máy

Chạy tại thư mục gốc repo `K5-L23-Day24-03096-vtv24h-Cuboid-Chain-Student` (Windows PowerShell):

```powershell
python -m pip install -r requirements.txt "cvat-sdk==2.83.0"
python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_CVAT --data-vf Data-VF
python scripts/setup_lab.py prepare --data-vf Data-VF
```

Lệnh `setup_lab.py prepare` sẽ đọc [ket-qua/schedule.csv](ket-qua/schedule.csv), tự tạo 3 tệp frame riêng:
- `local/frames_L1.txt` (6 frame của **Đằng**)
- `local/frames_L2.txt` (6 frame của **Hải**)
- `local/frames_L3.txt` (6 frame của **Linh**)

và in sẵn bộ lệnh Day 14 tương ứng cho từng người.

---

## Bước 1 · Mỗi thành viên tạo 1 task riêng, nạp Pre-label & xuất `.zip`

Mỗi người chỉ cần chạy PointPillars **đúng 1 phần việc của mình** từ repo Day 14 (`K5-L23-Day14-PointPillars-Prelabel`), nạp lên CVAT local rồi xuất gói backup `.zip`:

| Thành viên | Phần việc tạo & pre-label | File `r0` xuất ra | File `.zip` chia sẻ cho 2 bạn |
| --- | --- | --- | --- |
| Vũ Văn Đằng (`Dang`) | `L1` (`local/frames_L1.txt`) | `ket-qua/snapshots/r0_L1.csv` | `local/zips/L1_r0_prelabel.zip` |
| Đinh Hồng Hải (`Hai`) | `L2` (`local/frames_L2.txt`) | `ket-qua/snapshots/r0_L2.csv` | `local/zips/L2_r0_prelabel.zip` |
| Bùi Thảo Linh (`Linh`) | `L3` (`local/frames_L3.txt`) | `ket-qua/snapshots/r0_L3.csv` | `local/zips/L3_r0_prelabel.zip` |

### Lệnh thực hiện (ví dụ cho `L1`, thay `L1` bằng `L2`/`L3` và `<TASK_ID>` tương ứng):

1. Tạo task & chạy PointPillars ở repo Day 14:
   ```powershell
   python scripts/vf_cvat.py prelabel --student DAY24-03096-L1 --task L1 --data "DUONG_DAN_DATA_VF" --frames "DUONG_DAN_REPO_DAY24\local\frames_L1.txt" --host http://localhost:8080 --user TEN_CVAT
   python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames "DUONG_DAN_REPO_DAY24\local\frames_L1.txt" --out pp_L1.json
   ```
2. Chép `pp_L1.json` về `local/pp_L1.json` ở repo Day 24, đẩy pre-label vào task trống và xuất `r0` + `.zip`:
   ```powershell
   python scripts/prelabel.py to-csv local/pp_L1.json --out local/pre_L1.csv
   python scripts/prelabel.py push local/pre_L1.csv --host http://localhost:8080 --user TEN_CVAT --task <TASK_ID_L1>
   python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_CVAT --task <TASK_ID_L1> --out ket-qua/snapshots/r0_L1.csv
   python scripts/setup_lab.py export-zip --host http://localhost:8080 --user TEN_CVAT --task <TASK_ID_L1> --out local/zips/L1_r0_prelabel.zip
   ```
   *(Hoặc trên giao diện web CVAT: mở task → bấm dấu `⋮` góc phải → **Backup Task** → lưu vào `local/zips/L1_r0_prelabel.zip`.)*

3. Gửi file `L<n>_r0_prelabel.zip` và `ket-qua/snapshots/r0_L<n>.csv` cho 2 thành viên còn lại (commit riêng `r0_L<n>.csv` lên Git nhánh nhóm được phép vì không chứa ảnh/BIN).

---

## Bước 2 · Tự import 2 file `.zip` còn lại để máy nào cũng có đủ cả 3 task

Sau khi nhận đủ 2 file `.zip` của 2 bạn còn lại đặt vào `local/zips/` (ví dụ trên máy Đằng đã có `L1` và nhận thêm `L2_r0_prelabel.zip`, `L3_r0_prelabel.zip`):

### Cách 1 · Import tự động 1 lệnh bằng `setup_lab.py` (Khuyên dùng)

```powershell
# Trên máy Đằng (nhập L2 và L3):
python scripts/setup_lab.py import-zip --user TEN_CVAT --zip local/zips/L2_r0_prelabel.zip --zip local/zips/L3_r0_prelabel.zip --rename-prefix DAY24-03096
```

*(Tương tự: Hải import `L1` & `L3`; Linh import `L1` & `L2`.)*
Script tự gọi CVAT `create_from_backup`, nhận diện đúng phần việc (`L1/L2/L3`) theo 6 mã frame và ghi bản đồ Task ID của máy bạn vào `local/cvat_tasks.json`.

### Cách 2 · Import qua giao diện web CVAT

Mở `http://localhost:8080` → mục **Tasks** → bấm **+** → **Create from backup** → chọn file `.zip` → lặp lại cho cả 2 file còn lại. Sau khi xong, trên CVAT local của mỗi thành viên sẽ có **đủ 3 task: `L1`, `L2`, `L3`**, mỗi task có đủ 6 frame LiDAR + 7 góc camera + hộp pre-label `r0`.

---

## Bước 3 · Quy trình vận hành 3 vòng review (gồm 2 lượt kiểm chéo `K1`, `K2`)

### Vòng 1 · Tự review chính mình (`T → Self`)
Mỗi thành viên chỉ sửa & tự review **đúng task của mình** (`Dang`: `L1`, `Hai`: `L2`, `Linh`: `L3`):
1. Sửa pre-label theo [ket-qua/guideline_v0.md](ket-qua/guideline_v0.md).
2. Tự kiểm lại 100% 6 frame, ghi các lỗi tự bắt vào [ket-qua/audit_log_self.csv](ket-qua/audit_log_self.csv).
3. Xuất snapshot bàn giao:
   ```powershell
   python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_CVAT --task <TASK_ID> --out ket-qua/snapshots/r1_L<n>_T.csv
   ```
4. Điền số liệu vào [ket-qua/report_vong_1_self_review.md](ket-qua/report_vong_1_self_review.md) và push `r1_L<n>_T.csv` cho nhóm.

### Vòng 2 & Vòng 3 · Chuyền bài kiểm chéo `K1 → K2` giữa 3 máy

> [!WARNING]
> **Lưu ý kỹ thuật cực kỳ quan trọng về `shape.id` khi chuyển task qua `.zip` hoặc `sync-csv`:**
> Khi import lại `.zip` hoặc đẩy CSV sang một máy CVAT khác, CVAT có thể cấp lại `shape.id` mới khác với file CSV trên máy trước đó. Nếu người kiểm ghi `box_id` theo màn hình CVAT máy mình mà không đồng bộ ID, `script_eval.py` sẽ báo `audit_ngoai_mau` (không khớp `r1_L<n>_T.csv`).

Để **không bao giờ lệch `box_id` và không sinh task rác trên CVAT**, nhóm dùng quy trình đồng bộ chuẩn sau:

1. **Cách A · Đồng bộ gọn bằng CSV lên đúng 3 task đã import sẵn (Khuyên dùng):**
   - Trước khi bắt đầu kiểm ở lượt `K1` (hoặc `K2`), người kiểm chạy lệnh `sync-csv` để nạp bản mới nhất của đồng đội vào task `L<n>` đang có sẵn trên máy mình và lưu kèm bản đối chiếu ID cục bộ:
     ```powershell
     # Ví dụ Hải (K1) nạp bài r1_L1_T.csv của Đằng vào task L1 trên máy Hải:
     python scripts/setup_lab.py sync-csv --user TEN_CVAT --task <LOCAL_TASK_L1> --snapshot ket-qua/snapshots/r1_L1_T.csv --out-local-snapshot local/L1_T_local_ids.csv
     ```
   - `K1` kiểm trực tiếp trên CVAT máy mình, ghi `box_id` đang hiển thị vào `local/audit_L1_k1_raw.csv`, sau đó sửa hộp và xuất `ket-qua/snapshots/r1_L1_K1.csv`.
   - Cuối lượt, chạy 1 lệnh ánh xạ `box_id` về đúng ID của `r1_L1_T.csv` gốc (khớp theo tọa độ BEV-IoU ≥ 0,85):
     ```powershell
     python scripts/setup_lab.py map-audit local/audit_L1_k1_raw.csv --source-snapshot local/L1_T_local_ids.csv --target-snapshot ket-qua/snapshots/r1_L1_T.csv --out local/audit_L1_k1_mapped.csv
     ```
     *(Nếu dùng máy trực tiếp của tác giả như lab offline thì `shape.id` trùng sẵn, không cần bước `map-audit`.)*

2. **Cách B · Chuyền bằng file `.zip` cho từng lượt review (nếu muốn giữ riêng từng bản task trên CVAT):**
   - Tác giả xuất `.zip` sau khi xong (`setup_lab.py export-zip ... --snapshot-out ket-qua/snapshots/r1_L1_T.csv`).
   - Người kiểm import `.zip` mới (`setup_lab.py import-zip ... --snapshot-dir local/imported`) → kiểm & sửa → xuất `r1_L1_K1.csv` → chạy `setup_lab.py map-audit` nối từ `local/imported/L1_imported.csv` về `ket-qua/snapshots/r1_L1_T.csv`.

---

## Bước 4 · Kiểm tra nhanh trước khi qua mỗi mốc

```powershell
# Sau Vòng 2 (hoàn tất r1_L*_K2.csv và audit_log_r1.csv):
python -m labkit --checkpoint round-1

# Sau Vòng 3 (hoàn tất r2_L*_K2.csv, audit_log_r2.csv, qc5.csv, qc5-frames.csv, decision.md):
python -m labkit --checkpoint qc

# Trước khi nộp bài cuối buổi:
python -m labkit --checkpoint submit
```
