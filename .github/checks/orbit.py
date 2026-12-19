"""Small, dependency-free checks for Orbit distribution pull requests."""
import json
import os
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

AGENTS = ("codex", "claude-a", "claude-b", "gemini")


def check_task(branch, body):
    owner, _, suffix = branch.partition("/")
    if owner.lower() not in AGENTS:
        return
    match = re.fullmatch(r"([1-9][0-9]*)-[a-z0-9]+(?:-[a-z0-9]+)*", suffix)
    if not match or owner not in AGENTS:
        raise ValueError("Use <agent>/<issue>-<short-name>, e.g. codex/1-team-workflow")
    issue = match.group(1)
    if not re.search(rf"(?im)^[ \t]*Closes #{issue}[ \t]*\r?$", body or ""):
        raise ValueError(f"Add a line to the PR description containing Closes #{issue}")


def check_images(root):
    readme = (root / "README.md").read_text(encoding="utf-8")
    images = re.findall(r"""<img\b[^>]*?\bsrc\s*=\s*["']([^"']+)["']""", readme, re.I)
    images += re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", readme)
    for image in images:
        url = urlsplit(image)
        if url.scheme or url.netloc:
            continue
        path = (root / unquote(url.path)).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file() or not path.stat().st_size:
            raise ValueError("README image missing, empty or outside the repository")


if __name__ == "__main__":
    check_images(Path.cwd())
    if os.environ.get("GITHUB_EVENT_NAME") == "pull_request":
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        pr = event["pull_request"]
        check_task(pr["head"]["ref"], pr.get("body"))
    print("Orbit checks passed.")
