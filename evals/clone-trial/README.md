# Bài thử clone website thực tế

Thực hiện ngày 12/12/2026 với skill canonical `skills/frontend-harness`, CLI từ checkout và Chrome cô lập. Cùng agent vừa sửa skill vừa thực hiện bài thử; đây không phải đánh giá mù độc lập hoặc bằng chứng tương thích mọi host AI.

## Phạm vi và entry point

| Nguồn thật | Bản chạy local |
| --- | --- |
| [Books to Scrape — trang chủ](https://books.toscrape.com/) | http://127.0.0.1:8766/ |
| [Travel](https://books.toscrape.com/catalogue/category/books/travel_2/index.html) | http://127.0.0.1:8766/catalogue/category/books/travel_2/index.html |
| [It's Only the Himalayas](https://books.toscrape.com/catalogue/its-only-the-himalayas_981/index.html) | http://127.0.0.1:8766/catalogue/its-only-the-himalayas_981/index.html |
| [Bootstrap accordion example](https://getbootstrap.com/docs/5.3/components/accordion/) | http://127.0.0.1:8766/motion.html — chỉ component accordion, không clone toàn bộ trang tài liệu |

Ba route sách dùng asset cục bộ và HTML/CSS tự viết. Các link sản phẩm/danh mục ngoài phạm vi và trang tiếp theo vẫn dẫn tới website gốc; không tuyên bố đã clone 1.000 sản phẩm. Đường dẫn Books được map về trang chủ local. Không đưa source frontend bundle của website vào implementation. Bootstrap example text được giữ để so bố cục, ghi công Bootstrap team theo [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Code Bootstrap có [giấy phép MIT](BOOTSTRAP-LICENSE.txt); JS/CSS interaction ở đây được viết riêng. Phân biệt code/docs theo [trang giấy phép chính thức](https://getbootstrap.com/docs/5.3/about/license/).

Book covers và nội dung nguồn chỉ được giữ trong artifact thử nghiệm local, không đóng gói vào skill/CLI hoặc đưa vào catalog học chung. `site/` và `evidence/` được Git-ignore, không tự xóa; người dùng vẫn mở được trên máy. Scripts và báo cáo tóm tắt được lưu trong repo để tái hiện. Capture lại website có thể tạo baseline khác nếu nguồn thay đổi.

## Tái hiện

Cần Python, Playwright, Pillow và Chrome đã cài. Không cài browser hoặc dependency vào dự án người dùng trong bài thử này. Từ root repo:

```powershell
python -B evals/clone-trial/inspect_source.py
python -B evals/clone-trial/inspect_motion.py
python -B evals/clone-trial/build.py
python -B evals/clone-trial/build_motion.py
python -B -m http.server 8766 --bind 127.0.0.1 --directory evals/clone-trial/site
```

Trong terminal khác, tạo `site/existing.html` chứa một trang mẫu trước khi build lại để kiểm tra giữ route đã có. Chạy:

```powershell
python -B evals/clone-trial/verify_clone.py --label final
python -B evals/clone-trial/verify_motion.py
```

`inspect_source.py` đọc nội dung/đo geometry qua DOM và tải đúng 31 ảnh quan sát được, không nhập HTML/CSS/JS upstream. `build.py` tạo ba trang; `verify_clone.py` kiểm tra route qua HTTP thật, decode ảnh, nội dung, bàn phím, hover, overflow và font render qua CDP. `verify_motion.py` dùng real click/Enter/Space, lấy mẫu chiều cao theo frame, so trạng thái, reduced motion, resize và điều hướng quay lại.

## Bằng chứng và giới hạn

- `evidence/source/`: nội dung, asset manifest, geometry và 9 ảnh nguồn (3 route × 3 viewport).
- `evidence/before-review/`, `after-review/`, `final/`: ảnh local và JSON so sánh theo vòng sửa.
- `evidence/motion-source/`, `motion-final/`: ảnh component và chuỗi mẫu chuyển động theo thời gian.
- `evidence/routing.json`: định tuyến trước/sau và request thực tế.
- [REPORT.md](REPORT.md): kết quả cuối, lỗi đã sửa, phần còn khác và giới hạn UX.

Phép so pixel là sai số RGB trên phần giao nhau, không phải “phần trăm giống”. Cần đọc cả kích thước ảnh, số đo và ảnh thực; trang nhiều nền trắng có thể làm sai số trung bình trông rất nhỏ. Chỉ kiểm tra Chrome desktop với viewport hẹp, chưa phải native iOS/Android, Safari, screen reader đầy đủ hoặc chứng nhận WCAG. Bài accordion không kiểm chứng Framer, WebGL, scroll-linked animation hay hiệu năng 3D.
