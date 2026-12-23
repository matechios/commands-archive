# Kiểm tra bố cục và độ phủ của canvas

Mở toàn bộ sơ đồ trước. Giữ hướng ngang/dọc, tìm kiếm, phóng to từng màn, đánh dấu các đường vào/ra và xem chi tiết. Kiểm tra ở cả mức vừa khung và mức đọc được chữ. Giữ nhãn cạnh ngắn, đưa ghi chú dài vào chi tiết. Có thể tách node theo điểm vào nếu callback khác nhau.

## Khi nào gom, khi nào tách

| Trường hợp | Cách thể hiện |
|---|---|
| Nhiều nhóm cùng UI và cùng kết quả | Một nhánh hình; liệt kê các nhóm/giá trị đầy đủ trong bảng cạnh flow. |
| Cùng UI, khác gói hoặc giá hiển thị | Có thể dùng ảnh đại diện ghi rõ và bảng biến thể giữ đủ gói, giá, chọn sẵn; không khiến người đọc hiểu ảnh đó áp dụng cho mọi nhóm. |
| Một controller chứa nhiều trang giới thiệu liên tiếp | Mỗi trang có ID, ảnh, tiêu đề và thao tác chuyển tiếp riêng. Đếm theo trang thực tế ở từng điều kiện. |
| Khác quyền, đích tiếp tục, đóng/lỗi hoặc nội dung UI đáng kể | Tách nhánh hoặc trạng thái ảnh tương ứng. |
| Nhiều nơi gọi cùng màn nhưng trở về khác nhau | Giữ các điểm vào/đích trả về trong bảng hoặc nhánh cục bộ; dùng ảnh chung khi đúng trạng thái. |
| Cờ không được đọc hoặc nhánh bị che | Ghi đúng trạng thái, không vẽ như đang chạy. |
| Đã có flow bằng chữ nhưng chưa có ảnh đúng | Ghi thiếu ảnh; không lấy ảnh paywall hay trạng thái khác thay màn chức năng. |

Bảng điều kiện giữ tên khóa, thứ tự nhóm, giá trị Default/fallback, tần suất, giới hạn, quyền/gói, lựa chọn sẵn và trạng thái chỉ xem trước khi chúng ảnh hưởng hành vi. Mã nhánh trên mũi tên phải trỏ tới đúng hàng. Bảng tóm tắt không thay thế bản nguồn và hồ sơ chi tiết.

## Kiểm kê nội bộ

Lập bảng riêng tư với các cột tối thiểu:

| Biến / nhóm | Điểm gọi trong code | Màn nguồn / thao tác | Màn trung gian | Kết quả / quay về | Màn–trạng thái / ảnh | ID màn / nhánh | Trạng thái / thiếu |
|---|---|---|---|---|---|---|---|
| sample_export / Preview | ExportView.save | Detail → Xuất → Save | Quyền Ảnh nếu cần | Lưu; từ chối → hướng dẫn | Export; quyền; kết quả | F03 / B1 | Chỉ đối chiếu code; còn thiếu ảnh quyền |

Dòng ví dụ là dữ liệu giả định, không suy thành hành vi của app thật. Cùng một biến có thể có nhiều dòng. Menu hoặc màn chọn đầu vào không tự đọc biến nhưng vẫn thuộc dòng nếu dẫn tới điểm gọi. Chỉ tính điểm đang tới được; đoạn cũ, không còn caller hoặc điều kiện che phải có căn cứ loại trừ.

Báo riêng độ phủ khóa–giá trị, nơi gọi/đường đi và màn–trạng thái. “100% biến đã có tên” không chứng minh “100% flow” hoặc “100% ảnh”. Nếu mẫu số chưa được kiểm kê, ghi chưa xác định tỷ lệ, kèm phần đã xác minh.

## Rà đường vào

- Từ màn bắt đầu, lần qua từng tab và menu. So danh sách màn chưa nối mà trình đóng gói báo với các điểm vào ngoài app, màn chỉ xem trước và thao tác thực sự bị sót. Không thêm cạnh giả để hết cảnh báo.
- Rà thêm từng trạng thái quan trọng trong ảnh. Ví dụ, ảnh trang chọn có danh sách trống chưa xác nhận được trạng thái có dữ liệu.
- Khi chỉ chỉnh bố cục, giữ bản HTML cũ để đối chiếu số màn, đường nối, nhánh, ảnh, biến thể và giá trị. Không đổi snapshot hoặc tự bổ sung nhánh.
