# Guideline v1 · Nhóm `03096-vtv24h` (Áp dụng cho Vòng 3 & Nghiệm thu QC 5)

- **Lịch áp dụng:** [schedule_r2.csv](schedule_r2.csv) (`T` giữ nguyên, đảo cặp `K1 ↔ K2`)
- **Đầu vào quy tắc:** Kế thừa từ [guideline_v0.md](guideline_v0.md) và hồ sơ đề xuất [cr_form.csv](cr_form.csv).
- **Trạng thái duyệt CR hiện tại:** **Chưa có đề xuất nào được Coach đổi sang `da_duyet`** (`0/4` đề xuất `ĐX-01..ĐX-04` đang ở trạng thái `cho_duyet`). Theo đúng `RULES.md` và mục `8.4` tài liệu lab (*"đề xuất đổi quy tắc `cho_duyet` không áp dụng, vòng tiếp tục theo quy tắc v0 tương ứng"*), **`guideline_v1.md` giữ nguyên toàn bộ quy chuẩn gốc từ `guideline_v0.md` và không tự ý thay đổi quy tắc ngoài quy trình**.

---

## 1. Changelog v0 → v1 (Gắn mã CR từ `cr_form.csv`)

| Mã CR (`cr_form.csv`) | Rule ID liên quan | Trạng thái Coach | Quyết định áp dụng trong `v1` | Cách xử lý tại Vòng 3 & QC 5 |
| --- | --- | --- | --- | --- |
| **`ĐX-01`** | `R-03096-02` *(Người dắt xe đạp)* | `cho_duyet` | **Chưa áp dụng thay đổi.** Tiếp tục theo quy ước baseline `v0`/BTC | Với ca người đang đứng dắt xe sát xe hai bánh (`≤ 0,3 m`), nếu giữ theo baseline BTC thì gắn cờ `E9` và khi lọt vào mẫu QC 5 bắt buộc đánh dấu **`ambiguous_pending=yes`** (chờ Coach phân xử). Xe dựng trống tuyệt đối không gán |
| **`ĐX-02`** | `R-03096-04` *(Ranh giới `Car / Truck / Bus`)* | `cho_duyet` | **Chưa áp dụng thay đổi.** Giữ nguyên `v0` (`R-03096-04`) | Dùng tham chiếu đối chứng từ ảnh đa cam (van thùng hàng kín không kính hông khoang sau → `Truck`; MPV/SUV/bán tải cabin thường → `Car`; xe khách dài `l ≥ 7,5 m, h ≥ 2,7 m` → `Bus`). Nếu gặp minibus `5,6–7,5 m` mơ hồ khi QC 5 thì gắn **`ambiguous_pending=yes`** |
| **`ĐX-03`** | `R-03096-01`, `R-03096-03` *(Siết `yaw ≤ 15°`, đáy `≤ 0,15 m`)* | `cho_duyet` | **Chưa thay đổi định nghĩa chấm.** Giữ mức vận hành an toàn từ `v0` | `v0` đã đặt mục tiêu rà tay `|z_đáy − z_ground| ≤ 0,15 m` và `yaw ≤ 15°` để đảm bảo an toàn dưới ngưỡng Gold của `RUBRIC.md` (`≤ 0,20 m` và `BEV-IoU ≥ 0,70`). Tiếp tục giữ chỉ dẫn thao tác này trong lúc rà, không coi là sửa tiêu chuẩn chấm của Coach |
| **`ĐX-04`** | `R-03096-06` *(Vật `0` điểm phi-mặt-đất ở `> 35 m`)* | `cho_duyet` | **Chưa áp dụng thay đổi.** Giữ quy tắc lọc LiDAR của `v0` | Không bịa hộp 3D nếu cụm có `0` điểm phi-mặt-đất trên thân vật ở `> 35 m`, đồng thời ghi chú frame quét trong `qc5-frames.csv`. Mọi hộp tồn tại `< 5` điểm phi-mặt-đất không có vật thật được xóa theo `E6` |

> **Lưu ý cập nhật sau duyệt:** Nếu Coach duyệt bất kỳ mã nào trong `ĐX-01..ĐX-04` (`cho_duyet → da_duyet`) trước khi khóa bản nhãn `v1`, Guideline Owner chỉ kích hoạt đúng dòng CR có trạng thái `da_duyet` tại bảng Changelog này.

---

## 2. Bộ Rule ID giữ nguyên từ `guideline_v0.md` cho Vòng 3

1. **`R-03096-01` (Hướng đầu `yaw`):** Mũi tên luôn chỉ về đầu vật lý/cấu trúc; giữ độ lệch `≤ 15°` (`> 90°` = `E1` nặng).
2. **`R-03096-02` (Người dắt xe & Xe 2 bánh):** Người ngồi trên xe 2 bánh → `Cyclist`; xe dựng trống → không gán; ca dắt bộ sát xe ghi nhận `E9` / `ambiguous_pending=yes` theo trạng thái `cho_duyet` của `ĐX-01`.
3. **`R-03096-03` (Đáy hộp chạm mặt tiếp xúc):** Hạ/nâng **cả khối hộp** trong view `Side` để đáy chạm mặt tiếp xúc bánh xe/chân người (`|z_đáy − z_ground| ≤ 0,15 m`, dưới ngưỡng `0,20 m` của Rubric).
4. **`R-03096-04` (Kích thước & Lớp):** Ôm sát thân vật thực tế, siết độ dư nóc (`top − zmax`) và hạn chế sai lệch kích thước từng chiều `≤ 15%` (`Car / Truck / Bus / Cyclist / Pedestrian`).
5. **`R-03096-05` (Che khuất `occluded`):** `occluded = 1` khi bị che `≥ 20%` thân vật bởi xe khác, hàng rào, dải cây hoặc trụ biển trên camera nhìn rõ nhất; `0` khi thấy `> 80%`.
6. **`R-03096-06` (Thưa điểm & `E5 / E6`):** Gán mọi vật trong `√(x²+y²) ≤ 50,0 m` có `≥ 5` điểm LiDAR phi-mặt-đất (`≤ 30 m` bỏ sót = `E5` nặng gây `Rework`); xóa hộp ma `< 5` điểm hoặc trùng (`BEV-IoU > 0,30`).
7. **`R-03096-07` (Tâm hộp):** Lệch tâm cụm điểm `≤ 0,25 m`, đảm bảo `BEV-IoU ≥ 0,70`.
8. **`R-03096-08` (Biên `50 m` & Đa cam):** Không dịch tâm giả tạo ra ngoài `50,0 m`; bắt buộc đối chiếu đa cam (`cam01/03/05–09`) cho xe làn đối diện (`cam09`), góc rìa (`cam05/06`) và vỉa hè/cổng (`cam07/08`).

---

## 3. Quy trình Cổng QC Vòng 3 (`T6`)

1. **Đầu vào:** `r1_L1_K2.csv`, `r1_L2_K2.csv`, `r1_L3_K2.csv` (hoàn tất sau khi `Hai` khóa `r1_L3_K2.csv`).
2. **Bắt buộc chạy Cổng QC `checks.py` trước mỗi lần chuyền (`T → K1 → K2`):**
   ```sh
   python ket-qua/checks.py ket-qua/snapshots/<snapshot>.csv --data-vf Data-VF
   ```
   - Mọi cờ thật từ `R_DAY_STRICT`, `R_HEADROOM`, `R_CLASS_SIZE_CONFLICT`, `R_NON_GROUND_PTS`, `R_DUP_IOU`, `R_PTS` phải sửa dứt điểm trước khi xuất snapshot; cờ giả đã xác minh bằng `bev_viz.py` + ảnh camera (như bụi cây `R_DAY` hay xe 1 mặt cản `R_YAW_PCA`) phải ghi lý do rõ trong nhật ký kiểm.
3. **Nhật ký Vòng 3 ([audit_log_r2.csv](audit_log_r2.csv)):** Ghi đủ `14` cột theo mẫu, bắt buộc điền **`co_bi_script_co`** (`co` nếu hộp đó bị `checks.py` cắm cờ trước khi sửa, `khong` nếu người kiểm tự phát hiện ngoài script).
4. **Khóa bản `v1` & Nghiệm thu QC 5:** Khi đủ 3 bản `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`, QA Lead (`Linh`) rút mẫu `qc5.csv` (`≥ 60` cuboid, `≥ 20`/phần việc), `qc5-frames.csv` (`≥ 2` frame/phần việc = `6` frame) và ký `decision.md` trước khi đối chiếu Gold (nếu có).
