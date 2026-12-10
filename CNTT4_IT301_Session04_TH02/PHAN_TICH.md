# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Nhập thông tin | Tiền gửi (số nguyên 1.000.000 đến 10.000.000.000); lãi suất (0 đến 20, tối đa 2 số lẻ) | `Đã lưu: gửi 100.000.000đ, lãi 6.50%/năm.` | `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân` |
| 2. Số dư sau n tháng | n (số nguyên 1 đến 600) | `Sau 12 tháng: 106.697.178đ` | `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| 3. Số tháng đạt mục tiêu | Mục tiêu (cùng quy tắc với tiền gửi) | `Cần 34 tháng để đạt 120.000.000đ.` | Bẫy 1: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`. Bẫy 2: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu`. Bẫy 3: mục tiêu không lớn hơn tiền gửi thì `Cần 0 tháng ...` |
| 4. Bảng theo năm | Số năm (số nguyên 1 đến 50) | Mỗi năm một dòng, ví dụ `Năm 3: 121.467.143đ` | `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| 5. Thoát | Không | `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` | Không |
| Chọn menu sai | Ví dụ `abc` | Không | `Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```
Ban đầu: chưa có tiền gửi, chưa có lãi suất
LẶP MÃI:
    In menu, đọc lựa chọn
    Nếu chọn 5: chào tạm biệt, THOÁT
    Nếu chọn 1: nhập tiền gửi, nhập lãi suất, đúng cả hai thì lưu
    Nếu lựa chọn không phải 1-5: báo lựa chọn không hợp lệ
    Nếu chọn 2, 3, 4 mà chưa có thông tin: báo chưa nhập
    Nếu chọn 2: đọc số tháng, gọi balance_after, in kết quả
    Nếu chọn 3: đọc mục tiêu, gọi months_to_reach, in kết quả
    Nếu chọn 4: đọc số năm, gọi yearly_table, in từng dòng
    Nếu có lỗi ValueError: in "Lỗi: ...", rồi quay lại đầu vòng lặp
```

Chia việc: `tiet_kiem.py` chỉ **tính toán**, `main.py` lo **nhập và in**. Khi tính toán gặp trường hợp sai, nó `raise ValueError(...)`, còn `main.py` bắt lỗi bằng `try / except` và in ra.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | `months == 0`: trả về số dư | Cộng lãi, gọi lại với `months - 1` | `months` giảm 1 mỗi lần nên sẽ về 0. Lãi bằng 0 vẫn dừng, vì điều kiện dừng dựa vào số tháng |
| months_to_reach | (1) số dư >= mục tiêu: trả `months`; (2) lãi = 0: báo lỗi; (3) `months >= 600`: báo lỗi | Cộng lãi, gọi lại với `months + 1` | Lãi = 0 bị chặn ngay. Nếu lãi > 0 thì `months` tăng dần, chậm nhất đến 600 là dừng |
| yearly_table | `years == 0`: trả `[]` | Tính cuối năm này, ghép với bảng của `years - 1` năm | `years` giảm 1 mỗi lần nên sẽ về 0 |

Ví dụ `balance_after(100000000, 650, 2)` chạy như sau:

```
balance_after(100000000, 650, 2)
  -> balance_after(100541666, 650, 1)
       -> balance_after(101086266, 650, 0)
            trả về 101086266
```

**Vì sao bản thử đầu bị treo?** Với lãi 0%, số dư không đổi nên không bao giờ đạt mục tiêu. Hàm không có điều kiện dừng cho trường hợp này, nên cứ gọi lại mãi. Cách sửa là kiểm tra `interest == 0`.

## 4. Độ sâu đệ quy và giới hạn 600 tháng

Mỗi lần hàm gọi chính nó, Python phải nhớ thêm một **tầng gọi**. Mặc định Python chỉ cho khoảng **1000 tầng**, vượt quá sẽ báo `RecursionError`.

- `months_to_reach` chạy với `months` từ 0 đến 600, nên cần **tối đa 601 tầng**.
- 601 nhỏ hơn 1000, còn dư chỗ cho `main` và các hàm khác, nên không bị `RecursionError`.
- Nếu không giới hạn: từ 1.000.000đ muốn đạt 10.000.000.000đ với lãi 6,5%/năm cần hơn 1000 tháng, tức hơn 1000 tầng, chương trình sẽ lỗi.