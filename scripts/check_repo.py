"""Repo rules that `claude plugin validate` doesn't cover. Run from the repo root."""
import pathlib
import re
import sys

PLUGIN = pathlib.Path("plugins/app-security-check")
READ_ONLY = {"Read", "Grep", "Glob"}
errors = []


def field(text, name):
    match = re.search(rf"^{name}:[ \t]*(.+)$", text, re.M)
    return match.group(1).strip() if match else None


reviewers = set((PLUGIN / "agents").glob("*.md")) | set(pathlib.Path("plugins").glob("*/agents/*-reviewer.md"))
for agent in sorted(reviewers):
    tools = field(agent.read_text(encoding="utf-8").split("---")[1], "tools")
    names = {t.strip() for t in (tools or "").split(",") if t.strip()}
    if not names or not names <= READ_ONLY:
        errors.append(f"{agent}: tools must be only Read, Grep, Glob (found: {tools})")

for path in sorted(pathlib.Path("plugins/ui-animation/animations").glob("*.html")):
    text = path.read_text(encoding="utf-8")
    for name in ("Title", "Group", "Summary", "Use for", "Avoid for", "Look for", "Timing"):
        if not field(text, name):
            errors.append(f"{path}: {name} line is missing")

prefixes = {}
checks = sorted((PLUGIN / "skills").glob("check-*"))
for folder in checks:
    path = folder / "SKILL.md"
    if not path.is_file():
        errors.append(f"{folder}: SKILL.md is missing")
        continue
    text = path.read_text(encoding="utf-8")
    if field(text, "name") != folder.name:
        errors.append(f"{path}: name must be {folder.name}")
    if not re.search(r"^# \S", text, re.M):
        errors.append(f"{path}: title is missing")
    if not field(text, "Summary"):
        errors.append(f"{path}: Summary line is missing")
    if "CHANGE-ME" in text:
        errors.append(f"{path}: template text is still there")
    prefix = re.search(r"^Finding prefix: `([A-Z]+)`", text, re.M)
    if not prefix:
        errors.append(f"{path}: Finding prefix is missing")
    elif prefix.group(1) in prefixes:
        errors.append(f"{path}: prefix {prefix.group(1)} is used by {prefixes[prefix.group(1)]}")
    else:
        prefixes[prefix.group(1)] = folder.name

if not checks:
    errors.append("no check-* skills found")
if errors:
    sys.exit("\n".join(errors))
print(f"OK: {len(checks)} checks, reviewer agents are read-only")
