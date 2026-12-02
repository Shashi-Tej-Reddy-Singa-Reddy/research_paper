#!/usr/bin/env python3
"""Build manifest.json: the file list that index.html shows.

GitHub Pages cannot list folders by itself, so the site reads this file.
Run it from the repository root after adding, removing or renaming files:

    python3 build_manifest.py

The GitHub Actions workflow in .github/workflows/pages.yml runs it on every push.
"""
import json
import os
import subprocess
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))

# Website files and system files that should not appear in the listing.
SKIP_DIRS = {".git", ".github", "node_modules", "__pycache__", ".claude"}
SKIP_FILES = {".DS_Store", "Thumbs.db", "index.html", "manifest.json",
              "build_manifest.py", ".nojekyll", ".gitignore"}


def git_dates():
    """Last commit date for every tracked file (one git call, not one per file)."""
    dates = {}
    try:
        out = subprocess.run(
            ["git", "log", "--format=@%cI", "--name-only", "--no-renames"],
            cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return dates
    current = None
    for line in out.splitlines():
        if line.startswith("@"):
            current = line[1:]
        elif line and current and line not in dates:
            dates[line] = current  # git log is newest first
    return dates


def main():
    dates = git_dates()
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if name in SKIP_FILES or name.startswith("~$"):
                continue
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            if "/" not in rel and name.startswith("."):
                continue
            st = os.stat(full)
            modified = dates.get(rel) or datetime.fromtimestamp(
                st.st_mtime, timezone.utc).isoformat(timespec="seconds")
            files.append({"path": rel, "size": st.st_size, "modified": modified})
    manifest = {
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "count": len(files),
        "files": files,
    }
    with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, separators=(",", ":"))
    print(f"manifest.json: {len(files)} files")


if __name__ == "__main__":
    main()
