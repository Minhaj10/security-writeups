#!/usr/bin/env python3
"""One click: collect commands from every room note into cheatsheet.md, then push to GitHub.

Usage (from Terminal):  python3 save.py "optional commit message"
Add --no-push to only update the cheatsheet.
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTES = ROOT / "learning-notes"
CHEAT = ROOT / "cheatsheet.md"
START, END = "<!-- AUTO-COMMANDS:START -->", "<!-- AUTO-COMMANDS:END -->"

def table_rows(text):
    m = re.search(r"^## Commands and tools\s*$(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        return []
    rows = []
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line.startswith("|") or re.match(r"^\|[\s\-:|]+\|$", line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        cells += [""] * (3 - len(cells))
        cmd, what, ex = cells[:3]
        if not cmd or cmd.lower().startswith("command"):
            continue
        rows.append((cmd, what, ex))
    return rows

def build():
    seen, sections = set(), []
    for note in sorted(NOTES.glob("*.md")):
        if note.name.lower() == "readme.md":
            continue
        rows = [r for r in table_rows(note.read_text(encoding="utf-8")) if r[0].lower() not in seen]
        if not rows:
            continue
        seen.update(r[0].lower() for r in rows)
        lines = [f"### From [[{note.stem}]]", "", "| Command / tool | What it does | Example |", "|---|---|---|"]
        lines += [f"| `{c}` | {w} | {('`'+e+'`') if e else ''} |" for c, w, e in rows]
        sections.append("\n".join(lines))
    body = "\n\n".join(sections) if sections else "_No commands yet._"
    block = f"{START}\n## Commands from my room notes (auto-updated)\n\n{body}\n{END}"
    text = CHEAT.read_text(encoding="utf-8") if CHEAT.exists() else "# Cheat Sheet\n"
    if START in text and END in text:
        text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    CHEAT.write_text(text, encoding="utf-8")
    return len(seen)

def main():
    args = [a for a in sys.argv[1:] if a != "--no-push"]
    n = build()
    print(f"Cheatsheet updated: {n} commands.")
    if "--no-push" in sys.argv:
        return
    msg = args[0] if args else "Update notes and cheatsheet"
    subprocess.run(["git", "add", "."], cwd=ROOT, check=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode == 0:
        print("Nothing new to push.")
        return
    subprocess.run(["git", "commit", "-m", msg], cwd=ROOT, check=True)
    subprocess.run(["git", "push"], cwd=ROOT, check=True)
    print("Pushed to GitHub.")

if __name__ == "__main__":
    main()
