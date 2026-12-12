# Thư viện thiết kế có thể mở rộng

Skill đọc bộ tham chiếu có sẵn và thư viện chung. Khi chưa có mẫu phù hợp, AI tạo hướng riêng cho dự án, kiểm tra bản render rồi lưu phần tổng quát có thể tái sử dụng. Đây là bước trong phiên làm việc của AI, không phải tiến trình chạy ngầm hay mô hình tự huấn luyện.

## Dùng chung giữa các dự án

Chọn một thư mục ngoài gói cài CLI, ví dụ `D:\skill agent\frontend-harness\library`. Cấu hình biến `FRONTEND_HARNESS_LIBRARY` trong môi trường khởi chạy các AI host, hoặc truyền `--library` mỗi lần. Ví dụ trong phiên PowerShell hiện tại:

```powershell
$env:FRONTEND_HARNESS_LIBRARY = 'D:\skill agent\frontend-harness\library'
frontend-harness catalog --query 'kiểm kê' --include-candidates
frontend-harness learn skills/frontend-harness/data/learn-candidate.example.json
frontend-harness catalog --surface product-ui --include-candidates --preview inventory-options.html
```

Biến môi trường trên chỉ tồn tại trong phiên PowerShell và các tiến trình con. Cấu hình môi trường từng host nếu muốn dùng lại sau khi khởi động lại. Chưa cấu hình thì lệnh đọc vẫn dùng bộ có sẵn; lệnh ghi yêu cầu đường dẫn rõ ràng. Host chỉ đọc Markdown có thể đọc các file JSON tại cùng đường dẫn theo [playbook](../skills/frontend-harness/references/library-growth.md).

`--query` lọc theo các từ trong bối cảnh, tên font, phân bổ màu và bố cục, không phân biệt dấu tiếng Việt. Đây là tìm từ, chưa phải tìm kiếm ngữ nghĩa. Không có kết quả là lý do để đánh giá khoảng trống, không tự chọn mẫu bất kỳ.

## Dữ liệu đầu vào và trạng thái

Xem [file mẫu thực tế được đóng gói cùng skill](../skills/frontend-harness/data/learn-candidate.example.json). Mỗi lần `learn` nhận đúng một hướng, gồm:

- `fonts`: tên family và URL HTTPS nguồn, chỉ các font được dùng. Không kèm file font.
- `directions`: một mục có `id`, `surface`, `context`, `typography`, `palette`, `distribution`, `layout`.
- `status`: `candidate` hoặc `verified`.
- `provenance`: xác nhận nội dung nguyên bản, đã loại dữ liệu riêng tư, và mô tả nguồn phát triển.
- `evidence`: loại kiểm tra, trạng thái, môi trường và quan sát cụ thể.

CLI kiểm tra cấu trúc, trùng ID, nguồn font, các cặp tương phản chữ ≥4.5 và trạng thái bằng chứng. `verified` cần các mục visual/typography/responsive/accessibility đều passed; nếu ghi thêm mục khác thì mục đó cũng phải passed. Đây là bằng chứng **được báo lại**, không phải CLI tự nhìn giao diện hoặc xác nhận tính trung thực. Tình trạng candidate phù hợp khi kiểm tra chưa đủ.

Mẫu học thêm candidate không xuất hiện mặc định; dùng `--include-candidates` để khám phá. Bộ biên soạn sẵn vẫn hiển thị như ví dụ tham khảo với trạng thái và giới hạn riêng, không phải mọi mẫu đều đã qua thử nghiệm trình duyệt. Preview hiển thị ID và trạng thái để tránh nhầm.

Ghi cùng nội dung nhiều lần không tạo bản trùng. ID đã tồn tại với nội dung khác sẽ bị từ chối; dùng ID phiên bản mới và ghi quan hệ với bản cũ trong provenance. Ghi file hoàn chỉnh trước khi công bố vào thư viện, không thay thế bản đang có nếu lỗi hoặc có tác vụ ghi cạnh tranh. Không ghi trực tiếp vào thư mục package cài đặt.

Đồng bộ Git hoặc giữa máy là bước riêng theo quy trình người dùng đã cho phép. Thêm mẫu local không tự push repo, không sao chép nội dung khách hàng và không tự thay đổi các bản skill đã cài trên máy khác. Skill và CLI dùng chung dữ liệu qua đường dẫn đã cấu hình.
