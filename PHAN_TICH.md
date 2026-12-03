# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào | Kết quả khi hợp lệ | Trường hợp không hợp lệ |
|---|---|---|---|
| `busiest_window_v1(trips, k)` | `trips`: list số chuyến theo từng giờ; `k`: số giờ liên tiếp | Bộ `(vị_trí_bắt_đầu, tổng_số_chuyến)` | Trả `None` nếu `k <= 0`, `k > len(trips)` hoặc dữ liệu rỗng |
| `busiest_window_v2(trips, k)` | Giống hàm v1 | Cùng kết quả với v1 nhưng dùng cách tính cửa sổ trượt | Trả `None` trong các trường hợp không hợp lệ như v1 |
| `window_message(trips, k)` | `trips`: list số chuyến; `k`: độ dài khung | Chuỗi thông báo khung giờ cao điểm | `k <= 0`: thông báo độ dài phải lớn hơn 0; thiếu dữ liệu: thông báo cần ít nhất k giờ |

Quy ước chỉ số giờ bắt đầu từ 0. Giờ kết thúc bằng `start + k - 1`. Nếu có nhiều khung có tổng bằng nhau, chọn khung sớm hơn. Trong code, điều này được bảo đảm bằng cách chỉ cập nhật kết quả khi tổng mới **lớn hơn** tổng tốt nhất, không cập nhật khi bằng nhau.

## 2. Giải pháp 1: Tính lại tổng từng khung

**Ý tưởng:** Tính tổng k phần tử của khung đầu tiên. Sau đó dịch điểm bắt đầu sang phải một vị trí và tính lại tổng của cả k phần tử trong khung mới. Cách này dễ hiểu nhưng lặp lại nhiều phép cộng.

**Minh họa:** Với dữ liệu mẫu và `k = 3`, khung giờ 0–2 có tổng `12 + 8 + 5 = 25`; khung 1–3 có tổng `8 + 5 + 4 = 17`. Tiếp tục xét từng khung, khung giờ 16–18 có tổng `47 + 66 + 58 = 171`, là lớn nhất.

**Mã giả:**
```text
nếu k <= 0 hoặc k > n: trả None
tính tổng k phần tử đầu tiên
lưu tổng đó và vị trí 0 là kết quả tốt nhất
với mỗi vị trí bắt đầu tiếp theo:
    đặt tổng hiện tại = 0
    cộng lần lượt k phần tử của khung
    nếu tổng hiện tại > tổng tốt nhất:
        cập nhật tổng tốt nhất và vị trí
trả về (vị trí tốt nhất, tổng tốt nhất)
```

## 3. Giải pháp 2: Cửa sổ trượt

**Ý tưởng:** Tính tổng khung đầu tiên một lần. Khi dịch cửa sổ sang phải, không cộng lại toàn bộ k phần tử; chỉ trừ chuyến ở đầu khung cũ và cộng chuyến mới đi vào cuối khung. Vì mỗi lần dịch chỉ cần cập nhật hai giá trị nên thuật toán chạy tuyến tính theo số giờ.

**Minh họa:** Khung 0–2 có tổng `25`. Dịch sang khung 1–3: `25 - 12 + 4 = 17`. Dịch tiếp sang khung 2–4: `17 - 8 + 6 = 15`. Tiếp tục đến khung 16–18, tổng đạt `171`.

**Mã giả:**
```text
nếu k <= 0 hoặc k > n: trả None
tính tổng k phần tử đầu tiên
lưu tổng đó và vị trí 0 là kết quả tốt nhất
với mỗi phần tử mới ở cuối cửa sổ:
    tổng hiện tại = tổng hiện tại - phần tử rời cửa sổ + phần tử mới
    nếu tổng hiện tại > tổng tốt nhất:
        cập nhật tổng tốt nhất và vị trí bắt đầu mới
trả về (vị trí tốt nhất, tổng tốt nhất)
```

## 4. Đo thời gian và số phép tính

Đo bằng `timeit`, mỗi trường hợp chạy một lần. Dữ liệu được tạo theo công thức `(i * 37) % 101`. Số phép tính ở GP1 là số lần thực hiện phép cộng khi tính lại từng khung: `(n-k+1)*k`. Ở GP2, tính k phép cộng ban đầu, sau đó mỗi lần trượt thực hiện một phép trừ và một phép cộng: `k + 2*(n-k)` phép tính số học.

| Số giờ n | k | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Phép cộng GP1 | Phép tính GP2 |
|---:|---:|---:|---:|---:|---:|
| 20.000 | 100 | 0.066003 | 0.001539 | 1.990.100 | 39.900 |
| 20.000 | 1.000 | 0.567603 | 0.002009 | 19.001.000 | 39.000 |
| 40.000 | 100 | 0.119164 | 0.003325 | 3.990.100 | 79.900 |
| 40.000 | 1.000 | 1.165483 | 0.003186 | 39.001.000 | 79.000 |
| 80.000 | 100 | 0.253382 | 0.005945 | 7.990.100 | 159.900 |
| 80.000 | 1.000 | 2.326909 | 0.006164 | 79.001.000 | 159.000 |

**Môi trường đo:** Python 3.13.5, Linux x86_64 (môi trường thực thi dùng để tạo bảng). Thời gian trên máy cá nhân có thể khác; nếu cần số đo đúng máy của mình, chạy lại đoạn đo `timeit` trên máy cá nhân và cập nhật bảng.

## 5. So sánh

| Tiêu chí | Giải pháp 1: tính lại từng khung | Giải pháp 2: cửa sổ trượt |
|---|---|---|
| Thời gian (Big-O) | `O((n-k+1) * k)` | `O(n)` |
| Bộ nhớ phụ (Big-O) | `O(1)` | `O(1)` |
| Kết quả đo | Thời gian tăng rõ khi n và k tăng | Nhanh hơn rõ rệt trong các lần đo |
| Dễ đọc, dễ bảo trì | Trực quan, dễ hiểu | Cần hiểu cách cập nhật cửa sổ |
| Phù hợp bối cảnh | Không phù hợp dữ liệu rất lớn | Phù hợp dữ liệu 175.200 giờ |

**Giải pháp được chọn:** Chọn giải pháp 2 cho `window_message`. Lý do là giải pháp cửa sổ trượt chỉ cần duyệt dữ liệu tuyến tính, không tính lại toàn bộ k phần tử ở mỗi vị trí. Vì vậy, nó phù hợp với dữ liệu 20 năm và đáp ứng tốt yêu cầu thời gian dưới 2 giây trong bài kiểm thử.

## 6. Chạy tay

Dữ liệu: `[3, 1, 4, 1, 5, 9]`, `k = 3`.

### Giải pháp 1

| Khung | Tổng | Số phép cộng khi tính khung |
|---|---:|---:|
| 0–2 | 3 + 1 + 4 = 8 | 3 |
| 1–3 | 1 + 4 + 1 = 6 | 3 |
| 2–4 | 4 + 1 + 5 = 10 | 3 |
| 3–5 | 1 + 5 + 9 = 15 | 3 |
| **Tổng** | **15 là lớn nhất** | **12 phép cộng** |

### Giải pháp 2

| Khung | Cách cập nhật tổng | Tổng | Phép tính cập nhật |
|---|---|---:|---:|
| 0–2 | 3 + 1 + 4 | 8 | 3 phép cộng ban đầu |
| 1–3 | 8 - 3 + 1 | 6 | 1 trừ, 1 cộng |
| 2–4 | 6 - 1 + 5 | 10 | 1 trừ, 1 cộng |
| 3–5 | 10 - 4 + 9 | 15 | 1 trừ, 1 cộng |
| **Tổng** | **15 là lớn nhất** | | **3 phép cộng ban đầu, 3 phép trừ và 3 phép cộng khi trượt** |

Kết quả của cả hai giải pháp là `(3, 15)`, tức khung bắt đầu ở giờ thứ 3 theo chỉ số từ 0, gồm các giờ 3–5.
