"""Deterministic route suggestions. The agent can refine them using project context."""

import re
import unicodedata
from dataclasses import dataclass
from urllib.parse import urlsplit


NEGATED_PREFIX = (
    " no ", " not ", " don't ", " don t ", " do not ", " without ", " skip ",
    " khong ", " khong can ", " khong phai ", " khong dung ",
    " chua can ", " bo qua ", " tranh dung ",
    " khong tao ", " khong sinh ", " without generating ", " do not generate ",
    " don't generate ", " don t generate ", " no generated ",
    " do not use ", " don't use ", " don t use ", " without using ",
)
COMPLETED_PREFIX = (" da ", " vua ", " already ", " previously ")


def words(value: str) -> str:
    value = unicodedata.normalize("NFKD", value.casefold()).replace("đ", "d")
    value = "".join(char for char in value if not unicodedata.combining(char))
    return " ".join(re.findall(r"[a-z0-9]+", value))


def expand_excluded_lists(value: str) -> str:
    """Carry a negation across a bounded list, not across later task clauses."""
    item = r'(?:anh|images?|videos?|animation|motion|3d)'
    pattern = rf'\b(khong(?: can)?(?: tao| sinh| dung)?|without(?: generating| using)?|no|do not(?: generate| use)?|don t(?: generate| use)?|skip|bo qua) ({item}(?: (?:hoac|va|or|and) {item})+)\b'
    return re.sub(pattern, lambda m: ' '.join(
        f'{m[1]} {part}' for part in re.split(r' (?:hoac|va|or|and) ', m[2])
    ), value)


@dataclass(frozen=True)
class Rule:
    reference: str
    phrases: tuple[str, ...]

    def matches(self, request: str, excluded_prefixes=NEGATED_PREFIX) -> list[str]:
        matches = []
        for phrase in self.phrases:
            token = words(phrase)
            for match in re.finditer(rf"(?<= ){re.escape(token)}(?= )", request):
                if not request[:match.start()].endswith(excluded_prefixes):
                    matches.append(phrase)
                    break
        return matches


MODES = {
    "plan": Rule("product-discovery", (
        "brief", "wireframe", "ux research", "journey map", "concept only", "design only",
        "lên ý tưởng", "lên phương án", "lên kế hoạch", "nghiên cứu ux",
        "chỉ thiết kế", "chưa code", "tư vấn",
    )),
    "design": Rule("visual-direction", (
        "new design", "design a", "design new", "create a landing", "new ui", "new page",
        "build a landing", "thiết kế mới", "tạo giao diện", "làm giao diện mới", "làm landing page",
        "tạo landing page", "chọn font", "chọn màu", "phối màu", "phân bổ màu", "palette",
        "concept only", "design only", "chỉ thiết kế",
    )),
    "redesign": Rule("redesign-and-repair", (
        "redesign", "rebrand", "refresh the design", "thiết kế lại", "làm lại giao diện", "đổi phong cách",
        "làm mới giao diện", "làm mới bảng quản trị", "làm mới dashboard",
    )),
    "build": Rule("frontend-implementation", (
        "implement", "build", "design to code", "from figma", "chuyển thành code",
        "triển khai", "dựng giao diện", "viết code", "dựng web", "làm landing page", "code từ figma",
        "rồi tích hợp vào web", "rồi tích hợp vào trang web", "tích hợp ảnh", "tích hợp video",
        "integrate into the website", "gắn vào trang giới thiệu", "gắn vào trang web", "embed it on the website",
    )),
    "clone": Rule("interface-cloning", (
        "clone website", "clone a website", "clone this website", "clone web", "clone ui", "clone giao diện",
        "clone trang web", "clone this page", "replicate website", "reproduce this site",
        "screenshot to code", "image to code", "dựng lại từ ảnh", "sao chép giao diện",
    )),
    "generate": Rule("design-assets", (
        "generate image", "generate an image", "generate video", "generate a video",
        "generate a hero image", "edit image", "edit an image", "remove background",
        "create a logo", "tạo ảnh", "tạo video", "tạo logo", "tạo favicon", "chỉnh sửa ảnh",
        "sinh ảnh", "sinh video", "render video", "render a video",
    )),
    "fix": Rule("redesign-and-repair", (
        "fix", "broken", "overflow", "clipping", "sửa", "lỗi", "bị vỡ", "tràn chữ",
        "chỉnh giao diện",
    )),
    "audit": Rule("verification", (
        "audit", "design review", "critique", "review", "đánh giá", "rà soát", "kiểm tra thiết kế",
    )),
    "test": Rule("verification", (
        "test", "verify", "qa", "regression", "kiểm thử", "kiểm tra lại", "kiểm tra giao diện",
        "kiểm tra trên điện thoại", "kiểm tra trên mobile",
    )),
}

CAPABILITIES = {
    "visual-system": Rule("visual-direction", (
        "design system", "design token", "typography", "font", "palette", "color", "colours",
        "layout", "branding", "bố cục", "màu sắc", "phối màu", "phân bổ màu", "chọn màu", "kiểu chữ",
    )),
    "browser-ui": Rule("frontend-implementation", (
        "web", "website", "landing", "dashboard", "form", "browser", "html", "css",
        "trang web", "bảng quản trị", "giao diện web",
    )),
    "responsive": Rule("frontend-implementation", (
        "responsive", "mobile", "desktop", "breakpoint", "small screen", "điện thoại", "màn hình hẹp",
        "màn hình nhỏ", "co giãn",
    )),
    "native-ui": Rule("native-ui", (
        "ios", "android", "swiftui", "jetpack compose", "expo", "react native", "flutter",
        "native app", "app mobile", "ứng dụng di động",
    )),
    "figma": Rule("design-assets", ("figma", "design to code", "design handoff", "stitch")),
    "image": Rule("design-assets", (
        "mockup", "image", "illustration", "hero photo", "banner", "ảnh", "hình minh họa",
    )),
    "ui-clone": Rule("interface-cloning", MODES["clone"].phrases),
    "image-generation": Rule("image-generation", (
        "generate image", "generate an image", "image generation", "text to image",
        "generate a hero image", "edit image", "edit an image", "remove background",
        "tạo ảnh", "sinh ảnh", "chỉnh sửa ảnh", "xóa nền", "đổi nền",
    )),
    "video": Rule("video-assets", (
        "video", "clip", "remotion", "text to video", "image to video", "b roll",
        "đoạn phim", "tạo phim", "sinh phim", "phim giới thiệu", "phim nền", "video nền",
    )),
    "brand-assets": Rule("brand-assets", (
        "logo", "wordmark", "brand kit", "brandkit", "favicon", "app icon", "icon set",
        "social preview", "open graph", "og image", "bộ nhận diện", "bộ icon",
        "biểu trưng", "ảnh chia sẻ",
    )),
    "graphics-2d": Rule("graphics-and-charts", (
        "2d", "canvas", "svg", "sprite", "pixel art", "p5", "đồ họa 2d",
    )),
    "charts": Rule("graphics-and-charts", (
        "chart", "plot", "data viz", "data visualization", "d3", "biểu đồ", "đồ thị",
    )),
    "motion": Rule("motion", (
        "motion", "animation", "animate", "gsap", "scrolltrigger", "micro interaction",
        "hiệu ứng", "chuyển động", "chuyển cảnh", "hoạt ảnh",
        "scroll driven", "scroll linked", "scroll scrub", "parallax", "reveal", "fade",
        "cuộn ngang", "cuộn ngược", "xoay theo vị trí cuộn", "ghim khi cuộn",
    )),
    "3d": Rule("web-3d", (
        "3d", "three js", "threejs", "r3f", "react three fiber", "spline", "blender",
        "webgl", "webgpu", "gltf", "glb", "shader", "tsl",
    )),
    "accessibility": Rule("verification", (
        "accessibility", "a11y", "wcag", "keyboard", "screen reader", "focus",
        "tiếp cận", "tương phản", "bàn phím",
    )),
}

CRITERIA = {
    "direction": "Design decisions fit the audience, content, product constraints and established visuals.",
    "render": "Inspect the affected screen at representative sizes and in relevant states.",
    "interaction": "Exercise the affected user flow through its ordinary entry point.",
    "accessibility": "Check relevant keyboard, focus, contrast, labels and motion behavior.",
    "assets": "Check asset source, fidelity, delivery format and handling when an asset is unavailable.",
    "graphics": "Inspect graphic or chart readability, data mapping, scaling and fallback.",
    "motion": "Check triggers, interruption, reduced motion and the effect on usability.",
    "3d": "Inspect rendered assets, input, loading, fallback and representative device performance.",
    "native": "Inspect affected states, platform controls and insets on supported native targets.",
    "fidelity": "Compare reference and implementation at matching content, sizes and interaction states; document approximations.",
    "media": "Inspect the actual generated/exported media, dimensions, playback or render, and its intended web placement.",
    "brand": "Inspect exact identity, small-size legibility, light/dark variants and consistency at actual placements.",
}

CREATIVE_INTENT = Rule("visual-direction", ("create", "design", "make", "tạo", "thiết kế", "làm"))
DESIGN_ONLY = Rule("product-discovery", (
    "design only", "concept only", "mockup only", "no code", "chỉ thiết kế", "chỉ làm mockup",
    "chưa code", "không code", "không viết code", "không cần code",
))
PROMPT_ONLY = Rule("design-assets", ("prompt only", "chỉ viết prompt", "chỉ tạo prompt"))
SURFACES = {
    "marketing": ("landing", "marketing", "pricing", "portfolio", "trang giới thiệu"),
    "product-ui": ("dashboard", "admin", "settings", "form", "bảng quản trị", "cài đặt", "biểu mẫu"),
    "reading": ("documentation", "docs", "article", "bài viết", "tài liệu"),
    "data-ui": CAPABILITIES["charts"].phrases,
    "native-mobile": CAPABILITIES["native-ui"].phrases,
    "immersive": ("3d", "webgl", "gallery", "interactive scene", "trải nghiệm tương tác"),
}


def suggest(request: str, modes=(), capabilities=()) -> dict:
    if not request.strip():
        raise ValueError("request must contain text")

    # URLs are evidence locations, not task keywords. A directly requested web
    # clone may use only a URL; repository URLs must not become UI-clone intent.
    def url_intent(match):
        url = urlsplit(match.group(0).rstrip('.,;)'))
        repository = url.hostname in {"github.com", "gitlab.com", "bitbucket.org"} or url.path.endswith('.git')
        prefix = words(request[:match.start()])
        direct_clone = prefix.endswith('clone') and not prefix.endswith('git clone')
        return 'website' if direct_clone and not repository else ' '

    request_text = re.sub(r'https?://[^\s<>]+', url_intent, request)
    normalized = f" {expand_excluded_lists(words(request_text))} "
    by_mode = {key: rule.matches(normalized) for key, rule in MODES.items() if key != "build"}
    by_mode["build"] = MODES["build"].matches(normalized, NEGATED_PREFIX + COMPLETED_PREFIX)
    by_cap = {key: rule.matches(normalized) for key, rule in CAPABILITIES.items()}
    selected = list(dict.fromkeys(modes)) or [key for key in MODES if by_mode[key]]
    prompt_only = bool(PROMPT_ONLY.matches(normalized))
    design_only = bool(DESIGN_ONLY.matches(normalized)) or prompt_only
    if design_only and not modes:
        selected = [key for key in selected if key not in {"build", "clone", "fix"}]
        selected = list(dict.fromkeys(["plan", "design", *selected]))
    if not selected:
        by_mode["design"] = CREATIVE_INTENT.matches(normalized)
        if by_mode["design"]:
            selected = ["design"]
    if not selected:
        selected = ["plan"]
    selected_caps = list(dict.fromkeys([*capabilities, *(key for key, matches in by_cap.items() if matches)]))

    # In a faithful clone, mentioning fonts/colors/layout describes evidence to
    # preserve, not a request to invent a design system. Explicit overrides win.
    if 'clone' in selected and not set(selected) & {'design', 'redesign'} and 'visual-system' not in capabilities:
        selected_caps = [key for key in selected_caps if key != 'visual-system']

    modes_set = set(selected)
    cap_set = set(selected_caps)
    references = ["product-discovery"] if modes_set & {"plan", "design", "redesign"} else []
    references.extend(MODES[key].reference for key in selected if key not in {"audit", "test"})
    if "redesign" in modes_set:
        references.append("visual-direction")
    references.extend(
        CAPABILITIES[key].reference
        for key in selected_caps
        if key != "accessibility" and (
            key not in {"browser-ui", "responsive", "native-ui"}
            or (bool(modes_set & {"design", "build", "redesign", "fix", "clone"})
                and (not design_only or bool(modes_set & {"build", "clone"})))
        )
    )
    if "clone" in modes_set:
        references.append("frontend-implementation")

    planning_only = modes_set <= {"plan"}
    implementation = bool(modes_set & {"build", "redesign", "fix", "clone", "audit", "test"}) and (
        not design_only or bool(modes_set & {"build", "clone", "audit", "test"})
    )
    if not planning_only or "accessibility" in cap_set:
        references.append("verification")
    assessments = []
    if modes_set & {"plan", "design", "redesign"} or "visual-system" in cap_set:
        assessments.append("direction")
    if implementation:
        assessments.extend(["render", "interaction", "accessibility"])
    elif "accessibility" in cap_set:
        assessments.append("accessibility")
    if not planning_only:
        criteria_caps = cap_set | ({'ui-clone'} if 'clone' in modes_set else set())
        for supported_caps, criterion in (
            ({"figma", "image", "image-generation", "video", "brand-assets", "ui-clone"}, "assets"),
            ({"ui-clone"}, "fidelity"),
            ({"image-generation", "video"}, "media"),
            ({"brand-assets"}, "brand"),
            ({"graphics-2d", "charts"}, "graphics"),
            ({"motion"}, "motion"),
            ({"3d"}, "3d"),
            ({"native-ui"}, "native"),
        ):
            if criteria_caps & supported_caps and not (prompt_only and criterion == "media"):
                assessments.append(criterion)

    return {
        "request": request,
        "modes": selected,
        "surfaces": [
            key for key, phrases in SURFACES.items() if Rule("", phrases).matches(normalized)
        ],
        "deliverable": (
            "asset-brief" if prompt_only and not modes_set & {"build", "clone"} else
            "design-artifact" if design_only and "build" not in modes_set else
            "frontend-change" if modes_set & {"build", "redesign", "fix", "clone"} else
            "review-evidence" if modes_set & {"audit", "test"} else
            "media-asset" if "generate" in modes_set else
            "design-artifact" if "design" in modes_set else "brief"
        ),
        "capabilities": selected_caps,
        "needs_review": (
            (not modes and not any(by_mode.values()))
            or (not design_only and "plan" in modes_set and bool(modes_set & {"build", "redesign", "fix"}))
        ),
        "references": [f"references/{key}.md" for key in dict.fromkeys(references)],
        "matches": {
            "modes": {key: by_mode[key] for key in selected if by_mode[key]},
            "capabilities": {key: by_cap[key] for key in selected_caps if by_cap[key]},
        },
        "criteria": [{"id": key, "description": CRITERIA[key]} for key in assessments],
    }
