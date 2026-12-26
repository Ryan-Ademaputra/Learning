#!/usr/bin/env python3
"""
Automatically detects module progress inside Machine-Learning/ and updates:
  1. Machine-Learning/README.md (between AUTO-PROGRESS markers)
  2. README.md (between AUTO-SUMMARY markers)

Status rules per module (matched by NN-* folder prefix inside Machine-Learning/):
  - Completed   : Folder exists and has a `.done` file OR its README.md contains
                  `Status: Completed` / `Status: Done` / `[completed]` (case-insensitive).
  - In Progress : Folder exists and contains at least one `.py` or `.ipynb` file.
  - Planned     : Folder does not exist yet or contains no code/notebook files.
"""

from __future__ import annotations

from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
ML_DIR = REPO_ROOT / "Machine-Learning"
ML_README = ML_DIR / "README.md"
ROOT_README = REPO_ROOT / "README.md"

MODULES: list[tuple[str, str]] = [
    ("01", "Python Fundamentals"),
    ("02", "Core Python Data Structures"),
    ("03", "Advanced Python Programming"),
    ("04", "Development Tools & Environment"),
    ("05", "Mathematics for Machine Learning"),
    ("06", "NumPy for Numerical Computing"),
    ("07", "Pandas for Data Manipulation"),
    ("08", "Data Visualization"),
    ("09", "Data Preprocessing & Feature Engineering"),
    ("10", "Machine Learning Fundamentals"),
    ("11", "Scikit-learn for Machine Learning"),
    ("12", "Supervised Learning Algorithms"),
    ("13", "Unsupervised Learning Algorithms"),
    ("14", "Model Evaluation & Optimization"),
    ("15", "Natural Language Processing (NLP)"),
    ("16", "Computer Vision with Python"),
    ("17", "Generative AI & LLMs with Python"),
    ("18", "MLOps & Model Deployment"),
    ("19", "End-to-End Machine Learning Projects"),
    ("20", "Career & Interview Preparation"),
]

CODE_EXTENSIONS = {".py", ".ipynb"}
COMPLETED_RE = re.compile(
    r"(^|\b)(status\s*:\s*(completed|done)|\[completed\]|\[done\])($|\b)",
    re.IGNORECASE | re.MULTILINE,
)


def find_module_dir(ml_dir: Path, num: str) -> Path | None:
    if not ml_dir.is_dir():
        return None
    prefix = f"{num}-"
    matches = sorted(
        p for p in ml_dir.iterdir()
        if p.is_dir() and p.name.startswith(prefix)
    )
    return matches[0] if matches else None


def has_code_files(folder: Path) -> bool:
    for path in folder.rglob("*"):
        if path.is_file() and path.suffix.lower() in CODE_EXTENSIONS:
            if "__pycache__" not in path.parts and ".ipynb_checkpoints" not in path.parts:
                return True
    return False


def is_marked_completed(folder: Path) -> bool:
    if (folder / ".done").exists():
        return True
    readme = folder / "README.md"
    if readme.is_file():
        try:
            text = readme.read_text(encoding="utf-8", errors="ignore")
            if COMPLETED_RE.search(text):
                return True
        except OSError:
            pass
    return False


def detect_module_status(ml_dir: Path, num: str, title: str) -> tuple[str, str, str]:
    folder = find_module_dir(ml_dir, num)
    if folder is None:
        return num, title, "Planned"

    display_name = f"`{folder.name}`"
    if is_marked_completed(folder):
        return num, display_name, "Completed"
    if has_code_files(folder):
        return num, display_name, "In Progress"
    return num, display_name, "Planned"


def replace_section(content: str, start_marker: str, end_marker: str, replacement: str) -> str:
    pattern = re.compile(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        re.DOTALL,
    )
    new_block = f"{start_marker}\n{replacement}\n{end_marker}"
    if not pattern.search(content):
        raise ValueError(f"Markers {start_marker} / {end_marker} not found.")
    return pattern.sub(lambda _: new_block, content, count=1)


def update_readmes(ml_dir: Path = ML_DIR, ml_readme: Path = ML_README, root_readme: Path = ROOT_README) -> bool:
    rows = [detect_module_status(ml_dir, num, title) for num, title in MODULES]

    completed = [r for r in rows if r[2] == "Completed"]
    in_progress = [r for r in rows if r[2] == "In Progress"]
    planned = [r for r in rows if r[2] == "Planned"]

    total = len(rows)
    summary_line = (
        f"**Progress:** {len(completed)}/{total} completed · "
        f"{len(in_progress)} in progress · {len(planned)} planned"
    )

    table_lines = [
        summary_line,
        "",
        "| # | Module | Status |",
        "|---|---|---|",
    ]
    for num, name, status in rows:
        table_lines.append(f"| {num} | {name} | {status} |")
    ml_block = "\n".join(table_lines)

    if len(completed) == total:
        track_status = f"Completed ({total}/{total})"
    elif in_progress:
        active_names = ", ".join(r[1].strip("`") for r in in_progress)
        track_status = f"In Progress ({len(completed)}/{total} completed · active: `{active_names}`)"
    elif completed:
        track_status = f"In Progress ({len(completed)}/{total} completed)"
    else:
        track_status = f"Planned (0/{total})"

    root_block = "\n".join([
        "| Track | Status | Modules |",
        "|---|---|---|",
        f"| `Machine-Learning/` | {track_status} | {len(completed)} completed, {len(in_progress)} in progress, {len(planned)} planned |",
    ])

    changed = False

    if ml_readme.is_file():
        old_ml = ml_readme.read_text(encoding="utf-8")
        new_ml = replace_section(
            old_ml,
            "<!-- AUTO-PROGRESS:START -->",
            "<!-- AUTO-PROGRESS:END -->",
            ml_block,
        )
        if new_ml != old_ml:
            ml_readme.write_text(new_ml, encoding="utf-8")
            changed = True

    if root_readme.is_file():
        old_root = root_readme.read_text(encoding="utf-8")
        new_root = replace_section(
            old_root,
            "<!-- AUTO-SUMMARY:START -->",
            "<!-- AUTO-SUMMARY:END -->",
            root_block,
        )
        if new_root != old_root:
            root_readme.write_text(new_root, encoding="utf-8")
            changed = True

    return changed


def main() -> int:
    changed = update_readmes()
    print("README progress updated." if changed else "README progress already up to date.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
