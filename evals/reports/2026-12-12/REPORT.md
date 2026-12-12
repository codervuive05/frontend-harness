# Thử skill trên ba chủ đề — 12/12/2026

Ba lượt dựng độc lập nhận cùng điểm vào skill và brief riêng, tự chọn font, màu, bố cục. Không cung cấp đáp án thiết kế trước. Sau đó có review và sửa lỗi. Đây là thử nghiệm của cùng họ agent trong phiên này, chưa phải so sánh Codex/Claude/Antigravity hay nghiên cứu sở thích người dùng.

| Dự án | Hướng ban đầu và kết quả review | Sau sửa |
| --- | --- | --- |
| Mộc An: lưu trú sinh thái | Nền ngà, xanh núi, serif, câu chuyện và so sánh phòng phù hợp ý đồ nghỉ chậm. Phát hiện chữ tiếng Việt trong H1 bị trộn Georgia và Times New Roman; select mobile quá dài ở bản đầu. | Dùng Times New Roman nhất quán cho heading trong Chrome đã thử, rút ngắn option nhưng giữ giá ở phần so sánh; form hai đêm và xác nhận demo chạy đúng. |
| Kho Nhịp: vận hành kho | Bảng nhiều dữ liệu, số căn phải, cảnh báo thiếu hàng có nhãn phù hợp tác vụ quét ngoại lệ. Tổng cộng ban đầu trộn các đơn vị khác nhau. | Thay tổng vô nghĩa bằng số SKU đủ hàng; mobile chuyển thành bản ghi rõ nhãn. Lọc, tìm kiếm rỗng, reset và dialog hoạt động. |
| Chấm Nhỏ: lớp nghệ thuật | Minh họa phù hợp chủ đề, nhưng cream/green/serif và hero hai cột quá gần Mộc An. Chưa đạt mục tiêu đa dạng cấu trúc qua các dự án. | Sửa thành nền lavender/trắng, cobalt cho hành động, berry cho điểm nhấn, sans đậm và mở đầu gọn để thấy lớp sớm. Loại mixed font fallback trong H1. Đây là sửa sau review, không được tính là lựa chọn độc lập đúng ngay từ đầu. |

## Bằng chứng chạy thật

[verification.json](verification.json) ghi **136 assertion passed** trên Chrome **158.0.8127.90**, ba prototype × bốn độ rộng **320, 390, 768, 1440 CSS px**. Chạy qua file entry point của từng ứng dụng bằng Chrome cô lập; lượt kiểm tra trung tâm ban đầu còn dùng nội dung HTML đã inline qua Playwright MCP. Báo cáo JSON cuối là lượt chạy file entry đầy đủ sau sửa.

Các assertion bao gồm tràn ngang, skip link, bộ lọc/empty/reset, chọn lớp/phòng, nhập sai, phản hồi lỗi, dữ liệu hợp lệ, Enter gửi form, focus sau thành công, thay đổi dữ liệu xóa thông báo cũ, mở/đóng dialog và trả focus. Có kiểm tra lỗi JavaScript. Không phải 136 người dùng hoặc 136 màn hình độc lập.

CDP ghi nhận font thực dùng cho H1 sau sửa: Mộc An **Times New Roman**, Chấm Nhỏ **Segoe UI Black**, Kho Nhịp **Segoe UI Bold**; trong các H1 này không còn đo được font trộn. Kết quả chỉ áp dụng cho glyph đã hiển thị trên máy thử. Ba prototype dùng font hệ thống; không chứng minh 18 font trong catalog đều được tải và render tiếng Việt thành công.

## Ảnh đối chiếu

| Dự án | Desktop | Mobile |
| --- | --- | --- |
| Mộc An | [1440px](moc-an-1440.png) | [390px](moc-an-390.png) |
| Kho Nhịp | [1440px](kho-nhip-1440.png) | [390px](kho-nhip-390.png) |
| Chấm Nhỏ | [1440px sau sửa](cham-nho-1440.png) | [390px sau sửa](cham-nho-390.png) |

Giữ [Chấm Nhỏ trước sửa](cham-nho-desktop-before.png) và [Mộc An trước sửa font](moc-an-desktop-before-font.png). Ảnh toàn trang cùng các trạng thái còn lại nằm trong thư mục báo cáo. Reviewer đã xem desktop/mobile; kết luận phù hợp chủ đề là nhận xét có lý do, không phải điểm chất lượng khách quan.

## Kiểm tra skill và thư viện

- 28 test CLI/router/package/library đạt; validator skill đạt.
- 20 hướng tham chiếu, 18 font nguồn; 100 cặp màu chữ nền đặc tính toán đạt 4.5:1, thấp nhất 5.72:1. Đây là phép tính palette, chưa phải audit mọi màu trong ba giao diện.
- Mẫu học thêm `warehouse-exceptions-mobile-v1` được CLI ghi thật vào thư viện và đọc lại; nhập trùng trả `unchanged`. Giữ candidate vì kiểm tra typography toàn bộ và accessibility chưa đủ. Bộ test còn kiểm tra input sai, trùng ID khác nội dung, ghi lỗi và cạnh tranh ghi.
- ZIP và wheel đã build, 15 file Markdown/JSON của skill khớp byte; wheel cài vào thư mục thử riêng, `doctor`, `catalog`, `learn` chạy thành công. Chưa chạy GitHub CI của commit này.

## Giới hạn và bước tái hiện

Chưa thử Safari/Firefox, thiết bị native, screen reader, toàn bộ đường Tab, zoom thực, ảnh chụp dưới mọi font fallback hay audit accessibility hoàn chỉnh. Chưa thử các nhánh Figma/3D/shader và chưa chứng minh tương đương hành vi trên các AI host khác. Không có backend đặt phòng/đăng ký/kho thực.

Chạy `python evals/verify_projects.py` với Python Playwright và Chrome đã cài. Script tạo thư mục kết quả có timestamp riêng; `--output <folder>` chọn thư mục rõ ràng. Không dùng `--output` trỏ vào báo cáo lịch sử khi muốn giữ nguyên bằng chứng. Thử nghiệm lặp lại cần xem cả ảnh và JSON, không chỉ exit code.
