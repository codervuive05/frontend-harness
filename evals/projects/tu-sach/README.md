# Thử redesign trang tra cứu tiếng Việt

Codex CLI nhận bản skill trong thư mục dự án thử, đọc các playbook liên quan và sửa một danh mục tủ sách khu phố có sẵn. Brief yêu cầu giữ ba tựa và tìm kiếm hiện hành, làm mới bố cục, bổ sung phản hồi khi không có kết quả và kiểm tra bàn phím. Host tự chọn thiết kế trước khi có người review.

Bố cục một cột cho tựa dài. Phần tra cứu đặt ngay sau giới thiệu, dùng nền xanh nhạt trên nền giấy ngà, tiêu đề xanh mực và viền focus nâu. Times New Roman được dùng cho tiêu đề và Segoe UI cho nhãn, mô tả. Codex ghi nhận font thực qua DevTools và so ảnh trước khi hoàn tất. Bộ test kiểm tra tìm theo tựa lẫn mô tả, giữ dữ liệu, thông báo rỗng và trả focus sau khi xóa.

Lượt độc lập phát hiện chữ “phím” bị router chuẩn hóa trùng “phim”. Router đã được sửa để nhận ngữ cảnh media cụ thể và có hồi quy cho yêu cầu kiểm tra bàn phím. Với thiết kế chưa cần code, route giữ đầu ra thiết kế và bỏ các mode triển khai suy ra từ câu mô tả.

Hướng `community-reading-finder-vi-v1` được tổng quát hóa rồi lưu vào thư viện local. Lệnh tìm trong catalog trước khi học không trả kết quả cho chủ đề. Nhập lần hai giữ nguyên mục đã lưu. Từ thư mục của dự án sổ tay xưởng cộng đồng, truy vấn catalog tìm lại hướng đó và áp dụng bảng màu cùng cấu trúc tìm kiếm một cột. Bài thử trên dự án thứ hai qua tìm, xóa và kiểm tra tràn trang tại 320 và 1440 CSS px.

Trang tủ sách qua các luồng browser trên Chromium và WebKit ở 320, 390, 768 và 1440 CSS px. Axe không báo vi phạm trong tám lượt quét trạng thái ban đầu và trạng thái rỗng trên Chromium. Kiểm tra accessibility có phạm vi nêu trên. Chưa xác minh VoiceOver hoặc thiết bị iOS thật.

Chrome 158 trên điện thoại Android PLE110 ở 365 × 687 CSS px cũng qua lượt thử thông báo rỗng, chạm nút xóa, phục hồi đủ ba tài liệu và không tràn chiều ngang.

Chạy `python evals/verify_projects.py --browser chromium` hoặc `--browser webkit` sau khi cài Playwright và engine tương ứng. Mã thử, log host chi tiết, ảnh và thư viện cá nhân có phạm vi lưu riêng. Repo chỉ chứa trang thử hư cấu và hướng dẫn tái hiện.
