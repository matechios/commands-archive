# Bảo trì skill remote-config-flow-map

File này dành cho người sửa skill, installer không cài nó.

- Khi đổi phiên bản, sửa cùng lúc tiêu đề `# Remote Config Flow Map · X.Y.Z` trong SKILL.md và `VERSION` trong scripts/branches.py. Installer đọc phiên bản từ tiêu đề và từ chối hạ phiên bản trừ khi đặt `RCFM_ALLOW_DOWNGRADE=1`.
- Thêm hoặc bỏ file trong skill thì cập nhật `FILES` trong remote-config-flow-map-installer.sh. Chạy `python3 -B tests/selftest.py` trước khi push.
- Khi người dùng thay đổi quy tắc dùng chung, đồng bộ hướng dẫn, script, mẫu sạch, demo, bản cài và ZIP local đang duy trì trong cùng lượt. Gốc ZIP chỉ gồm `README.md`, `Demo.html` và thư mục `remote-config-flow-map/`. Giữ prompt trong README. Dùng bản sao độc lập của `assets/workflow.html` với dữ liệu mẫu làm `Demo.html`. Không đóng gói ảnh mẫu rời hay file lệnh riêng. Không lấy thêm skill khác từ máy. Kiểm tra khác biệt trước khi nâng cấp. Không tự sửa dự án khác. Thử lại bằng app mẫu khác tên khóa, kiểm tra sau giải nén và không gửi dữ liệu cho người khác. Mỗi máy nâng cấp bản cài cá nhân rồi mở phiên mới.
