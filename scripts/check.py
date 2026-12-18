#!/usr/bin/env python3
"""Check local links, skill metadata, standalone references and generated guidance."""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
errors = []


def fail(path, message):
    errors.append(str(path.relative_to(ROOT)) + ": " + message)


for path in sorted(ROOT.rglob("*.md")):
    if ".git" in path.parts:
        continue
    text = path.read_text(encoding="utf-8")
    skill_root = next((parent for parent in path.parents if parent.parent == SKILLS), None)
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        resolved = (path.parent / unquote(parsed.path)).resolve()
        if not resolved.is_relative_to(ROOT):
            fail(path, "reference escapes the repository: " + target)
        elif not resolved.exists():
            fail(path, "missing reference: " + target)
        if skill_root and not resolved.is_relative_to(skill_root):
            fail(path, "runtime reference escapes the standalone skill: " + target)

skill_files = sorted(SKILLS.glob("*/SKILL.md"))
if not skill_files:
    errors.append("No installable skills found.")
if (ROOT / "SKILL.md").exists():
    errors.append("A root SKILL.md can shadow discovery of the specialist skills.")

for path in skill_files:
    text = path.read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not frontmatter:
        fail(path, "missing YAML frontmatter")
        continue
    values = {}
    for line in frontmatter.group(1).splitlines():
        if not line.strip():
            continue
        if ": " not in line:
            fail(path, "use the repository's single-line name/description convention")
            continue
        key, value = line.split(": ", 1)
        if key in values:
            fail(path, "duplicate frontmatter key: " + key)
        values[key] = value
    if set(values) != {"name", "description", "license"} or values.get("license") != "MIT":
        fail(path, "frontmatter must contain name, description and the MIT license")
    name = values.get("name", "")
    if name != path.parent.name or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        fail(path, "invalid or mismatched skill name")
    if not 1 <= len(values.get("description", "")) <= 1024:
        fail(path, "description must be 1 to 1024 characters")
    metadata = path.parent / "agents/openai.yaml"
    if not metadata.is_file():
        fail(path, "missing agent UI metadata")
    elif "$" + name not in metadata.read_text(encoding="utf-8"):
        fail(metadata, "default prompt must name the skill")

result = subprocess.run([sys.executable, str(ROOT / "scripts/build-assistant.py"), "--check"], capture_output=True, text=True)
if result.returncode:
    errors.append(result.stdout + result.stderr)
if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked {len(skill_files)} skills, local Markdown links, standalone references and generated guidance.")
