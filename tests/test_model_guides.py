"""Exercise model discovery, version boundaries and JSON examples without API calls."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
GUIDES = {
    "gpt-image-2.6": ("gpt-image-2.6-sunburst", "gpt-image-2.6-flare", "frame_count"),
    "nano-banana-2.1": ("gemini-nano-banana-2.1", "gemini-nano-banana-3"),
    "gemini-omni-flash": ("gemini-omni-1.2-flash",),
    "seedance-2.5": ("dreamina-seedance-2-5-flash-261115",),
    "seedream-5.5": ("dola-seedream-5-5-261028",),
    "seedream-5": ("dola-seedream-5-0-flash-260915",),
    "flux-3.1-image": ("FLUX 3.1", "Klein"),
    "flux-3.1-video": ("FLUX 3.1",),
    "happywan": ("happywan-prime", "happywan-prime-us", "happy-wan-prime", "Higgsfield", "Magnific"),
    "ideogram-4.6": ("Ideogram 4.6", "Precise Edit"),
    "minimax-h3": ("MiniMax-H3-Highspeed", "MiniMax-H3-Lite"),
    "minimax-h3-image": ("MiniMax-H3-Image-Highspeed",),
    "kling-4.5-preview": ("Kling 4.5 Preview",),
}


def read(path):
    return path.read_text(encoding="utf-8")


class ModelGuideTests(unittest.TestCase):
    def test_model_selection_reaches_sourced_guides(self):
        for stem, terms in GUIDES.items():
            with self.subTest(guide=stem):
                filename = stem + ".md"
                for index in ("knowledge-routing.md", "intake-and-brief.md"):
                    self.assertIn(filename, read(REF / index), f"{filename} missing from {index}")
                guide = read(REF / filename)
                for term in (*terms, "https://"):
                    self.assertIn(term, guide, f"{term} missing from {filename}")

    def test_active_omni_routes_do_not_send_obsolete_tags(self):
        for path in (ROOT / "SKILL.md", ROOT / "README.md", REF / "knowledge-routing.md",
                     REF / "intake-and-brief.md", REF / "cinematic-orchestration.md"):
            with self.subTest(path=path.name):
                obsolete = re.findall(r"<(?:IMAGE_REF_\w+|VIDEO_REF_\w+|FIRST_FRAME|LAST_FRAME)>"
                                      r"|gemini-omni-1\.1-flash", read(path))
                self.assertEqual([], obsolete)
                self.assertIn("Omni 1.2 Flash", read(path))

    def test_direct_api_examples(self):
        for stem in ("gpt-image-2.6", "nano-banana-2.1", "minimax-h3-image", "minimax-h3"):
            with self.subTest(guide=stem):
                blocks = re.findall(r"```json\n(.*?)\n```", read(REF / (stem + ".md")), re.S)
                self.assertTrue(blocks)
                models = {json.loads(block).get("model") for block in blocks}
                self.assertIn(GUIDES[stem][0], models)

    def test_examples_and_local_links(self):
        guides = {REF / (stem + ".md") for stem in GUIDES}
        companions = set(REF.glob("gemini-omni-flash-*.md"))
        for path in sorted(guides | companions | {REF / "gpt-image-2-templates.md"}):
            with self.subTest(path=path.name):
                source = read(path)
                fences = re.findall(r"^```", source, re.M)
                self.assertEqual(len(fences) % 2, 0, path.name)
                for block in re.findall(r"```json\n(.*?)\n```", source, re.S):
                    self.assertIsInstance(json.loads(block), dict)
                for link in re.findall(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)", source):
                    if "://" not in link:
                        self.assertTrue((path.parent / link).is_file(), link)

    def test_version_specific_decisions(self):
        intake = read(REF / "intake-and-brief.md")
        self.assertNotRegex(intake, r"(?im)вне списка.*\bflux,")
        self.assertIn("Kling 4.5 Preview (только по запросу)", intake)
        self.assertIn("gpt-image-2.6.md", read(REF / "gpt-image-2.md"))
        self.assertIn("flux-3.1-video.md", read(REF / "cinematic-orchestration.md"))

    def test_happywan_routes(self):
        for path in (ROOT / "SKILL.md", ROOT / "README.md", REF / "cinematic-orchestration.md"):
            with self.subTest(path=path.name):
                self.assertIn("happywan.md", read(path), path.name)
        header = read(ROOT / "SKILL.md").split("---", 2)[1]
        description = re.search(r"^description: (.+)$", header, re.M)
        self.assertIsNotNone(description)
        for alias in ("HappyWan", "Happy Wan", "HappyWan Prime", "Black Falcon"):
            self.assertIn(alias, description[1])

    def test_happywan_request_examples(self):
        guide = REF / "happywan.md"
        self.assertTrue(guide.is_file())
        blocks = re.findall(r"```json\n(.*?)\n```", read(guide), re.S)
        requests = [json.loads(block) for block in blocks]
        modes = {r["parameters"]["reference_task_type"] for r in requests}
        self.assertEqual(modes, {"auto", "reference", "edit", "extend"})
        for request in requests:
            with self.subTest(model=request["model"], parameters=request["parameters"]):
                self.check_happywan_request(request)

    def check_happywan_request(self, request):
        self.assertIn(request["model"], {"happywan", "happywan-prime", "happywan-prime-us"})
        opts = request["parameters"]
        mode = opts["reference_task_type"]
        self.assertIn(opts["resolution"], {"480P", "720P", "1080P"})
        self.assertIn(opts["duration"], {-1, *range(2, 46)})
        inputs = request["input"]
        self.assertTrue(inputs.get("prompt") or inputs.get("media"))
        types = {asset["type"] for asset in inputs.get("media", [])}
        frames = {"first_frame", "last_frame"}
        refs = {"reference_image", "reference_video", "reference_audio"}
        self.assertTrue(types <= frames or types <= refs)
        if types & frames:
            self.assertEqual(mode, "auto")
        if mode == "reference":
            self.assertTrue(types & refs)
        if mode in {"edit", "extend"}:
            self.assertIn("reference_video", types)
            self.assertEqual(opts["ratio"], "adaptive")
        if mode == "edit":
            self.assertEqual(opts["duration"], -1)
        if mode == "extend":
            self.assertEqual(types, {"reference_video"})
