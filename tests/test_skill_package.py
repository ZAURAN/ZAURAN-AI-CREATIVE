"""Guard the public skill set and the installation instructions."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "zauran-ai-creative", "zauran-story-engine", "zauran-character-forge",
    "zauran-scene-director", "zauran-context-guard", "zauran-voice-director",
}


class SkillPackageTests(unittest.TestCase):
    def test_public_entries_match_readme(self):
        entries = [ROOT / "SKILL.md", *ROOT.glob("zauran-*/SKILL.md"),
                   *ROOT.glob("skills/zauran-*/SKILL.md")]
        names = [re.search(r"^name: (.+)$", p.read_text(encoding="utf-8"), re.M)[1]
                 for p in entries]
        self.assertCountEqual(EXPECTED, names)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertCountEqual(EXPECTED, re.findall(r"^\| \*\*(zauran-[\w-]+)\*\*", readme, re.M))

    def test_both_installers_include_all_skills(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for shell in ("powershell", "bash"):
            with self.subTest(shell=shell):
                block = readme.split("```" + shell + "\n")[-1].split("```")[0]
                for name in sorted(EXPECTED):
                    self.assertIn(name, block)
                self.assertIn("skills/zauran-voice-director", block)

    def test_skill_links_and_test_directories_exist(self):
        for page in [ROOT / "README.md", ROOT / "SKILL.md", *ROOT.glob("zauran-*/SKILL.md"),
                     *ROOT.glob("skills/zauran-*/SKILL.md")]:
            for link in re.findall(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)", page.read_text(encoding="utf-8")):
                if "://" not in link:
                    self.assertTrue((page.parent / link).is_file(), f"{page}: {link}")
        ci = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        for directory in re.findall(r"unittest discover -s (\S+)", ci):
            self.assertTrue((ROOT / directory).is_dir(), directory)
