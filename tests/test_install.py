"""Ensure the independently installed skill contains its instructions and examples."""
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/galgame-port"


class InstalledGuide(unittest.TestCase):
    def test_one_entry_and_self_contained_links(self):
        self.assertEqual(list((ROOT / "skills").rglob("SKILL.md")), [SKILL / "SKILL.md"])
        for page in SKILL.rglob("*.md"):
            text = page.read_text(encoding="utf8")
            for dest in re.findall(r"\]\(([^)]+)\)", text):
                if dest.startswith(("http://", "https://")):
                    continue
                name, _, anchor = unquote(dest).partition("#")
                path = (page.parent / name).resolve() if name else page
                with self.subTest(page=page.name, dest=dest):
                    self.assertTrue(path.is_relative_to(SKILL) and path.is_file(), path)
                    if anchor:
                        body = path.read_text(encoding="utf8")
                        self.assertTrue(f'id="{anchor}"' in body or f"# {anchor}\n" in body)

    def test_case_commands_use_installed_files(self):
        for page in (SKILL / "references").glob("*/cases/*.md"):
            for command in re.findall(r"^python (.+)$", page.read_text(encoding="utf8"), re.M):
                with self.subTest(page=page.name, command=command):
                    script, *args = command.split()
                    self.assertTrue((SKILL / script).is_file(), script)
                    for arg in args:
                        if arg.endswith(".json") and "/" in arg:
                            self.assertTrue((SKILL / arg).is_file(), arg)
