# Frontend Harness showcase

Bộ demo gồm bảy trang có điểm vào và tệp page.css riêng. Điều hướng, các thành phần dùng chung và bằng chứng thử được giữ trong shared để có thể cập nhật một chỗ.

| Trang | Luồng chính |
| --- | --- |
| [Tổng quan](01-overview/) | Đổi dự án, xem khung nghiêng khi cuộn, phát qua hai bản chụp, đổi tab cài và xem lại quá trình review |
| [Gallery](02-gallery/) | Duyệt sáu brief theo mục lục, lọc dự án, xem ảnh desktop/mobile và báo cáo |
| [So sánh](03-compare/) | Đổi bộ ảnh, kéo trực tiếp để đối chiếu trước/sau trên Woodland Retreat và Little Dots |
| [Catalog](04-catalog/) | Đổi sáng/tối, tìm font và màu, mở mẫu giao diện theo bảng màu từ catalog |
| [Thử brief](05-workbench/) | Đọc chế độ, đầu ra, playbook và tiêu chí của bốn lần chạy CLI |
| [Motion & 3D](06-motion/) | Chọn mốc cuộn, mở bản WebGL local, thử thêm cảnh CSS 3D và xem kết quả đo Android |
| [Playbook](07-playbook/) | Tìm và lọc 18 playbook theo nhóm việc hoặc đầu ra, sắp xếp theo tên và xem cách cài |

## Mở local

Chạy từ thư mục gốc của repo.

```powershell
python -B websites/serve.py
```

Mở [bộ demo](http://127.0.0.1:8770/websites/). Chạy từ gốc repo để các liên kết bản thử và tài nguyên còn nằm ngoài `websites/` hoạt động. Phần 3D liên kết tới bản thử WebGL có sẵn trong checkout và chỉ tải khi người xem mở. Nếu chưa có bản build, trang vẫn xem được các ảnh chụp và dẫn tới hướng dẫn dựng bản thử.

## Kiểm tra

Cần Python Playwright, Chrome và Playwright WebKit đã cài. Lệnh tự mở server loopback trong quá trình kiểm tra.

```powershell
python -B websites/verify.py --screenshots .local-research/web-proof
```

Keep the IDs, interface types, font pairings, and palettes in `shared/catalog-data.json` in sync with the canonical catalog at `skills/frontend-harness/data/design-directions.json`. Translate the context, color distribution, and layout descriptions into English for the showcase. Chạy lại các brief bằng `frontend-harness route` và cập nhật `shared/routes.js` theo đầu ra CLI. Kiểm tra tự động đối chiếu hai bản dữ liệu với skill đang dùng.

Ảnh Gallery lấy từ các báo cáo thử nghiệm trong repo hoặc bằng chứng local tương ứng. Số FPS trên trang Motion thuộc lần đo Android được dẫn trong báo cáo, còn kiểm tra web demo dùng các trình duyệt và viewport đã nêu trong lệnh kiểm tra.


## Kết quả kiểm tra bản demo

- Chrome ở 320, 390, 768 và 1440 px. Playwright WebKit ở 390 và 1440 px. Cả bảy trang qua ở mỗi cấu hình.
- Đã thử lọc Gallery, chuyển ảnh mobile, đóng bằng Escape và trả focus, kéo thanh so sánh bằng phím mũi tên, tìm catalog không dấu, đổi brief và xem tiêu chí, lọc playbook.
- Chrome desktop đã tải model trong khung WebGL, thao tác chuyển mẫu, bật giảm chuyển động và mở hộp thoại. Clip AI trong bản thử Glaze Marks phát và đã tiến thời gian phát.
- Đối chiếu 20 hướng thiết kế và bốn brief với dữ liệu canonical. Bộ kiểm thử Python của skill qua 35 bài.
- Kết quả FPS trong showcase trích từ phép đo Android trước đó. Kiểm tra bộ demo lần này dùng các trình duyệt desktop với viewport mô phỏng mobile.


## Public deployment

Build the allowlisted Cloudflare static asset directory from the repository root:

```powershell
python -B websites/build_public.py
```

Deploy `dist/showcase` as a Cloudflare Pages direct upload. The root opens the Overview. Keep the asset output separate from the source directory and local test media.

The public site includes project screenshots, reports, and the interactive CSS 3D study. The local loopback preview additionally links to the playable evaluation projects and the WebGL test. For a browser smoke test of public assets, pass the deployed `/websites/` URL to `websites/verify.py --url`.
