# Báo cáo Đối chiếu Gold (`gold_report.md`) · Nhóm `03096-vtv24h`

> **Tuyên bố trung thực (`RULES.md` & `RUBRIC.md`):** Tại thời điểm khóa và nộp hồ sơ trước hạn `23:59` (`10/12/2026`), **Coach chưa công bố/chiếu bộ nhãn Gold ẩn của 18 frame**. Nhóm **không tự tạo hoặc ước đoán số liệu Gold (`F1`, `ca ngược đầu`, `sai đáy & kích thước`)**, mọi cột so Gold thực tế ở Mục 3 được giữ nguyên để Coach chiếu/chấm trực tiếp từ **bộ snapshot `v1` đã khóa trước QC 5**.

---

## 1. Bộ Snapshot `v1` Khóa dùng cho Chấm Gold (`SUBMISSION.md` & `RUBRIC.md`)

Bộ snapshot cuối cùng sau `K2` Vòng 3 (`r2_L<n>_K2.csv`, trùng khớp SHA-256 ghi trong [`decision.md`](decision.md)):

| Phần việc | Snapshot `v1` khóa | SHA-256 (12 ký tự) | Tổng hộp | Hộp `≤ 50 m` | Hộp `≤ 30 m` | Cơ cấu lớp `≤ 50 m` |
| --- | --- | --- | ---: | ---: | ---: | --- |
| `L1` | [`r2_L1_K2.csv`](snapshots/r2_L1_K2.csv) | `5f9c756a46fb` | `85` | `80` | `49` | `Car 58`, `Pedestrian 9`, `Cyclist 6`, `Truck 5`, `Bus 2` |
| `L2` | [`r2_L2_K2.csv`](snapshots/r2_L2_K2.csv) | `d6e35558920b` | `77` | `75` | `38` | `Car 54`, `Truck 7`, `Cyclist 6`, `Bus 4`, `Pedestrian 4` |
| `L3` | [`r2_L3_K2.csv`](snapshots/r2_L3_K2.csv) | `e477e14340cb` | `82` | `80` | `52` | `Car 48`, `Pedestrian 11`, `Cyclist 10`, `Truck 4`, `Bus 2` *(tính tổng toàn lô `Car 160, Cyclist 27, Pedestrian 24, Truck 16, Bus 8`)* |
| **Tổng lô** | **`3` tệp `v1`** | **Khớp `decision.md`** | **`244`** | **`235`** | **`139`** | **`Car 160`, `Cyclist 27`, `Pedestrian 24`, `Truck 16`, `Bus 8`** |

---

## 2. Ba Nhận xét Bắt buộc chuẩn bị cho Đối chiếu Gold (`docs/lab-day24.html` · T8)

### 2.1 Những lỗi còn rủi ro sót sau `v1` (cần soi đầu tiên khi Coach mở Gold)
1. **Ca mơ hồ thuộc `ĐX-01` chưa phân xử (`1` ca trong mẫu QC 5):** `s01f59 #6711` (`Pedestrian`, `d = 13,6 m`, đứng sát hai xe đạp vàng `≤ 0,3 m`, đã gắn `ambiguous_pending=yes` gây quyết định `Hold` trong `decision.md`) và các ca lân cận `s01f59 #6712` / `s01f33`. Nếu Gold gộp cụm người + xe đạp thành `Cyclist`, cả `L1–L3` theo baseline `v0` sẽ lệch lớp `E4` đúng nhóm ca đã đề xuất tại `cr_form.csv`.
2. **Xe ở khoảng xa `40–50 m` bị che chéo hoặc ít tia LiDAR (`E2/E3/E7`):** Trên các hộp chỉ có `12–50` điểm như `s04f41 #6913` (`47,0 m`, `pca=86°` do chỉ thấy 1 mặt cản), `s02f55 #6720` (`47,3 m`, `hd=+0,23 m`), `s05f35 #6930` (`49,8 m`, `14` điểm, tia chỉ chạm hông), và `4` xe `R_YAW_PCA` trên `L2` (`#6787, #6797, #6832, #6834`), chỉ có phần mặt cắt dọc thân xe mới lộ còn đầu/đuôi phụ thuộc kích thước giả định theo loại xe nên độ bất định `BEV-IoU` quanh ngưỡng `0,70` cao hơn nhóm `≤ 30 m`.
3. **Chiều cao người đi bộ/xe đạp thưa tia ở `> 35 m`:** Hộp `s01f59 #6848` (`39,9 m`, `13` điểm, `zmax=-0,29 m`, `hd=+0,37 m`) có tia LiDAR cao nhất chưa tới chỏm đầu nên kích thước `1,44 m` vẫn có nguy cơ chênh `5–10%` khi so với chiều cao thật trong Gold.

### 2.2 Thao tác kiểm có thể gây thêm lỗi & Cách phòng tránh đã áp dụng
1. **Ép đáy theo mặt đường trung bình khi hộp đứng trên vỉa hè/bậc cao:** Ở bước thử `r2_L1_T` cho `s03f08 #6892` (`Cyclist`, `d=33,9 m`), khi hạ đáy từ `-1,52 m` xuống `-1,71 m` theo cao độ làn xe ô tô kế bên, hộp bị tụt sâu vào lòng vỉa hè `0,21 m` và kéo theo cờ `R_DAY_STRICT`. **Cách phòng tránh:** Đọc ảnh `cam07/cam08` xem xe/người đang đi dưới lòng đường (`-1,73 m`) hay trên vạch/đảo vỉa hè (`-1,52 m`), đồng thời kiểm tra `Side` view sao cho đáy bám đúng cụm điểm tiếp xúc của bánh/giày chứ không áp đặt mặt đường lân cận.
2. **Cắt trần `h` mù quáng để triệt cờ `R_HEADROOM` ở khoảng xa `> 35 m`:** Nếu hạ nóc xuống sát `zmax` trên vật chỉ có `< 25` điểm thưa (`s04f41 #6912` ở `47,9 m`, `44` điểm chỉ quét tới nắp capo `-0,34 m`), hộp `Car` dễ bị cắt thành `h < 1,35 m` gây lỗi `E3` thật so với Gold. **Cách phòng tránh:** Chỉ giảm `h` về khoảng chuẩn thân xe thật (`1,45–1,55 m` cho sedan) khi ảnh camera xác nhận là xe con gầm thấp, không cắt dưới `1,40 m`.

### 2.3 Ca pre-label sai mà cả nhiều lượt cùng giữ nguyên (*"đồng thuận ≠ đúng"*)
Bằng chứng rõ nhất trong dữ liệu thực tế của nhóm ở Vòng 1–3 (`6` hộp `E5` bị `r0` bỏ sót và giữ nguyên qua nhiều lượt trước khi bị bắt):
1. **`s03f16 #6937` (`Car`, `d = 44,3 m`, `79` điểm LiDAR, `occ = 1`):** Bị che nửa đầu sau xe `#6730` trên `cam05`; **cả `r0`, `T` (`Linh`) và `K1` (`Dang`) cùng bỏ qua** trong suốt Vòng 1–2 cho đến tận `L3 K2` mới được phát hiện và gán bổ sung.
2. **`s05f43 #6939` (`Cyclist`, `d = 45,6 m`, `19` điểm) & `s01f20 #6940` (`Cyclist`, `d = 44,3 m`, `23` điểm):** Đi sát cạnh xe khác (`#6844`) hoặc đứng cạnh tủ điện/cọc vỉa hè trên `cam03`, bị giữ nguyên trạng thái thiếu (`E5`) qua trọn cả **Vòng 1 + Vòng 2 (`r0 → T → K1 → K2`)** với độ đồng thuận lượt cao giả tạo, chỉ lộ ra ở **Vòng 3 (`K1/K2`)** khi nhóm chạy quét cụm điểm ngoài hộp kết hợp phóng to ảnh camera.
3. **`s03f08 #6936` (`Cyclist`, `d = 37,8 m`, `24` điểm):** Chồng góc phía sau `#6892` trên hướng nhìn thẳng, thoát cả Vòng 1 & Vòng 2 trước khi bị tách cụm phát hiện ở `r2_L1_T`.

---

## 3. Bảng Trống Chờ Coach Chiếu Gold (`RUBRIC.md`: `23 điểm`)

| Hạng mục chấm (`RUBRIC.md`) | Kết quả khi Coach mở Gold | Ghi chú đối chiếu trên bộ `v1` (`235` hộp `≤ 50 m`) |
| --- | --- | --- |
| `F1` trung bình theo lớp (theo số hộp Gold từng lớp, `15 điểm`) | _[Chờ Coach chiếu Gold]_ | Bộ `v1` khóa đủ `Car 160`, `Cyclist 27`, `Pedestrian 24`, `Truck 16`, `Bus 8` |
| `E1` ca ngược đầu (`yaw lệch > 90°`, `4 điểm`) | _[Chờ Coach chiếu Gold]_ | Đã rà 100% camera 2D & `4` cờ `R_YAW_PCA` trên `L2` |
| Sai số đáy (`≤ 0,20 m`) & kích thước (`≤ 15%`) (`4 điểm`) | _[Chờ Coach chiếu Gold]_ | Trung bình sai đáy so `robust_ground_z` sau `v1` đạt `≤ 0,05 m` trên phần lớn hộp có nền |
