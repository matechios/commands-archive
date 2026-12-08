---
name: task-report
description: "Soạn báo cáo kỹ thuật mobile/backend dạng một file HTML (khuyến nghị ≤ 3 trang A4 nếu in) cho dev gửi leader hoặc PO. Ghép các khối nội dung theo nhu cầu: hiện trạng, nguyên nhân, diễn biến, số liệu, so sánh phương án, kế hoạch, ước lượng, tiến độ, rủi ro, nội dung cần xác nhận. Dùng cho bug/incident, postmortem, khảo sát code, hiệu năng, tích hợp SDK/API, chọn giải pháp, ước lượng, migration/nâng cấp, nợ kỹ thuật, tiến độ hoặc tổng quan tính năng. Chỉ soạn và xuất file HTML."
---

# Báo cáo dev gửi leader / PO

Người nhận đọc xong phải biết: **đang có gì, ảnh hưởng gì, đề xuất gì, cần ai chốt gì**. Mặc định tiếng Việt, xuất **một file HTML**, không xuất PDF hay định dạng khác.

Báo cáo phải **gọn, ít chữ, dễ quét**: người nhận nắm ý chính trong khoảng một phút. Mặc định **1 trang A4** nếu in; so sánh phương án, postmortem hoặc khảo sát nhiều phát hiện **tối đa 2 trang**. Vượt thì cắt theo mục **Viết gọn**. Chỉ dài hơn khi người dùng yêu cầu, hoặc khi thiếu phần đó người nhận không quyết được. Không đệm chữ cho đủ trang. Yêu cầu rõ về định dạng/độ dài của người dùng được ưu tiên.

## Tài nguyên

Đường dẫn tính từ thư mục chứa `SKILL.md`. Đọc template và báo cáo mẫu gần với loại đang soạn nhất trước khi soạn; đọc `references/blocks.md` khi dùng khối chưa có trong template. Thiếu file thì báo người dùng, không giả vờ đã đọc.

- `assets/report-template.html`: khung và CSS dùng cho mọi báo cáo.
- Báo cáo mẫu đã điền, để tham khảo độ dài, giọng văn, cách dùng tag/badge và cách ghép khối. Nội dung là giả định; không chép tình huống, tên hay số liệu. Hai mẫu là hai cách ghép khối khác nhau, không phải hai khung cố định:
  - `assets/example-report.html`: chọn giải pháp (so sánh hai API: tính năng, chất lượng đo thử, chi phí).
  - `assets/example-postmortem.html`: postmortem sự cố production (số liệu, diễn biến, nguyên nhân kèm luồng xử lý và log, hành động khắc phục, callout).
- `references/blocks.md`: markup mẫu cho các khối luồng xử lý, diễn biến, số liệu, callout rủi ro, log/code, ảnh, và bảng tiến độ, ước lượng.

## Chọn thông tin

- Xác định: báo cáo việc gì, gửi ai, để thông báo hay xin quyết định. Chưa rõ người nhận thì viết chung cho leader và PO.
- Chỉ giữ ý phục vụ kết luận, đánh giá ảnh hưởng, chọn phương án hoặc giao việc; gộp ý trùng nhưng giữ đủ căn cứ và đánh đổi để người nhận tự đánh giá.
- Giữ nguyên yêu cầu bắt buộc của sản phẩm. Phương án thiếu chức năng phải nêu khoảng thiếu và cách kiểm chứng, không tự giảm scope.
- Thiếu dữ liệu vẫn soạn phần đã đủ căn cứ. Chỉ hỏi 1–2 câu khi thông tin thiếu làm đổi kết luận; có thể đưa bản nháp trong lúc chờ.

## Viết gọn

Ưu tiên hình thức nhìn là hiểu; chữ chỉ để nói điều hình thức không nói được.

- **Ngân sách chữ** (phần chữ trong `<body>`): 1 trang khoảng 300–400 từ, 2 trang khoảng 500–550 từ. Hai báo cáo mẫu là mức trần cho loại của chúng.
- **Tóm tắt:** 2 ý, tối đa 3; mỗi ý một câu, khoảng 25 từ.
- **Ô bảng:** cụm từ, không viết câu đầy đủ; khoảng 12 từ, tối đa 2 dòng khi in. Cột đầu tối đa khoảng 5 từ. Dùng số thay cho tính từ (“94%” thay vì “chính xác cao”).
- **Bullet:** một câu, khoảng 25 từ. `.recommendation` và `.callout` tối đa 2 câu; mỗi việc trong `.decisions` một câu.
- **Caption, `.table-note`, nguồn:** mỗi mục một dòng.
- **Để hình thức nói thay chữ:** số → `.metrics`; trạng thái, mức đáp ứng → tag; luồng → `.flow`; diễn biến → `.timeline`. Không viết lại bằng chữ điều mà tag, số hoặc sơ đồ đã nói.
- **Mỗi thông tin xuất hiện một lần.** Tóm tắt nêu kết luận và một hai con số quan trọng nhất; các mục dưới không nhắc lại tóm tắt.
- **Mỗi mục `h2` một đến hai khối;** tối đa một `.callout` cho cả báo cáo.
- **Bỏ:** từ đệm (“việc”, “thực hiện”, “tiến hành”, “nhằm”, “có thể thấy rằng”, “hiện tại thì”), câu dẫn trước bảng, kiến thức người nhận đã biết, chi tiết không đổi quyết định (log dài, cách đo chi tiết, lịch sử thao tác).
- **Thứ tự cắt:** ý lặp → chi tiết không đổi quyết định → gộp hàng bảng → rút chữ trong ô. Không thu nhỏ chữ, không bỏ căn cứ của kết luận.

## Căn cứ và nguồn

Nguyên tắc chung cho toàn bộ báo cáo: **chỉ ghi điều có căn cứ**. Không bịa số đo, nguyên nhân gốc, trạng thái hoàn tất, owner, deadline, người nhận, báo giá, ngày công, hạ tầng, SLO, tải, trạng thái production, link hay số dòng code.

- Phân biệt: đã đọc source/tài liệu, đã chạy thử, đã đo, nhận định, đề xuất. Có code hoặc có API chưa chứng minh app đáp ứng đủ nhu cầu; thiếu bằng chứng ≠ không hỗ trợ; tài liệu marketing ≠ kết quả thử của dự án.
- Thông tin chưa biết: bỏ nếu không ảnh hưởng quyết định; nếu có thì ghi ngắn cạnh ý liên quan (“chưa đo”, “cần xác nhận”). Một lưu ý phạm vi kiểm chứng là đủ; không lặp disclaimer.
- Chi phí: giữ đơn vị, giả định sản lượng, chu kỳ thanh toán, khoản chưa gồm. Không so giá khi phạm vi chưa tương đương.
- Gắn nguồn ngắn cạnh phát hiện quan trọng (ticket, PR, test, tài liệu). Footer **Nguồn và phạm vi kiểm chứng** liệt kê link thật (docs SDK/API, bảng giá, store guideline, ticket/PR), mỗi link kèm vài từ cho biết dùng làm căn cứ gì. Không ghi đường dẫn hay tên file local. Nguồn nội bộ thì tìm trang chính thức tương ứng; không có thì ghi tên dự án/tài liệu, loại nguồn và mốc, ví dụ `Source code CleanMaster iOS, nhánh main, 12/11/2026` hoặc `Log tạo đơn tháng 10/2026`. Tài liệu cũ thì ghi mốc, không trình bày giá/quy định cũ như đã xác minh hiện tại.

## Cấu trúc

**Phần cố định:** header, Tóm tắt, các mục `h2` đánh số liên tục (01, 02…), footer nguồn. **Phần thân** ghép từ các khối bên dưới, chọn theo câu hỏi người nhận cần được trả lời. Bỏ khối không có giá trị, đánh lại số. Tiêu đề phụ 2.1, 2.2… là `h3` trong mục cha, không phải mục riêng.

- **Tóm tắt:** 2 ý, tối đa 3: vấn đề và ảnh hưởng; hướng xử lý hoặc việc cần chốt. Đủ ý thì dừng.
- **Tiêu đề mục:** dùng tên khối hoặc nói cụ thể nội dung (ví dụ “Nguyên nhân crash khi mở lại app”). Không dùng chữ “kỹ thuật”.
- **Mục tiêu & phạm vi:** không tạo mục riêng. Chỉ thêm khi chính phạm vi là điều cần chốt (ước lượng, đề xuất thiết kế).
- **Thứ tự mặc định:** đang có gì → ảnh hưởng gì → vì sao → làm gì → cần ai chốt gì. Báo cáo không khớp loại nào dưới đây, hoặc lai nhiều loại, thì chọn khối theo chuỗi này. Không thêm khối chỉ để giống mẫu.

### Khối nội dung

Dạng trình bày là gợi ý: dùng bảng khi có từ 3 mục trở lên so theo cùng tiêu chí, còn lại viết bullet. Markup của các khối chưa có trong template nằm ở `references/blocks.md`.

| Khối | Trả lời | Dạng gợi ý |
|---|---|---|
| Hiện trạng & vấn đề | Đang có gì, ảnh hưởng gì | Nhiều luồng: bảng **Chức năng / luồng** – **Hiện trạng** (kèm căn cứ: code/log/crash/test/số đo) – **Ảnh hưởng**. Một vấn đề đơn lẻ: bullet triệu chứng → căn cứ → ảnh hưởng |
| Nguyên nhân | Vì sao | Bullet; tách đã xác nhận khỏi giả thuyết. Ngắn thì gộp vào Hiện trạng |
| Luồng xử lý | Request/dữ liệu đi qua đâu, hỏng ở bước nào | `.flow` cho 3–5 bước tuyến tính; rẽ nhánh hoặc dài hơn thì dùng bảng hoặc ảnh do người dùng cung cấp |
| Diễn biến | Xảy ra khi nào, phát hiện và xử lý ra sao | `.timeline`, mỗi mốc một dòng có giờ |
| Số liệu | Trước / sau, baseline | `.metrics` cho 2–4 chỉ số chính; nhiều hơn thì dùng bảng. Ghi điều kiện đo |
| So sánh phương án | Chọn hướng nào | Bảng tiêu chí (xem **So sánh phương án**) + `.recommendation` |
| Hướng xử lý / cải tiến | Làm gì | Mỗi hướng một bullet, mở bằng tên in đậm; nhiều hướng cùng tiêu chí thì bảng **Hướng** – **Cách làm** – **Cần kiểm chứng** |
| Kế hoạch & nghiệm thu | Làm theo thứ tự nào, xong khi nào là đạt | Bảng **Bước** – **Thay đổi** – **Nghiệm thu**; 2–3 bước đơn giản thì dùng danh sách có số |
| Ước lượng | Tốn bao nhiêu công | Bảng **Hạng mục** – **Phạm vi** – **Estimate** – **Giả định**; nêu độ tin cậy và phần chưa gồm |
| Kết quả & tiến độ | Đã xong gì | Bảng **Hạng mục** – **Trạng thái** (tag) – **Kết quả & căn cứ** |
| Rủi ro & lưu ý | Điều gì có thể làm hỏng kế hoạch | Bullet, hoặc `.callout` khi cần nổi bật; mỗi rủi ro kèm cách giảm hoặc cách theo dõi |
| Bằng chứng | Người nhận cần thấy tận mắt | `pre` cho log/stack trace ngắn, `figure` cho ảnh do người dùng cung cấp |
| Cần xác nhận | Ai chốt gì | `.decisions` |

### Gợi ý theo loại báo cáo

| Loại | Khối thường dùng | Lưu ý riêng |
|---|---|---|
| Bug / sự cố / reject / blocker | Hiện trạng, Nguyên nhân, Hướng xử lý + Kế hoạch, Cần xác nhận | Có phương án dự phòng chỉ khi hướng chính có thể không đạt |
| Postmortem sự cố production | Tóm tắt ảnh hưởng (Số liệu), Diễn biến, Nguyên nhân, Hành động khắc phục (bảng kèm tag trạng thái) | Nêu cách phát hiện và vì sao chưa phát hiện sớm hơn; không quy lỗi cá nhân |
| Tích hợp SDK/API, chọn dịch vụ / giải pháp | Hiện trạng, So sánh, Kế hoạch, Cần xác nhận | Trọng tâm là so sánh; giữ yêu cầu bắt buộc, khoảng thiếu, chi phí, ảnh hưởng chuyển đổi |
| Khảo sát / cải tiến | Hiện trạng (phát hiện), Hướng cải tiến, Kế hoạch kiểm chứng | Xem quy tắc bên dưới |
| Hiệu năng / tối ưu | Số liệu baseline, Nguyên nhân / điểm nghẽn, Hướng cải tiến, Kế hoạch đo lại | Luôn nêu thiết bị/môi trường đo và cách đo; chưa đo thì không ghi mức cải thiện |
| Ước lượng / scoping | Phạm vi (làm / không làm), Ước lượng, Rủi ro, Cần xác nhận | Estimate là khoảng hoặc kèm giả định; không trình bày như cam kết |
| Migration / nâng cấp (min OS, SDK major, schema, API version) | Hiện trạng, Ảnh hưởng tương thích, Kế hoạch theo giai đoạn kèm rollback, Cần xác nhận | Nêu app version cũ, client cũ và dữ liệu cũ bị ảnh hưởng ra sao |
| Nợ kỹ thuật / refactor | Hiện trạng (cái giá đang trả: bug, thời gian dev, rủi ro), Hướng, Kế hoạch chia nhỏ được | Lợi ích phải gắn với tác động cụ thể, không chỉ “code sạch hơn” |
| Tiến độ ngày/tuần/sprint | Kết quả & tiến độ, Vướng mắc & ảnh hưởng, Kế hoạch kỳ tới | Thêm Cần xác nhận chỉ khi có việc cần chốt |
| Tổng quan tính năng / công nghệ | Tính năng làm gì, Luồng chính, Giới hạn & lưu ý | Không ép có sự cố, so sánh hay phê duyệt |

### Quy tắc theo khối

- **Hiện trạng:** mỗi hàng hoặc ý là một phát hiện, xếp theo mức ảnh hưởng; gộp các phát hiện nhỏ cùng luồng. Ghi rõ từng ý là đã đọc code, đã tái hiện hay đã đo. Tên class/module để trong nội dung; không đưa danh sách file source vào báo cáo.
- **Khảo sát / cải tiến:** dùng khi chưa có hai phương án cụ thể để so và chưa tới bước release.
  - Mỗi mục tiêu khảo sát là một tiểu mục `h3` (ví dụ 2.1 Tăng tốc, 2.2 Phân loại nội dung). Mỗi hướng gồm: làm gì, lợi ích kỳ vọng, đánh đổi hoặc điều kiện; lợi ích chưa đo thì không ghi số.
  - Thường kết bằng tiểu mục “Kiểm chứng & thứ tự triển khai”: bước đầu là đo baseline và chuẩn bị dữ liệu kiểm thử, sau đó tới `.recommendation` nêu nên làm gì trước và vì sao. Chưa có estimate thì nói rõ thứ tự chưa chốt.
  - Không dựng bảng so sánh hay bước release khi khảo sát chưa tới đó.
- **Phương án & kế hoạch:** so sánh, tác động và cách làm thường gộp trong một mục (so sánh → implement–test–release → tiêu chí nghiệm thu), không tách thành ba mục riêng. Chỉ có một hướng thì bỏ phần so sánh và bỏ số phụ.
- **Kết quả & tiến độ:** tag `.ok` Hoàn tất, `.warn` Đang làm, `.no` Bị chặn. Căn cứ là PR, build hoặc môi trường đã lên; không dùng số commit thay kết quả, không gọi “đã triển khai” khi mới có code. Vướng mắc ghi mỗi việc một dòng: bị chặn bởi gì, ảnh hưởng tới mốc nào, cần ai hỗ trợ.
- **Tổng quan tính năng:** thường 2–4 ý về mục đích, người dùng, nền tảng. Luồng chính dùng bảng **Luồng** – **Cách hoạt động** – **Module / service / SDK liên quan**; một luồng tuyến tính quan trọng có thể minh họa thêm bằng `.flow`. Giới hạn chỉ ghi khi có căn cứ.
- **Cần xác nhận:** chỉ những việc thật sự cần chốt (phương án, scope, lịch release, quyền làm bước kiểm chứng), thường 1–2 việc. Nhiều hơn thì gom theo người chốt. Mỗi việc một `li`; người phản hồi và hạn đặt trong `.owner`, chỉ khi đã biết. Bỏ mục nếu báo cáo chỉ để cập nhật.
- **Luồng xử lý:** chỉ dùng khi sơ đồ giúp hiểu nhanh hơn chữ, ví dụ lỗi nằm ở bước nào hay thay đổi chạm tới service nào. Mỗi bước là một thành phần thật (app, endpoint, service, queue, DB, SDK) kèm một ghi chú ngắn về việc nó làm. Bước có vấn đề thêm `.warn`/`.no` kèm tag chữ. Không lặp lại nội dung sơ đồ trong bullet ngay dưới.
- **Sơ đồ:** chỉ dùng `.flow` hoặc ảnh do người dùng cung cấp. Không tự vẽ bằng SVG/canvas, không dùng Mermaid hay thư viện vẽ.
- **Bằng chứng:** `pre` chỉ dùng khi log là bằng chứng chính mà chữ không thay được; giữ dòng liên quan, thường dưới khoảng 8 dòng; che token, email, dữ liệu người dùng. Chỉ chèn ảnh khi người dùng cung cấp file ảnh: nhúng data URI để file vẫn độc lập, kèm `alt` và `figcaption`; ảnh quá lớn thì hỏi trước hoặc mô tả bằng chữ.

## Diễn đạt

- Dùng từ team dev quen thuộc (luồng xử lý, module/service, SDK/API, contract, cache, dependency, regression test, staging/production, rollback…) khi đúng ngữ cảnh.
- Viết theo chuỗi **thành phần → hành vi/lỗi → tác động → cách xử lý/test**. Mới đọc code thì dùng “luồng hiện tại có thể…” kèm cách tái hiện.
- **Mobile:** chọn khía cạnh liên quan: build/version, iOS/Android, máy thật/simulator, SDK, lifecycle/background, permission, local storage, offline sync, crash/ANR, startup, RAM/pin, review store. Không giả định có cả hai nền tảng.
- **Server:** endpoint/service, tương thích API, auth, schema/migration, query/cache, queue/job, latency/error rate, timeout/retry, deploy/rollback.
- **App + server:** nêu API/data contract, tương thích app version cũ, thứ tự release.
- Tránh văn quản trị chung chung (“tóm tắt điều hành”, “hướng đầu tư”, “điểm được/mất”). Dùng “tóm tắt”, “hướng xử lý”, “ưu điểm/hạn chế”, “tiêu chí nghiệm thu”.
- Gửi **PO**: giải thích tác động tới người dùng, scope, release. Gửi **leader**: thêm module, nguyên nhân, dependency, hướng implement và test đủ để chia task.

## So sánh phương án

- Chỉ so khi có ít nhất hai hướng thực sự cần cân nhắc hoặc người dùng yêu cầu; không dựng phương án giả. Đối chiếu hiện tại với hướng cải tiến cũng là so sánh.
- Bảng so sánh: thường 2–3 phương án, 4–6 tiêu chí liên quan (đáp ứng tính năng, thay đổi app/server/API/data, hiệu năng, công implement/test, chi phí, tương thích, rủi ro release). Chọn tiêu chí theo điều thực sự làm khác kết quả, không cần đủ danh sách. Ma trận quá rộng thì tách hai bảng liền nhau (ví dụ tính năng/chất lượng và chi phí), không thu nhỏ chữ.
- Gắn tag đầu ô: **Đáp ứng** (`.tag.ok`), **Một phần** (`.tag.warn`), **Không đáp ứng** (`.tag.no`), **Chưa xác minh** (`.tag.unk`).
- Đánh dấu cột phương án đề xuất bằng `class="pick"` trên `th` và mọi `td` của cột (chỉ khi đã có hướng đề xuất). Ưu điểm, hạn chế, dependency, phạm vi sửa nằm ngay trong bảng; không lặp ở mục khác.
- Dưới bảng: `.recommendation` nêu chọn hướng nào, vì sao, chạy thử/đo/test cần làm trước khi implement hoặc release. Không chấm điểm có trọng số khi chưa có căn cứ.

## Xuất HTML

- **Tên và vị trí file:** `YYYY-MM-DD-<slug>.html` (ngày báo cáo; slug chữ thường không dấu, nối bằng `-`, tối đa khoảng 6 từ, ví dụ `2026-11-14-upload-anh-background.html`). Lưu ở thư mục làm việc hiện tại, kể cả khi tài liệu nguồn nằm ở thư mục khác; chỉ lưu nơi khác khi người dùng chỉ định. Đã có file trùng tên thì thêm hậu tố `-2`, `-3`…; không ghi đè file sẵn có trừ khi người dùng yêu cầu sửa chính file đó.
- Không ghi được file thì trả toàn bộ HTML trong một khối mã `html`, không nói đã tạo file.
- Một file độc lập, UTF-8, CSS nhúng, không cần mạng/font/thư viện ngoài. `lang` theo ngôn ngữ báo cáo (`vi` mặc định, `en` nếu người dùng yêu cầu tiếng Anh). Khi viết tiếng Anh thì dịch cả nhãn cố định (Tóm tắt, Ngày, Báo cáo bởi, Nguồn và phạm vi kiểm chứng, tag trạng thái).
- Giữ nguyên CSS của template và chỉ dùng class đã có (gồm `.flow`, `.timeline`, `.metrics`, `.callout`, `pre`, `figure`). Chỉ chỉnh biến trong `:root` (màu thương hiệu, font, cỡ chữ, khoảng cách), theo màu thương hiệu người dùng cung cấp nếu có. Không tự thêm CSS mới; khối không có class phù hợp thì viết bằng bảng hoặc bullet.
- **Header:** eyebrow ghi **tên app hoặc tên tính năng** (báo cáo về cả app hoặc nhiều tính năng thì ghi tên app; về một tính năng thì ghi tên tính năng), không ghi tên module/class hay nền tảng. `h1` ghi vấn đề hoặc đề xuất, không lặp lại eyebrow. Subtitle: một dòng, dạng cụm từ ngắn nối bằng “·”, chỉ gồm **nền tảng** (iOS, Android, server), **version/build/min OS** và **môi trường** (máy thật, simulator, staging, production), ví dụ `iOS 4.12 · min iOS 14 · máy thật`. Không đưa framework/SDK/class (PhotoKit, Vision, `UploadService`…) hay cách khảo sát vào subtitle; những thứ đó nằm trong nội dung và footer nguồn. Không có trường Gửi.
- **Ngày** và **Báo cáo bởi** luôn có trong header:
  - Ngày: ngày hiện tại của môi trường (ngày soạn báo cáo), định dạng `dd/mm/yyyy`; chỉ dùng ngày khác khi người dùng nêu rõ. Ngày ghi trong tài liệu nguồn (ví dụ “ngày khảo sát” của bản cũ) không thay ngày báo cáo.
  - Báo cáo bởi: chỉ ghi tên người báo cáo, không ghi team hay chức danh. Tên lấy theo người dùng nêu. Chưa có thì, nếu chạy được lệnh, đọc `git config user.name` để gợi ý và hỏi người dùng xác nhận một câu; không có gợi ý thì hỏi trực tiếp. Không bịa tên.
  - Bản nháp khi chờ xác nhận: có gợi ý từ git thì ghi nguyên giá trị đó, không thêm chú thích như “(chờ xác nhận)” vào file; không có gợi ý thì giữ placeholder `[Tên người báo cáo]`. Trong câu trả lời, nói rõ tên đang chờ xác nhận.
- **Badge** cạnh Tóm tắt ghi mức kiểm chứng: `.badge` (trung tính) khi mới đọc code/tài liệu, `.badge.ok` khi đã chạy thử/đo, `.badge.warn` khi phần quan trọng chưa xác minh.
- Template là khung mặc định cho loại bug/chọn giải pháp, có ví dụ cả mobile lẫn server trong placeholder. Thay, thêm hoặc bỏ mục theo khối đã chọn; chỉ giữ khía cạnh đúng với báo cáo, không để sót hàng hay tiêu chí của nền tảng không liên quan.
- Thay cả `<title>` lẫn nội dung. Xóa mọi placeholder và **mọi comment HTML trong `<body>`**; giữ nguyên comment trong `<style>` (thuộc CSS). Xóa badge, mục, nguồn không có dữ liệu.
- Escape ký tự đặc biệt; không đưa script/markup từ ghi chú nguồn vào file; link chỉ dùng URL thật (HTTPS).
- Bảng: `.table-wrap > table` với `thead`, `th scope="col"`, `th scope="row"` cho cột đầu, `tbody`. Không dùng chiều cao cố định hay `overflow: hidden` để cắt nội dung. Trạng thái luôn kèm chữ, không chỉ dựa vào màu.
- **Độ dài:** không tự xuất PDF hay đếm trang. Ước lượng bằng **số từ của phần chữ trong `<body>`**: bỏ thẻ HTML và comment, tách theo khoảng trắng, mỗi tiếng Việt tính một từ. Mốc đã đo: `example-report.html` khoảng 430 từ, 2 bảng ≈ 1,5 trang A4; `example-postmortem.html` khoảng 360 từ, 1 bảng, số liệu, timeline và sơ đồ luồng ≈ 1,5 trang. Bảng nhiều hàng chiếm chỗ hơn bullet cùng số từ. Vượt ngân sách ở mục **Viết gọn** thì cắt theo thứ tự cắt ở mục đó. Không thu nhỏ chữ để ép trang. CSS in (`@media print`) trong template đã lo khổ A4, lặp header bảng, không ngắt giữa hàng; giữ nguyên.

## Trước khi trả kết quả

- Đọc lại theo mục **Viết gọn**: câu nào bỏ đi mà người nhận vẫn quyết được thì bỏ. Không có mở đầu xã giao, danh sách file đầy đủ hay kết luận lặp. Chỉ dùng bảng khi đối chiếu nhiều mục theo cùng tiêu chí; ý đơn lẻ thì viết bullet.
- Thay “đang nghiên cứu tối ưu” bằng điều đã phát hiện và bước sẽ kiểm chứng. Báo cáo chỉ thông tin thì không tự tạo việc cần phê duyệt.
- Kiểm tra: không còn `[` placeholder `]` (trừ tên người báo cáo đang chờ xác nhận), không còn comment trong `<body>`, không còn `example.com`, không tài nguyên ngoài (ảnh nhúng bằng data URI là được). Mỗi khối trong thân trả lời một câu hỏi người nhận cần; khối nào chỉ có để giống mẫu thì bỏ.
- Trả lời người dùng ngắn: đường dẫn file đã tạo và 1–2 điểm cần họ xác nhận (nếu có); không kèm giải thích quá trình hay checklist nội bộ. Soạn báo cáo không đồng nghĩa được phép gửi tin nhắn, email hay nộp lên hệ thống.
