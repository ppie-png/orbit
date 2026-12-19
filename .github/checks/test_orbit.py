from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from orbit import check_images, check_task


class OrbitChecks(unittest.TestCase):
    def test_agent_branches(self):
        for agent in ("codex", "claude-a", "claude-b", "gemini"):
            check_task(agent + "/12-setup-ui", "Summary\r\nCloses #12\r\n")

    def test_malformed_branches(self):
        for name in ("claude-a/work", "claude-b/0-foo", "gemini/4-UI", "codex/2-", "Codex/2-test"):
            with self.assertRaises(ValueError):
                check_task(name, "Closes #2")

    def test_missing_or_mismatched_issue(self):
        for body in (None, "Closes #10", "Example Closes #1"):
            with self.assertRaises(ValueError):
                check_task("codex/1-team-workflow", body)

    def test_all_sessions_require_a_reference(self):
        for prefix in ("claude-a", "claude-b", "codex", "gemini"):
            with self.assertRaises(ValueError):
                check_task(prefix + "/15-test", "Closes #14")

    def test_regular_contributor(self):
        check_task("docs/quick-start", None)

    def test_readme_images(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            doc = root / "README.md"
            doc.write_text('<img src="logo.jpg"> ![link](https://example.org/a.jpg)')
            with self.assertRaises(ValueError):
                check_images(root)
            (root / "logo.jpg").write_bytes(b"test")
            check_images(root)
            doc.write_text("![banner](missing.jpg)")
            with self.assertRaises(ValueError):
                check_images(root)

    def test_outside_image(self):
        with TemporaryDirectory() as folder:
            root = Path(folder) / "repo"
            root.mkdir()
            (root.parent / "other.jpg").write_bytes(b"example")
            (root / "README.md").write_text("![outside](../other.jpg)")
            with self.assertRaises(ValueError):
                check_images(root)
