# Cấu trúc Frontend Harness

| Tầng | Đường dẫn | Trách nhiệm |
| --- | --- | --- |
| Điểm vào agent | [skills/frontend-harness/SKILL.md](../skills/frontend-harness/SKILL.md) | Đọc brief, phân loại công việc, chọn playbook phù hợp trên host đang chạy |
| Nghiệp vụ thiết kế | [skills/frontend-harness/references/](../skills/frontend-harness/references/) | Quy trình gốc của skill, từ UX, font, màu và bố cục tới Figma, đồ họa, motion, 3D và test |
| CLI | [src/frontend_harness/](../src/frontend_harness/) | Định tuyến xác định, đọc repo, quản lý cấu hình và thu bằng chứng từ lệnh được chọn |
| Ví dụ | [examples/route-cases.json](../examples/route-cases.json) | Yêu cầu tiếng Việt/Anh, mode, surface và playbook kỳ vọng. Các test đọc trực tiếp file này. |
| Dữ liệu thiết kế | `skills/frontend-harness/data/`, `catalog.py`, `preview.py` | Bộ biên soạn sẵn, tìm từ khóa, tính tương phản và preview |
| Thư viện học thêm | `src/frontend_harness/library.py`, thư mục `FRONTEND_HARNESS_LIBRARY` | Ghi mẫu nguyên bản có trạng thái, không ghi đè ID; CLI và agent đọc chung |
| Thử nghiệm hành vi | [evals/](../evals/) | Brief, prototype độc lập, kiểm tra Chrome và báo cáo sau review; không đưa vào gói skill |
| Kiểm thử và đóng gói | [tests/](../tests/), [scripts/](../scripts/), [.github/workflows/](../.github/workflows/) | Kiểm tra hồi quy, phát hiện liên kết gãy, tạo ZIP, wheel và source distribution |

Agent chịu trách nhiệm diễn giải ý định, đọc code và giao diện thật, chọn công cụ có sẵn và quyết định hướng thiết kế phù hợp. CLI giúp gợi ý và lưu kết quả. Các playbook Markdown chạy được độc lập và không cần có Python hay CLI cài trong phiên agent.

## Luồng làm việc

1. Đọc yêu cầu cùng brief, quy ước repo, token và giao diện hiện tại.
2. Xác định mode, surface và đầu ra. Xem gợi ý CLI nếu có, rồi chỉnh theo ngữ cảnh.
3. Nạp playbook cần thiết. Với việc nhiều công đoạn, dùng chung brief, hướng thiết kế và tiêu chí nghiệm thu.
4. Kiểm tra đầu ra qua entry point thật. Ghi lần chạy tự động và quan sát được báo lại thành các loại bằng chứng riêng.

Giữ `skills/frontend-harness/` làm nguồn chính. Wheel đóng gói lại đúng cây này làm dữ liệu của CLI. ZIP skill đóng gói cùng cây dưới thư mục gốc `frontend-harness/`. Hướng dẫn các host trỏ tới cùng nội dung và dùng liên kết Markdown tương đối.

Cấu hình trong `.frontend-harness/config.json` mô tả tài liệu và check của repo đích. Plan và báo cáo thực tế nằm trong `.frontend-harness/local/`. Lưu kết quả của từng lần kiểm chứng riêng để các trạng thái chưa chạy, lỗi và quan sát tĩnh còn nhìn thấy được.
