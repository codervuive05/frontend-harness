# Kết quả clone scroll-linked 3D — 12/12/2026

## Kiểm tra lại sau khi sửa

**152/152 kiểm tra Chrome và 34/34 test hồi quy đạt.** Hai phiên tải mới của trang gốc ở 768 × 900 cho cùng camera target, orbit và FOV. Bản local khớp các số đo đó và sai số RGB bằng **0/255** trong vùng chứa chiếc Adidas khi đặt cùng góc. Lượt giữ lại request GLB đến khi thấy màn hình loading cũng đạt cùng kết quả sau khi tải xong. Mô hình giữ tư thế ban đầu trong khi tải và chỉ nhận góc cuộn sau khi camera đã fit.

Ảnh nguồn cũ vẫn được giữ. Khung hình trong đó khác hai lượt tải mới. Ảnh cũ thiếu số đo camera nên chưa thể khẳng định nguyên nhân cụ thể của sai lệch lịch sử. Kết quả khớp ở đây áp dụng cho cảnh 3D ở cùng góc, theo hai lượt tái hiện độc lập. Kiểm tra cuộn dùng đầu vào riêng.

- Đã kiểm tra wheel tiến/lùi, snap, title reveal, footer fade và hướng xoay ở 390, 768 và 1440 px. Lượt đo riêng lấy 40 mẫu tiến/lùi ở 768 px. Sai số góc trung bình bản local dưới 0,001° so với vị trí cuộn thực tế. Cadence rAF p95 là 6,2 ms trong cấu hình thử, không có long task từ 50 ms trong đoạn đo.
- Đã kiểm tra bố cục ở 320 × 568, 568 × 320, 844 × 390 và 1024 × 500. Thanh điều khiển nằm ngoài vùng mô hình, nút tối thiểu 44 × 44 CSS px. Credit dùng chữ đậm vừa trên nền sáng. Tab chỉ đi vào credit của card đang hiển thị, kể cả khi giảm chuyển động.
- Đã làm mất WebGL qua `WEBGL_lose_context` sau khi model render. Trang chuyển sang trạng thái lỗi có tên, credit và điều hướng hoạt động. Các ca thiếu model, thiếu module và thiếu WebGL khi khởi tạo cũng đạt.
- Chưa có dữ liệu hiệu năng trên điện thoại thật hoặc kiểm tra bằng trình đọc màn hình thật.

Bằng chứng lượt mới nằm trong `evidence/framing-retest/`, `evidence/local-retest/` và `evidence/profile-retest/`. Phần dưới ghi lại kết quả của lượt đầu.

## Kết quả lượt đầu

Đã clone một website demo có cuộn ngang lồng, **bốn model GLB/WebGL thật**, tiêu đề reveal và footer fade. Không dùng video hay ảnh tĩnh giả làm model. Xem [bản local](http://127.0.0.1:8767/), [nguồn](https://scroll-driven-animations.style/demos/3d-shoe-explorer/css/) và [cách tái hiện](README.md).

## Harness chọn gì và đã sửa gì

| Giai đoạn | Playbook được chọn |
| --- | --- |
| Trước sửa, request không nêu literal “3D” ngoài URL | Clone + implementation + **video bị chọn nhầm** + verification; thiếu motion |
| Sau sửa theo nội dung request | Clone + implementation + **motion** + verification; loại video theo “không tạo ảnh hoặc video” |
| Sau quan sát renderer/GLB và thêm capability `3d` | Clone + implementation + motion + **web-3d** + verification |

Định tuyến hai lượt giúp phân biệt thông tin người dùng nói với khả năng phát hiện khi quan sát nguồn. CLI không tự đọc website; agent kiểm tra renderer thật rồi cập nhật route. Không lấy chữ `3d` trong URL làm bằng chứng. Các case hồi quy cũng kiểm tra phần phủ định không nuốt yêu cầu khẳng định phía sau.


## Browser và UI/UX

**118/118 kiểm tra tự động đạt**, Chrome **158.0.8127.90**, DPR 1, các viewport **1440×900, 768×900, 390×844**. Đây là kiểm tra chức năng và invariant có giới hạn, không phải 118 chứng nhận về thẩm mỹ.

- Bốn model tải và render, góc xoay khớp tiến trình hiện tại; snap ở từng card, cuộn ngược và resize giữ đúng biên.
- Probe trung gian kiểm tra góc model và opacity; các probe tắt snap tạm thời, được tách khỏi kiểm tra wheel thật.
- Arrow/Home/End, nút previous/next, trạng thái disabled ở biên; dialog mở, Escape đóng và focus quay lại.
- Reduced motion giữ góc tĩnh hữu ích, hiện đầy đủ thông tin; footer vô hình không nhận focus khi đang chuyển động.
- Touch qua CDP Chromium emulation hoạt động. Chưa phải thiết bị cảm ứng thật hoặc iOS/Safari.
- Chặn riêng file GLB, module renderer, và WebGL: cả ba đều có fallback đọc được, giữ credits và tiếp tục điều hướng; không chỉ giả lỗi bằng một checkbox.
- Không có page error ở các lượt normal. Asset tải lỗi có chủ đích được kiểm tra ở context riêng.

## Những lỗi vòng thử phát hiện

**Camera auto-framing của bản đầu:** đặt rotation trước khi model load làm camera target/radius được tính trên pose đã xoay, gây sai khung ngay cả lúc đưa góc về cùng nguồn. Đã sửa: đợi renderer fit model chưa xoay, sau đó mới áp góc theo scroll. Sai số ảnh khi đặt cùng pose giảm rõ ở hầu hết các mẫu.

**Độ trễ của nguồn:** trang hiện import `@bramus/sda-utilities@1`, tại lúc kiểm tra resolve thành **1.1.2**. Nhánh ScrollTimeline đọc progress trong callback scroll. Trong chuỗi 40 bước wheel nhỏ ở 768px, sai lệch góc so với tiến trình hiện tại trung bình khoảng **5,21°** ở nguồn; bản local dùng frame đã cập nhật geometry có sai lệch dưới **0,001°** tại các mẫu đo. Cuộn nhảy lớn còn có thể tạo sai lệch lớn hơn trên nguồn. Đây là quan sát của phiên này, không khẳng định mọi browser/phiên bản helper đều lỗi.

Bản local sửa độ trễ này có chủ đích. Vì vậy ảnh khi cùng vị trí cuộn không luôn cùng pose với nguồn. Phép so asset/camera riêng đặt model local về **góc thực tế đã ghi của nguồn**; không dùng phép so đó để tuyên bố motion giống hoàn toàn.

## Độ giống và phần chưa hoàn tất

Stage gallery khớp geometry trong **1 CSS px** ở ba viewport. Trong **12 ảnh cùng pose**, **11 ảnh** có sai số RGB trung bình toàn viewport khoảng **0,30–0,79/255**; một ảnh **Adidas ở 768px** còn lệch rõ, sai số khoảng **7,97/255**. Phép đo gồm nền trắng và toolbar khác nhau, không phải phần trăm độ giống.

Mẫu Adidas còn khác framing/render so với baseline đã ghi. Auto-framing phụ thuộc thời điểm load là một khả năng cần đối chiếu thêm; chưa xác minh dứt điểm cho chính capture đó. Không sửa baseline để làm số đo đẹp hơn và không tuyên bố pixel-perfect. Tiêu chí **fidelity tổng thể vẫn failed** trong báo cáo harness, dù các kiểm tra chức năng đã đạt.

Các thay đổi UX có chủ đích: toolbar điều hướng, điều khiển reduced motion, dialog/focus, trạng thái tải/lỗi và chống focus vào credits vô hình. Credits vẫn theo kiểu chữ mảnh của nguồn trong chế độ bình thường; chưa thực hiện một lần redesign typography. Trang mẫu không có luồng mua hàng/backend.

## Hiệu năng và giới hạn

Đã ghi video nguồn/local và lấy mẫu cadence trong một chuỗi wheel tiến/lùi. rAF p95 khoảng **6,2ms** ở cả hai; không thấy long task ≥50ms trong đoạn đo ngắn đó. **Đây không phải FPS GPU**, không chứng minh đạt 60/120fps hoặc mượt trên điện thoại yếu. Lượt đo không throttle CPU, không bao gồm toàn bộ tải ban đầu, và không có trace GPU/thiết bị thật.

Asset lấy về khoảng **15,13 MB** gồm model, renderer và font; chưa chứng minh ngân sách payload mobile đạt yêu cầu sản phẩm thật. Đã kiểm tra lỗi khi khởi tạo WebGL, chưa kiểm tra mất context giữa phiên. Chưa kiểm thử Safari, Firefox, screen reader đầy đủ, vertical pinned/parallax hoặc shader tự viết. Đây là lượt thử có giám sát của cùng agent, không phải blind evaluation độc lập.

## Bằng chứng

CLI đã chạy build thành công và lưu báo cáo với fidelity `failed`; accessibility và 3D còn `blocked` ở phần kiểm tra chưa thực hiện đầy đủ. Bộ hồi quy Python đạt **34 tests**; wheel cài độc lập định tuyến đúng và **22 file** skill trong wheel giống từng byte với ZIP phát hành.

- `evidence/source/capture.json`: 30 state/probe, asset manifest/hash và browser.
- `evidence/local/report.json`: 118 kiểm tra, source/local state, góc nguồn bị trễ, ảnh thường và ảnh cùng pose.
- `evidence/profile/report.json`: 40 mẫu mỗi nguồn, cadence, long tasks và đường dẫn hai video WebM.
- `evidence/routing.json`: trước sửa, sau sửa text và sau inspection.
- `results-summary.json`: tóm tắt có hash, lưu trong Git. Asset, ảnh, video giữ local, không đưa vào gói skill hoặc catalog dùng chung.

## Điện thoại thật

Đã thử trên điện thoại Android PLE110 qua USB, Chrome 158, viewport 365 × 687 CSS px, DPR 3,5. Vuốt ADB qua bốn mẫu và vuốt ngược đều snap đúng, góc xoay đúng tiến trình và trang không tràn ngang. Đã xem ảnh chiếc Adidas trên thiết bị. Chạm giảm chuyển động, mở About và đóng dialog đều đạt khi đợi phản hồi chạm 700 ms. Lượt kiểm tra trước đó dùng 200 ms đọc trạng thái quá sớm, được giữ trong bằng chứng.

Sau khi bốn model tải xong, sáu lượt vuốt tiến/lùi cho 370 mẫu rAF, median 16,6 ms, p95 33,1 ms, không có khoảng trên 50 ms và không có long task trong đoạn đo. Có nhịp dài khoảng 33 ms, nên chưa đạt mục tiêu 60 fps đều tuyệt đối. Đây là cadence callback trên điện thoại thật, chưa đo GPU presented frames. Lượt bao gồm tải model có long task tối đa 219 ms.

Các luồng đã thử hoạt động đúng, không phát hiện lỗi chức năng cần sửa trong lượt này. Phạm vi là một thiết bị Android ở chiều dọc. Kết quả lưu tại physical-phone-results.json và ảnh local trong evidence/physical-phone/.

## Tối ưu tải và kiểm tra ngang trên điện thoại

Model đầu tải ngay trong màn giới thiệu. Model liền kề được tải đón sau khi model hiện tại sẵn sàng và cuộn dừng 500 ms. Các DOM dùng lặp trong callback cuộn được lưu lại. Nút dùng touch-action manipulation.

Màn hình ngang 759 × 253 CSS px ban đầu có tiêu đề và credit che giày. Đã đổi sang bố cục thông tin bên trái, model bên phải. Sau sửa, bốn lượt vuốt ở cả dọc 365 × 687 và ngang đều đạt, không tràn trang, toolbar hiện đủ và nằm ngoài scene. Đã xem ảnh thực tế Adidas sau sửa. Cài đặt xoay điện thoại được khôi phục.

Lượt tải lại với cache hiện có qua USB cho model đầu sẵn sàng khoảng 847 ms ở dọc và 657 ms ở ngang. rAF median 16,6 ms và p95 33,1 ms ở cả hai. Chưa có bằng chứng tăng FPS hoặc giảm thời gian cold load so với baseline được kiểm soát. 152 kiểm tra Chrome và 34 test Python đạt sau thay đổi. Xem phone-optimized-results.json.

Email GitHub Actions của cf03c8e báo lỗi Python 3.10 do backslash trong biểu thức f-string. Đã tách xử lý regex khỏi f-string để giữ tương thích. Job packages trước đó thành công.

## FPS trình bày và tải sạch browser cache

Đo SurfaceFlinger của bề mặt nội dung Chrome trong ba lượt vuốt ADB dài 3 giây mỗi phiên. Trước tối ưu đạt 57,49–58,68 FPS, sau tối ưu đạt 58,64–58,98 FPS. p95 khoảng cách frame trình bày khoảng 16,56 ms. Đây là FPS của bề mặt Chrome, chưa chứng minh mỗi frame có một lần render WebGL riêng. Chênh lệch nhỏ và số mẫu còn ít.

Tab chuyển sang document mới giữa các lượt, vô hiệu browser cache qua CDP, không thấy response dùng disk cache hoặc service worker. Tải model đầu qua USB mất 854–876 ms trước và 886–972 ms sau. Chưa có cải thiện thời gian tải; OS/GPU cache vẫn có thể ảnh hưởng. Đã khôi phục chế độ cache của phiên test.

Bản mới bỏ cập nhật orientation khi model nằm ngoài màn hình và tránh ghi style khi tiến trình không đổi. Khi trở lại vùng nhìn hoặc bật reduced motion, pose được cập nhật. Bộ 152 kiểm tra UI đạt. Số liệu tổng hợp lưu trong presented-frame-results.json; timestamp thô giữ local.

## Thử tải song song module trên Android

So sánh HTML hiện tại với HTML thêm `modulepreload` cho renderer. Sáu lượt mỗi biến thể trên PLE110 qua USB, xen kẽ thứ tự ABBA, vô hiệu browser cache và bỏ qua service worker. Mỗi lượt đều có byte truyền dương cho GLB và module. Mốc kết thúc là sự kiện `load` của model đầu tính từ navigation start.

Trung vị HTML hiện tại **705 ms**, biến thể preload **711 ms**. Hai dải kết quả chồng lấn. Giữ đường tải hiện tại vì bài thử này chưa chứng minh preload có lợi. Kết quả áp dụng cho kết nối USB thử nghiệm.
