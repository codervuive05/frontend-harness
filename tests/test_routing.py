from pathlib import Path
import json
import re
import unittest

from frontend_harness.cli import skill_root
from frontend_harness.routing import CAPABILITIES, MODES, suggest


class RoutingTests(unittest.TestCase):
    def test_media_integration_and_test_keeps_frontend_deliverable(self):
        plan = suggest("Chọn font, tạo ảnh hero, logo, video rồi tích hợp vào web và test")
        self.assertIn("build", plan["modes"])
        self.assertEqual(plan["deliverable"], "frontend-change")
        self.assertTrue({"assets", "media", "brand", "interaction"} <= {c["id"] for c in plan["criteria"]})
        review = suggest("Kiểm thử video và logo đã tích hợp vào web")
        self.assertEqual(review["deliverable"], "review-evidence")
        self.assertEqual(suggest("Kiểm thử trang đã tích hợp video")["deliverable"], "review-evidence")
        self.assertEqual(suggest("Tích hợp video vào web rồi test")["deliverable"], "frontend-change")

    def test_scroll_discovery_and_coordinated_exclusions(self):
        for prefix in ('do not use', "don't use", 'without using', 'không dùng', 'skip', 'bỏ qua'):
            with self.subTest(prefix=prefix):
                result = suggest(f'Fix mobile navigation; {prefix} 3D and animation')
                self.assertFalse({'3d', 'motion'} & set(result['capabilities']))
                self.assertNotIn('immersive', result['surfaces'])
                later = suggest(f'Fix mobile navigation; {prefix} 3D and animation; test video playback')
                self.assertIn('video', later['capabilities'])
        request = 'Clone https://example.org/3d/ với cuộn ngang, mô hình xoay theo vị trí cuộn, tiêu đề reveal và footer fade; test UI/UX desktop/mobile, không tạo ảnh hoặc video.'
        result = suggest(request)
        self.assertIn('motion', result['capabilities'])
        self.assertNotIn('video', result['capabilities'])
        self.assertNotIn('image', result['capabilities'])
        self.assertNotIn('3d', result['capabilities'])  # URL alone is not renderer evidence.
        confirmed = suggest(request, capabilities=['3d'])
        self.assertIn('references/web-3d.md', confirmed['references'])
        self.assertTrue({'motion','3d','fidelity'} <= {c['id'] for c in confirmed['criteria']})
        self.assertNotIn('3d', suggest('Clone website, no animation or 3D')['capabilities'])
        self.assertIn('video', suggest('Clone website, không tạo ảnh hoặc video; dùng video có sẵn')['capabilities'])
        self.assertIn('motion', suggest('Clone website without images or video; test animation')['capabilities'])

    def test_url_clone_preserves_fidelity_without_design_or_media_generation(self):
        result = suggest('Clone https://books.toscrape.com/ giữ font, màu và bố cục gốc; không tạo ảnh, không video; test desktop và mobile')
        self.assertEqual(result['modes'], ['clone', 'test'])
        self.assertEqual(result['deliverable'], 'frontend-change')
        self.assertEqual(result['references'], ['references/interface-cloning.md', 'references/frontend-implementation.md', 'references/verification.md'])
        self.assertIn('fidelity', [item['id'] for item in result['criteria']])
        explicit=suggest('Reproduce the supplied reference',modes=['clone'])
        self.assertTrue({'fidelity','assets'} <= {item['id'] for item in explicit['criteria']})
        self.assertNotIn('image', result['capabilities'])
        for request in ('git clone https://example.org/repo.git', 'Clone https://github.com/acme/site', 'Không clone https://example.org/', 'Review https://example.org/design/animation/video'):
            with self.subTest(request=request):
                route = suggest(request)
                self.assertNotIn('clone', route['modes'])
                self.assertNotIn('video', route['capabilities'])
        adapted = suggest('Clone https://example.org/ và redesign font màu theo thương hiệu mới')
        self.assertIn('references/visual-direction.md', adapted['references'])
        self.assertIn('references/visual-direction.md', suggest('Clone https://example.org/', capabilities=['visual-system'])['references'])

    def test_media_deliverables_and_review_evidence_are_distinct(self):
        generated = suggest("Tạo video logo outro cho website")
        self.assertEqual(generated["deliverable"], "media-asset")
        self.assertTrue({"assets", "media", "brand"} <= {c["id"] for c in generated["criteria"]})
        review = suggest("Review logo và video trên website")
        self.assertEqual(review["deliverable"], "review-evidence")
        self.assertNotIn("generate", review["modes"])

    def test_clone_is_not_generic_git_clone(self):
        result = suggest("Clone giao diện website từ ảnh")
        self.assertEqual(result["deliverable"], "frontend-change")
        self.assertIn("fidelity", [c["id"] for c in result["criteria"]])
        self.assertNotIn("clone", suggest("git clone repository")['modes'])
        design = suggest("Chỉ thiết kế mockup để clone giao diện website, không code")
        self.assertEqual(design["deliverable"], "design-artifact")
        self.assertNotIn("clone", design["modes"])

    def test_prompt_only_does_not_claim_generated_media(self):
        result = suggest("Chỉ viết prompt tạo video cho website")
        self.assertEqual(result["deliverable"], "asset-brief")
        self.assertIn("references/video-assets.md", result["references"])
        self.assertNotIn("media", [c["id"] for c in result["criteria"]])

    def test_vietnamese_mobile_fix_and_test(self):
        result = suggest("Sửa menu bị vỡ trên mobile rồi test lại")
        self.assertEqual(result["modes"], ["fix", "test"])
        self.assertEqual(result["capabilities"], ["responsive"])
        self.assertEqual(result["deliverable"], "frontend-change")
        self.assertEqual(result["references"], [
            "references/redesign-and-repair.md",
            "references/frontend-implementation.md",
            "references/verification.md",
        ])

    def test_multidomain_3d_landing(self):
        result = suggest("Làm landing page mới có ảnh hero và hiệu ứng 3D rồi test trên mobile")
        self.assertEqual(result["modes"], ["design", "build", "test"])
        self.assertEqual(result["surfaces"], ["marketing", "immersive"])
        self.assertEqual(set(result["capabilities"]), {"browser-ui", "responsive", "image", "motion", "3d"})
        self.assertEqual(set(item["id"] for item in result["criteria"]), {
            "direction", "render", "interaction", "accessibility", "assets", "motion", "3d",
        })
        self.assertEqual(len(result["references"]), len(set(result["references"])))

    def test_color_font_layout_routes_to_own_playbook(self):
        result = suggest("Chọn font, phối màu và bố cục cho công cụ chẩn đoán")
        self.assertEqual(result["modes"], ["design"])
        self.assertIn("visual-system", result["capabilities"])
        self.assertIn("references/visual-direction.md", result["references"])
        self.assertEqual([item["id"] for item in result["criteria"]], ["direction"])

    def test_design_only_keeps_assets_without_runtime_criteria(self):
        result = suggest("Chỉ thiết kế mockup Figma cho dashboard, không viết code")
        self.assertEqual(result["modes"], ["plan", "design"])
        self.assertEqual(result["deliverable"], "design-artifact")
        self.assertIn("references/design-assets.md", result["references"])
        self.assertNotIn("interaction", [item["id"] for item in result["criteria"]])

    def test_english_mixed_review(self):
        result = suggest("Audit chart labels and keyboard focus on an iOS dashboard")
        self.assertEqual(result["modes"], ["audit"])
        self.assertIn("native-mobile", result["surfaces"])
        self.assertEqual(set(result["capabilities"]), {"accessibility", "browser-ui", "charts", "native-ui"})
        self.assertNotIn("references/frontend-implementation.md", result["references"])

    def test_underspecified_and_explicit_modes(self):
        result = suggest("Help with this feature")
        self.assertTrue(result["needs_review"])
        self.assertEqual(result["references"], ["references/product-discovery.md"])
        result = suggest("Review this component", modes=["fix"], capabilities=["native-ui"])
        self.assertEqual(result["modes"], ["fix"])
        self.assertIn("references/native-ui.md", result["references"])

    def test_skill_entry_point_and_module_links(self):
        root = skill_root()
        source = (root / "SKILL.md").read_text(encoding="utf-8")
        entry_links = set(re.findall(r"\((references/[^)]+\.md)\)", source))
        playbooks = {f"references/{item.reference}.md" for item in (*MODES.values(), *CAPABILITIES.values())}
        self.assertTrue(playbooks <= entry_links)
        for path in sorted(root.rglob("*.md")):
            source = path.read_text(encoding="utf-8")
            for link in re.findall(r"\(([^):/#]+\.md|references/[^)]+\.md)\)", source):
                with self.subTest(path=path.name, link=link):
                    self.assertTrue((path.parent / Path(link)).is_file())

    def test_checked_in_request_examples(self):
        path = Path(__file__).resolve().parents[1] / "examples" / "route-cases.json"
        cases = json.loads(path.read_text(encoding="utf-8"))
        for case in cases:
            with self.subTest(case=case["name"]):
                route = suggest(case["request"])
                references = {Path(reference).stem for reference in route["references"]}
                self.assertEqual(route["modes"], case["modes"])
                if "surfaces" in case:
                    self.assertEqual(route["surfaces"], case["surfaces"])
                self.assertTrue(set(case["include"]) <= references)
                self.assertFalse(set(case.get("exclude", [])) & references)
                self.assertEqual(route["deliverable"], case.get("deliverable", route["deliverable"]))
                self.assertTrue(set(case.get("criteria", [])) <= {item["id"] for item in route["criteria"]})
