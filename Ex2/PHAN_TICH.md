# Phân tích và thiết kế — Kỳ nghỉ rẻ nhất

## 1. Input và output

`nightly` là list số nguyên không âm hoặc số thực biểu diễn giá nghìn đồng;
`nightly[d]` là giá đêm thứ `d`, với ngày nhận phòng cũng bắt đầu từ 0. `k` là
số đêm và `budget` là ngân sách.

| Hàm | Input | Output thông thường | Trường hợp biên |
|---|---|---|---|
| `window_totals(nightly, k)` | list giá, số nguyên `k` | List có `len(nightly)-k+1` tổng cửa sổ | `k > n` trả `[]`; `k <= 0` báo `ValueError` |
| `cheapest_stay(nightly, k)` | list giá, `k` | `(ngày nhận phòng, tổng giá)` | Không có cửa sổ trả `None`; giá bằng nhau chọn ngày sớm nhất |
| `stays_within(nightly, k, budget)` | list giá, `k`, ngân sách | List ngày nhận phòng tăng dần | Không có ngày phù hợp trả `[]`; `k > n` cũng trả `[]` |
| `stay_report(nightly, k, budget)` | list giá, `k`, ngân sách | Hai dòng báo cáo | `k > n` trả một dòng thiếu bảng giá; `k <= 0` báo `ValueError` |

Với bảng rỗng, mọi `k > 0` đều lớn hơn số đêm 0: `window_totals` và
`stays_within` trả list rỗng, `cheapest_stay` trả `None`, còn báo cáo ghi
`k đêm: bảng giá chỉ có 0 đêm`. `k = 1` trả chính bảng giá dưới dạng cửa sổ;
`k = n` tạo đúng một cửa sổ.

## 2. Quy trình bốn bước

1. **Tính lại từ đầu:** với mỗi ngày nhận phòng `d`, cộng
   `nightly[d] + ... + nightly[d + k - 1]`. Mỗi cửa sổ tốn `k` phép cộng,
   tổng thể `O((n-k+1)k)`, gần `O(nk)`.
2. **Tìm phần lặp:** hai cửa sổ liên tiếp chỉ khác một vị trí. Cửa sổ tại `d`
   bỏ đêm `nightly[d]`; cửa sổ tại `d+1` thêm đêm `nightly[d+k]`. `k-1` đêm
   ở giữa là phần bị cộng lại không cần thiết.
3. **Bỏ phần lặp:** tính tổng cửa sổ đầu một lần, sau đó cập nhật:

   ```python
   total = total + nightly[i] - nightly[i - k]
   ```

   Mỗi lần trượt chỉ có một phép cộng và một phép trừ, nên `window_totals`
   chạy `O(n)` thời gian và dùng `O(n-k+1)` bộ nhớ cho kết quả.
4. **Đối chiếu:** so sánh từng tổng cửa sổ với cách cộng tay; kiểm tra cửa sổ
   cuối, `k = 1`, `k = n`, `k > n`, ngân sách đúng bằng tổng và trường hợp
   bằng giá. `cheapest_stay` chỉ thay ứng viên khi tổng mới **nhỏ hơn**, nhờ
   đó giữ ngày sớm nhất khi bằng giá.

## 3. Giải thuật `window_totals`

1. Nếu `k <= 0`, ném `ValueError("số đêm phải lớn hơn 0")`.
2. Nếu `k > len(nightly)`, trả `[]` vì không thể tạo cửa sổ.
3. Cộng `k` đêm đầu để có tổng cửa sổ ngày 0 và đưa vào kết quả.
4. Với mỗi vị trí `index` từ `k` đến `n-1`, cộng giá đêm mới
   `nightly[index]`, trừ giá đêm cũ `nightly[index-k]`, rồi lưu tổng mới.
5. Trả list tổng theo thứ tự ngày nhận phòng.

Lưu đồ dạng chữ:

```text
Bắt đầu
   |
kiểm tra k <= 0? -- có --> ValueError
   | không
k > n? ---------- có --> trả []
   | không
tính tổng k đêm đầu, lưu total và kết quả
   |
còn đêm mới? -- có --> total += đêm mới - đêm cũ --> lưu total --> lặp
   |
  không
trả kết quả --> Kết thúc
```

### Chạy tay với k = 3

Kịch bản dùng bảng giá:

```text
nightly = [1000, 1000, 1000, 1000, 1100, 700, 800, 800, 800, 900, 1000, 1000, 1000, 1050]
```

| Ngày nhận | Cửa sổ | Tổng cũ | Đêm thêm | Đêm bớt | Tổng mới |
|---:|---|---:|---:|---:|---:|
| 0 | 1000, 1000, 1000 | — | — | — | 3000 |
| 1 | 1000, 1000, 1000 | 3000 | 1000 | 1000 | 3000 |
| 2 | 1000, 1000, 1100 | 3000 | 1100 | 1000 | 3100 |
| 3 | 1000, 1100, 700 | 3100 | 700 | 1000 | 2800 |
| 4 | 1100, 700, 800 | 2800 | 800 | 1000 | 2600 |
| 5 | 700, 800, 800 | 2600 | 800 | 1100 | 2300 |
| 6 | 800, 800, 800 | 2300 | 800 | 700 | 2400 |
| 7 | 800, 800, 900 | 2400 | 900 | 800 | 2500 |
| 8 | 800, 900, 1000 | 2500 | 1000 | 800 | 2700 |
| 9 | 900, 1000, 1000 | 2700 | 1000 | 900 | 2800 |
| 10 | 1000, 1000, 1000 | 2800 | 1000 | 1000 | 2800 |
| 11 | 1000, 1000, 1050 | 2800 | 1050 | 1000 | 2850 |

```

Sáu lần trượt đầu đã cho thấy đúng quy tắc thêm đêm mới và bớt đêm cũ. Cửa
sổ nhỏ nhất là ngày 5 với 2300; ngân sách 2500 vừa đủ cho các ngày 5, 6 và 7,
đúng với kịch bản chạy thử.

## 4. Bộ dữ liệu kiểm thử

| # | Input chính | Kết quả mong đợi | Kết quả chạy thật |
|---:|---|---|---|
| 1 | `[2,4,6,8,10]`, `k=3` | `[12,18,24]` | `[12,18,24]` |
| 2 | `[5,1,4,1,5]`, `k=2` | `(1,5)`, giữ ngày sớm khi bằng giá | `(1,5)` |
| 3 | `[100,100,100,100]`, `k=2`, budget 200 | `[0,1,2]` | `[0,1,2]` |
| 4 | `[1,2]`, `k=3` | `[]`, `None`, báo bảng có 2 đêm | Đúng như mong đợi |
| 5 | `[]`, `k=1` | `[]`, `None` | Đúng như mong đợi |
| 6 | `[1,2]`, `k=0` | `ValueError("số đêm phải lớn hơn 0")` ở mọi hàm | Đúng như mong đợi |

Ngoài ra có test `k=1`, `k=n` và dữ liệu 365.000 đêm với `k=90.000` để kiểm
tra đủ năm bẫy và hiệu năng.

## 5. Độ phức tạp và số phép cộng

Với `n = 365.000`, `k = 90.000`, cách tính lại từ đầu tạo
`n-k+1 = 275.001` cửa sổ, mỗi cửa sổ cần khoảng `k-1 = 89.999` phép cộng:

```text
275.001 × 89.999 ≈ 24.750.000.099 phép cộng
```

Cửa sổ trượt cộng `k` đêm đầu (khoảng `89.999` phép cộng) và mỗi lần trong
`n-k = 275.000` lần trượt có một phép cộng giá mới. Tổng khoảng `364.999`
phép cộng, cùng `275.000` phép trừ. Vì vậy cách trượt là `O(n)` thay vì
`O(nk)`, đáp ứng dữ liệu lớn trong giới hạn thời gian.
