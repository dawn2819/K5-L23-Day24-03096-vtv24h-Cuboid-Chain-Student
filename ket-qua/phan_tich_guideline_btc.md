# Phân tích điểm bất hợp lý trong hướng dẫn của Ban Tổ Chức & Đề xuất sửa cho mô hình học

Tài liệu này rà soát toàn bộ tài liệu và mã nguồn starter của BTC (`README.md`, `docs/lab-day24.html`, `docs/lab/nhap-mon-day-24.html`, `RUBRIC.md`, `scripts/checks_starter.py`, `scripts/prelabel.py`, `scripts/audit_report.py`, `scripts/bev_viz.py`, `Data-VF/sequence_01/calib.json`) cùng dữ liệu thực tế `Data-VF/` (18 frame mẫu ngẫu nhiên) để chỉ ra **8 điểm bất hợp lý / mâu thuẫn / thiếu chuẩn hóa**, giải thích tác động tiêu cực tới mô hình học 3D (như PointPillars) và cách `guideline_v0.md` đã khắc phục.

---

## Tóm tắt nhanh 8 vấn đề phát hiện

| # | Chủ đề | Điểm bất hợp lý trong tài liệu/code BTC | Hệ quả cho mô hình học & chấm điểm | Cách sửa trong `guideline_v0` & `cr_form` |
| --- | --- | --- | --- | --- |
| 1 | **Đầu xe vs Hướng di chuyển** | Sơ đồ `huong-hop.png` và mục 11 nói hướng theo **đầu xe**, nhưng mục T4 (`lab-day24.html`) lại gợi ý luật bắt `E1` theo **chiều di chuyển của nhóm xe** | Xe lùi, xe đỗ ngược chiều bị gán sai 180° trong bài toán single-frame → nhiễu nhãn `yaw` | Khóa cứng `[R-03096-01]`: `yaw` luôn chỉ **đầu vật lý/cấu trúc**, không dùng vận tốc suy đoán |
| 2 | **Ngưỡng `E1 ≤ 30°` vs `BEV-IoU ≥ 0,70`** | `E1` coi lệch `≤ 30°` là đạt, nhưng đo thực tế trên `prelabel.py` cho thấy `Car 4,4×1,8 m` lệch `20°` đã tụt `BEV-IoU = 0,662 < 0,70` (bị tính lỗi `E7`) | Hộp "đạt E1" vẫn rớt `E7` khi so Gold và làm lệch góc dự đoán của anchor | Siết mục tiêu `E1` xuống **`≤ 15°`** (`BEV-IoU = 0,725 > 0,70`) |
| 3 | **Người dắt xe đạp & Xe 2 bánh** | `nhap-mon-day-24.html` bảo gán người dắt xe là `Pedestrian`, bỏ mặc thân xe dài ~1,8 m không có box (nếu ôm cả xe sẽ vi phạm `SIZES["Pedestrian"] ≤ 0,9 m`), đồng thời bỏ sót quy ước xe máy/xe đạp dựng trống | Gây biến dạng phân phối anchor `Pedestrian`, bỏ sót vật cản kim loại ~1,8 m thành background, làm model nhầm xe đạp dựng trống với `Cyclist` | `[R-03096-02]`: Dắt bộ sát xe (≤ 0,3 m) tối ưu cho ML là `Cyclist` hợp khối; xe dựng trống không gán; lập `ĐX-01` xin phân xử đối chiếu Gold |
| 4 | **Chồng lấn `SIZES` (`Car/Truck/Bus`)** | `checks_starter.py` đặt `Truck = (2,0–16,0) × (1,5–2,6) × (0,8–4,1)`, bao trùm toàn bộ `Car` và nửa `Bus`, không phân rõ pickup/cargo van/minibus | Gán nhầm `Car → Truck` không bao giờ bị `rule_size` bắt; nhãn lớp nhập nhằng giữa van giao hàng, pickup, minibus | `[R-03096-04]`: Định nghĩa tường minh theo công năng thùng hàng & kính hông + lập `ĐX-02` & sửa `checks.py` |
| 5 | **Ngưỡng đáy `E2` & lỗi `ground_z`** | Bảng 8.1 ghi `E2 > 0,30 m`, nhưng `RUBRIC.md` và `prelabel.py` chấm ở `0,20 m`. Hàm `ground_z` dùng `percentile(z, 5)` không lọc nhiễu/vỉa hè | Học viên căn theo `0,30 m` sẽ mất điểm Gold `0,20 m`; `ground_z` báo cờ giả khi xe đậu sát vỉa hè | `[R-03096-03]`: Siết `E2 ≤ 0,15 m`; đề xuất sửa `ground_z` bằng median các điểm nền ổn định (`checks.py`) |
| 6 | **`rule_pts < 5` & `E5` "thấy rõ trên camera"** | `points_in_box` đếm cả điểm mặt đường; mục 8.1 bắt gán `E5` chỉ cần "thấy rõ trên camera" dù 0 điểm LiDAR | Hộp ma sát mặt đường vẫn ≥ 5 điểm nên thoát `rule_pts`; ép gán 3D từ ảnh 2D khi 0 điểm LiDAR gây sai sâu hàng mét (`hallucination`) | `[R-03096-06]`: Trừ điểm mặt đường (`z > z_ground + 0,15 m`) khi đếm điểm; không bịa hộp `> 35 m` nếu 0 điểm LiDAR |
| 7 | **Ngưỡng `occluded` "15–20%" mơ hồ** | Không chốt 15% hay 20%, không nói đo theo 2D camera hay 3D LiDAR | K1 và K2 mâu thuẫn liên tục ở lỗi `E8`, thuộc tính `occluded` mất nhất quán | `[R-03096-05]`: Chốt 1 ngưỡng **`≥ 20%`** thân vật bị che trên camera chính hoặc LiDAR |
| 8 | **Thiếu Self-Review, biên `50 m` & `audit_report.py`** | Cấm tự kiểm chính mình (không có bước Self-Review log); biên `50 m` cắt cứng theo tâm; `audit_report.py` không tổng hợp bảng `nguon_loi=K1` | Lỗi sơ đẳng dồn sang K1 gây quá tải; hộp vùng `49,8–50,2 m` biến mất khỏi `script_eval` giữa các lượt | Thêm Vòng 1 Self-Review (`audit_log_self.csv`), khóa tâm vùng biên (`[R-03096-08]`), thống kê riêng `nguon_loi=K1` |

---

## Phân tích chi tiết từng điểm bất hợp lý

### 1. Mũi tên `yaw`: Đầu xe vật lý vs. Hướng di chuyển (và sự nhầm lẫn hệ trục)
- **BTC hướng dẫn:**
  - `README.md` (mục A) và `docs/lab/nhap-mon-day-24.html` (`#huong-hop`): minh họa mũi tên hướng về **đầu xe (đèn pha)**, sai nếu chỉ về đuôi (đèn hậu).
  - Tuy nhiên, ở mục T4 (`docs/lab-day24.html` dòng 240), khi gợi ý viết script bắt `E1`, BTC lại viết: *"ví dụ E1 ngược đầu: hướng ngược chiều di chuyển của hộp cùng nhóm"*. Còn mục 11 (dòng 377) lại ghi: *"quy ước hướng theo đầu xe nếu xe đứng yên"* — khiến người gán dễ hiểu nhầm rằng khi xe chuyển động thì gán theo hướng chạy.
- **Tại sao bất hợp lý cho mô hình học:**
  - Bài toán Day 14/Day 24 dùng **single-frame PointPillars** (không có tracking hay chuỗi thời gian — mục 1 xác nhận *"Không gán track, không nội suy"*). Từ một đám mây điểm tĩnh ở 1 thời điểm `t`, mô hình không có thông tin vận tốc `v` để biết xe đang tiến hay đang **lùi (reversing)**, hoặc đang đậu ngược chiều trên đường (như gặp trong khu dân cư/bãi đỗ).
  - Mô hình học nhận biết góc `yaw` dựa vào **hình thái 3D bất biến**: độ dốc nắp capo trước vs đuôi cụt/cốp sau, vị trí cabin xe tải, kính chắn gió. Nếu gán theo "chiều di chuyển" khi xe lùi hoặc theo heuristic "cùng chiều nhóm xe" trên đường hai chiều có dải phân cách (rất phổ biến trong `Data-VF/sequence_01..05`), nhãn `yaw` bị lật 180° trên cùng một hình dáng 3D, làm mô hình phân kỳ khi học `sin/cos(yaw)`.
  - Ngoài ra, kiểm tra `Data-VF/sequence_01/calib.json` cho thấy `cam01/cam03` nhìn theo `-y_velo` (phía trước ego-car), `cam09` nhìn theo `+y_velo` (phía sau), còn `+x_velo` sang trái. Trong `bev_viz.py` (dòng 37) và `checks_starter.py` (dòng 31), trục dọc `l` của hộp ứng với `(cos(yaw), sin(yaw))`. Nghĩa là xe đi cùng chiều phía trước ego-car có `yaw ≈ -π/2` (270°), **không phải `0°`**.
- **Sửa trong `guideline_v0` (`[R-03096-01]`):** Bắt buộc gán `yaw` 100% theo **đầu vật lý/giải phẫu** trên mọi trạng thái (đang chạy, đang lùi, đang đỗ), đối chiếu 7 camera (`cam01/03/05–09`) để xác nhận đầu/đuôi. Không dùng heuristic "cùng chiều nhóm xe" để tự động lật `yaw` nếu chưa kiểm làn ngược chiều.

### 2. Mâu thuẫn toán học giữa ngưỡng `E1 ≤ 30°` và ngưỡng `BEV-IoU ≥ 0,70` (`E7` & `prelabel.py`)
- **BTC hướng dẫn:**
  - Bảng 8.1 (`docs/lab-day24.html` dòng 284): *"Lệch 30°–90° = lệch hướng, ghi E1 mức chính (khớp ngưỡng 'hộp đúng' d ≤ 30°)"*.
  - Bảng 8.1 (dòng 290) & `RUBRIC.md` (dòng 26): *"Các cặp có BEV-IoU từ 0,50 đến dưới 0,70 vẫn được tính khi đo F1 và được ghi riêng là lỗi E7"*.
- **Kiểm chứng toán học trực tiếp trên `scripts/prelabel.py` (`bev_iou`):**
  Với một chiếc `Car` tiêu chuẩn (`l = 4,4 m, w = 1,8 m`), tâm trùng khớp tuyệt đối `(0, 0)` và kích thước chuẩn 100%, chỉ xoay góc `yaw`:
  - Lệch `15°` → `BEV-IoU = 0,725` (đạt `≥ 0,70`)
  - Lệch `20°` → `BEV-IoU = 0,662` (**rơi xuống lỗi `E7`!**)
  - Lệch `25°` → `BEV-IoU = 0,606`
  - Lệch `30°` → `BEV-IoU = 0,554` (suýt trượt luôn ngưỡng ghép `0,50` của F1!)
  Với `Bus` (`12 m × 2,6 m`), góc lệch chỉ cần `10–12°` đã làm `BEV-IoU < 0,70`.
- **Sửa trong `guideline_v0` (`[R-03096-01]`):** Siết tiêu chuẩn xoay trong nhóm xuống **`≤ 15°`** để đồng bộ với mục tiêu `BEV-IoU ≥ 0,70`, tránh tình trạng đạt `E1` nhưng bị phạt `E7` khi so Gold.

### 3. Người dắt xe đạp (`hoi-an.jpg`) & Xe hai bánh trên đường phố thực tế
- **BTC hướng dẫn:**
  - `docs/lab/nhap-mon-day-24.html` dòng 110: *"Với quy ước lab, người đang dắt xe được gán Pedestrian, tức người đi bộ. Cyclist áp dụng cho người đang điều khiển xe hai bánh khi ngồi trên xe."*
  - `scripts/checks_starter.py` dòng 18–19: `Pedestrian` có `l ∈ [0,3; 0,9]`, `w ∈ [0,3; 0,9]`; `Cyclist` có `l ∈ [1,6; 3,5]`, `w ∈ [0,5; 1,5]`.
  - `docs/lab-day24.html` mục 9.2 (dòng 364): Đề xuất "Đơn B: Cyclist tách thành hai hộp: hộp người và hộp xe", nhưng chính BTC lại lưu ý Task 5 nhãn cố định (`Car, Truck, Bus, Cyclist, Pedestrian`) không có nhãn `Bicycle/Vehicle` riêng.
- **Tại sao bất hợp lý cho mô hình học:**
  1. **Xung đột kích thước & bỏ sót vật cản:** Khi người dắt xe đạp/xe máy (kể cả xe đạp chở hàng như trong `hoi-an.jpg` hoặc dắt xe dọc vỉa hè như ngữ cảnh `s01f43, s01f45` trong `Data-VF`), phần khung xe dài `1,7–2,0 m` dính liền với người. Nếu gán `Pedestrian` mà chỉ ôm người (`l ≤ 0,9 m`), toàn bộ chiếc xe đạp kim loại phản xạ LiDAR mạnh bị bỏ ngoài nhãn (coi như background, gây nguy hiểm cho lập kế hoạch quỹ đạo xe tự lái và làm nhiễu negative samples). Nếu ôm cả người + xe vào hộp `Pedestrian`, kích thước `~1,9 m` vượt gấp đôi ngưỡng `0,9 × 1,15 = 1,035 m` của `rule_size`, phá hỏng phân phối kích thước anchor của lớp `Pedestrian` trong PointPillars!
  2. **Thiếu quy ước cho xe máy / xe đạp điện & xe dựng trống:** Quan sát thực tế `Data-VF` (`s04f50`, `s01f22`, `s03f09`, `s03f47`, `s05f49`, `s01f43`, `s01f57`) cho thấy rất nhiều **người đi xe máy / xe máy điện** đang chạy và **hàng chục xe đạp/xe máy dựng trống** trên vỉa hè (`s03f24`, `s02f25`, `s05f49`, `s01f43`). BTC không ghi rõ trong 5 lớp cố định rằng xe máy có người lái gộp vào `Cyclist`, còn xe hai bánh dựng trống thì bỏ qua không gán.
- **Sửa trong `guideline_v0` (`[R-03096-02]`):**
  - Chuẩn ML (trong khuôn khổ 5 lớp cố định): Mọi xe 2 bánh (xe đạp, xe điện, xe máy) **có người ngồi điều khiển hoặc đang giữ tay lái dắt sát thân (khe hở ≤ 0,3 m)** gán hợp khối `Cyclist` (`l ∈ [1,5; 3,5] m`). Xe dựng trống không người → không gán.
  - Để bảo toàn điểm nếu Gold ẩn của BTC vẫn giữ quy ước tách riêng thân người = `Pedestrian` khi dắt bộ, nhóm tạo sẵn đề xuất `ĐX-01` trong `cr_form.csv` để xác nhận với Coach trước Vòng 3 và đánh dấu `E9` cho ca dắt bộ.

### 4. Khoảng kích thước `SIZES` chồng lấn & Thiếu ranh giới `Car / Truck / Bus`
- **BTC hướng dẫn (`scripts/checks_starter.py` dòng 14–20):**
  - `Car`: `l (3,8–5,3)`, `w (1,7–2,1)`, `h (1,4–2,1)`
  - `Truck`: `l (2,0–16,0)`, `w (1,5–2,6)`, `h (0,8–4,1)`
  - `Bus`: `l (10,0–18,5)`, `w (2,5–3,1)`, `h (3,0–3,5)`
- **Bất hợp lý:**
  1. `Truck` có cận dưới `l = 2,0 m`, `w = 1,5 m`, `h = 0,8 m` — nhỏ hơn cả một `Car` và thấp hơn `Pedestrian`! Khoảng của `Truck` **bao trùm 100% khoảng của `Car`** và trùng với nửa dưới của `Bus` (`10–16 m`). Khi nhân thêm dung sai ±15% (`[1,7; 18,4] × [1,275; 2,99] × [0,68; 4,715]`), `rule_size` gần như vô hiệu với mọi hộp mang nhãn `Truck`.
  2. Trên ảnh thật `Data-VF` (`s03f09`, `s05f02`, `s05f14`, `s02f11`, `s01f06`, `s01f27`) xuất hiện nhiều **van chở hàng kín thùng**, **minibus / Iveco nóc cao**, **xe tải thùng hở nhỏ**, và **MPV/minivan cỡ nhỏ**. Tài liệu BTC chỉ ghi "ranh giới Car/Truck (bán tải, van)" ở T1 mà không có tiêu chí phân lớp, cũng như không xử lý xe minibus `5,6–7,5 m` (nhỏ hơn cận `10,0 × 0,85 = 8,5 m` của `Bus`).
  3. Mục 9.2 Đơn A đòi siết sai số kích thước còn `±5% / ±10%` nhưng `rule_size` lại kiểm trên khoảng min–max toàn lớp chứ không kiểm sai số so với vật thật!
- **Sửa trong `guideline_v0` (`[R-03096-04]`):** Phân tách rõ theo thiết kế thân xe (Pickup không thùng cao & MPV gia đình ≤ 5,6 m → `Car`; xe có thùng hàng rời/van chở hàng kín chuyên dụng → `Truck`; xe khách chuyên tuyến `l ≥ 7,5 m, h ≥ 2,7 m` → `Bus`). Bổ sung luật mới trong `checks.py` ở Vòng 2 để bắt riêng nhóm ranh giới `Car/Truck/Bus`.

### 5. Mâu thuẫn ngưỡng đáy `E2` (`0,30 m` vs `0,20 m`) và lỗi hàm `ground_z`
- **BTC hướng dẫn:** Bảng 8.1 (`lab-day24.html` dòng 285) và `rule_day` (`checks_starter.py` dòng 62) định nghĩa lỗi `E2` là lệch quá **`0,30 m`**. Trong khi đó, `RUBRIC.md` (dòng 28) yêu cầu *"sai số đáy trung bình ≤ 0,20 m"* để đạt điểm tối đa, và `prelabel.py` (dòng 152) tính hộp bị sửa nếu `bottom > 0,20 m`.
- **Lỗi kỹ thuật của `ground_z` (`checks_starter.py` dòng 40–49):** Lấy `np.percentile(z, 5)` trong vành đai `l+4, w+4` quanh hộp. Nếu mặt đường có điểm nhiễu phản xạ đa tia (`z` âm sâu), hố ga, hoặc xe chạy sát vỉa hè/dải phân cách thấp hơn/cao hơn bánh xe, phân vị 5% bị tụt xuống khiến `rule_day` báo sai giả (False Positive).
- **Sửa trong `guideline_v0` (`[R-03096-03]`):** Siết chuẩn gán nhãn ngay từ Vòng 1 về **`≤ 0,15 m`** so với mặt tiếp xúc thực tại bánh xe/bàn chân để an toàn tuyệt đối trước cả ngưỡng `0,20 m` của Rubric.

### 6. Lỗ hổng `rule_pts` đếm cả điểm mặt đường & `E5` "thấy rõ trên camera" dù 0 điểm LiDAR
- **BTC hướng dẫn:**
  - `checks_starter.py` dòng 34–38 & 73: `points_in_box(box)` lấy toàn bộ điểm trong `±h/2`, bao gồm cả **hàng chục điểm mặt đường** lọt vào đáy hộp; do đó một **hộp ma trống rỗng đặt sát mặt đất** vẫn dễ dàng có `≥ 5` điểm và vượt qua `rule_pts`!
  - Bảng 8.1 (`lab-day24.html` dòng 288): *"Vật có đủ điểm (hoặc thấy rõ trên camera) trong 50 m mà không có hộp"*. Nếu một xe ở `40–50 m` bị xe trước che hoàn toàn khỏi tia LiDAR (**0 điểm LiDAR trên thân**) nhưng vẫn thấy nóc xe trên camera, việc ép người gán "tự ước lượng" tọa độ 3D `(x, y, z)` từ ảnh 2D đơn lẻ tạo ra sai số vị trí 1–3 m, khiến **mô hình LiDAR-only (`PointPillars`) phải học gán nhãn dương ở nơi đám mây điểm hoàn toàn trống rỗng**!
- **Sửa trong `guideline_v0` (`[R-03096-06]`):** Yêu cầu `≥ 5` điểm **phi-mặt-đất** (`z > z_ground + 0,15 m`) để bắt buộc gán ở vùng xa; không bịa hộp 3D ở `> 35 m` khi có `0` điểm LiDAR (ghi vào nhật ký frame quét để phân xử). Trong `checks.py` sẽ viết hàm `rule_non_ground_pts` thay thế cho giới hạn của `rule_pts`.

### 7. Ngưỡng `occluded` "15–20%" không rõ ràng về khoảng và modality
- **BTC hướng dẫn:** Bảng 8.1 dòng 291: *"occluded bật/tắt sai so với quy tắc 15–20% của Day 13"*. Khoảng `15–20%` vừa mơ hồ về con số, vừa không quy định đo trên ảnh 2D (camera) hay trên LiDAR 3D (trong thực tế LiDAR gắn trên nóc thường nhìn vượt qua xe thấp trong khi camera thấp hơn bị che, hoặc ngược lại ở góc mù giữa các camera).
- **Sửa trong `guideline_v0` (`[R-03096-05]`):** Chốt một ngưỡng duy nhất **`≥ 20%`** phần thân vật bị che khuất trên camera chính hoặc bị chắn tia LiDAR.

### 8. Thiếu bước Self-Review chính thức, biên `50 m` cứng và thiếu thống kê lỗi `K1` gây thêm
- **BTC hướng dẫn:** Khẩu hiệu *"không ai tự kiểm việc của mình"* khiến tác giả dễ đẩy lỗi sơ đẳng (hộp lơ lửng, ngược đầu rõ ràng) sang K1. Ngoài ra, `checks_starter.py` (dòng 96) lọc cứng `hypot(x, y) <= 50` làm hộp ở vùng `49,8–50,2 m` có thể "biến mất" giữa hai lượt kiểm nếu K1 dịch nhẹ tâm ra `50,1 m`. Cuối cùng, `scripts/audit_report.py` (dòng 46) chỉ đếm lỗi K1 bỏ sót (`source in {"T", "PL"}`) mà **không xuất mục `nguon_loi == "K1"`** dù `member_report_v0.md` có cột `"Gây thêm"`.
- **Sửa trong quy trình 3 vòng của nhóm:**
  1. Thiết lập **Vòng 1 = Self-Review bắt buộc** (`audit_log_self.csv` + `report_vong_1_self_review.md`) trước khi đưa sang `K1/K2` ở Vòng 2 và Vòng 3.
  2. Khóa quy tắc `[R-03096-08]` giữ nguyên tâm thật theo LiDAR ở vùng `[49,5; 50,5] m`.
  3. Tổng hợp riêng cột `"Gây thêm (nguon_loi = K1)"` thủ công/bổ sung bên cạnh đầu ra của `audit_report.py` trong `report_vong_2_cross_review.md`.

---

## Bảng hướng dẫn chi tiết các Ca mơ hồ / Khó chọn trên dữ liệu thật `Data-VF`

Tài liệu BTC chỉ nhắc chung *"với ca mơ hồ, ghi bằng chứng và chuyển phân xử"* mà không tách rõ **khi nào được phép suy đoán hình học, khi nào bắt buộc chuyển người sau review, và khi nào tuyệt đối không gán**. Bảng dưới áp dụng trực tiếp vào 18 frame của nhóm:

| Nhóm ca khó | Ví dụ thực tế trong 18 frame & tài liệu | Phân loại xử lý | Lý do kỹ thuật cho mô hình học |
| --- | --- | --- | --- |
| **Che khuất một phần rõ lớp** (`≥ 5` điểm thân xe, lộ đầu/đuôi) | Xe sedan nối đuôi ở `s04f20`, `s01f57`; xe đỏ khuất bụi cây trái `s05f02` | **Cho phép đoán (`allow_guess`)** + `occluded=1` | PointPillars cần kích thước đầy đủ của thân xe chứ không phải hộp cụt theo phần điểm nhìn thấy; sai số chiều khuất ≤ 15% chấp nhận được nếu giữ đúng đáy & cạnh lộ ra |
| **Che khuất nặng (`1–4` điểm ở `≤ 35 m`) hoặc cắt mép `cam01`** | SUV mép phải `s04f50`, đầu xe xanh mép phải `s05f49`, minivan mép trái `s02f11` | **Bắt buộc Review (`need_review`)** | Camera chính mất góc nhưng LiDAR 360° + `cam06/07/05/08` vẫn thấy toàn thân → cần người kiểm xác nhận, không bật `occluded=1` nhầm cho vật ngoài FOV `cam01` |
| **Vật `> 35 m` có `0` điểm LiDAR trên thân** | Xe xa sau đoàn xe ở `s04f20`, `s01f57` chỉ ló nóc trên cam | **Không gán (`low_lidar_skip`)** | Ảnh 2D đơn không cho phép nội suy độ sâu `(x, y, z)` chính xác; ép gán khiến mô hình LiDAR-only học positive box tại vùng rỗng điểm |
| **`Pedestrian` xa `30–50 m` hoặc khuất sau hàng rào** | Người đi bộ sau cây/hàng rào ở `s02f40`, `s02f11`, `s01f06` | **Cho phép đoán `yaw` (`allow_guess`)** | Ở `> 30 m`, cụm điểm người gần đối xứng tròn; đoán `yaw` theo dáng bước trên cam, không phạt `E1` nếu người kiểm khác ước lượng lệch nhưng hợp lý |
| **Xe van/tải nhỏ đối xứng ở xa (`> 35 m`) hoặc lóa sáng** | Van trắng-xanh & tải nhỏ ở `s03f09`, van bạc `s01f06`, tải ở `s01f27` | **Bắt buộc Review (`need_review`)** | Góc `yaw` ngược 180° trên xe vuông đầu-đuôi gây nhiễu nặng; phải kiểm đủ 7 camera ở vòng `K1/K2` trước khi chốt |
| **Người dắt xe đạp / đứng sát xe & Minibus `5,6–7,5 m`** | Ảnh `hoi-an.jpg`; cụm người + xe đạp `s01f43`, `s01f45`; Iveco trắng `s05f14` | **Phân xử `E9` (`ambiguous_pending=yes`)** | Liên quan trực tiếp sự lệch pha giữa chuẩn ML và Gold BTC (`ĐX-01`, `ĐX-02`); không tự suy diễn một phía, gắn cờ chờ Coach duyệt trước Vòng 3 |
| **Xe đạp/xe máy dựng trống & người đứng cạnh cách `0,3–1,0 m`** | Hàng xe đạp vỉa hè `s03f24, s02f25, s01f43`; dãy xe máy `s05f49` | **Không gán xe trống; tách người + Review (`need_review`)** | Xe không người là vật tĩnh không thuộc 5 lớp (`E6` nếu gán); nếu có người đứng cạnh cần `K1` soát biên hộp `Pedestrian` không ôm lấn sang xe |

