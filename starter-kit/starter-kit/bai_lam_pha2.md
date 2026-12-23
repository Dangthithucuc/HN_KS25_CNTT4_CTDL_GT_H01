# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:Đặng Thị Thu Cúc**
- **Lớp:CNTT4**
- **Link repository:[github.com/Dangthithucuc/HN_KS25_CNTT4_CTDL_GT_H01.git](https://github.com/Dangthithucuc/HN_KS25_CNTT4_CTDL_GT_H01.git)[chatgpt.com/share/6b2b7eed-f128-83ec-869f-bc4e2e2fb84a](https://chatgpt.com/share/6b2b7eed-f128-83ec-869f-bc4e2e2fb84a)**
- **Công cụ AI đã dùng:** ChatGPT
- **Link trò chuyện (Share):[chatgpt.com/share/6b2b7eed-f128-83ec-869f-bc4e2e2fb84a](https://chatgpt.com/share/6b2b7eed-f128-83ec-869f-bc4e2e2fb84a)**

## 4.6. Đơn giặt rời hàng chờ

- [X] roi_hang

Đã cài đặt phương thức `roi_hang(value)` trong file `cleanpro/hang_doi.py` để tìm và xóa đơn giặt đầu tiên có giá trị tương ứng khỏi hàng đợi.

Phương thức trả về `True` nếu xóa thành công và `False` nếu không tìm thấy đơn cần xóa. Đồng thời cập nhật `head`, `tail` và `_size` phù hợp để đảm bảo hàng đợi hoạt động chính xác.

## 4.7. Kiểm thử roi_hang với pytest

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
====================================================================== warnings summary =======================================================================
..\..\..\..\AppData\Local\Programs\Python\Python314\Lib\site-packages\anyio\pytest_plugin.py:14
  C:\Users\ADMIN\AppData\Local\Programs\Python\Python314\Lib\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2 passed, 1 warning in 0.03s
```

**Nhận xét:** Cả 2 bài kiểm thử đều thành công:

- Kiểm thử xóa đơn giặt cuối hàng: đạt.
- Kiểm thử xóa đơn giặt đầu hàng: đạt.

Có 1 cảnh báo liên quan đến phiên bản thư viện pytest/anyio, không ảnh hưởng đến kết quả kiểm thử.

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp                                                        | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| -------------------------------------------------------------------- | --------------------------- | ------------------ |
| TH1. Hàng rỗng                                                     | Đúng                      | –                 |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng       | Đúng                      | –                 |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Đúng                      | –                 |
| TH4. Mã đơn giặt không có trong hàng                          | Đúng                      | –                 |

**Kết luận:** Cả 4 trường hợp kiểm chứng đều đạt yêu cầu. Phương thức `roi_hang()` xử lý đúng các trường hợp biên, cập nhật đúng `head`, `tail`, `_size` và giữ nguyên hàng đợi khi không tìm thấy đơn cần xóa.

### b) Độ phức tạp của roi_hang

| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do                                                                             |
| ------------------------------------------------------------------- | ---------------------------- | ---------------------------------------------------------------------------------- |
| Tìm node có giá trị value                                       | O(n)                         | Phải duyệt tối đa toàn bộ n node để tìm giá trị cần xóa.              |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | Chỉ cần thay đổi liên kết giữa các node và cập nhật con trỏ nếu cần. |

**Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?**

Không. Độ phức tạp của toàn bộ `roi_hang()` vẫn là O(n) vì vẫn phải duyệt danh sách để tìm node có giá trị cần xóa. Danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn nhờ có con trỏ `prev`.
