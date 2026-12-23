# Đối chiếu Firebase production trước khi vẽ

Áp dụng cho mỗi dự án mới, kể cả khi vừa làm app khác bằng cùng tài khoản. Không ghi vào Firebase production của app, không đổi project mặc định của CLI và không sửa cấu hình SDK.

1. Xác định sản phẩm, mã app và target hoặc flavor của bản production. Tìm nguồn Firebase mà bản này thực sự dùng, gồm cấu hình SDK, lựa chọn theo build, biến môi trường hoặc cấu hình được nạp động. Với iOS, lần theo GoogleService-Info.plist và target membership. Với Android, đối chiếu client package và google-services.json theo flavor. Với web, kiểm tra projectId trong cấu hình triển khai. Tên file hoặc chữ “prod” chưa đủ để kết luận.
2. Ghi project ID production dự kiến từ nguồn trên. Một Firebase project có thể phục vụ nhiều app. So cả mã bundle/package hoặc Firebase app ID và nền tảng, không chỉ so tên project. Nếu bản production dùng nguồn ngoài repo, lấy thông tin đã được xác minh từ người phụ trách trước khi xác nhận.
3. Đối chiếu project ID với link Firebase Console nếu có. Không đoán project theo tên hay dùng lại project của app trước. Khi đã xác định đích, dùng tài khoản Firebase CLI mặc định toàn máy của Dev. Cần Node.js 22+, npm, Firebase CLI cài bằng npm và quyền đọc Remote Config trên chính project này (cloudconfig.configs.get).
4. Từ thư mục skill, chạy `node scripts/dev_account.cjs` để xem email. Sau khi đối chiếu, chạy `node scripts/read_remote_config.cjs PROJECT_ID NEW_PRIVATE_FILE.json` với đường dẫn tuyệt đối tới file mới trong vùng riêng. Script chỉ đọc template hiện hành và giữ phiên bản nếu có. Không lưu template gốc trong thư mục bàn giao. Khi bị từ chối, không chuyển sang tài khoản hay nguồn xác thực khác.
5. Ghi project ID, mã app, build/commit, nguồn bằng chứng production, thời điểm đọc và phiên bản template nếu nguồn có cung cấp. Template export có thể không chứa project ID. Giữ liên kết giữa kết quả đọc và lệnh hoặc URL đã kiểm tra, không tự suy ra project ID từ tên file. Không đưa token, nội dung nhạy cảm hoặc JSON gốc vào sơ đồ chia sẻ.
6. Chỉ đánh dấu “Production đã đọc và đối chiếu” khi target production, project/app ID và kết quả truy cập Remote Config đều khớp. Sau đó giữ cố định snapshot cho lượt vẽ. Nếu thiếu bằng chứng target hoặc chỉ có JSON offline, ghi “Bản nháp từ nguồn được cung cấp, chưa xác minh trực tiếp production” và nêu rõ phần thiếu.

Nếu quyền đọc bị chặn, báo project ID cần cấp quyền và tài khoản Firebase đang dùng cho người yêu cầu, không gửi lời mời hay thông tin cho người khác. Người phụ trách có thể cấp quyền đọc hoặc xuất template kèm nguồn và thời điểm. Không tự chuyển sang Firebase của dự án khác để hoàn tất.

Chữ “production” xác định bằng nguồn triển khai thực tế. Nếu người dùng chủ động yêu cầu môi trường khác, giữ đúng yêu cầu và gắn nhãn môi trường đó trên đầu ra.
