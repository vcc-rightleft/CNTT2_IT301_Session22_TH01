# Fahasa Gift Voucher CLI

Khách cần hai cuốn khác nhau có tổng giá bằng đúng giá trị phiếu. Chương trình duyệt theo thứ tự nhập kho, dừng ngay khi tìm được cặp đầu tiên và in hai cuốn theo thứ tự đó.

## 1. Input / Output

Mỗi phần tử trong `books` là bộ `(mã, tên, giá)` có kiểu `(str, str, int)`. Giá và giá trị phiếu tính bằng đồng. Hàm `check_amount` đọc chuỗi số tiền từ 1.000 đến 5.000.000, cho phép dấu chấm phân cách hàng nghìn. Hàm `money` định dạng số tiền khi in.

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp biên |
|---|---|---|---|
| 1. Xem sách | Chọn `1`, dùng danh sách hiện có | Mỗi dòng có dạng `1. FH101 \| Dế Mèn phiêu lưu ký \| 65.000đ`. Cuối danh sách in `Có 8 cuốn` với kho mẫu. | Kho rỗng chỉ in `Có 0 cuốn`. |
| 2. Tìm cho một phiếu | Chọn `2`, nhập một chuỗi như `200000` | `Phiếu 200.000đ: FH101 Dế Mèn phiêu lưu ký + FH104 Đất rừng phương Nam` | Kho rỗng, chỉ một cuốn hoặc không có cặp thì `find_pair` trả `None`. Ví dụ, `Phiếu 240.000đ: không có hai cuốn nào vừa đúng`. |
| 3. Tìm cho nhiều phiếu | Chọn `3`, nhập chuỗi như `200000; 90000` | Mỗi phiếu một dòng theo thứ tự nhập. Phiếu đầu ghép được FH101 và FH104, dòng sau là `Phiếu 90.000đ: không có hai cuốn nào vừa đúng`. | Bỏ qua mục trống. Nếu danh sách rỗng hoặc một phiếu sai, chỉ in lỗi, không in kết quả của bất kỳ phiếu nào trong lượt đó. |
| 4. Thêm sách | Chọn `4`, nhập ba chuỗi mã, tên và giá | Với `fh109`, `Chí Phèo`, `120.000`, in `Đã thêm FH109 \| Chí Phèo \| 120.000đ`. Sách mới ở cuối kho. | Mã sai, trùng mã, tên hoặc giá không hợp lệ thì giữ nguyên cả danh sách và tập mã. |
| 5. Thoát | Chọn `5` | In số cuốn hiện có rồi kết thúc, ví dụ `Kho có 9 cuốn. Tạm biệt!` sau khi thêm một cuốn. | Nếu kho rỗng, in `Kho có 0 cuốn. Tạm biệt!`. |

### Thông báo khi nhập sai

| Dữ liệu | Dòng hiển thị |
|---|---|
| Phiếu hoặc giá sách là `abc`, `999` hay `5000001` | `Lỗi: Số tiền phải là số nguyên từ 1000 đến 5000000` |
| Danh sách chỉ gồm khoảng trắng và dấu `;` | `Lỗi: Chưa nhập phiếu nào` |
| Danh sách `200000; ; abc; 170000` | `Lỗi: Phiếu thứ 2: Số tiền phải là số nguyên từ 1000 đến 5000000` |
| Mã `FH12` | `Lỗi: Mã sách phải có dạng FH và 3 chữ số` |
| Mã `fh101` đã có sau khi chuẩn hóa | `Lỗi: Mã sách đã có: FH101` |
| Tên chỉ có khoảng trắng hoặc dài hơn 40 ký tự sau khi bỏ khoảng trắng ở hai đầu | `Lỗi: Tên sách phải có từ 1 đến 40 ký tự` |
| Lựa chọn ngoài các phím `1` đến `5` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo kho mẫu bằng `make_books()` và tạo tập `codes` chứa các mã đã có. Chỉ khởi tạo một lần để giữ các cuốn mới thêm giữa các lượt thao tác.
2. In menu bằng `show_menu()`, đọc lựa chọn và bỏ khoảng trắng ở hai đầu.
3. Thực hiện chức năng đã chọn.
   - **Xem sách** duyệt kho theo thứ tự nhập, đánh số từ 1, định dạng giá rồi in số cuốn.
   - **Một phiếu** gọi `check_amount`, tìm cặp bằng `find_pair` và in bằng `show_pair`.
   - **Nhiều phiếu** gọi `find_many` để tách theo dấu `;`, bỏ mục trống, đánh số từ 1 và kiểm tra toàn bộ số tiền. Nếu hợp lệ, hàm trả danh sách `(giá trị phiếu, cặp hoặc None)`. Menu in lần lượt từng kết quả, kể cả phiếu trùng nhau.
   - **Thêm sách** đọc đủ ba trường. Hàm `add_book` bỏ khoảng trắng ở hai đầu mã và tên, chuyển mã sang chữ hoa, kiểm tra mẫu `FH` kèm ba chữ số, mã trùng, độ dài tên và giá. Khi mọi trường đều hợp lệ, hàm thêm cuốn vào cuối `books`, cập nhật `codes` và trả về cuốn mới để menu in.
   - **Thoát** kết thúc vòng lặp và in lời chào kèm số cuốn thực tế.
4. Với lựa chọn sai, in hướng dẫn chọn lại. Nếu một hàm nghiệp vụ báo `ValueError`, menu in `Lỗi: <thông báo>`. Sau mỗi thao tác hoặc lỗi nhập, quay lại bước 2, trừ khi đã thoát.

## 3. Thuật toán và lưu đồ của `find_pair`

### Các bước

- **B1.** Tạo từ điển rỗng `by_price`. Mỗi khóa là một giá sách, giá trị là cuốn đầu tiên đã gặp ở mức giá đó.
- **B2.** Lấy cuốn tiếp theo trong kho. Nếu đã hết, trả `None`.
- **B3.** Đọc giá `price` của cuốn hiện tại và tra khóa `voucher - price` trong từ điển.
- **B4.** Nếu tìm thấy `partner`, trả ngay `(partner, book)`. Cuốn đã lưu luôn đứng trước cuốn đang xét.
- **B5.** Nếu chưa tìm thấy, dùng `by_price.setdefault(price, book)` để ghi cuốn hiện tại khi giá này chưa có. Quay lại B2.

```mermaid
flowchart TD
    A["B1. Tạo từ điển rỗng"] --> B{"B2. Còn sách để xét?"}
    B -->|Không| C["Trả về None"]
    B -->|Có| D["B3. Lấy cuốn tiếp theo và tính giá còn thiếu"]
    D --> E{"Đã lưu cuốn có giá còn thiếu?"}
    E -->|Có| F["B4. Trả cuốn đã lưu và cuốn hiện tại"]
    E -->|Không| G["B5. Lưu cuốn hiện tại nếu giá chưa có"]
    G --> B
```

### Chạy tay với phiếu 200.000đ

Bảng dùng đơn vị đồng và ghi mã thay cho bộ thông tin sách trong từ điển.

| Cuốn đang xét | Giá cần tìm | Đã có trong từ điển? | Từ điển sau bước |
|---|---:|---|---|
| FH101 · 65.000đ | 135.000đ | Chưa | `{65000: FH101}` |
| FH102 · 120.000đ | 80.000đ | Chưa | `{65000: FH101, 120000: FH102}` |
| FH103 · 85.000đ | 115.000đ | Chưa | `{65000: FH101, 120000: FH102, 85000: FH103}` |
| FH104 · 135.000đ | 65.000đ | Có, FH101 | `{65000: FH101, 120000: FH102, 85000: FH103}` |

Ở bước cuối, hàm trả ngay FH101 và FH104 vì `65.000 + 135.000 = 200.000`. Từ điển chưa cần ghi FH104. Dù FH103 và FH108 cũng có tổng đúng, cặp đầu tiên đã xuất hiện khi xét FH104.

## 4. Vì sao phải tra trước rồi mới ghi?

Trước khi xét mỗi cuốn, từ điển chỉ chứa sách ở các vị trí trước đó. Vì thế, nếu tìm thấy giá còn thiếu, hai vị trí chắc chắn khác nhau. Ngược lại, nếu có một cặp hợp lệ, khi duyệt đến cuốn sau, giá của cuốn trước đã nằm trong từ điển. Giữ cuốn đầu tiên ở mỗi mức giá vẫn đủ để tìm được cặp.

### Phiếu 240.000đ khi làm ngược thứ tự

| Cuốn | Thao tác ghi trước | Giá tra ngay sau khi ghi | Hệ quả |
|---|---|---:|---|
| FH101 | Ghi `65000 → FH101` | 175.000đ | Chưa tìm thấy. |
| FH102 | Ghi `120000 → FH102` | 120.000đ | Tìm thấy chính FH102 và trả nhầm `(FH102, FH102)`. |

Với cách tra trước, lúc xét FH102 chỉ mới có FH101 trong từ điển. Giá 120.000đ chưa xuất hiện ở một cuốn khác. Duyệt hết tám cuốn vẫn không có cặp nên hàm trả `None`. Khi thêm FH109 giá 120.000đ, lượt tìm tiếp theo gặp FH109 và tra được FH102. Kết quả là `Phiếu 240.000đ: FH102 Tuổi thơ dữ dội + FH109 Chí Phèo`.

### Hai cuốn cùng giá với phiếu 170.000đ

Khi xét FH103, giá cần tìm là `170.000 − 85.000 = 85.000` đồng. Tra chưa thấy nên lưu FH103. Đến FH105, cùng giá 85.000đ, phép tra tìm thấy FH103 ở vị trí trước. Kết quả là `Phiếu 170.000đ: FH103 Số đỏ + FH105 Truyện Kiều`.

## 5. Số cặp của vét cạn và Big-O

Với `n` cuốn, chỉ xét các vị trí `i < j` để mỗi cặp được tính một lần. Nếu không có cặp hoặc cặp đúng nằm cuối cùng, vét cạn phải thử `n × (n − 1) / 2` cặp.

| Số cuốn | Số cặp vét cạn tối đa | Số cuốn xét tối đa khi dùng từ điển |
|---:|---:|---:|
| 8 | 8 × 7 / 2 = **28** | 8 |
| 200.000 | 200.000 × 199.999 / 2 = **19.999.900.000** | 200.000 |

| Cách tìm một phiếu | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Vét cạn bằng hai vòng lặp | `O(n²)` khi phải thử hết các cặp | `O(1)` vì chỉ cần các chỉ số và tổng của cặp đang xét |
| Duyệt một lượt với bảng băm | Trung bình `O(n)` vì mỗi lần tra và ghi có chi phí trung bình `O(1)` | `O(d)` với `d` là số mức giá khác nhau, tối đa `O(n)` |

Hàm `find_pair` không sắp xếp hay thay đổi `books`. Với `m` phiếu hợp lệ, `find_many` gọi hàm này `m` lần nên phần tìm kiếm mất trung bình `O(mn)` thời gian. Mỗi lượt có từ điển riêng.

### Kiểm chứng

Chạy `python kiem_tra.py` trong thư mục bài làm cho kết quả **4/4 mục đạt**. Bộ kiểm tra đối chiếu 300 trường hợp ngẫu nhiên với vét cạn, kiểm tra thêm sách và xử lý nhiều phiếu, thử kho 200.000 cuốn và tự chạy menu với cả dữ liệu sai.

Trong một lần đo riêng trên kho 200.000 cuốn của bộ kiểm tra, tìm phiếu 1.001đ không có cặp mất khoảng 0,033 giây. Phiếu 801.994đ chỉ khớp ở hai cuốn cuối mất khoảng 0,026 giây. Cả hai lượt đều giữ nguyên danh sách đầu vào và hoàn thành trong giới hạn 2 giây. Thời gian thực tế phụ thuộc vào máy chạy.
