# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:Đặng Thị Thu Cúc**
- **Lớp:CNTT4**
- **Link repository:**
- **Hệ điều hành (Windows/macOS):Windows**
- **Phiên bản Python (gõ `python --version`):**

## 4.1. Phân tích độ phức tạp

| Hàm         | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                                                                   |
| ------------ | --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| tim_don_giat | O(N)                                    | vì mã đơn giăt có thể ở cuối nên trường hợp xấu nhất là phải duyệt hết tất cả phần tử nên độ phức tạp bằng O(N)                         |
| loc_trung    | O(N^2)                                  | vì kiểm tra trùng có thể trùng ở cuối hoặc không trùng nên phải duyệt hết và có 2 vòng lặp lồng nhau dựa theo n nên độ phức tạp là O(N^2) |
| goi_het      | O(N)                                    | vì phải gọi hết đơn giặt cho đến khi nào danh sách bằng 0 tức là duyệt hết phần tử nên độ phức tạp là O(N)                                   |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [ X] enqueue
- [ X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ X] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [ ] huy_nhan
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text

ABBA
```

### b) Tên lỗi Python báo

```Python
IndexError: string index out of range
```

### b) Nguyên nhân

vì khi chuỗi mã là số chẵn thì khi mình duyệt hết 2 đầu chuỗi có thể bằng 0 nếu chỉ ghi điều kiện dừng là bằng 1 sẽ bị xót trường hợp chuỗi chẵn st
