# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / thông báo |
|---|---|---|---|
| Xem danh sách | Không có | Chuỗi `A -> B -> None` và `Có n chương trình` | Danh sách rỗng: `None`, `Có 0 chương trình`. |
| Mở chương trình | Tên chương trình dạng chuỗi | Đưa tên lên đầu; in `Đang xem: <tên>.` | Tên rỗng hoặc dài hơn 40 ký tự: `Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự`. Tên đã ở đầu: không thay đổi. Tên ở tail: xóa node cũ, cập nhật tail rồi thêm lên đầu. Khi vượt 5 node, bỏ tail và in `Đã bỏ chương trình cũ nhất: <tên>.` |
| Xem tiếp | Không có | In `Tiếp tục xem: <tên đầu>` | Danh sách rỗng: `Danh sách Xem tiếp đang trống.` |
| Đánh dấu đã xem xong | Tên chương trình | Xóa node và in `Đã xem xong <tên>.` | Không tồn tại: `Lỗi: Không có <tên> trong danh sách xem tiếp`. Tên rỗng hoặc dài hơn 40 ký tự dùng thông báo kiểm tra tên. |
| Thoát | Lựa chọn `5` | In `Hẹn gặp lại trên FPT Play!` và kết thúc vòng lặp | Không ảnh hưởng danh sách. |
| Menu sai | Chuỗi không phải `1` đến `5` | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` | Tiếp tục vòng lặp, không làm chương trình dừng. |

Tên chương trình được bỏ khoảng trắng ở hai đầu trước khi xử lý. Các hàm nghiệp vụ chỉ xử lý dữ liệu, không gọi `input()` hoặc `print()`.

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu bằng `make_list()`; node đầu tiên được trỏ bởi `head`, node cuối bởi `tail`.
2. In menu và đọc lựa chọn.
3. Với lựa chọn 1, duyệt từ `head` để in danh sách và đếm node.
4. Với lựa chọn 2, kiểm tra tên. Nếu đã có, tìm và gỡ node đó; sau đó thêm node lên đầu. Nếu chưa có, thêm node mới lên đầu. Nếu số node vượt 5, xóa node cuối và cập nhật `tail`.
5. Với lựa chọn 3, đọc giá trị tại `head`; nếu `head is None` thì thông báo danh sách rỗng.
6. Với lựa chọn 4, kiểm tra tên rồi xóa node đầu tiên trùng tên. Nếu không tìm thấy, báo lỗi nhưng vẫn tiếp tục vòng lặp.
7. Với lựa chọn 5, in lời chào và kết thúc. Mọi lựa chọn khác đều báo sai và quay lại menu.

Mã giả cho thao tác mở chương trình:

```text
kiểm tra và chuẩn hóa tên
nếu tên nằm ở vị trí đầu: không thay đổi
ngược lại:
    nếu tên đã tồn tại: remove(tên)
    add_first(tên)
nếu count() > 5:
    ghi lại giá trị tail
    remove(giá trị tail)
    trả về tên bị bỏ
trả về None
```

## 3. Sơ đồ head, tail

Ký hiệu `[Tên]` là một node; mũi tên là liên kết `next`.

### Trước khi mở lại chương trình đang ở cuối

```text
head                                      tail
 |                                          |
 v                                          v
[Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] -> [Phim tối thứ Bảy] -> None
```

### Sau khi mở lại `Phim tối thứ Bảy`

Node cuối được tìm và gỡ ra. `tail` lùi về node đứng trước, rồi node vừa gỡ được nối lên đầu. `tail.next` vẫn là `None`.

```text
head                                                       tail
 |                                                           |
 v                                                           v
[Phim tối thứ Bảy] -> [Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] -> None
```

### Khi danh sách đang có 5 node và mở chương trình thứ sáu `F`

Trước khi loại node cũ nhất:

```text
head                                                                  tail
 |                                                                      |
 v                                                                      v
[F] -> [A] -> [B] -> [C] -> [D] -> [E] -> None
```

Sau khi xóa `E`, `tail` chuyển về `D`:

```text
head                                                   tail
 |                                                       |
 v                                                       v
[F] -> [A] -> [B] -> [C] -> [D] -> None
```

## 4. Trường hợp biên của add_first và remove

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| `add_first(x)` | Rỗng | `head = None`, `tail = None` | `head` và `tail` cùng trỏ node `x`; `x.next = None`. |
| `add_first(x)` | Có một node | `head = tail = A` | `head = x`, `x.next = A`, `tail = A`. |
| `add_first(x)` | Có nhiều node | `A -> B -> ...` | `x -> A -> B -> ...`; `tail` không đổi. |
| `remove(x)` | Rỗng | `head = tail = None` | Trả `False`, hai con trỏ vẫn `None`. |
| `remove(x)` | Một node, trúng node duy nhất | `head = tail = A` | Trả `True`, cả `head` và `tail` về `None`. |
| `remove(x)` | Trúng `head` trong danh sách nhiều node | `A -> B -> C` | `head = B`; `tail` không đổi. |
| `remove(x)` | Trúng `tail` | `A -> B -> C`, `tail = C` | `B.next = None`, `tail = B`. |
| `remove(x)` | Trúng node ở giữa | `A -> B -> C` | `A.next = C`; `head`, `tail` không đổi. |
| `remove(x)` | Không có giá trị | `A -> B` | Trả `False`, danh sách và hai con trỏ không đổi. |

## 5. Big-O

Gọi `n` là số chương trình hiện có.

| Thao tác | Độ phức tạp | Lý do |
|---|---|---|
| `add_first` | `O(1)` | Chỉ tạo node và cập nhật một vài liên kết. |
| `add_last` | `O(1)` | Có `tail`, nối node mới trực tiếp vào cuối. |
| `count` | `O(n)` | Phải duyệt tất cả node. |
| `find` | `O(n)` | Trường hợp xấu nhất phải duyệt hết danh sách. |
| `remove` | `O(n)` | Cần tìm node và node đứng trước nó. |
| `watch` | `O(n)` | Tìm vị trí, xóa node và kiểm tra số lượng đều cần duyệt; thêm đầu là `O(1)`. |
| `next_show` | `O(1)` | Đọc trực tiếp `head.value`. |

`watch` có độ phức tạp tổng thể `O(n)`. Trong ứng dụng này danh sách bị giới hạn tối đa 5 node, nhưng phân tích vẫn dùng `n` để thể hiện chi phí tổng quát.
