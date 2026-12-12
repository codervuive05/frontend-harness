# Frontend Harness

Một Agent Skill cho frontend, UI/UX và thiết kế thị giác, kèm CLI tùy chọn. Skill chọn playbook theo yêu cầu, loại giao diện và bối cảnh repo. Mỗi dự án có thể có typography, bảng màu, bố cục và cách phân bổ màu riêng.

A frontend, UI/UX, and visual design Agent Skill with an optional CLI. It selects playbooks based on the request, interface type, and repository context. Each project can establish its own typography, palette, layout, and color roles.

[Mở website demo / Open the live showcase](https://frontend-harness.pages.dev/) · [Mã nguồn và hướng dẫn / Source and setup](websites/)

## Cài và dùng skill / Install and use the skill

Dùng cùng bộ [`skills/frontend-harness`](skills/frontend-harness/) trên các agent hỗ trợ chuẩn [Agent Skills](https://agentskills.io/specification). Sao chép **cả thư mục** vào một trong các vị trí dưới đây. Thư mục đích phải có `frontend-harness/SKILL.md` và `frontend-harness/references/`.

Use [`skills/frontend-harness`](skills/frontend-harness/) with agents that support the [Agent Skills](https://agentskills.io/specification) standard. Copy the **entire folder** to one of the locations below. The installed folder should contain `frontend-harness/SKILL.md` and `frontend-harness/references/`.

| Agent | Trong dự án / Project directory | Cấp tài khoản / User directory |
| --- | --- | --- |
| [Codex](https://developers.openai.com/api/reference/cli) | `.agents/skills/` | `~/.agents/skills/` |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | `~/.gemini/config/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.gemini/skills/` hoặc / or `.agents/skills/` | `~/.gemini/skills/` |
| [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `.github/skills/` | `~/.copilot/skills/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/` hoặc / or `.agents/skills/` | `~/.config/opencode/skills/` |
| [Cursor / Grok Build](https://docs.grok.com/build/agents-window/skills) | `.agents/skills/` hoặc / or `.cursor/skills/` | `~/.agents/skills/` |
| [Devin Local / Windsurf](https://docs.devin.ai/desktop/devin-local/customizations) | `.agents/skills/` hoặc / or `.devin/skills/` | `~/.agents/skills/` |

Ở phạm vi repo, các agent hỗ trợ `.agents/skills/` có thể dùng chung một bản sao. Ký hiệu `~` tương ứng với thư mục người dùng, trên Windows thường là `%USERPROFILE%`. Mở phiên mới trong repo cần làm và thử *“Dùng frontend-harness để sửa menu tràn ở mobile rồi test lại trên route thật.”* Có thể gọi thẳng bằng `$frontend-harness` trong Codex, hoặc `/frontend-harness` trong Claude Code và Antigravity.

Agents that support `.agents/skills/` can share a project-local copy. `~` is your home directory, typically `%USERPROFILE%` on Windows. Open a new session in the project and try *“Use frontend-harness to fix the overflowing mobile menu and retest the actual route.”* You can invoke `$frontend-harness` in Codex or `/frontend-harness` in Claude Code and Antigravity.

Codex CLI và Antigravity CLI là hai host tham chiếu. Codex đã đọc playbook, sửa trang và chạy kiểm tra. Antigravity đã đọc và sửa trang, còn quyền chạy lệnh phụ thuộc chế độ phiên. Với một host mới, xác nhận host tìm thấy skill, đọc được playbook tương đối và có công cụ chạy bài kiểm tra của dự án. [Bằng chứng thử host](evals/media-trial/README.md#kiểm-tra-lại-hai-host).

Codex CLI and Antigravity CLI are the tested hosts. Codex read the playbook, edited the page, and ran checks. Antigravity read the playbook and edited the page. Its ability to run commands depends on the session mode. On another host, verify skill discovery, relative playbook links, and access to the project’s test tools. See the [host evaluation](evals/media-trial/README.md#kiểm-tra-lại-hai-host).

Với công cụ chat hỗ trợ đọc tệp, gửi `SKILL.md` cùng playbook liên quan và bối cảnh cần thiết của dự án, rồi yêu cầu áp dụng quy trình. Các thao tác sửa source, mở trình duyệt hoặc truy cập Figma dùng khả năng có sẵn trong phiên. CLI là phần cài tùy chọn. Khi dùng nội dung từ `frontend-harness skill-path`, đặt tên thư mục đích là `frontend-harness`.

In a chat tool that can read attachments, provide `SKILL.md`, the relevant playbook, and the project context. Editing source, opening a browser, and accessing Figma depend on the tools available in that session. If you copy the skill from `frontend-harness skill-path`, name the installed folder `frontend-harness`.

Skill đọc brief, repo và giao diện hiện hành. Nó chọn hướng dẫn cần thiết cho thiết kế, redesign, sửa UI, responsive, accessibility, UI native, Figma, ảnh, đồ họa 2D, biểu đồ, motion, shader, 3D hoặc kiểm thử. Khi brief cần một hướng thị giác mới, dùng các vai trò chữ và màu, nội dung thực tế và mục đích của màn hình để chọn hướng, rồi lưu quy tắc theo dự án.

The skill reads the brief, repository, and current UI. It selects guidance for design, redesign, UI repairs, responsive layout, accessibility, native UI, Figma, imagery, 2D graphics, charts, motion, shaders, 3D, or testing. For a new visual direction, define typography and color roles against real content and user goals, then record these decisions in the project.

Nhánh asset còn có clone giao diện từ URL/ảnh, tạo/chỉnh ảnh, tạo hoặc tích hợp video, logo/wordmark/favicon/icon và social preview. Các playbook kiểm tra sự nhất quán với website, phân biệt prompt/concept với file đã tạo và giao diện đã tích hợp. CLI định tuyến tới quy trình; việc tạo ảnh/video dùng công cụ sẵn có trong host, không phải API media được tích hợp sẵn vào CLI.

The media playbooks cover authorized UI reconstruction from URLs or images, image generation and editing, video generation and integration, brand marks, icons, favicons, and social previews. They distinguish prompts and concepts from generated files and integrated UI. The CLI routes the work, while the agent uses its available media tools to create the assets.

## Dùng CLI / Use the CLI

Yêu cầu Python 3.10 trở lên. Từ checkout này chạy `python -m pip install .`. Để tìm skill đã đóng gói chạy `frontend-harness skill-path`.

Python 3.10 or later is required for the CLI. Install from this checkout with `python -m pip install .`. Use `frontend-harness skill-path` to locate the bundled skill.

```powershell
frontend-harness --project "D:\MyProject" init
frontend-harness --project "D:\MyProject" inspect
frontend-harness --project "D:\MyProject" doctor
frontend-harness --project "D:\MyProject" route "Sửa menu bị vỡ trên mobile rồi test lại" --save
frontend-harness --project "D:\MyProject" verify
frontend-harness --project "D:\MyProject" route "Fix the broken mobile menu and retest it"
frontend-harness catalog --surface product-ui
```

`catalog` đọc dữ liệu đi kèm skill. Dùng `frontend-harness catalog --surface marketing --preview design-preview.html` để tạo trang mẫu offline và xem các cặp màu trên trình duyệt. Trang hiển thị bảng màu, bố cục đề xuất và độ tương phản. Nó dùng font có sẵn trên hệ thống và chỉ tạo file khi đường dẫn đích còn trống.

`catalog` reads the bundled design data. Run `frontend-harness catalog --surface marketing --preview design-preview.html` to generate an offline specimen of the suggested palettes, layouts, and contrast pairs. The preview uses system fonts and writes to a new path.

Bộ tham chiếu hiện có 20 hướng thiết kế và 18 font, gồm cách phân bổ màu và bố cục theo bối cảnh. Dùng `catalog --query "kiểm kê"` để lọc theo từ khóa. Khi dự án tạo ra hướng mới, `learn proposal.json --library <thư-mục-chung>` lưu mẫu để các dự án sau dùng lại. Xem [cơ chế học và đồng bộ thư viện](docs/library.md) và [bộ thử giao diện nhiều chủ đề](evals/README.md).

The catalog includes 20 design directions and 18 font families. Use `catalog --query "inventory"` to filter by keyword. Save an original direction with `learn proposal.json --library <shared-directory>` so other projects can reuse it. See the [shared library guide](docs/library.md) and [design trials](evals/README.md).

`route` trả về mode, capability, cụm từ nhận diện, đường dẫn tương đối với thư mục skill và tiêu chí cần kiểm chứng. Đọc kết quả cùng yêu cầu và repo. CLI dùng quy tắc xác định và báo `needs_review` khi thiếu tín hiệu hoặc có dấu hiệu chồng phạm vi. Dùng `--mode` để chỉ định mode thay cho gợi ý và `--capability` để thêm capability. `route` và `inspect` đều dùng được trước khi chạy `init`.

`route` returns suggested modes, capabilities, matching phrases, relative playbook paths, and verification criteria. Review the result against the brief and repository. The CLI applies deterministic rules and sets `needs_review` when signals are missing or overlap. Use `--mode` to override the suggested modes and `--capability` to add a capability. Both `route` and `inspect` work before `init`.

`init` tạo `.frontend-harness/config.json` và quy tắc bỏ qua dữ liệu trong `.frontend-harness/local/`. Cấu hình có thể chia sẻ giữa các máy. Active plan và các báo cáo lưu bằng `--save` nằm dưới thư mục local. Dùng tài liệu thiết kế đang có và khai báo đường dẫn nếu nó nằm ngoài các vị trí mà `inspect` tự phát hiện.

`init` creates `.frontend-harness/config.json` and ignore rules for `.frontend-harness/local/`. Share the configuration between machines as needed. Active plans and reports saved with `--save` stay in the local directory. Reuse existing design documents and configure their paths if `inspect` cannot discover them.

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

`verify` previews check commands and criteria. After reviewing the configuration, use `--run unit` to run a check once. Repeat `--run` for multiple checks. Use `--record render passed "320px, 768px, 1440px on /settings: no clipping"` to attach an observation to a criterion created by `route --save`. Record `passed`, `failed`, `blocked`, or `source-only`. Each `--save` writes a fresh report and distinguishes observations from subprocess results.

Báo cáo có `source_state`: commit Git và cờ `dirty` được đọc trước khi chạy check; nếu không đọc được Git thì ghi `unavailable`, với commit và dirty là `null`. Khi có thay đổi chưa commit, giữ patch hoặc snapshot cùng bằng chứng local; SHA chỉ xác định commit nền. Metadata này không xác nhận thay cho các quan sát nhập qua `--record`.

Reports include `source_state`: the Git commit and dirty flag observed before checks start. If Git cannot be read, the status is `unavailable`, with null commit and dirty values. For uncommitted changes, retain a patch or snapshot with local evidence; the SHA identifies only the base commit. This metadata does not independently validate observations supplied through `--record`.

Ví dụ check frontend có thể dùng `"argv": ["npm", "run", "build"]`. Trên Windows, CLI có thể chạy npm đi kèm bản cài Node.js thông qua script JavaScript của npm và ghi lệnh thực thi vào báo cáo. Khai báo các lệnh chạy một lần và tự thoát. Timeout áp dụng cho tiến trình check trực tiếp.

A frontend check can use `"argv": ["npm", "run", "build"]`. On Windows, the CLI can invoke npm through the JavaScript entry bundled with Node.js and records the executed command. Configure finite, one-shot checks. The timeout applies to the direct check process.

Exit code của `verify` là `0` khi mọi mục đạt, `1` khi có mục lỗi, `2` khi đầu vào hoặc cấu hình sai, và `3` khi còn mục chờ kiểm chứng. Dùng quy trình kiểm tra hiện có của dự án để có bằng chứng browser, Figma, thiết bị hoặc renderer 3D.

`verify` exits with `0` when all items pass, `1` for a failed check, `2` for invalid inputs or configuration, and `3` when evidence is pending. Use the project’s browser, Figma, device, or 3D-renderer workflow to collect the appropriate evidence.

## Kiểm thử và bàn giao / Verify and deliver

Với thay đổi UI web, chạy ứng dụng rồi mở route thật trên trình duyệt. Thử luồng bị ảnh hưởng ở desktop và màn hình hẹp, sửa lỗi và kiểm tra lại. Trước khi commit hoặc push, chạy lint, build và test của dự án. Ghi rõ kết quả và phần bị chặn hoặc chưa chạy.

For web UI changes, start the application and open the affected route in a browser. Exercise the flow on desktop and a narrow viewport, fix issues, and retest. Before committing or pushing, run the project’s lint, build, and test commands. Record the results and any checks that were blocked or skipped.

Xem [playbook kiểm thử / verification playbook](skills/frontend-harness/references/verification.md) và [kết quả thử nghiệm / evaluation evidence](evals/README.md).

Để kiểm tra checkout, cài các công cụ phát triển rồi chạy các lệnh dưới đây. CI chạy lint, test CLI trên Windows/Linux, đóng gói wheel/ZIP, bốn dự án UI và bảy trang showcase trên Chromium/WebKit. Bản build public được test độc lập với tài nguyên thử nghiệm local. Đây là kiểm thử tự động trong trình duyệt; không thay cho phép đo mới trên điện thoại thật hoặc đánh giá thẩm mỹ của người dùng.

To validate the checkout, install the development tools and run the commands below. CI covers lint, CLI tests on Windows/Linux, wheel/ZIP packaging, four UI projects, and all seven showcase pages on Chromium/WebKit. The public build is tested independently of optional local evaluation assets. These are automated browser checks, not fresh physical-phone measurements or user judgments of aesthetic quality.

```powershell
python -m pip install . build ruff playwright==1.60.0
python -m playwright install chromium webkit
python -m ruff check --isolated --select E9,F src tests websites
python -m unittest discover -s tests -v
python -m build
python scripts/build_skill_zip.py
python websites/build_public.py
python websites/verify.py --public --browser chromium
python websites/verify.py --public --browser webkit
python evals/verify_projects.py --browser chromium --output .local-research/projects-chromium
python evals/verify_projects.py --browser webkit --output .local-research/projects-webkit
```

## Website demo / Showcase

Bảy trang tiếng Anh trình bày các dự án đã thử, ảnh trước/sau, catalog thiết kế, ví dụ CLI, motion và 3D, cùng kho playbook. Bản Cloudflare Pages có cảnh CSS 3D tương tác. Bản local còn mở được các prototype và bản thử WebGL nếu có sẵn tài nguyên.

Seven English pages present evaluated projects, before-and-after screenshots, the design catalog, CLI examples, motion and 3D, and the playbook library. Cloudflare Pages serves an interactive CSS 3D study. The local preview also opens the prototypes and WebGL evaluation when its assets are available.

[Mở bản public / Open the public site](https://frontend-harness.pages.dev/) · [Chạy và deploy / Run and deploy](websites/)

## Cấu trúc nguồn / Repository layout

| Vị trí / Path | Trách nhiệm / Purpose |
| --- | --- |
| `skills/frontend-harness/SKILL.md` | Điểm vào và định tuyến / Skill entry point and routing |
| `skills/frontend-harness/references/` | Playbook chuyên trách / Specialized playbooks |
| `skills/frontend-harness/data/`, `src/frontend_harness/catalog.py` | Mẫu thiết kế và độ tương phản / Design examples and contrast checks |
| `src/frontend_harness/routing.py` | Định tuyến Việt–Anh và tiêu chí / Vietnamese–English routing and criteria |
| `src/frontend_harness/project.py` | Đọc repo, kiểm soát đường dẫn và lưu cấu hình / Repository inspection, path validation, and local configuration |
| `src/frontend_harness/checks.py`, `cli.py` | Lệnh CLI, thực thi kiểm tra và báo cáo / CLI commands, check execution, and reports |
| [`examples/`](examples/) | Ví dụ định tuyến Việt–Anh / Vietnamese and English routing examples |
| [`websites/`](websites/) | Bảy trang demo, kiểm tra browser và build Cloudflare Pages / Seven showcase pages, browser checks, and the Pages asset build |
| `tests/` | Kiểm thử CLI, cấu hình và định tuyến / CLI, configuration, and routing tests |
| [`scripts/`](scripts/), [`.github/workflows/`](.github/workflows/) | Đóng gói và CI / Packaging and CI |

Từ checkout chưa cài package, đặt `PYTHONPATH` vào `src` để chạy module `python -m frontend_harness` và `python -m unittest discover -s tests`.

To work from a checkout without installing the package, put `src` on `PYTHONPATH`. Run the CLI using `python -m frontend_harness` and the tests using `python -m unittest discover -s tests`.

Xem [cấu trúc và luồng xử lý](docs/architecture.md) hoặc [đóng gói và phát hành](docs/release.md).

See [architecture and workflow](docs/architecture.md) or [packaging and releases](docs/release.md).
