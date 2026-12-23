# Kiểm tra từng app và từng phiên bản

Chạy từ thư mục skill hoặc dùng đường dẫn tuyệt đối tới script. Các file dữ liệu và hồ sơ bên dưới là đường dẫn riêng trong vùng tạm của từng lần chạy, tuyệt đối không để trong thư mục skill, thư mục đồng bộ, ZIP hoặc Git. Trên Windows có thể thay python3 bằng py -3. Các giá trị dưới đây chỉ là ví dụ.

```sh
python3 -B scripts/branches.py "SOURCE.json" --summary
python3 -B scripts/branches.py "SOURCE.json"
python3 -B scripts/review.py "SOURCE.json" --scope "app.example" "ios" "staging" "sample-project" "42" "abc123" --init "CHECK.json"
python3 -B scripts/review.py "SOURCE.json" --scope "app.example" "ios" "staging" "sample-project" "42" "abc123" --check "CHECK.json"
```

- Không công khai stdout có giá trị thật. Đọc số liệu trước, chỉ dùng bộ lọc `--prefix` để xem phụ sau khi rà hết. JSON gốc cần có parameters hoặc parameterGroups. UTF-8 có hoặc không có BOM đều được. Mỗi cặp biến với giá trị có thật, kể cả Default hoặc chỉ thị dùng giá trị trong app, tính một lần. Dòng Default bị thiếu phục vụ kiểm tra fallback và không tăng số giá trị.
- Phạm vi gồm mã ứng dụng, nền tảng, môi trường, project ID, build và commit theo đúng thứ tự. Xác minh các phần này từ bên ngoài template. Script so sánh với lần khởi tạo, không chứng minh bạn đã chọn đúng dự án. Nếu chưa xác định được nguồn, chỉ lập bản nháp.
- Tạo CHECK một lần cho mỗi phạm vi. Không sửa định danh, thứ tự, giá trị băm hoặc cảnh báo. Cùng một điều kiện có thể chứa nhiều luồng, kể cả Popup chuyển sang IAP sau giới hạn. Tạo từng phần tử routes cho từng đường và từng điểm gọi có kết quả khác. Ghi các khóa chỉ có trong code riêng ngoài số lượng Firebase.
- Điền evidence bằng đường dẫn mã và hàm, vị trí khai báo, hoặc nguồn chứng minh bị che. status có thể là mapped, inactive, shadowed, out_of_scope, no_ui, local_only hoặc unresolved. Với trường hợp loại trừ, ghi reason, để routes trống. Nếu giá trị cục bộ tạo luồng cần vẽ, ghi luồng thực tế riêng, chỉ rõ nguồn cục bộ. Không gắn luồng giả vào giá trị Firebase không dùng.
- Với mapped, mỗi route cần type, from (thao tác trước), ref (tên HTML, ID nhánh và màn trên canvas), next (màn hoặc hành động tiếp), proof (ảnh đã kiểm tra hoặc căn cứ từ code kèm giới hạn). Ghi riêng các trường tùy loại dưới đây. Ghi việc thật sự xảy ra. Nếu code không có một trường hợp, ghi lý do cụ thể, không thêm đường giả.

| type | Các trường phải điền thêm |
|---|---|
| iap | purchased, dismissed, failure. Tách thêm restore, pending, cancel khi kết quả khác nhau. |
| reward | earned, notEarned, failure. Kiểm tra xác nhận máy chủ nếu có. |
| interstitial | closed, failure |
| ui, direct, native, resume | Ghi rõ trạng thái tại chỗ nếu không chuyển màn. |

Ví dụ một trường hợp giả định với cả gói trả phí và xem video.

```json
[
  {"type":"iap","from":"Chạm Xuất","ref":"report.html • export • A","next":"Chọn định dạng","proof":"Ảnh mẫu A","purchased":"Mở chọn định dạng","dismissed":"Ở lại trình sửa","failure":"Giữ màn mua"},
  {"type":"reward","from":"Chọn xem video","ref":"report.html • export • B","next":"Chọn định dạng","proof":"Ảnh mẫu B","earned":"Cấp một lượt và mở chọn định dạng","notEarned":"Về trình sửa, chưa có lượt","failure":"Hiện thử lại"}
]
```

Mã thoát 0 khi đủ các trường và không có cảnh báo nguồn. Mã 1 cần rà nhánh hoặc cảnh báo. Mã 2 báo lỗi đầu vào, sai phạm vi hoặc khác bản xuất. Đừng tự sửa dữ liệu gốc để làm mất cảnh báo. Đối chiếu ảnh và đầu ra bằng mắt, kiểm tra loại luồng đã gán với callback thực, không xem kết quả kiểm tra biểu mẫu là bằng chứng ứng dụng đã chạy. Nếu chưa xác minh, nêu giới hạn theo từng app trong bàn giao.


## Độ phủ và kiểm tra sau bố trí

- CHECK ở trên xác nhận cấu trúc hồ sơ theo khóa–điều kiện, không tự phát hiện mọi nơi gọi trong code và không chứng nhận đủ ảnh. Đối chiếu thêm bảng riêng tư theo [bố cục và độ phủ](readable-layout.md).
- Đếm riêng: (1) khóa–giá trị đã phân loại, (2) nơi gọi/đường đi đang tới được đã truy vết, (3) màn–trạng thái trong phạm vi đã có ảnh đúng. Liệt kê các điểm chưa xác minh và lý do loại trừ. Không dùng một tỷ lệ chung nếu chưa chốt cả mẫu số lẫn tiêu chí hoàn tất.
- Một route có thể tham chiếu cùng ảnh/khung với route khác khi cùng UI và kết quả. Giữ các nguồn gọi trong hồ sơ; nếu điểm đến, đóng, lỗi, quyền hay trạng thái khác nhau thì tách route. Đường không có biến trực tiếp nhưng dẫn tới hoặc tiếp tục từ điểm gọi vẫn phải đối chiếu.
- Trước khi bàn giao, đối chiếu bản mở trực tiếp từ một file HTML theo [quy trình ngoại tuyến](html-workflow.md).
