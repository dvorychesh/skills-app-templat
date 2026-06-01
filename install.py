#!/usr/bin/env python3
"""
התקנת Claude Skills
מריץ: python install.py
"""

import os
import sys
import shutil
from pathlib import Path


def find_claude_dir() -> Path:
    if sys.platform == "win32":
        # Windows — AppData\Roaming\Claude
        appdata = os.environ.get("APPDATA", "")
        candidate = Path(appdata) / "Claude"
        if candidate.exists():
            return candidate
        # fallback: ~/.claude
        return Path.home() / ".claude"
    else:
        # Mac / Linux
        return Path.home() / ".claude"


def install():
    here = Path(__file__).parent
    claude_dir = find_claude_dir()

    skills_src    = here / "skills"
    templates_src = here / "templates"

    skills_dst    = claude_dir / "skills"
    templates_dst = claude_dir / "templates"

    skills_dst.mkdir(parents=True, exist_ok=True)
    templates_dst.mkdir(parents=True, exist_ok=True)

    installed = []

    for src_file in skills_src.glob("*.md"):
        dst = skills_dst / src_file.name
        shutil.copy2(src_file, dst)
        installed.append(f"  ✅ skills/{src_file.name} → {dst}")

    for src_file in templates_src.glob("*.md"):
        dst = templates_dst / src_file.name
        shutil.copy2(src_file, dst)
        installed.append(f"  ✅ templates/{src_file.name} → {dst}")

    if not installed:
        print("❌ לא נמצאו קבצים להתקנה.")
        return

    print(f"\nהותקן בהצלחה ב: {claude_dir}\n")
    for line in installed:
        print(line)

    print("""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ ההתקנה הושלמה!

פקודות זמינות ב-Claude Code:
  /dev-workflow          — פרויקט חדש (Blueprint)
  /dev-workflow qa       — QA לפני build
  /dev-workflow phase    — מצב שלב נוכחי
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")


if __name__ == "__main__":
    install()
