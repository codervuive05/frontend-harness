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

## Kiểm tra lại hai host

Hai dự án thử được cài cùng nội dung skill vào `.agents/skills/frontend-harness/`. Bài kiểm tra yêu cầu đọc hai playbook, sửa thẻ video cho phép phát inline khi người xem chủ động, rồi chạy một kiểm tra HTML xác nhận thuộc tính. Bài thử markup dùng đường dẫn clip và poster giả định. Phần phát file thật được kiểm riêng trên Chrome.

| Host | Quan sát |
| --- | --- |
| Codex CLI 0.167.0 | Bản gọi ban đầu bị Windows chặn đọc/ghi. Bản npm độc lập chạy với `workspace-write`, cấu hình hiện có và `--add-dir` trỏ đúng thư mục test đã đọc hai playbook, ghi và đọc lại báo cáo, sửa HTML và chạy kiểm tra với exit code 0. |
| Antigravity CLI 1.5.30 | Sau khi người dùng xác minh tài khoản, host đọc hai playbook, ghi và đọc lại báo cáo, rồi sửa đúng HTML. Phiên CLI không tương tác từ chối quyền chạy lệnh kiểm tra Python. |

Khi đã sinh và tải clip minh họa không lời về máy, chạy `python -B verify_media.py --ffmpeg ffmpeg --generated-video <đường-dẫn-clip>`. Bài thử giữ clip nguồn, sinh WebM và poster riêng, mở trang xem thử AI, kiểm tra phát/dừng ở bốn độ rộng và xử lý khi tải lỗi. Kết quả lưu tại `evidence/report-ai.json`. Trang và tài nguyên thử được bỏ qua trong Git.

Lượt sinh trực tiếp dùng ZeroScope v2 576w qua Diffusers, RTX 4050 Laptop, seed 1723, 18 bước. Prompt yêu cầu một góc trưng bày gốm men ngọc và đất nung với ánh sáng dịu, máy tiến chậm, không chữ. MP4 gốc dài 1,6 giây với 16 frame ở 320 × 192 và 10 FPS. Ba khung được giải mã cho thấy chủ thể ổn định và nền chuyển nhẹ. Đây là clip minh họa cho bài thử kỹ thuật.

FFmpeg xuất WebM 960 × 540 giữ tỷ lệ bằng viền, kích thước 178.188 byte. Chrome qua 46 kiểm tra với chính clip xuất từ model ở 320, 390, 768 và 1440 CSS px, gồm đúng URL tài nguyên, poster, thời lượng, phát/dừng và thông báo khi chặn yêu cầu video. Bài đồ họa trước đó qua lại 42 kiểm tra. Clip gốc, bản giao web, log và ảnh chụp lưu local.
