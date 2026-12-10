# Report Vòng 1 · Tự Review Chính Mình (Self-Review)

- **Nhóm:** `03096-vtv24h` (`K5-L23`) · **SEED:** `202624` · **SHA256:** `b4aef23bdddd576614edc2a9cb2cadf9913a4d02f0dc4629fa1e0f5a83ed5c43`
- **Mục tiêu Vòng 1:** Mỗi tác giả tự sửa pre-label `r0_L<n>.csv` theo [guideline_v0.md](guideline_v0.md), sau đó **tự review lại chính 6 frame của mình** qua 4 view LiDAR + 7 camera + `checks_starter.py`, ghi lại các lỗi tự phát hiện vào [audit_log_self.csv](audit_log_self.csv) và khóa snapshot `r1_L<n>_T.csv` trước khi chuyển sang Vòng 2 (kiểm chéo `K1`).

---

## 1. Phân công Vòng 1 (Tác giả tự kiểm chính mình)

| Phần việc | Thành viên (`Bí danh` · `MSSV`) | 6 frame được giao | Đầu vào | Đầu ra bắt buộc sau Self-Review |
| --- | --- | --- | --- | --- |
| `L1` | Vũ Văn Đằng (`Dang` · `2A202603046`) | `s04f50 s04f20 s03f24 s01f22 s01f06 s02f25` | `r0_L1.csv` | `snapshots/r1_L1_T.csv` + các dòng `L1` trong `audit_log_self.csv` |
| `L2` | Đinh Hồng Hải (`Hai` · `2A202603096`) | `s03f09 s05f49 s03f47 s02f27 s02f40 s05f02` | `r0_L2.csv` | `snapshots/r1_L2_T.csv` + các dòng `L2` trong `audit_log_self.csv` |
| `L3` | Bùi Thảo Linh (`Linh` · `2A202603093`) | `s05f14 s01f43 s01f57 s02f11 s01f45 s01f27` | `r0_L3.csv` | `snapshots/r1_L3_T.csv` + các dòng `L3` trong `audit_log_self.csv` |

---

## 2. Kiểm kê dữ liệu thật & Cảnh báo bẫy (Đã kiểm tra trực tiếp trên `Data-VF`)

Các thông số điểm LiDAR (`total`, `in_50m`, `z_p5`) được đo trực tiếp từ file `.bin`, và đặc điểm hiện trường được quan sát từ ảnh `cam01` tương ứng của 18 frame:

| Phần việc | Frame | Tổng điểm LiDAR | Điểm `≤ 50 m` | `z_p5` (m) | Đối tượng & Bẫy cần lưu ý khi Self-Review (quan sát từ `cam01`) |
| --- | --- | ---: | ---: | ---: | --- |
| `L1` (`Dang`) | `s04f50` | 61.716 | 58.216 | -1,86 | Nhiều `Car` gần + SUV trắng mép phải; 1 `Cyclist` (xe máy phía trước); dải phân cách kim loại |
| `L1` (`Dang`) | `s04f20` | 59.114 | 52.908 | -1,79 | Giao lộ đông, xe bị che khuất sau sedan xanh; van trắng ló sau hàng xe trái; người/xe 2 bánh sát rào phải |
| `L1` (`Dang`) | `s03f24` | 65.813 | 59.127 | -1,81 | 2 `Car`, 1 `Bus` xa phía trước; **bẫy xe đạp xanh dựng trống vỉa hè phải** (không gán `Cyclist`) |
| `L1` (`Dang`) | `s01f22` | 65.913 | 60.607 | -1,75 | SUV trắng mép trái, xe tại ngã tư; `Cyclist` tại vạch qua đường phải; người đi bộ/xe xa bên trái |
| `L1` (`Dang`) | `s01f06` | 65.709 | 61.191 | -1,97 | **Bẫy `Car/Truck`**: xe van bạc chạy ngược chiều làn trái; `Bus` xa; `Pedestrian` lẫn trong bụi cây phải |
| `L1` (`Dang`) | `s02f25` | 68.350 | 63.243 | -2,01 | Xe ngược chiều qua dải phân cách; **bẫy xe đạp vàng dựng trống tại trạm buýt trái** |
| `L2` (`Hai`) | `s03f09` | 66.305 | 64.370 | -1,75 | **Bẫy `Car/Truck`**: van giao hàng trắng-xanh & tải nhỏ phía trước; `Cyclist` làn phải khuất bụi cây |
| `L2` (`Hai`) | `s05f49` | 66.624 | 63.966 | -1,99 | Đường thưa (1 `Car` xa) nhưng có **dãy hàng chục xe máy dựng trống vỉa hè phải** + đầu xe xanh mép phải |
| `L2` (`Hai`) | `s03f47` | 66.676 | 62.037 | -1,77 | `Bus` đang qua giao lộ; 3–4 `Car`; `Cyclist` đội mũ bảo hiểm trắng ở làn phải |
| `L2` (`Hai`) | `s02f27` | 68.641 | 64.685 | -1,97 | Xe Audi bạc ngược chiều trái, 3 `Car` phía trước; xe đạp dựng trống dưới nhà chờ trái |
| `L2` (`Hai`) | `s02f40` | 69.289 | 65.823 | -1,90 | Đường thoáng, 2 `Car` trước; **bẫy `E5` người đi bộ sát gốc cây vỉa hè phải** |
| `L2` (`Hai`) | `s05f02` | 67.644 | 65.329 | -1,76 | 2 `Car` + **van giao hàng đỏ-trắng (`Car/Truck`)**; xe đỏ bị bụi cây dải phân cách che bên trái |
| `L3` (`Linh`) | `s05f14` | 65.666 | 57.625 | -1,86 | SUV sẫm mép phải, sedan giữa; **van cao nóc trắng (Iveco) & `Truck` xanh lá làn ngược chiều** bị bụi cây che phần dưới |
| `L3` (`Linh`) | `s01f43` | 66.311 | 62.022 | -1,87 | Nhiều `Car` + **cụm người đi bộ/xe đạp dày đặc bên vỉa hè phải** (bẫy `R-03096-02` người đi cạnh xe đạp) |
| `L3` (`Linh`) | `s01f57` | 65.790 | 61.521 | -1,86 | Nhiều `Car` chồng che khuất giữa đường; `Bus` xanh lá xa bên trái; cụm xe đạp + người vỉa hè phải |
| `L3` (`Linh`) | `s02f11` | 66.335 | 58.698 | -2,00 | **Minivan xanh-trắng** mép trái, SUV & sedan; **nhóm `Pedestrian` đi bộ sau hàng rào vỉa hè phải** |
| `L3` (`Linh`) | `s01f45` | 66.206 | 62.027 | -1,89 | Khung cảnh kế tiếp `s01f43` (thêm xe xanh làn trái) — kiểm tra tính nhất quán lớp/kích thước cùng xe |
| `L3` (`Linh`) | `s01f27` | 66.145 | 59.339 | -1,89 | **`Truck` thùng hở đầu trắng** làn trái; sedan trắng; `Pedestrian` & `Cyclist` giữa hàng xe đạp vỉa hè phải |

---

## 3. Checklist bắt buộc khi Tự Review (trước khi xuất `r1_L<n>_T.csv`)

1. **Hướng đầu (`R-03096-01`):** Đối chiếu ảnh camera (`cam01/03/05–09`) cho mọi xe đang đỗ, quay đầu, xe van/tải hai đầu gần vuông — bảo đảm mũi tên chỉ đúng đầu vật lý (`sai số ≤ 15°`).
2. **Đáy hộp (`R-03096-03`):** Kiểm view `Side`, hạ **cả khối hộp** sát mặt tiếp xúc (`|z_đáy − z_nền| ≤ 0,15 m`).
3. **Kích thước & Tâm (`R-03096-04`, `R-03096-07`):** Kiểm view `Top` & `Front`, ôm sát cụm điểm, không nhầm `Car` vs `Truck` ở các xe van/minivan/tải nhỏ.
4. **Xe hai bánh & Ca mơ hồ (`R-03096-02`, Mục 2 Guideline v0):** Loại bỏ hộp ma trên xe đạp/xe máy dựng trống (`s03f24, s02f25, s05f49, s01f43...`). Với mọi ca khó, gắn rõ nhãn quyết định trong cột `ghi_chu` của nhật ký: `allow_guess` (che khuất rõ lớp / hướng Pedestrian xa), `need_review` (cắt mép `cam01` / che khuất `1–4` điểm / người đứng cạnh xe đạp / van mờ), `E9_pending` (dắt xe đạp `ĐX-01` / minibus `ĐX-02`), hoặc `low_lidar_skip` (`0` điểm LiDAR `> 35 m`).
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
| `L1` | `Dang` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `L2` | `Hai` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| `L3` | `Linh` | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |
| **Tổng** | **3 thành viên** | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ | _[TBD]_ |

### 4.2 Bảng lỗi tự phát hiện & tự sửa trong Self-Review (từ `audit_log_self.csv`)

| Thành viên | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | `E9` | Tổng lỗi tự bắt | Ca mơ hồ bàn giao cho `K1` lưu ý |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Dang` (`L1`) | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[TBD]_ | _[Ghi frame/box_id nếu có ca phân xử]_ |
| `Hai` (`L2`) | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[TBD]_ | _[Ghi frame/box_id nếu có ca phân xử]_ |
| `Linh` (`L3`) | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[0]_ | _[TBD]_ | _[Ghi frame/box_id nếu có ca phân xử]_ |

### 4.3 Kết luận chuyển giao sang Vòng 2
- **Trạng thái Vòng 1:** Đã phân xong dữ liệu `18` frame thật (`SEED=202624`), hoàn thành tiền kiểm dữ liệu và cảnh báo bẫy cho từng frame; chờ từng tác giả xuất `r0_L<n>.csv`, `r1_L<n>_T.csv` và điền số liệu tự kiểm thực tế trước khi chuyển máy cho `K1` ở Vòng 2.
