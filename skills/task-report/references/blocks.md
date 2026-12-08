# Markup các khối bổ sung

Đọc khi dùng khối chưa có trong `assets/report-template.html`. Mọi class dưới đây đã có CSS trong template; không thêm CSS mới. Nội dung trong ngoặc vuông là placeholder; ví dụ cụ thể chỉ để minh họa giọng văn, không chép.

Mỗi khối đặt trong `.section-body` của một mục `h2`, hoặc trong `.subsection` khi là tiểu mục `h3`. Nhiều khối liên tiếp trong một mục tự có khoảng cách.

## Luồng xử lý (bug, sự cố, tổng quan tính năng)

Sơ đồ tuyến tính 3–5 bước; mũi tên do CSS tự sinh, trên mobile tự xếp dọc. Mỗi bước: tên thành phần trong `strong`, việc nó làm trong `.note`. Bước có vấn đề thêm `.warn` hoặc `.no` vào `.node` và luôn kèm tag chữ. Luồng rẽ nhánh hoặc dài hơn thì dùng bảng hoặc ảnh do người dùng cung cấp; không tự vẽ SVG.

```html
<ol class="flow" aria-label="[Luồng upload ảnh]">
  <li><div class="node"><strong>[App iOS]</strong><span class="note">[Nén ảnh, tạo upload task]</span></div></li>
  <li><div class="node no"><strong>[URLSession background]</strong><span class="note">[Task bị hủy khi app bị kill]</span><span class="tag no">Lỗi</span></div></li>
  <li><div class="node"><strong>[upload-service]</strong><span class="note">[Nhận file, ghi S3]</span></div></li>
</ol>
```

## Diễn biến (postmortem, sự cố)

Mỗi mốc một `li`, thời điểm trong `<time>` (ghi múi giờ một lần ở mốc đầu hoặc trong câu dẫn). Mỗi mốc nêu một việc: phát hiện, chẩn đoán, xử lý, khôi phục. Thường 3–6 mốc, mỗi mốc một câu ngắn; gộp các mốc nhỏ liền nhau.

```html
<ol class="timeline">
  <li><time datetime="2026-11-20T09:12+07:00">20/11 09:12 (GMT+7)</time>[Deploy / release gì, ở đâu.]</li>
  <li><time datetime="2026-11-20T09:40+07:00">09:40</time>[Phát hiện qua alert / báo cáo người dùng nào.]</li>
  <li><time datetime="2026-11-20T10:05+07:00">10:05</time>[Rollback / tắt flag; chỉ số trở lại bình thường.]</li>
</ol>
```

## Số liệu (hiệu năng, ảnh hưởng sự cố, kết quả A/B)

Dùng cho 2–4 chỉ số chính cần nhìn nhanh; từ 5 chỉ số hoặc cần nhiều cột (trước/sau/mục tiêu) thì dùng bảng. `.delta` ghi thay đổi hoặc điều kiện đo; có hướng tốt/xấu thì thêm tag kèm chữ, không chỉ dùng màu. Ghi thiết bị/môi trường, cỡ mẫu, cách đo trong câu dẫn hoặc `.table-note`.

```html
<ul class="metrics">
  <li><span class="value">[1,8 s]</span><span class="label">[Cold start p50 · iPhone 12]</span><span class="delta"><span class="tag ok">Giảm</span> [từ 2,6 s]</span></li>
  <li><span class="value">[0,4%]</span><span class="label">[Crash rate 4.12]</span><span class="delta">[Chưa đủ 7 ngày dữ liệu]</span></li>
</ul>
<p class="table-note">[Đo 20 lần trên máy thật, build release, ngày …]</p>
```

## Callout rủi ro / lưu ý

Dùng cho một hoặc hai điều người nhận không được bỏ qua (rủi ro release, giới hạn của số đo, việc không thể rollback). Danh sách rủi ro dài thì viết bullet thường. Mặc định trung tính; `.warn` cho rủi ro cần chú ý; `.no` cho việc chặn hoặc không thể hoàn tác.

```html
<p class="callout warn"><strong>Rủi ro:</strong> [Điều gì có thể xảy ra, ảnh hưởng gì, cách giảm hoặc theo dõi.]</p>
```

## Log / stack trace / đoạn code

Chỉ dùng khi log là bằng chứng chính. Giữ dòng liên quan, thường dưới khoảng 8 dòng; cắt bớt bằng `…`. Che token, email, số điện thoại, ID người dùng. Escape `<`, `>`, `&`. Đặt một câu dẫn ngay trước khối để nói khối này chứng minh điều gì.

```html
<p>[Crash xảy ra khi … ; stack trace rút gọn từ Crashlytics, build 4.12 (512):]</p>
<pre><code>[Fatal Exception: NSInvalidArgumentException
0  CoreFoundation  __exceptionPreprocess
…
5  App  UploadService.resume(task:) + 132]</code></pre>
```

## Ảnh chụp màn hình / biểu đồ

Chỉ dùng ảnh người dùng cung cấp; không tự vẽ hay tạo ảnh minh họa. Nhúng bằng data URI để file vẫn độc lập; ảnh lớn (khoảng trên 1 MB) thì hỏi trước hoặc mô tả bằng chữ. `alt` mô tả điều ảnh chứng minh, `figcaption` ghi nguồn và mốc.

```html
<figure>
  <img src="data:image/png;base64,[...]" alt="[Màn hình upload báo lỗi sau khi app vào background 30 giây]">
  <figcaption>[Ảnh chụp trên iPhone 12, iOS 17.5, build 4.12, ngày …]</figcaption>
</figure>
```

## Kết quả & tiến độ

```html
<div class="table-wrap">
  <table>
    <thead><tr><th scope="col">Hạng mục</th><th scope="col">Trạng thái</th><th scope="col">Kết quả &amp; căn cứ</th></tr></thead>
    <tbody>
      <tr><th scope="row">[Hạng mục]</th><td><span class="tag ok">Hoàn tất</span></td><td>[PR đã merge, build / môi trường đã lên]</td></tr>
      <tr><th scope="row">[Hạng mục]</th><td><span class="tag warn">Đang làm</span></td><td>[Phần đã xong, phần còn lại]</td></tr>
      <tr><th scope="row">[Hạng mục]</th><td><span class="tag no">Bị chặn</span></td><td>[Bị chặn bởi gì, ảnh hưởng mốc nào, cần ai hỗ trợ]</td></tr>
    </tbody>
  </table>
</div>
```

## Ước lượng

Estimate ghi dạng khoảng hoặc kèm giả định. Ghi rõ đơn vị (ngày công, điểm) và phần chưa gồm (review store, QA, thiết kế). Dòng tổng chỉ thêm khi các hạng mục cùng đơn vị.

```html
<div class="table-wrap">
  <table>
    <thead><tr><th scope="col">Hạng mục</th><th scope="col">Phạm vi</th><th scope="col">Estimate</th><th scope="col">Giả định</th></tr></thead>
    <tbody>
      <tr><th scope="row">[App iOS]</th><td>[Màn hình / module cần sửa]</td><td>[3–4 ngày công]</td><td>[API giữ nguyên contract]</td></tr>
      <tr><th scope="row">[Server]</th><td>[Endpoint / migration]</td><td>[2 ngày công]</td><td>[Chưa gồm migration dữ liệu cũ]</td></tr>
    </tbody>
  </table>
</div>
<p class="table-note">[Độ tin cậy: đã đọc code / mới ước theo mô tả. Chưa gồm: QA regression, review store.]</p>
```

## Hành động khắc phục (postmortem)

Dùng bảng tiến độ ở trên với cột đầu là hành động, tag trạng thái, cột cuối là owner/hạn (chỉ khi đã biết) và ticket.
