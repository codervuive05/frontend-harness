# Frontend Harness Showcase

[Mở bản public / Open the public site](https://frontend-harness.pages.dev/)

Bộ demo gồm bảy trang tiếng Anh. Mỗi trang có điểm vào và stylesheet riêng, còn điều hướng, logic và tài nguyên nằm trong `shared/`.

The showcase consists of seven English-language pages. Each page has its own entry point and stylesheet. Navigation, shared logic, and assets live in `shared/`.

| Trang / Page | Nội dung / What to try |
| --- | --- |
| [Tổng quan / Overview](01-overview/) | Đổi dự án, xem chuyển động khi cuộn, phát lại review và đổi tab cài đặt / Switch projects, see scroll motion, replay the review, and change install tabs |
| [Gallery](02-gallery/) | Duyệt sáu brief, lọc dự án, đổi ảnh desktop/mobile / Browse six briefs, filter projects, and switch desktop and mobile screenshots |
| [So sánh / Compare](03-compare/) | Kéo thanh trước/sau của Woodland Retreat và Little Dots / Drag the before-and-after divider for Woodland Retreat and Little Dots |
| [Catalog](04-catalog/) | Tra 20 hướng thiết kế, thử sáng/tối và xem mẫu palette / Browse 20 design directions, toggle the theme, and inspect palette examples |
| [Thử brief / Try a brief](05-workbench/) | Đối chiếu đầu ra thật của bốn brief CLI / Inspect actual CLI results for four briefs |
| [Motion & 3D](06-motion/) | Chọn mốc cuộn, xoay cảnh CSS 3D và xem kết quả đo Android / Choose scroll positions, rotate the CSS 3D study, and read the Android results |
| [Playbook](07-playbook/) | Tìm và lọc 18 playbook theo đầu ra hoặc nhóm việc / Search and filter 18 playbooks by output or task |

## Chạy local / Run locally

Chạy lệnh từ thư mục gốc của repo rồi mở [bản local](http://127.0.0.1:8770/websites/). Các prototype và WebGL dùng tài nguyên thử nghiệm trong checkout nếu có.

Run from the repository root, then open the [local showcase](http://127.0.0.1:8770/websites/). The playable prototypes and WebGL evaluation use local evaluation assets when available.

```powershell
python -B websites/serve.py
```

## Kiểm tra / Verify

Cài Python Playwright, Chrome và Playwright WebKit. Lệnh đầu chạy bản local, lệnh sau kiểm tra cùng các luồng trên bản public. Suite chạy Chrome ở 320, 390, 768 và 1440 px, cùng WebKit ở 390 và 1440 px.

Install Python Playwright, Chrome, and Playwright WebKit. The first command checks the local site and the second checks the public build. The suite runs Chrome at 320, 390, 768, and 1440 px, and WebKit at 390 and 1440 px.

```powershell
python -B websites/verify.py --screenshots .local-research/web-proof
python -B websites/verify.py --url https://frontend-harness.pages.dev/websites/
```

Để kiểm tra đúng thư mục build mà không cần prototype/video/WebGL local, dùng `--public`. Chọn `--browser chromium` hoặc `--browser webkit` khi chỉ cài engine đó; `--browser chrome` dùng Chrome hệ thống. CI chạy hai engine với bản build public. Các URL nội bộ được kiểm tra một lần trong mỗi lần chạy; lỗi HTTP vẫn làm bài kiểm tra thất bại.

Use `--public` to test the built directory without local prototypes, video, or WebGL assets. Select `--browser chromium` or `--browser webkit` when only that engine is installed; `--browser chrome` uses system Chrome. CI tests both engines against the public build. Internal URLs are checked once per run; HTTP errors still fail verification.

```powershell
python -B websites/build_public.py
python -B websites/verify.py --public --browser chromium
python -B websites/verify.py --public --browser webkit
```

Suite đối chiếu ID, loại giao diện, font và bảng màu với catalog chính. Khi cập nhật dữ liệu, dịch các phần mô tả cho showcase và chạy lại bốn brief bằng CLI để cập nhật `shared/routes.js`. Kết quả FPS trên trang Motion trích từ phép đo Android của bài thử trước.

The suite compares catalog IDs, interface types, fonts, and palettes to the canonical data. Translate the descriptions for the showcase and rerun the four CLI briefs when updating `shared/routes.js`. The Motion page quotes FPS from an earlier Android evaluation.

## Triển khai / Deploy

Build thư mục static từ thư mục gốc và upload `dist/showcase` vào dự án `frontend-harness` trên Cloudflare Pages. Bản public có ảnh chụp, liên kết báo cáo và cảnh CSS 3D. Giữ các prototype thử nghiệm và tài liệu nghiên cứu trong checkout local.

Build the static directory from the repository root and upload `dist/showcase` to the `frontend-harness` Cloudflare Pages project. The public site includes screenshots, report links, and the CSS 3D study. Keep evaluation prototypes and research files in the local checkout.

```powershell
python -B websites/build_public.py
```
