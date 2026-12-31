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

## Build, ảnh đầu tiên và phương án dự phòng

- Dùng đúng Xcode qua DEVELOPER_DIR, kiểm tra xcrun simctl list, xcodebuild -list, workspace, scheme, target và lockfile của repo. Dùng DerivedData tạm. Bảo toàn file chưa commit. Không thay cấu hình chung, không chạy script upload, không đẩy code, không gọi giao dịch hoặc dịch vụ thật khi tạo preview.
- Với build mới, chạy trong shell có pipefail. Theo dõi stdout của pipeline từ khi chạy, kiểm tra thường xuyên và đọc ngay lỗi đầu trong log riêng. Script chỉ phát tín hiệu, AI phải gửi thông báo trong phiên khi nhận được tín hiệu. Thay các biến dưới đây bằng thông tin repo. Nếu dùng project, đổi -workspace thành -project. Giữ log trong thư mục riêng tư ngoài output.

```sh
set -o pipefail
xcodebuild -workspace "$WORKSPACE" -scheme "$SCHEME" -sdk iphonesimulator -configuration Debug -destination 'generic/platform=iOS Simulator' -derivedDataPath "$TMP_BUILD/DerivedData" CODE_SIGNING_ALLOWED=NO build 2>&1 | tee "$TMP_BUILD/build.log" | python3 -B "$SKILL/scripts/review.py" --watch-build
```

- Khi linker lỗi, đọc log và kiểm tra file, lipo, vtool hoặc otool. Cùng CPU arm64 vẫn có thể khác platform iOS và iOS Simulator. Không mặc định loại arm64 hoặc thay Podfile. Ưu tiên slice hợp lệ trong SDK sẵn có, tiếp đến thay dịch vụ không tương thích bằng stub tối thiểu chỉ trong bản sao Debug cho Simulator. Tắt side effect của SDK thật. Nếu SDK gắn sâu, dựng target preview tối thiểu với controller, XIB/storyboard, SwiftUI, font và asset thật. Nếu không thể dùng các phương án này, báo phần bị chặn ngay. Không hứa build được mọi repo.
- Dùng Simulator tạm, fixtures ẩn danh, snapshot đã chốt và router hoặc factory của app. Chụp từng trạng thái phân trang. Kiểm ảnh đầu tiên trước khi chạy theo lô. Đối chiếu bằng mắt sau resize, phát hiện ảnh đen, ảnh trắng, sai màn, placeholder, lớp phủ và bản trùng. Nếu một case lỗi, ghi tên, báo ngay và chạy các case độc lập. Dọn Simulator và dữ liệu tạm do lượt này tạo.
- Ghi imageSource là simulator-preview cho màn/variant có ảnh dựng cách ly, ghi note về trạng thái mô phỏng và previewNotice ở cấp graph. Ghi rõ giá, giao dịch, quyền, kết nối hoặc quảng cáo chưa xác minh. Giá hiện trên ảnh Simulator hoặc từ file .storekit là giá giả; giá trong báo cáo lấy từ store theo html-workflow.md. Không thay màn thiếu bằng ảnh của màn khác. Với trường hợp chưa thể chụp, ghi previewReason tại màn đó. Nếu thiếu toàn bộ ảnh, thử các phương án trên trước, chỉ dùng draftReason ở cấp graph để xuất nháp có giải thích. Không ghi đè bản tốt bằng bản nháp thiếu ảnh.
- Đối chiếu nguồn và đếm riêng ảnh runtime, preview, thiếu, và số file duy nhất. Màn kết quả chỉ có chữ dùng kind=result theo ngữ nghĩa. Không đổi loại màn để tăng tỷ lệ. Bàn giao bản có giới hạn với trạng thái nháp hoặc preview và lý do.


## Kiểm tra mũi tên trên Param

Dùng cùng nguyên tắc cho app nhỏ và lớn. Ở trạng thái ban đầu, xác nhận có thể theo dõi từ màn đầu qua nhãn và mũi tên tới màn tiếp theo khi dữ liệu có đường đi. Kiểm tra số cặp nguồn và đích có hướng, tổng ID cạnh trên các mũi tên và khả năng mở từng nhóm trùng. Thử một màn có nhiều đường vào và ra, một nhánh có điều kiện và một nhánh bị cắt. Xem cả sơ đồ tổng và khung sau khi lọc. Nếu nguồn chưa có chuyển tiếp đã xác minh, báo giới hạn, không tự nối theo thứ tự ảnh.
