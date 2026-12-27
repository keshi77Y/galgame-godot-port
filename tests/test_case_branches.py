"""Check navigation and exercise updates against a temporary, local Git remote."""
import subprocess
import tempfile
import unittest
from pathlib import Path, PureWindowsPath
from unittest.mock import patch

from tools import case_branches as cases


class CasePages(unittest.TestCase):
    def test_windows_navigation_uses_url_separators(self):
        win = PureWindowsPath("skills/galgame-godot-port")
        with patch.object(cases, "SKILL", win):
            page = cases.render(win / "references/sample.md", "# Sample")
        self.assertIn("](skills/galgame-godot-port/SKILL.md)", page)

    def test_guides_are_available_without_switching_branches(self):
        for key, page in cases.pages().items():
            with self.subTest(key=key):
                self.assertIn(cases.REPO + "/tree/main", page)
                self.assertNotIn("](../", page)
                self.assertNotIn("<!-- case:", page)
                self.assertIn("$galgame-godot-port", page)

    def test_only_home_changes_and_independent_edits_stop_publication(self):
        with tempfile.TemporaryDirectory() as folder:
            repo = Path(folder) / "local"
            remote = Path(folder) / "origin.git"
            subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True)
            subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
            with patch.object(cases, "ROOT", repo):
                git = cases.git
                git("config", "user.name", "Fixture")
                git("config", "user.email", "fixture@example.invalid")
                git("remote", "add", "origin", str(remote))
                (repo / "README.md").write_text("Index\n", encoding="utf8")
                (repo / "shared").write_text("Common rules\n", encoding="utf8")
                git("add", ".")
                git("commit", "-qm", "Initial")
                git("push", "-qu", "origin", "main")
                pages = {"demo": "Example\n"}
                cases.publish(pages)
                branch = "origin/case/demo"
                first = git("rev-parse", branch)
                cases.publish(pages)
                self.assertEqual(first, git("rev-parse", branch))
                (repo / "shared").write_text("New shared rule\n", encoding="utf8")
                git("commit", "-qam", "Update rules")
                git("push", "-q", "origin", "main")
                cases.publish(pages)
                git("merge-base", "--is-ancestor", first, branch)
                self.assertEqual(git("diff", "--name-only", "main", branch), "README.md")
                self.assertEqual(git("show", branch + ":README.md"), "Example")
                git("checkout", "-qb", "manual", branch)
                (repo / "shared").write_text("Independent edit\n", encoding="utf8")
                git("commit", "-qam", "Independent work")
                git("push", "-q", "origin", "HEAD:refs/heads/case/demo")
                git("checkout", "-q", "main")
                with self.assertRaisesRegex(ValueError, "independent changes"):
                    cases.publish(pages)
                self.assertEqual(git("show", branch + ":shared"), "Independent edit")
