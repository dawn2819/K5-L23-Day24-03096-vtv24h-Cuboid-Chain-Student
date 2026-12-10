# Guideline v0 · Nhóm `03096-vtv24h` (Tối ưu cho mô hình 3D)

- **Phạm vi & Hệ trục:** Cuboid `Shape` (không track) cho đối tượng trong bán kính ngang **`√(x² + y²) ≤ 50,0 m`** tính từ tâm hộp. Hệ LiDAR VF: `+x` trái, `+y` sau, `+z` lên; `yaw` từ `+x` ngược chiều kim đồng hồ (rad).
- **5 lớp cố định:** `Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`. *(Xem phân tích chi tiết các điểm sửa từ tài liệu BTC tại [phan_tich_guideline_btc.md](phan_tich_guideline_btc.md)).*

## 1. Quy tắc gán nhãn đo được (Rule ID)

| Rule ID | Chủ đề | Tiêu chí đo được & Chuẩn hóa cho mô hình học |
| --- | --- | --- |
| **`R-03096-01`** | **Hướng đầu (`yaw`)** | Mũi tên `yaw` **LUÔN chỉ về đầu vật lý/cấu trúc** (đầu xe/cabin/đèn pha với `Car/Truck/Bus`; bánh trước/tay lái với `Cyclist`; hướng mặt/ngực với `Pedestrian`), **không** suy theo chiều chạy nhất thời (xe lùi/đỗ ngược chiều vẫn giữ đầu xe). Sai số mục tiêu **`≤ 15°`** (để `BEV-IoU ≥ 0,70`, thay ngưỡng `30°` lỏng của BTC). `> 90°` = `E1` nặng; `15°–90°` = `E1` chính. |
| **`R-03096-02`** | **Người dắt xe & Xe 2 bánh** | **Đang ngồi/chống chân trên xe đạp, xe điện, xe máy** → `Cyclist` (ôm cả người + xe). **Người đang dắt bộ sát xe (khe hở ≤ 0,3 m)**: theo chuẩn mô hình học 5 lớp, gán **`Cyclist` hợp khối** (`l ∈ [1,5; 3,5] m`) để không bỏ xe đạp làm background và không vi phạm kích thước `Pedestrian` (`l ≤ 0,9 m`). *Ghi chú đối chiếu Gold BTC:* gắn cờ `E9` (`ambiguous_pending=yes`, CR `ĐX-01`) nếu Coach chốt chấm tách riêng thân người = `Pedestrian`. **Xe đạp/xe máy dựng trống không có người điều khiển** → **không gán**. |
| **`R-03096-03`** | **Đáy hộp chạm mặt tiếp xúc** | Siết chuẩn từ `0,30 m` (BTC) xuống **`\|z_đáy − z_mặt_tiếp_xúc\| ≤ 0,15 m`** (an toàn trước ngưỡng chấm Gold `≤ 0,20 m` của Rubric). Hạ **cả khối hộp** ở view `Side` (không kéo riêng cạnh đáy làm lệch `h`). Tham chiếu mặt đường/vỉa hè ngay dưới bánh xe/bàn chân. |
| **`R-03096-04`** | **Kích thước & Ranh giới `Car / Truck / Bus`** | Ôm sát cụm điểm + thân xe thực tế, sai số từng chiều **`≤ 15%`** (Vòng 1–2; siết `≤ 5–10%` nếu áp dụng Đơn A ở Vòng 3). Phân tách vùng chồng lấn của `SIZES`: **`Car`** = xe con/SUV/MPV/bán tải (pickup cabin kép/đơn không thùng cao quá nóc)/van chở khách nhỏ (`l ≤ 5,6 m`, `h ≤ 2,15 m`); **`Truck`** = xe có thùng hàng rời/kín chuyên chở (`l ≥ 3,8 m`, `h ≥ 1,9 m`) hoặc van giao hàng thùng kín không cửa kính sau; **`Bus`** = xe khách thân dài chuyên tuyến (`l ≥ 7,5 m`, `h ≥ 2,7 m`). Xe minibus `5,6–7,5 m` ghi chú `ĐX-02`. |
| **`R-03096-05`** | **Che khuất (`occluded`)** | Bật `occluded = 1` khi **≥ 20%** phần thân vật bị che bởi vật khác trên camera chính hoặc bị khuất tia LiDAR (cố định 1 ngưỡng thay cho khoảng mờ `15–20%`), và `occluded = 0` khi thấy `> 80%`. |
| **`R-03096-06`** | **Thưa điểm & Vật bỏ sót (`E5/E6`)** | Bắt buộc gán khi vật nằm trong `50 m` **có ≥ 5 điểm LiDAR trên thân (đã trừ điểm mặt đường)** và nhận diện được lớp trên camera (`E5` nếu bỏ sót: `≤ 30 m` mức `nang`, `> 30–50 m` mức `chinh`). Vật ở `> 35 m` có **0 điểm LiDAR** trên thân dù thấy trên camera → **không bịa hộp 3D** (tránh nhiễu độ sâu), ghi log quét frame. Hộp `< 5` điểm phi-mặt-đất không có vật thật trên 7 camera → xóa (`E6`). |
| **`R-03096-07`** | **Tâm hộp & Hộp trùng (`E7/E6`)** | Tâm `(x, y)` lệch cụm điểm **`≤ 0,25 m`**, đảm bảo `BEV-IoU ≥ 0,70`. Hai hộp chồng lấn **`BEV-IoU > 0,30`** cho cùng 1 vật → xóa hộp thừa (`E6`). |
| **`R-03096-08`** | **Vùng biên 50 m & Kiểm đa cam** | Đối chiếu ít nhất camera chính + camera kề (`cam01/03/05–09`) với vật ở mép ảnh. Vật có tâm thật trong `[49,5; 50,5] m` phải giữ đúng tâm vật lý theo LiDAR, không dịch tâm ra `> 50 m` để né kiểm. |

## 2. Xử lý Ca mơ hồ & Khó chọn (Đoán vs. Cần Review vs. Khác)

Mỗi ca khó khi gán phải rơi vào đúng **1 trong 4 quyết định** sau (ghi từ khóa vào cột `ghi_chu` của nhật ký):

| Tình huống mơ hồ / Khó chọn | Quyết định | Hành động chuẩn & Điều kiện áp dụng |
| --- | --- | --- |
| **Che khuất một phần** (`≥ 5` điểm thân xe, thấy ≥ 1 góc + rõ lớp) | **Cho phép đoán (`allow_guess`)** | Suy đoán phần thân khuất theo kích thước chuẩn lớp (`Car ~4,4–4,8 m`), bắt buộc bật `occluded = 1` và chạm đáy (`R-03096-03`). |
| **Che khuất nặng (`1–4` điểm LiDAR ở `≤ 35 m`) hoặc cắt mép `cam01`** | **Bắt buộc Review (`need_review`)** | Tham chiếu camera hông/sau (`cam05–09`) + BEV; vẫn ghi chú `need_review` để `K1/K2` đối chiếu lại tâm và lớp. |
| **Vật ở `> 35 m` có `0` điểm LiDAR trên thân** (chỉ thấy nóc trên cam) | **Không gán (`low_lidar_skip`)** | Tuyệt đối không bịa hộp 3D từ ảnh 2D; ghi vào nhật ký quét frame để giải trình `E5`. |
| **`Pedestrian` xa `30–50 m`** (cụm điểm tròn, không thấy mặt trên cam) | **Cho phép đoán (`allow_guess`)** | Ước lượng `yaw` theo dáng bước/lưng trên camera; không bắt lỗi `E1` trừ khi ngược hẳn dáng chạy rõ ràng. |
| **Xe van/minibus đối xứng mờ `> 35 m` hoặc lóa đèn** | **Bắt buộc Review (`need_review`)** | Soi kính lái/gương ở 7 cam; nếu vẫn mơ hồ tạm giữ hướng làn chạy và gắn `need_review` cho `K2` chốt. |
| **Người dắt xe đạp sát thân (`≤ 0,3 m`) & Minibus `5,6–7,5 m`** | **Phân xử `E9` (`pending`)** | Theo ML: dắt sát → `Cyclist` hợp khối (`R-03096-02`), minibus → ghi chú lớp; gắn `E9` + `ambiguous_pending=yes` chờ duyệt `ĐX-01/02`. |
| **Người đứng cạnh dãy xe đạp dựng trống (`0,3–1,0 m`)** | **Tách riêng + Review (`need_review`)** | Chỉ gán `Pedestrian` ôm riêng thân người; **không gán** xe đạp dựng trống; chuyển `K1` kiểm lại mép hộp. |
| **Vật sau hàng rào/dải cây (`≤ 50 m`), nghi cột/tán cây thành vật** | **Không gán nếu vật tĩnh (`E6`) / Review nếu nghi ngờ** | Xe/người thật sau hàng rào có `≥ 5` điểm vẫn gán (`occluded=1`); cột/cây/trạm buýt thì xóa (`E6`), còn nghi ngờ → `need_review`. |

## 3. Bảng mã lỗi chốt (E1–E8 + E9, E10)

| Mã | Tên lỗi | Tiêu chí nhận ra | Mức |
| --- | --- | --- | --- |
| `E1` | Sai hướng | Ngược đầu (`> 90°`): **`nang`**; lệch hướng (`15°–90°`): **`chinh`** (hoặc `30°–90°` khi so baseline BTC) | `nang` / `chinh` |
| `E2` | Sai đáy z | Đáy hộp lơ lửng hoặc chìm quá **`0,15 m`** (Vòng 3/Gold: `0,20 m`) so với mặt tiếp xúc | `chinh` |
| `E3` | Sai kích thước | Chiều `l, w, h` lệch quá **`15%`** so với vật thật hoặc ngoài khoảng hợp lý của lớp | `chinh` |
| `E4` | Sai lớp | Nhầm `Car/Truck/Bus` hoặc `Pedestrian/Cyclist` (an toàn: `Pedestrian ↔ Cyclist` = **`nang`**) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật đủ điều kiện (`[R-03096-06]`) trong `50 m` chưa có hộp: `≤ 30 m` (**`nang`**), `30–50 m` (`chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma / Trùng | Hộp không có vật thật (`< 5` điểm thân xe và trống trên 7 cam) hoặc trùng `BEV-IoU > 0,30` | `chinh` |
| `E7` | Lệch tâm | Tâm hộp lệch cụm điểm `> 0,25 m` (mắt thường) hoặc `BEV-IoU ∈ [0,50; 0,70)` (so Gold) | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai so với ngưỡng che khuất **`20%`** (`[R-03096-05]`) | `nhe` |
| `E9` | Xung đột chuẩn | Ca vướng mâu thuẫn chuẩn ML vs quy ước BTC (vd: người dắt xe đạp, minibus), cần phân xử | `nhe` |
| `E10` | Lọt tự kiểm | Lỗi cơ bản (`E1 > 90°`, `E2 > 0,3 m`, `E6`) còn tồn sau Vòng 1 Self-Review của Tác giả | `chinh` |
