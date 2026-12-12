# Kết quả thử clone và harness — 12/12/2026

Đã hoàn thành một lượt từ brief → định tuyến → quan sát nguồn → triển khai → build → thao tác browser → so sánh và sửa. Phạm vi là ba trang Books to Scrape và component accordion từ tài liệu Bootstrap. HTML/CSS/JS của bản thử được viết riêng; ảnh và nội dung cần đối chiếu được ghi rõ nguồn, không đưa vào skill phân phối.

## Harness và phần hợp nhất

Yêu cầu `Clone + URL` ban đầu bị nhận thành chỉ `test`, kéo theo `visual-direction` và bỏ mất clone. Sau sửa, request giữ font/màu/layout gốc chọn đúng `clone + test`, đầu ra `frontend-change`, ba playbook `interface-cloning`, `frontend-implementation`, `verification`. Request accordion có hiệu ứng chọn thêm `motion`. Không chọn tạo ảnh/video, không tự chọn palette mới. Từ nằm trong URL không còn kích hoạt capability. Git clone và URL repository không bị nhận thành clone giao diện.


## Kết quả kiểm tra thực tế

| Kiểm tra | Kết quả |
| --- | --- |
| Hồi quy CLI/route/library và liên kết skill | **33/33 đạt** |
| Kiểm tra frontmatter/cấu trúc skill | Đạt |
| Books to Scrape | **64/64 kiểm tra đạt**, 3 route × 1440/768/390px |
| Accordion component | **46/46 kiểm tra đạt**, 3 viewport; có mẫu frame giữa chuyển động |
| Build qua CLI `verify --run` | Cả build sách và build motion đạt |
| Wheel cài riêng | `doctor` không có issue; request clone thực tế chọn đúng |
| ZIP và wheel | **22 file Markdown/JSON trùng byte** |

Chrome dùng trong báo cáo JSON của lần chạy. Kiểm tra sách bao gồm HTTP, đúng số sản phẩm/nội dung, 31 ảnh decode thành công, không tràn ngang, điều hướng nội bộ, bàn phím, hover, focus, reduced motion, giữ route cũ và font giá sách thật qua CDP. Font giá nguồn và local đều **Arial**, cùng số glyph; không suy từ tên CSS.

Accordion có mẫu chiều cao trung gian, tiến trình mở liên tục, transition **350ms** khớp nguồn, trạng thái một panel mở, Enter/Space, focus, reduced motion, thao tác liên tục, resize và back navigation. Kiểm tra bổ sung bằng pointer thật ở 768px khi chuyển nhanh từ panel 2 sang 3 cho cùng trạng thái cuối `[false, false, true]` trên nguồn/local. Không suy ra hiệu năng FPS hoặc mọi kiểu animation từ kết quả này.

## Vòng sửa sau so sánh

- Trang chi tiết: sửa chiều rộng cột bảng, khoảng cách section và line-height/cỡ chữ h2 gây xuống dòng thừa trên mobile.
- Danh mục: sửa khoảng cuối trang ở desktop/mobile.
- Giá sách: bỏ font phỏng đoán, kiểm tra font thực tế và khớp Arial.
- Accordion: sửa hộp mũi tên gây lệch chiều cao mỗi header; giữ vùng focus nhìn thấy.
- Phép kiểm thử bàn phím: thêm chờ URL sau Enter; thất bại ban đầu là kiểm tra quá sớm, không phải tự bỏ qua lỗi.

Sau sửa, sai lệch lớn nhất ở **các điểm geometry đã chọn** là **0,062 CSS px**; không phải phép đo mọi pixel hoặc mọi element. Chín ảnh trang nguồn/local có cùng kích thước toàn trang. Sai số RGB trung bình trong các cặp ảnh từ **0,307 đến 1,120 trên thang 255**, không diễn giải thành phần trăm giống. Icon ngôi sao/checkmark, khoảng breadcrumb và vài đường viền vẫn có khác biệt; không gọi pixel-perfect.

Accordion còn chênh 1px chiều cao capture và tối đa 1px chiều rộng do vị trí/rounding, cùng nét mũi tên tự dựng. So sánh component cùng chiều rộng nội dung; không so cả layout trang Bootstrap. Sai số RGB của component dao động khoảng 0,94–6,47/255; có ảnh trạng thái đầu, đang chuyển động và cuối để xem trực tiếp.

## UI/UX: các điểm chưa đạt vẫn được giữ trong báo cáo

Clone trung thực không đồng nghĩa UX nguồn tốt:

- Chữ xanh lá `#5cb85c` trên trắng có tương phản **2,48:1**; xanh link `#428bca` trên trắng **3,63:1**. Không đánh dấu accessibility hoàn tất. Focus bàn phím của local được làm rõ và reduced motion được tôn trọng; đó là cải thiện có ghi nhận, không phải bằng chứng màu gốc đã đạt.
- Danh sách 50 danh mục đẩy sản phẩm xuống sâu ở màn hình hẹp. Bài này giữ cấu trúc nguồn; nên xử lý ở một nhiệm vụ redesign riêng.
- Nút “Add to basket” của nguồn chỉ submit GET và tải lại trang, không tạo giỏ. Bản clone giữ hành vi đã quan sát, không giả vờ checkout thành công.
- Link ngoài ba route vẫn dẫn về nguồn. Nội dung “recently viewed” là snapshot sáu sách nguồn, không xây tracking lịch sử xem mới.

CLI lưu build là `passed` nhưng tiêu chí `accessibility` là **failed**, nên tổng trạng thái báo cáo verify là **failed** có chủ đích. Các kết quả render, interaction, assets, fidelity là quan sát **reported**; không giả thành kiểm tra mà CLI tự thực hiện. Kết quả browser tự động nằm ở JSON riêng.

Chưa kiểm thử Safari, thiết bị cảm ứng thật, screen reader đầy đủ, Framer, WebGL/3D hay scroll-linked animation. Bài này là thử có giám sát của cùng agent, không chứng minh mọi AI host hoặc mọi website sẽ đạt chất lượng tương tự.

## Xem lại trên máy

- [Bản clone đang chạy](http://127.0.0.1:8766/)
- [Accordion đang chạy](http://127.0.0.1:8766/motion.html)
- [Bằng chứng browser cuối](evidence/final/report.json), [bằng chứng motion](evidence/motion-final/report.json), [route trước/sau](evidence/routing.json).
- [Ảnh mobile chi tiết](evidence/final/detail-390.png), [ảnh accordion mở](evidence/motion-final/opened-768.png).

Artifact lớn ở `site/` và `evidence/` vẫn giữ local và Git-ignore. Xem [README](README.md) để tái hiện; các link artifact chỉ tồn tại ở checkout đã chạy bài thử.
