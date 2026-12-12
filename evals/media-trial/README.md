# Bài thử triển lãm Dấu Men

Brief là một trang triển lãm gốm Việt hư cấu. Khách hiểu chủ đề trước, xem ảnh hiện vật rồi có thể mở đoạn phim giới thiệu. Thiết kế dùng Noto Serif cho phần đọc, chữ hệ thống cho dấu hiệu và điều khiển, nền ngà và mực nâu cho nội dung, xanh men đậm cho nhận diện và hành động. Trang dùng bố cục hai cột ở desktop và đọc theo một cột ở mobile.

## Luồng được kiểm tra

- Yêu cầu kết hợp thiết kế, tạo ảnh/logo/video, tích hợp vào web và kiểm thử từng bị định tuyến thành `review-evidence`. Sau khi nhận diện cụm yêu cầu tích hợp, CLI trả `frontend-change` và giữ các tiêu chí media, nhận diện và tương tác. Trường hợp chỉ kiểm thử tài nguyên đã tích hợp vẫn trả `review-evidence`.
- Ảnh hero được tạo trong Codex bằng ImageGen rồi xuất WebP 112.118 byte. Dấu hiệu hình bình là vector nguyên bản, được dùng ở 32 px trên thanh đầu trang và làm favicon.
- Video WebM 960 × 540, khoảng 3,3 giây, 193.555 byte. Đoạn phim đồ họa không lời chuyển từ dấu hiệu sang ảnh gốm. Bản đầu quay canvas cho trình phát hiện `0:00`. Bản xuất FFmpeg có thời lượng hữu hạn và khung hình ở đoạn sau được đối chiếu với ảnh nguồn.
- Ảnh chụp mobile bản đầu cho thấy dấu tiếng Việt bị tách trong font serif. Sau khi thay bằng Noto Serif có Latin và Vietnamese, Chrome CDP xác nhận font thực dùng cho tiêu đề tại 320, 390, 768 và 1440 CSS px. Đã xem lại ảnh mobile.
- Chrome qua 42 kiểm tra, gồm giải mã ảnh/logo, không tràn ngang, Enter để đến phần phim, poster ở chế độ giảm chuyển động, phát/dừng, khung sau đoạn chuyển cảnh và xử lý khi ảnh/video không tải. Luồng cinematic từ công cụ sinh video, Safari/iOS và trình đọc màn hình chưa được kiểm chứng.
- Catalog chưa có kết quả cho “gốm Việt”. Một hướng mới đã được lưu qua `learn` vào thư viện local, nhập lại trả `unchanged` và truy vấn mới tìm ra khi bật `--include-candidates`. Giữ trạng thái candidate vì kiểm tra accessibility chưa đầy đủ.
- Ba dự án có sẵn về nghỉ dưỡng, vận hành kho và lớp nghệ thuật qua lại 136 kiểm tra Chrome. Đây là lượt hồi quy của ba brief cũ, bổ sung cho bài triển lãm mới.

## Thử trên các host

Thử đặt bản skill ở vị trí theo dự án cho từng host trước khi gọi. Codex Desktop của phiên này áp dụng trực tiếp skill và chạy bài triển lãm. Codex CLI nhận skill trong thư mục dự án thử và chọn đúng nhánh clone, motion, 3D, verification sau khi chuyển sang model trong catalog tài khoản. Phiên CLI báo sandbox chặn đọc file tham chiếu nên chưa xác nhận bước đọc chi tiết trực tiếp. Claude Code báo lỗi model mặc định, rồi gặp lỗi kết nối gateway với alias Sonnet. Antigravity CLI chặn ở bước xác minh điều kiện tài khoản trước khi thực thi. Các host khác chưa qua lượt chạy trực tiếp.

## Tái hiện bài thử

Yêu cầu Python Playwright, Chrome cài sẵn, FontTools và FFmpeg có encoder `libvpx`. Tạo `assets/master.png` bằng công cụ ảnh có sẵn. Prompt đã dùng mô tả ảnh editorial chân thực của một bình men ngọc thủ công và hai món gốm đất trên bục đá vôi, ánh sáng bên dịu, tường vôi ngà, không thêm người, chữ hoặc logo, bố cục ngang và chủ thể đủ khoảng trống để crop.

Lấy font biến thiên và giấy phép từ [Noto Serif](https://github.com/google/fonts/tree/main/ofl/notoserif). Lưu bản font gốc thành `assets/NotoSerif.ttf` và giấy phép vào cùng thư mục. Chạy trong thư mục trial.

```powershell
python -m fontTools.subset assets/NotoSerif.ttf --output-file=assets/NotoSerif-vi.woff --flavor=woff --unicodes=U+0000-024F,U+0300-036F,U+1E00-1EFF,U+2000-206F,U+20AB
python -B verify_media.py --ffmpeg ffmpeg
```

Script xuất ảnh và video, mở server loopback tự động và lưu ảnh chụp cùng JSON vào `evidence/`. Tài nguyên tạo ra và bằng chứng thô được giữ local.
