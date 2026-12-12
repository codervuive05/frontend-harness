# Frontend Harness

Một Agent Skill cho frontend, UI/UX và thiết kế thị giác, kèm CLI tùy chọn. Skill chọn playbook theo yêu cầu, loại giao diện và bối cảnh repo. Mỗi dự án có thể có typography, bảng màu, bố cục và cách phân bổ màu riêng.

[Xem mã nguồn và hướng dẫn chạy website demo](websites/)

## Dùng skill trong agent

Dùng cùng bộ [`skills/frontend-harness`](skills/frontend-harness/) trên các agent hỗ trợ chuẩn [Agent Skills](https://agentskills.io/specification). Sao chép **cả thư mục** vào một trong các vị trí dưới đây. Thư mục đích phải có `frontend-harness/SKILL.md` và `frontend-harness/references/`.

| Agent trên máy | Thư mục cha trong dự án | Thư mục cha dùng chung cho tài khoản |
| --- | --- | --- |
| [Codex](https://developers.openai.com/api/reference/cli) | `.agents/skills/` | `~/.agents/skills/` |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | `~/.gemini/config/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.gemini/skills/` hoặc `.agents/skills/` | `~/.gemini/skills/` |
| [GitHub Copilot trong VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `.github/skills/` | `~/.copilot/skills/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/` hoặc `.agents/skills/` | `~/.config/opencode/skills/` |
| [Cursor / Grok Build](https://docs.grok.com/build/agents-window/skills) | `.agents/skills/` hoặc `.cursor/skills/` | `~/.agents/skills/` |
| [Devin Local / Windsurf](https://docs.devin.ai/desktop/devin-local/customizations) | `.agents/skills/` hoặc `.devin/skills/` | `~/.agents/skills/` |

Ở phạm vi repo, các agent hỗ trợ `.agents/skills/` có thể dùng chung một bản sao. Ký hiệu `~` tương ứng với thư mục người dùng, trên Windows thường là `%USERPROFILE%`. Mở phiên mới trong repo cần làm và thử *“Dùng frontend-harness để sửa menu tràn ở mobile rồi test lại trên route thật.”* Có thể gọi thẳng bằng `$frontend-harness` trong Codex, hoặc `/frontend-harness` trong Claude Code và Antigravity.

Codex CLI và Antigravity CLI là hai host tham chiếu. Codex đã đọc playbook, sửa trang và chạy kiểm tra. Antigravity đã đọc và sửa trang, còn quyền chạy lệnh phụ thuộc chế độ phiên. Với một host mới, xác nhận host tìm thấy skill, đọc được playbook tương đối và có công cụ chạy bài kiểm tra của dự án. [Bằng chứng thử host](evals/media-trial/README.md#kiểm-tra-lại-hai-host).

Với công cụ chat hỗ trợ đọc tệp, gửi `SKILL.md` cùng playbook liên quan và bối cảnh cần thiết của dự án, rồi yêu cầu áp dụng quy trình. Các thao tác sửa source, mở trình duyệt hoặc truy cập Figma dùng khả năng có sẵn trong phiên. CLI là phần cài tùy chọn. Khi dùng nội dung từ `frontend-harness skill-path`, đặt tên thư mục đích là `frontend-harness`.

Skill đọc brief, repo và giao diện hiện hành. Nó chọn hướng dẫn cần thiết cho thiết kế, redesign, sửa UI, responsive, accessibility, UI native, Figma, ảnh, đồ họa 2D, biểu đồ, motion, shader, 3D hoặc kiểm thử. Khi brief cần một hướng thị giác mới, dùng các vai trò chữ và màu, nội dung thực tế và mục đích của màn hình để chọn hướng, rồi lưu quy tắc theo dự án.

Nhánh asset còn có clone giao diện từ URL/ảnh, tạo/chỉnh ảnh, tạo hoặc tích hợp video, logo/wordmark/favicon/icon và social preview. Các playbook kiểm tra sự nhất quán với website, phân biệt prompt/concept với file đã tạo và giao diện đã tích hợp. CLI định tuyến tới quy trình; việc tạo ảnh/video dùng công cụ sẵn có trong host, không phải API media được tích hợp sẵn vào CLI.

## Dùng CLI

Yêu cầu Python 3.10 trở lên. Từ checkout này chạy `python -m pip install .`. Để tìm skill đã đóng gói chạy `frontend-harness skill-path`.

```powershell
frontend-harness --project "D:\MyProject" init
frontend-harness --project "D:\MyProject" inspect
frontend-harness --project "D:\MyProject" doctor
frontend-harness --project "D:\MyProject" route "Sửa menu bị vỡ trên mobile rồi test lại" --save
frontend-harness --project "D:\MyProject" verify
frontend-harness catalog --surface product-ui
```

`catalog` đọc dữ liệu đi kèm skill. Dùng `frontend-harness catalog --surface marketing --preview design-preview.html` để tạo trang mẫu offline và xem các cặp màu trên trình duyệt. Trang hiển thị bảng màu, bố cục đề xuất và độ tương phản. Nó dùng font có sẵn trên hệ thống và chỉ tạo file khi đường dẫn đích còn trống.

Bộ tham chiếu hiện có 20 hướng thiết kế và 18 font, gồm cách phân bổ màu và bố cục theo bối cảnh. Dùng `catalog --query "kiểm kê"` để lọc theo từ khóa. Khi dự án tạo ra hướng mới, `learn proposal.json --library <thư-mục-chung>` lưu mẫu để các dự án sau dùng lại. Xem [cơ chế học và đồng bộ thư viện](docs/library.md) và [bộ thử giao diện nhiều chủ đề](evals/README.md).

`route` trả về mode, capability, cụm từ nhận diện, đường dẫn tương đối với thư mục skill và tiêu chí cần kiểm chứng. Đọc kết quả cùng yêu cầu và repo. CLI dùng quy tắc xác định và báo `needs_review` khi thiếu tín hiệu hoặc có dấu hiệu chồng phạm vi. Dùng `--mode` để chỉ định mode thay cho gợi ý và `--capability` để thêm capability. `route` và `inspect` đều dùng được trước khi chạy `init`.

`init` tạo `.frontend-harness/config.json` và quy tắc bỏ qua dữ liệu trong `.frontend-harness/local/`. Cấu hình có thể chia sẻ giữa các máy. Active plan và các báo cáo lưu bằng `--save` nằm dưới thư mục local. Dùng tài liệu thiết kế đang có và khai báo đường dẫn nếu nó nằm ngoài các vị trí mà `inspect` tự phát hiện.

```json
{
  "schema_version": 1,
  "design_documents": ["DESIGN.md"],
  "checks": {
    "unit": {
      "argv": ["python", "-m", "unittest", "discover"],
      "cwd": ".",
      "timeout_seconds": 60
    }
  }
}
```

`verify` hiển thị các lệnh và tiêu chí dự kiến. Khi đã kiểm tra cấu hình, dùng `--run unit` để chạy check một lần. Có thể lặp `--run` để chọn nhiều check. Dùng `--record render passed "320px, 768px, 1440px on /settings: no clipping"` để đính kèm quan sát thực tế vào tiêu chí đã tạo bởi `route --save`. Trạng thái ghi nhận gồm `passed`, `failed`, `blocked` và `source-only`. Mỗi lần gọi có `--save` lưu một báo cáo mới và phân biệt quan sát được báo lại với kết quả subprocess thực chạy. Báo cáo chỉ phản ánh bằng chứng của lần gọi đó.

Ví dụ check frontend có thể dùng `"argv": ["npm", "run", "build"]`. Trên Windows, CLI có thể chạy npm đi kèm bản cài Node.js thông qua script JavaScript của npm và ghi lệnh thực thi vào báo cáo. Khai báo các lệnh chạy một lần và tự thoát. Timeout áp dụng cho tiến trình check trực tiếp.

Exit code của `verify` là `0` khi mọi mục đạt, `1` khi có mục lỗi, `2` khi đầu vào hoặc cấu hình sai, và `3` khi còn mục chờ kiểm chứng. Dùng quy trình kiểm tra hiện có của dự án để có bằng chứng browser, Figma, thiết bị hoặc renderer 3D.

## Cấu trúc nguồn

| Vị trí | Trách nhiệm |
| --- | --- |
| `skills/frontend-harness/SKILL.md` | Điểm vào duy nhất và hướng dẫn chọn playbook |
| `skills/frontend-harness/references/` | Các playbook chuyên trách do dự án viết lại |
| `skills/frontend-harness/data/`, `src/frontend_harness/catalog.py` | Ví dụ font, màu và bố cục theo bề mặt, kèm phép đo tương phản cho các cặp màu chữ |
| `src/frontend_harness/routing.py` | Quy tắc định tuyến tiếng Việt/Anh và tiêu chí |
| `src/frontend_harness/project.py` | Giới hạn đường dẫn, đọc repo và lưu cấu hình cục bộ |
| `src/frontend_harness/checks.py`, `cli.py` | Chạy check đã chọn, nhận lệnh CLI và xuất báo cáo |
| [`examples/`](examples/) | Ví dụ route thực tế bằng tiếng Việt và tiếng Anh |
| `tests/` | Kiểm tra routing, cấu hình, trạng thái và CLI |
| [`scripts/`](scripts/), [`.github/workflows/`](.github/workflows/) | Đóng gói ZIP skill và kiểm tra bản cài CLI |

Từ checkout chưa cài package, đặt `PYTHONPATH` vào `src` để chạy module `python -m frontend_harness` và `python -m unittest discover -s tests`.

Xem [cấu trúc và luồng xử lý](docs/architecture.md) hoặc [đóng gói và phát hành](docs/release.md).
