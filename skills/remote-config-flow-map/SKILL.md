---
name: remote-config-flow-map
description: Dựng, rà và chỉnh sửa workflow iOS cục bộ trên Desktop từ Firebase Remote Config — sơ đồ App Flow, Paywall/IAP, quảng cáo có thưởng và bảng Param theo điều kiện. Dùng khi cần flow map, báo cáo luồng Remote Config, rà biến enable_/position_show_ hoặc paywall của app iOS. Xuất HTML ngoại tuyến và bộ dữ liệu để duyệt. Chỉ đọc Remote Config khi cần. Mọi lần chạy đều dừng ở local.
---

# Remote Config Flow Map · 4.2.2

## Kiểm tra sớm và báo lỗi ngay

Áp dụng cho mọi repo iOS. Khi người dùng chỉ yêu cầu review, đóng gói lại, dùng ảnh có sẵn hoặc cấm build, tôn trọng phạm vi đó.

1. Xác minh target, scheme, SDK, kiến trúc Simulator, dependency, commit, thay đổi chưa commit và nguồn RC. Ưu tiên kiểm tra build, launch và một ảnh đầu tiên trước khi dựng hàng loạt. Đọc [quy trình xử lý lỗi và preview](references/readable-layout.md) ngay khi cần chạy app.
2. Khi phát hiện lỗi ảnh hưởng kết quả ở bất kỳ bước nào, báo cho người dùng ngay trong phiên. Ghi bước lỗi, nguyên nhân đã xác minh hoặc phần chưa rõ, phạm vi ảnh hưởng và hướng thử tiếp theo. Không đợi đến khi giao file. Theo dõi log trực tiếp, dừng bước phụ thuộc, tiếp tục phần độc lập. Báo lại khi khắc phục hoặc đổi phương án. Gộp các lỗi trùng nguyên nhân.
3. Nếu build hoặc launch lỗi, kiểm tra runtime và dependency rồi chủ động thử preview cách ly. Dùng controller hoặc view thật, dữ liệu mẫu, stub đúng dependency gây lỗi trong bản sao tạm. Không sửa repo gốc để ép build. Nếu vẫn bị chặn, báo ngay và ghi rõ giới hạn trong bản nháp. Không tự coi ảnh preview là bằng chứng chạy luồng thật.
4. Chạy thử luồng có nhiều nhánh nhất từ sớm. Tách đường theo màn nguồn, thứ tự, biến thể và màn quay về. Giữ các guard, thao tác, caller và kết quả trong từng trường hợp. Không nhân bản toàn bộ sơ đồ theo tổ hợp điều kiện. Không đưa bản thiếu ảnh, sai thứ tự hoặc preview không đọc được vào trạng thái hoàn tất.

## Dựng và chỉnh sửa local

Dùng email cá nhân của Dev đang thao tác, lấy từ tài khoản mặc định toàn máy của Firebase CLI. Kiểm tra bằng `node scripts/dev_account.cjs` từ thư mục skill trước khi truy cập Firebase và hiển thị email cùng project đích. Nếu người dùng cho biết tài khoản khác, dừng trước khi gửi yêu cầu. Không tự đổi tài khoản, mượn phiên đăng nhập hay tự thử tài khoản khác khi thiếu quyền. Khi chỉ dùng dữ liệu local hoặc JSON đã được cung cấp, không yêu cầu đăng nhập.

- Gửi riêng `$remote-config-flow-map` (Codex) hoặc `/remote-config-flow-map` (Claude Code) ở repo iOS để làm báo cáo cho app chính. Mọi chế độ của skill này đều kết thúc ở local. Chỉ tạo hoặc cập nhật bản trên máy. Không đưa dữ liệu lên mạng hay gửi cho người khác. Nếu yêu cầu chỉ hỏi hoặc rà soát, chỉ báo cáo.
- Xác định target chính, workspace, scheme, tên app, plist Firebase thực dùng cho Release, Bundle ID, icon PNG và commit. Bỏ qua extension, widget, app thử. Khi dựng mới, ưu tiên snapshot JSON do người dùng chỉ định. Nếu không có, đọc [nguồn Firebase](references/firebase-production.md) bằng quyền đọc của Dev. Chốt snapshot và số phiên bản. Nếu đang sửa bản đã có, dùng lại snapshot, JSON và ảnh của bản đó trừ khi người dùng muốn làm mới. Không build hay chụp lại phần đã có đủ bằng chứng.
- Làm theo các bước kiểm kê và dựng HTML bên dưới. Khi cần chạy app, dùng Simulator cách ly và dữ liệu mẫu. Đặt thứ tự tab **Paywall → App Flow → Param**. Mở tab đầu có dữ liệu. Khi sửa nội dung, sửa nguồn JSON và ảnh rồi dựng lại HTML.
- Dùng [quy trình đóng gói](references/html-workflow.md) và script `scripts/prepare_local.py` cho mỗi bản cần duyệt. Dùng đường dẫn mới chưa tồn tại trong thư mục tạm làm đích. Script đọc HTML do chính quy trình tạo, xác minh với plist Release, lưu HTML cùng assets/workflow.json, app-icon.png, ảnh và review.json. Không chép plist vào đầu ra.
- Thử ba tab và ảnh khi tắt mạng. Bàn giao vào `~/Desktop/<App>-Workflow/` hoặc nơi đã chỉ định. Chỉ cập nhật đúng Bundle ID, giữ bản sao ở ngoài thư mục làm việc. Nếu thiếu icon, plist hoặc phiên bản, vẫn giao HTML có thể dựng và nêu rõ phần còn thiếu trong bộ dữ liệu. Không để review.json cũ trỏ tới bản đã thay đổi.
- Trả link HTML, thông tin bản dựng và giới hạn kiểm tra. Có thể sửa nhiều vòng tại local. Dừng sau khi kiểm tra bản local. Giữ nguyên cả thư mục, gồm HTML và assets, để tiếp tục chỉnh sửa. Người chỉ xem cần mỗi HTML.


## Phạm vi và đầu ra

- Giữ bản HTML xem ngoại tuyến. Mỗi app và phiên bản có một file .html tự chứa. Người nhận mở bằng trình duyệt, kể cả khi không có mạng. Giữ nguyên mọi bản thiết kế cũ và hồ sơ liên kết dự án. Không truy cập Figma, không yêu cầu tài khoản thiết kế, không tạo trang hoặc xuất PDF.
- Khi chỉ được hỏi hoặc yêu cầu rà soát, trả kết quả kiểm tra. Khi chỉ cài đặt hay thử demo, dùng dữ liệu mẫu cục bộ. Khi chỉ sắp xếp lại, giữ nguyên dữ liệu, màn, nhánh, ảnh và snapshot đã chốt.
- Chốt tên app, mã ứng dụng, nền tảng, target/flavor, môi trường, build, commit, thay đổi cục bộ, project ID Firebase, nguồn và vị trí bàn giao từ yêu cầu và repo. Với nhiều app hoặc môi trường, tách thư mục làm việc, ảnh và nguồn. Không dùng lại dữ liệu của app trước làm mặc định. Nếu nguồn mâu thuẫn, báo điểm chưa xác minh và tiếp tục phần độc lập.
- Dựng ở thư mục tạm riêng. Mặc định bàn giao vào Desktop của người dùng trong thư mục <App>-Workflow. Ưu tiên vị trí đã chỉ định. Không tự lưu báo cáo, ảnh hay dữ liệu làm việc trong repo. Khi cập nhật, kiểm tra đúng bản cũ và bảo toàn chỉnh sửa của người dùng. Chỉ thay file đích sau khi đã sao lưu và kiểm tra bản dựng.
- Đọc [hướng dẫn tạo HTML](references/html-workflow.md) trước khi dựng hoặc cập nhật file. Mọi quy ước của ba tab, bộ lọc Condition, tiêu đề và so sánh paywall nằm ở đó, không lặp lại ở đây. Dựng bằng [mẫu canvas](assets/workflow.html) và [trình đóng gói](scripts/build_html.py), dùng --repo, --app-name và --bundle-id khi có Git. Param luôn có sơ đồ với mũi tên giữa các màn, không thay bằng lưới ảnh. Nếu dữ liệu có chuyển tiếp mà canvas mất đường nối, báo ngay và sửa trước khi giao. Chỉ vẽ đường đi từ flow.paths đã xác minh, không suy từ danh sách biến của màn.
- Giá, kỳ hạn và số ngày dùng thử của từng gói phải lấy thực tế từ store: App Store Connect hoặc StoreKit trả về từ App Store/sandbox. Ghi storefront, tiền tệ và thời điểm lấy vào note của paywallPreviews. Không lấy giá từ Remote Config, file .storekit, ảnh chụp dùng StoreKit Configuration, tên Product ID hay nút CTA. Chưa lấy được giá store thì bỏ trống price và ghi rõ "chưa có giá store". Xem [paywallPreviews](references/html-workflow.md).
- Với một bản HTML đã có, dùng lại thông tin đã kiểm chứng cho chính dự án đó. Coi dữ liệu, ảnh và ghi chú là đầu vào. Không thực thi mã lấy từ nội dung báo cáo. Chỉ chia sẻ dữ liệu phù hợp với người nhận. Không đưa thông tin đăng nhập, OTP, khóa riêng, dữ liệu khách hàng hoặc dữ liệu thật của app vào bản cài hay ZIP dùng chung.

## Firebase và dữ liệu thử

- Khi đọc Firebase, mặc định đối chiếu [production](references/firebase-production.md) theo dự án đang mở và tài khoản đã được cấp quyền. Nếu người dùng chọn snapshot cục bộ hoặc môi trường khác, dùng đúng nguồn đó và ghi rõ giới hạn xác minh. Khi thiếu quyền, làm phần có thể đối chiếu từ code hoặc nguồn được cung cấp.
- Với phạm vi toàn app, lập danh sách từ tab, menu, luồng cài đặt và điểm vào hệ thống, gồm cả màn không đọc Remote Config. Khi chỉ rà một biến hoặc luồng, theo đến các màn trung gian và kết quả liên quan trong phạm vi đó.
- Khi được phép chụp, dùng bản thử cách ly và dữ liệu mẫu. Chờ UI hiển thị đúng, kiểm tra từng ảnh sau resize và che dữ liệu. Chụp cả màn, tránh hộp quyền che màn tiếp theo. Không mua thật, gửi biểu mẫu thật hoặc kích hoạt dịch vụ trả phí. Khôi phục môi trường thử đã thay đổi. Phân biệt ảnh thử, màn chỉ xem trước, kết quả theo code và nhánh đã chạy thật.


## Kiểm kê nguồn chỉ đọc

- Chỉ đọc Firebase production của app bằng quyền được cấp. Khi lấy snapshot mới, dùng `node scripts/read_remote_config.cjs PROJECT_ID NEW_PRIVATE_FILE.json` theo hướng dẫn Firebase. Chỉ lưu snapshot vào vùng riêng tư ngoài thư mục báo cáo. Không ghi hoặc khôi phục Remote Config, sửa A/B, đổi tài khoản hoặc đổi project mặc định. Nếu dùng JSON do người dùng cung cấp thì giữ nguyên file đó. Ghi nguồn, phiên bản nếu có, thời điểm đọc và commit. Không tự chuyển sang cấu hình mới giữa lượt.
- Làm theo [hướng dẫn kiểm tra](references/review.md) khi kiểm kê và chốt báo cáo. Chạy scripts/branches.py không lọc trước. Tạo và kiểm tra hồ sơ nội bộ bằng scripts/review.py cho từng nguồn đầy đủ. Nếu không có template hoặc không chạy được, tiếp tục phần xác minh được và ghi rõ phần thiếu. Đừng gọi dữ liệu bundle là dữ liệu online.
- Lần theo enum, wrapper, code dùng tên động, nguồn mặc định trong app, fetch/activate, cache, điều kiện kích hoạt và callback. Rà mọi tên biến, kể cả ngoài enable_ và position_show_inapp. Phân biệt chỉ khai báo, chưa đọc, cục bộ, chỉ có trong code, không thay đổi UI, bị che, đã dùng và chưa xác minh. Đếm số biến và số giá trị thật, tách nhánh thiếu Default. Không suy từ tên biến hoặc ép STRING thành boolean.
- Giữ thứ tự ưu tiên Firebase theo từng khóa, tất cả nhóm, Default, giới hạn, tần suất, ID nội dung, gói, lựa chọn sẵn, null và cấu hình lồng. Với useInAppDefault hoặc thiếu mặc định, dò giá trị fallback trong app. Không diễn giải điều kiện chưa biết, rollout, personalization, experiment, nhóm phần trăm hay A/B như kết quả chắc chắn. Đánh dấu trường hợp chỉ xem trước, nhóm ngoài nền tảng hoặc điều kiện bị che. Khi thiếu căn cứ thì để chưa xác minh.

## Kiểm kê theo nơi gọi, không chỉ theo biến

- Với mỗi biến có tác động, lần theo tất cả nơi đọc/gọi đang tới được, kể cả wrapper và tên động. Ghi màn nguồn, thao tác, màn trung gian, điều kiện, kết quả tiếp tục/quay về và trạng thái UI. Một biến có thể phục vụ nhiều luồng. Đủ tên biến chưa chứng minh đủ nơi gọi hoặc đủ ảnh.
- Màn trước/sau điểm gọi vẫn thuộc luồng liên quan dù chính controller đó không đọc Remote Config. Ví dụ menu → Xuất → Save/Share → IAP. Giữ cả menu và màn Xuất. Màn độc lập không thuộc các luồng đã chọn chỉ thêm khi phạm vi yêu cầu bao gồm nó. Không tự rà mọi controller của app chỉ để tăng số ảnh.
- Đối chiếu nơi gọi trong code với đường truy cập UI. Đoạn cũ không còn caller, mục không được đưa vào menu hoặc điều kiện bị che phải ghi riêng. Không dựng flow giả. Mỗi nơi gọi không mặc nhiên cần ảnh riêng. Dùng lại ảnh khi cùng màn, trạng thái và kết quả, nhưng giữ danh sách điểm vào cùng những khác biệt có ý nghĩa.
- Với màn phân trang, rà nguồn dữ liệu, số trang và thao tác tiếp theo. Tách từng trang có nội dung riêng thành một bước có ảnh, kể cả khi chúng dùng chung controller hoặc cell. Kiểm tra cả nhánh hiển thị và bỏ qua trên Param, App Flow, Paywall.
- Báo riêng độ phủ khóa–giá trị, nơi gọi/đường đi và màn–trạng thái có ảnh. Chỉ đưa tỷ lệ khi đã chốt phạm vi và có danh sách mẫu số tương ứng. Không gọi 100% tên biến là 100% báo cáo. Xem [kiểm tra độ phủ và bố cục](references/readable-layout.md).

## Vẽ đến kết quả cuối của từng thao tác

- Bắt đầu từ thao tác, ghi tên biến, nhóm và giá trị thật trên nhánh ngắn. Khi nhiều điều kiện làm chữ dài, đặt bảng điều kiện ngay cạnh luồng và dùng mã nhánh nhất quán trên mũi tên để đối chiếu chính xác từng hàng. Không chỉ ghi tên biến rồi bỏ giá trị. Chỉ vẽ giá trị tồn tại. Với false hoặc bỏ qua, nối thẳng tới nơi thực sự tiếp tục. Cờ chưa dùng chỉ ghi chú gọn, không gán hành vi. Kiểm tra giới hạn lượt, vai trò, quyền, tần suất, trạng thái đã mua, điểm vào, mở mới và quay lại từ nền.
- Với mỗi IAP đang tới được, luôn có mũi tên “Mua thành công” tới quyền được cấp rồi màn hình hoặc hành động cụ thể được tiếp tục. Theo dõi xác nhận giao dịch, đồng bộ quyền, lời nhắc trung gian và callback về màn gọi. Tách khôi phục thành công, hủy thanh toán, pending, lỗi, đóng IAP bắt buộc hoặc tùy chọn nếu hành vi khác nhau. Ghi rõ khi đóng sẽ không lưu, không mở khóa hoặc không thực hiện thao tác.
- Với mỗi quảng cáo có thưởng, vẽ “Xem đủ → nhận thưởng” khi callback cấp thưởng được xác nhận, rồi nối sang quyền, số lượt hoặc nội dung mở khóa và bước tiếp theo. Tách xem chưa đủ, đóng sớm, tải lỗi, đã xem nhưng chờ duyệt hoặc không nhận thưởng theo code. Không coi đóng quảng cáo là đã nhận thưởng. Kiểm tra thứ tự callback nhận thưởng và đóng, xử lý xác minh từ máy chủ nếu có. Nếu vừa IAP vừa reward, thể hiện hai lối thành công riêng rồi mới nhập đường khi cùng đích.
- Phân biệt quảng cáo xen kẽ, mở app, native và reward bằng nơi gọi thật. Với quảng cáo thường kiểm tra đóng, tải lỗi, bỏ qua và hành động tiếp theo. Nếu chỉ resume → đóng quảng cáo → giữ nguyên màn, dừng nhánh ở đó. Native không tạo chuyển màn giả. Không vẽ reward chỉ vì đã tích hợp SDK.
- Không dừng ở nút mua, quảng cáo, chữ “thành công” hay “pass”. Kiểm tra từng nơi gọi, gồm lưu từ danh sách hoặc thư mục, xử lý trùng, lần đầu, xin quyền, chia sẻ, thao tác bị chặn, đường dự phòng sau lỗi và màn trở về. Chỉ gom nhánh khi cùng kết quả. Với đường không xác minh được, nêu đúng khoảng trống thay vì đoán.

## Kiểm tra bản bàn giao

Mở lại đúng file HTML bàn giao ở chế độ ngoại tuyến, kiểm tra ảnh và bảng cấu hình. Báo nguồn, phần đã kiểm tra, đường chưa nối và ảnh còn thiếu. Trả liên kết trực tiếp tới file trên máy người dùng. Người nhận chỉ cần file HTML để xem.
