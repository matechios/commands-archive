# Xuất một HTML ngoại tuyến

Các lệnh dưới đây chạy từ thư mục skill. Dùng đường dẫn tuyệt đối cho dữ liệu riêng của từng dự án. Cần Python 3.9+ với thư viện chuẩn để dựng. Người nhận mở HTML bằng trình duyệt.

## Dựng mới

1. Kiểm kê nguồn theo [quy trình rà soát](review.md) và [độ phủ màn](readable-layout.md). Lập graph theo [demo nhúng trong mẫu HTML](../assets/workflow.html) hoặc trích `flow.json` theo lệnh bên dưới. Giữ mã màn và nhánh ổn định khi dùng lại ảnh. Chuẩn bị ảnh đã che thông tin riêng trong thư mục chứa graph hoặc thư mục con.
2. Chạy trình đóng gói với một trong hai nguồn dữ liệu dưới đây. Đích là tên file mới trong một thư mục đã tồn tại. Các đường dẫn ảnh trong graph tính từ thư mục chứa graph. Bản HTML tự chứa toàn bộ ảnh, dữ liệu, mã hiển thị và thư viện bố cục.

```sh
python3 -B scripts/build_html.py /path/to/flow.json /path/to/report.html --repo /path/to/repo --app-name "Tên app" --bundle-id "com.example.app" --snapshot /path/to/snapshot.json
python3 -B scripts/build_html.py /path/to/flow-with-config.json /path/to/report.html --repo /path/to/repo --app-name "Tên app" --bundle-id "com.example.app"
```

- Cách đầu lấy các biến từ bản xuất Firebase đã kiểm tra, gồm cả parameterGroups. Dùng configNotes nếu cần thêm ghi chú, ID, trạng thái và ảnh theo điều kiện. Đối chiếu dữ liệu và cảnh báo với nguồn trước khi bàn giao. Giữ nguyên chuỗi có kiểu STRING. Dòng thiếu Default không được tính vào số giá trị.
- Cách sau dùng graph đã có remoteConfig.conditions và remoteConfig.parameters. Mỗi biến có rows, mỗi hàng có group và value, có thể có id, status và image. Dùng missing=true cho dòng Default bị thiếu. Không mang cả hai nguồn vào một lệnh. Không để dữ liệu thật trong thư mục skill.
- Demo đã chứa ảnh và cấu hình giả lập. Để thử offline, trích dữ liệu rồi dựng lại trong thư mục tạm bằng các lệnh dưới đây. Khi dùng snapshot khác, tạo graph cho app đó và truyền `--snapshot` với graph chưa có `remoteConfig`.

```sh
demo_dir="$(mktemp -d)"
python3 -B scripts/extract_html.py assets/workflow.html "$demo_dir/source"
python3 -B scripts/build_html.py "$demo_dir/source/flow.json" "$demo_dir/demo.html"
```

## Thông tin dự án và cách tìm

- Dùng --repo với đúng thư mục Git của ứng dụng, kể cả khi chạy từ thư mục skill. Truyền --app-name là tên app, giữ phiên bản Remote Config trong remoteConfig.templateVersion. Tiêu đề gồm tên app, nhánh, commit ngắn và dòng nhỏ ghi Bundle ID · DD/MM/YYYY HH:mm. Hiển thị trực tiếp hai giá trị, không thêm nhãn. Dùng project.updatedAt theo múi giờ của commit. Nếu thiếu một giá trị, chỉ hiện giá trị còn lại và bỏ dấu phân cách. Đối chiếu --bundle-id với target chính và đúng cấu hình build. Không dùng mã extension hoặc Firebase App ID. Nếu chưa xác minh được thì bỏ trống và ghi rõ giới hạn. Khi xuất bản lịch sử ngoại tuyến, giữ thông tin project.name, branch, commit, bundleId, updatedAt đã xác minh trong graph. Không gán Git của skill hay repo khác vào báo cáo.
- Dưới từng biến, hàng **Điều kiện** chỉ gồm tên nhóm có giá trị của biến đó trong kết quả đang xem. Giữ thứ tự ưu tiên và Default ở cuối. Bấm tên để đến đúng dòng chi tiết mà không đổi bộ lọc chung. Không dùng tên màn làm nhãn ở đây.
- Dropdown điều kiện trong Remote Config lấy tên và thứ tự từ conditions của từng snapshot. Đặt Tất cả điều kiện ở đầu, Default ở cuối. Ẩn nhóm có số lượng bằng 0 trong từng bộ lọc, kể cả bảng Remote Config. Giữ nguyên số ưu tiên gốc và toàn bộ điều kiện trong dữ liệu. Điều kiện chưa có thứ tự được đánh dấu ? và xếp sau nhóm đã biết. Lọc đúng tên nhóm, kết hợp với ô tìm từ khóa. Đếm lại biến và giá trị khớp, không tính dòng thiếu Default. Kiểm tra thứ tự các hàng trong từng biến. Bộ lọc tra giá trị đã khai báo, không tính kết quả áp dụng cho một người dùng cụ thể.
- Thứ tự tab là Paywall → App Flow → Param. Mở Paywall khi có IAP. Nếu thiếu IAP, mở App Flow khi có vị trí, nếu không mở Param. Giữ liên kết ?tab=pay, ?tab=flow và ?tab=param. Khi mở Param, hiện toàn bộ canvas. Giữ dữ liệu JSON nhúng bên trong file và dùng script để cập nhật. Không thêm nút JSON hay cột soạn thảo vào giao diện người xem.
- Rê chuột lên từng màn ở mức thu nhỏ để kiểm tra tên và biến thể. Thử tìm theo màn, kể cả từ khóa không dấu, Enter và Esc. Tìm theo tên biến trong bảng Remote Config.
- Chọn **Luồng theo điều kiện** trên canvas, kiểm tra tên nhóm, số giá trị, thứ tự ưu tiên và Default giống bảng Remote Config. Chọn nhóm để tô luồng đầu tiên đã nối ngay trên canvas tổng. Giữ bố cục của sơ đồ tổng khi đổi nhóm. Với app lớn, tự căn khung theo màn tìm thấy hoặc luồng của biến đã chọn để đọc từng bước. Khi bỏ lọc, khôi phục sơ đồ tổng. Đổi biến ở danh sách ngay trên sơ đồ hoặc xem tất cả luồng đã nối. Khi chuyển nhóm, giữ biến nếu nhóm mới cũng khai báo biến đó. Kiểm tra **Xem cấu hình**, ảnh biến thể, chi tiết và đường nối cho từng trường hợp. **Tất cả điều kiện** và Esc khôi phục sơ đồ đầy đủ.
- Lọc theo những giá trị khai báo riêng trong từng nhóm. Số trong ngoặc ở điều kiện đếm giá trị, kể cả biến không sinh điều hướng. Không mô phỏng kết quả Firebase cho thiết bị, không tự động gán Default của biến khác vào nhóm này.

## Ba tab của báo cáo

- Param giữ sơ đồ tổng và bảng Remote Config. Mọi biến và luồng độc lập vẫn tra cứu được, kể cả màn không gọi IAP. Mở Luồng theo điều kiện để lọc theo nhóm. Chuyển tab giữ bộ lọc Condition nếu có dữ liệu ở tab đích. Khi số lượng của nhóm bằng 0, chọn Tất cả điều kiện. Kiểm tra trường hợp một nhóm có biến ở Param hoặc App Flow nhưng không có IAP ở Paywall. Số trong ngoặc ở Param đếm giá trị, App Flow đếm biến vị trí và Paywall đếm mẫu IAP ở Default, đếm vị trí ở các nhóm còn lại.
- App Flow vẽ một khung bo góc riêng cho mỗi khóa bắt đầu bằng position_show_ trên cùng canvas. Bỏ thanh chọn bên trái. Ghi positionLabels ở cấp gốc của graph nếu có tên nghiệp vụ cho từng vị trí. Thứ tự trong object này là thứ tự hiển thị. Đặt đường liên tục trong flow.paths theo hướng dẫn dưới đây, một đường cho mỗi điểm vào và kết quả. Ghi flow.note khi cờ enable_ hoặc config_ thay đổi đường đi. Không tự tạo mục độc lập cho các cờ này. Đối chiếu ảnh từng bước với variants. Bộ lọc Condition ở đầu trang áp dụng cả ba tab. Khi xem tất cả điều kiện, mỗi khung bắt đầu với giá trị ưu tiên đầu tiên. Đổi nhóm trong một khung chỉ đổi bản xem trước của khung đó. Khi chọn nhóm chung, chỉ hiển thị các biến có giá trị riêng trong nhóm. Với biến chưa có đường đi, dùng flow.reason.
- Paywall đọc iap.iap_id, content_id và data.bundle_price từ giá trị gốc. Mẫu giống nhau phải khớp toàn bộ object IAP. Giữ các vị trí và điều kiện dẫn tới từng mẫu. Với đường thực sự mở IAP, đặt flow.paywallState bằng linked và flow.paywallScreen bằng ID màn mua nằm trong đường. Với giá trị bị che, bị tắt, chỉ quảng cáo, đi thẳng hoặc chưa xác minh, dùng reference và giải thích ở note hoặc reason. Không hiển thị ảnh quảng cáo thay cho paywall.
- Mỗi thẻ Paywall hiển thị tên vị trí, khóa position_show_ đầy đủ, điều kiện, mã RC nếu có và đường đi qua IAP. Chỉ dùng các chuỗi liên tục trong flow.paths có chứa flow.paywallScreen của đúng hàng linked. Nêu điều kiện cho bước tùy chọn nếu hai đường đi xác nhận bước này. Với nhiều nhánh, cho biết số nhánh qua IAP và minh họa một nhánh. Nút **Xem App Flow** mở đúng biến, nhóm và đường đi có IAP. Khi nhiều vị trí hoặc nhóm dùng chung một mẫu, hiển thị danh sách trong chi tiết và cho chọn từng dòng. Khi tìm theo khóa hoặc mã RC, ưu tiên đúng dòng khớp. Với cấu hình tham khảo, ghi trạng thái và cho xem cấu hình. Không vẽ thêm đường qua IAP. Kiểm tra luồng có và không có bước tùy chọn, các vị trí dùng chung, lọc nhóm, tìm theo biến và mở lại vị trí từ chi tiết.
- Khai báo paywallPreviews ở cấp gốc của graph. Mỗi phần tử có key và group xác định đúng giá trị RC, image trỏ đến ảnh mẫu cục bộ, products là object theo Product ID. Mỗi gói có thể có label, price và trialDays. Xem `paywallPreviews` trong `flow.json` trích từ demo. Không suy ra giá hoặc ưu đãi từ tên Product ID hay nút CTA.
- Giá bán, kỳ hạn và dùng thử phải lấy thực tế từ store, theo thứ tự: App Store Connect (giá theo quốc gia, offer, introductory offer) hoặc StoreKit `Product.products(for:)` / `SKProductsRequest` trả về từ App Store hay sandbox trên thiết bị đăng nhập tài khoản thử. `bundle_price` trong Remote Config chỉ cho biết Product ID và gói chọn sẵn, không phải giá bán. File `.storekit`, ảnh chụp trên Simulator dùng StoreKit Configuration và giá in sẵn trong ảnh thiết kế đều là giá giả. Không dùng chúng cho price, kể cả khi ảnh đã hiện giá.
- Ghi vào note của từng phần tử paywallPreviews: nguồn giá, storefront (ví dụ VN, US), tiền tệ và thời điểm lấy, ví dụ `Giá App Store Connect · storefront VN · VND · 31/12/2026`. Nếu giá trên ảnh khác giá store, giữ giá store trong price và ghi sai khác ở note. Nếu chưa có quyền đọc App Store Connect hoặc chưa lấy được từ StoreKit, bỏ trống price, ghi `Chưa có giá store` và nêu trong phần giới hạn khi bàn giao. Không tự đăng nhập hay mua thật để lấy giá. Khi đổi snapshot phải đối chiếu lại ảnh, sản phẩm và giá. Không dùng dữ liệu của dự án trước.
- Thử các tab với điều kiện có nhiều biến, điều kiện không có đường đi và Default. Kiểm tra từng nhánh mua, đóng, đi thẳng và quảng cáo. Từ Paywall mở đúng vị trí App Flow rồi trở lại Param. So sánh ảnh, gói chọn mặc định, dữ liệu gốc và thứ tự condition. Kiểm tra desktop và màn hình hẹp. Khi không có biến vị trí hoặc cấu hình IAP, hiển thị trạng thái trống.

## Canvas App Flow

- Kiểm tra trước trên biến nhiều nhánh nhất. Trong một giá trị, bỏ đường trùng hoàn toàn theo chuỗi ID cạnh. Khi nhiều đường có cùng chuỗi màn và biến thể, hiển thị một đường tại một thời điểm, giữ từng trường hợp trong bộ chọn. So cả màn bắt đầu và lần quay lại. Không gộp dữ liệu khác khóa hoặc Condition. Giữ nguyên RC, thứ tự, thao tác, nguồn, điều kiện, callback và kết quả cho từng trường hợp.
- Param luôn mở sơ đồ tổng có mũi tên và nhãn. Khi có trên 350 chuyển tiếp hoặc 140 mục, gom theo cặp màn nguồn và đích đúng chiều, kể cả vòng quay lại. Mở nhãn để xem từng trường hợp. Căn vùng xem ban đầu vào màn bắt đầu và bước liền kề. Dùng Vừa khung để xem toàn bộ và Trở lại để khôi phục mức zoom. Tìm theo màn để xem các đường vào và ra trực tiếp. Với một biến, ưu tiên khung chi tiết khi có thể. Tất cả luồng đã nối phải giữ đường nối và làm mờ nhánh ngoài nhóm. Hover chỉ lần theo chuỗi cạnh hợp lệ.
- Kiểm tra trên trình duyệt ngoại tuyến ở desktop và mobile. Khi dữ liệu có cạnh, đối chiếu các ID gốc với toàn bộ mũi tên hiện có trên Param sau khi bỏ lọc. Kiểm tra cả chiều, nhãn, đầu mũi tên, thu phóng, đổi hướng, chi tiết, lọc nhóm, tìm màn và quay về tổng quan. Không dùng số liệu trên thanh công cụ để kết luận đã vẽ đủ đường. Nếu quan sát thấy lưới ảnh thiếu mũi tên, sơ đồ trống hoặc mất nhánh, báo lỗi và sửa mẫu.
- App Flow giữ khung sơ đồ cho luồng đơn giản. Dùng bộ chọn đường và trường hợp khi khung có trên 6 đường, có đường dài trên 7 cạnh hoặc nhiều trường hợp cùng chuỗi màn. Kiểm tra chuyển bộ chọn, hover, liên kết qua lại, kích thước và ảnh cả desktop và mobile.
- Nếu có ảnh mô phỏng, khai báo imageSource và previewNotice theo readable-layout.md. prepare_local.py ghi trạng thái và thống kê vào review.json. Dừng sớm khi tất cả ảnh bị thiếu và chưa có lý do xuất nháp.


- Hiện tên chức năng, khóa, điều kiện, RC, trạng thái, IAP và Content ID khi có. Với mỗi giá trị, gom màn dùng chung trong các đường liên tục. Giữ riêng bước quay lại và các cạnh có cùng đầu đích nhưng hành động khác nhau. Tách hẳn dữ liệu giữa các khung. Dùng đúng biến thể ảnh của nhóm đang xem.
- Tô sáng theo thành viên của từng flow.paths. Khi rê màn, đường nối hoặc nhãn, chỉ tô các nhánh đi qua phần tử đó trong khung. Với khung nhỏ cho chọn từng nhánh và khôi phục tất cả. Khung lớn chỉ vẽ trường hợp đang chọn. Nếu thiếu đường đi đã xác minh, giữ khung với lý do. Không suy diễn đường mới từ đồ thị gộp.
- Thử tìm theo biến, màn, controller và RC, điều hướng tới đúng khung. Kiểm tra thu phóng, kéo, chế độ Vừa khung và mở lại từng khung, màn hình hẹp, phóng to ảnh, bảng cấu hình và liên kết hai chiều từ Param, Paywall. Dùng dữ liệu của từng app và kiểm tra bản mẫu ngoại tuyến.

## Màn có nhiều trang

Với UICollectionView, ViewPager hoặc thành phần tương tự, kiểm tra danh sách model, số trang theo điều kiện, dữ liệu bind vào từng cell, nút chuyển bước và callback ở trang cuối. Mỗi trang có nội dung riêng mà người dùng lần lượt đi qua cần một phần tử screens, ảnh riêng và cạnh chuyển tiếp đúng thao tác. Có thể thêm controller và pageTitle để tìm theo controller chung và tiêu đề gốc. Phân biệt các trang tuần tự với các biến thể loại trừ nhau và với các dòng danh sách có cùng hành vi.

Cập nhật routes, transitions, flow.edges và flow.paths của các giá trị liên quan. Kiểm tra số trang hiển thị, thứ tự và ảnh ở Param và App Flow, đường dẫn trên Paywall và nhánh bỏ qua. Chỉ tính paywall là một trang trong bộ phân trang nếu mã nguồn thực sự đưa paywall đó vào bộ phân trang ở cấu hình đang xem.

## Nối đúng đường đi theo điều kiện

Gán một id chuỗi ổn định, duy nhất cho từng cạnh trong transitions. Với mỗi giá trị có luồng, ghi flow trong configNotes.<tên biến>.groups.<tên điều kiện> khi dùng --snapshot, hoặc trong chính hàng rows nếu cấu hình đã nhúng. Ví dụ cho một giá trị trong demo

```json
{"flow":{"edges":["openBeta","export"],"paths":[["openBeta","export"]],"variants":{"menu":"beta"}}}
```

- edges chỉ gồm ID cạnh đã xác minh cho giá trị đó, kể cả bước vào, các nhánh sau hành động và điểm quay lại. variants chọn ID ảnh cho từng màn có nhiều biến thể trong luồng. Kiểm tra cả variant và allowedVariants trên cạnh. Nếu cùng một giá trị dẫn tới nhiều giao diện của cùng màn, tách màn theo ngữ cảnh.
- Ghi flow.paths cho từng giá trị có luồng. Mỗi phần tử là một danh sách ID cạnh liên tiếp từ điểm vào đến kết quả. Tách từng điểm vào, lần bấm, nhánh bỏ qua, mua, đóng, quay về và tình huống bị chặn. Dừng ở kết quả của thao tác. Không kéo sang hành động độc lập tiếp theo. Đối chiếu ưu tiên, điều kiện bật tắt, số lượt và ảnh tại từng bước. Tập hợp ID của paths phải khớp edges. Với file cũ chỉ có edges, rà lại và thêm paths trước khi bàn giao. Trong lúc thiếu paths, hover chỉ truy các cạnh trực tiếp.
- Trên canvas tổng, thử rê vào màn và nhãn của đường đang sáng. Chỉ nhấn mạnh những đường đã ghi nhận có chứa đúng màn hoặc ID cạnh đó. Không sáng lan sang nhánh khác qua màn chung. Khi rời chuột, khôi phục đường của nhóm đang chọn. Màn mờ không nhận chuột hoặc focus. Kiểm tra chi tiết, ảnh và mũi tên song song với cùng cặp màn đầu cuối.
- Với giá trị bị che, tắt, chưa đọc hoặc chưa đủ bằng chứng, dùng {"flow":{"reason":"Lý do cụ thể"}} khi không có luồng riêng. Giữ giá trị gốc và ghi chú. Không dựa vào cặp màn đầu cuối, tên điều kiện hoặc keys chung để suy đoán đường đi. Báo riêng số giá trị có luồng và số chỉ có giải thích.
- Kiểm tra nhóm không có giá trị đã ẩn trong bộ lọc, trường hợp không có đường đi, hai biến thể của cùng màn, chiều ngang và dọc. Đảm bảo đường của điều kiện khác vẫn mờ và không tương tác được và bỏ lọc khôi phục toàn bộ dữ liệu.

## Bổ sung từ một bản báo cáo cũ

```sh
python3 -B scripts/extract_html.py /path/to/report.html /path/to/new-work
python3 -B scripts/build_html.py /path/to/new-work/flow.json /path/to/reviewed.html
```

Tách dữ liệu nhúng ra thư mục tạm chưa tồn tại. Hỗ trợ bản hiện tại và bản canvas cũ có REPORT cùng EMBEDDED_ASSETS. Công cụ đọc dữ liệu đã đóng gói. Đối chiếu lại metadata với Git của bản đang rà và bổ sung --repo, --app-name, --bundle-id nếu cần. Chỉnh flow.json trước khi dựng lại, so sánh với HTML cũ. Khi đổi nguồn, rà lại từng điều kiện, ghi chú, ảnh và đường đi liên quan. Không dùng giá trị bản cũ cho phiên bản mới. Nếu HTML không thuộc hai dạng trên, kiểm tra cấu trúc nguồn và dùng lại dữ liệu tương thích.

## Quy ước graph

- app là tên báo cáo. direction dùng LR hoặc TB. start trỏ tới ID màn đầu. screens là mảng có id, title, image, note, keys và variants nếu có. Mỗi variant dùng id, title, image hoặc kế thừa ảnh của màn. Ảnh chấp nhận PNG, JPEG, WebP hoặc GIF theo đường dẫn tương đối hoặc data URI. Không dùng URL mạng. Thiếu ảnh thật thì bỏ image và ghi lý do. Chỉ đặt kind bằng result cho kết quả mô tả bằng chữ.
- transitions nhận danh sách cạnh from, to hoặc object nhóm theo ID nguồn. Ghi action, condition và variant của màn đích khi cần. Thêm context cho callback theo điểm vào. Danh sách keys trên màn chỉ các biến liên quan đến luồng. Ghi rõ nơi đọc trong ghi chú khi cần phân biệt. Chỉ đổi ảnh khi hành vi không thay đổi. Nếu thay đổi kết quả, tách cạnh có điều kiện hoặc tách màn theo ngữ cảnh.
- Khi có routes, mỗi nhánh có id, group, title, steps, note. Đặt danh sách ID nhánh tại routes của từng màn và cạnh liên quan. Giữ màn lặp và kết quả khác nhau. Đối chiếu đường đi hai chiều từ tab, menu và các điểm vào riêng. Màn không đọc biến vẫn có thể là một bước của luồng.
- Dùng mã màn, điều kiện hoặc ID nhánh để kiểm tra từ canvas sang bảng chi tiết. Ghi rõ nguồn, build, giới hạn xác minh và trạng thái ảnh trong ghi chú của màn phù hợp. Chỉ đưa vào HTML các giá trị được phép chia sẻ. Không nhúng dữ liệu nhạy cảm hoặc JSON thông tin xác thực.

## Vị trí thanh tab

Tâm thanh tab Paywall, App Flow và Param luôn nằm giữa chiều ngang cửa sổ. Giữ nguyên tọa độ từng nút khi chuyển tab, đổi điều kiện hoặc chế độ tìm. Dành hai cột bên có chiều rộng bằng nhau. Khi thiếu chỗ, đưa công cụ xuống hàng riêng. Kiểm tra vị trí cả ba nút trên máy tính và điện thoại.

## Nghiệm thu

Chép riêng HTML sang một thư mục trống. Mở trong trình duyệt tách biệt, tắt mạng, kiểm tra không có yêu cầu ngoài, lỗi script hay ảnh hỏng. Kiểm tra canvas toàn chiều ngang, tiêu đề, tooltip, cả hai chế độ tìm, chi tiết, đường vào/ra, biến thể, zoom và đổi hướng. Bấm Remote Config, đối chiếu số biến, điều kiện, thứ tự, ảnh và giá trị lồng. Kiểm thử màn hình nhỏ. Đọc lại file ở đích sau khi bàn giao.

Chỉ cần gửi file HTML để xem. Không cần gửi thư mục ảnh, JSON, skill hay cài server.

## So sánh hai paywall

- Ở Tất cả điều kiện và Default, giữ thư viện nhóm theo cấu hình IAP. Khi chọn điều kiện khác, tách từng vị trí kể cả khi nhiều vị trí dùng chung mẫu. Ghép với IAP Default bằng đúng khóa position_show_ của vị trí. Nếu thiếu IAP Default thì giữ một thẻ của nhóm được chọn. Chỉ hiển thị các giá trị riêng của nhóm.
- Mỗi thẻ có tên và khóa vị trí, hai ảnh cùng kích thước, Default bên trái và nhóm đang chọn bên phải. Giữ ảnh cạnh nhau trên điện thoại. Ghi tên nhóm, mã RC, IAP ID và Content ID của từng bên. Cấu hình IAP trùng hoàn toàn vẫn giữ cả hai ảnh và nhãn Giống Default. Bấm từng ảnh để xem đúng gói, sản phẩm và vị trí. Đặt đường đi và nút Xem App Flow theo nhóm được chọn. Đánh dấu Tham khảo riêng cho mỗi bên chưa xác minh được đường qua IAP.
- Bảng dưới ảnh ghép theo Product ID, sau đó theo kỳ hạn đã xác minh duy nhất ở cả hai bên. Dùng nhãn nhất quán như Tuần, Tháng, Năm và Trọn đời. Tránh ghép theo thứ tự hiển thị. Ghi rõ gói thêm, bỏ, số ngày thử và dấu ★ với gói chọn sẵn. Chỉ tính mức tăng giảm khi cả hai giá đều lấy từ store, cùng storefront, cùng đơn vị tiền tệ và có định dạng hỗ trợ. Giữ nguyên giá nguồn khi chưa tính được chênh lệch.
- Kiểm tra tìm kiếm trên cả hai bên, trường hợp đảo thứ tự gói, thay đổi gói chọn sẵn, trùng cấu hình, thiếu Default, chỉ tham khảo, desktop và điện thoại. Với demo Sổ tay, chọn Ưu đãi để so sánh giá tháng từ $2.99 xuống $1.99. Dữ liệu demo chỉ dùng minh họa.

## Tạo bộ dữ liệu để duyệt

Dùng HTML đã kiểm tra, icon PNG của app chính và plist Release để tạo thư mục mới trong vùng tạm. Cần phiên bản từ nguồn đã xác minh khi graph thiếu số phiên bản. Ví dụ dưới đây dùng 123 làm số minh họa.

```sh
python3 -B scripts/prepare_local.py /path/to/App-Workflow.html /path/to/new-review --plist /path/to/Release/GoogleService-Info.plist --icon /path/to/app-icon.png --version 123
```

Bộ dữ liệu gồm HTML, assets/workflow.json, assets/app-icon.png, các ảnh theo đường dẫn tương đối và assets/review.json ghi định danh, phiên bản và mã SHA-256. Dùng screens/ cho ảnh màn hình. Không đưa plist hoặc thông tin đăng nhập vào đó. Sửa graph từ assets/workflow.json và giữ đúng thư mục ảnh, dựng lại HTML rồi tạo bộ dữ liệu mới cho mỗi vòng sửa. Soát ảnh và dữ liệu riêng trước khi bàn giao. Sao lưu bản trước ở ngoài thư mục làm việc rồi cập nhật đúng thư mục workflow trên Desktop. Dừng ở đây để người dùng duyệt.
