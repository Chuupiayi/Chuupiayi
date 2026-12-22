"""Rewrites every <!--stars:owner/repo-->…<!--/stars--> span in README.md with the repo's live star count."""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

README = Path(__file__).resolve().parents[2] / "README.md"
SPAN = re.compile(r"<!--stars:([\w.-]+/[\w.-]+)-->.*?<!--/stars-->")


def fetch_stars(repo: str) -> int:
    request = urllib.request.Request(f"https://api.github.com/repos/{repo}")
    request.add_header("Accept", "application/vnd.github+json")
    request.add_header("User-Agent", "profile-stars-sync")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return int(json.load(response)["stargazers_count"])


def format_stars(count: int) -> str:
    return f"★ {count:,}" if count > 0 else "—"


def main() -> None:
    text = README.read_text(encoding="utf-8")
    repos = sorted(set(SPAN.findall(text)))
    if not repos:
        sys.exit(f"{README}: no stars spans found")
    counts = {repo: fetch_stars(repo) for repo in repos}
    updated = SPAN.sub(
        lambda m: f"<!--stars:{m[1]}-->{format_stars(counts[m[1]])}<!--/stars-->",
        text,
    )
    README.write_text(updated, encoding="utf-8", newline="\n")
    for repo, count in counts.items():
        print(f"{repo}: {count}")


if __name__ == "__main__":
    main()
