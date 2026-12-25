#!/usr/bin/env python3
"""Structural and privacy checks for this skills repository (stdlib only).

Run from anywhere: python3 scripts/validate_repo.py
Exits non-zero when any check fails.
"""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
errors = []
MAX_DESCRIPTION = 260


def fail(path, message):
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def tracked_text_files():
    skip_dirs = {".git", "node_modules"}
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if skip_dirs.intersection(path.relative_to(ROOT).parts):
            continue
        yield path


def parse_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if match is None:
        fail(path, "missing YAML frontmatter")
        return None
    block = match.group(1)
    name = re.search(r"^name:\s*(.+?)\s*$", block, re.M)
    description = re.search(r"^description:\s*(.*)$", block, re.M)
    if name is None:
        fail(path, "frontmatter lacks name")
    if description is None:
        fail(path, "frontmatter lacks description")
        return None
    if description.group(1).strip() in {"", ">-", ">", "|", "|-"}:
        # Folded/literal block: require an indented continuation line.
        tail = block[description.end():]
        if not re.match(r"\n\s+\S", tail):
            fail(path, "description is empty")
    folded = " ".join(part.strip() for part in block[description.start():].splitlines()[1:]
                      if part.startswith(" "))
    text = folded or description.group(1).strip()
    if len(text) > MAX_DESCRIPTION:
        fail(path, f"description has {len(text)} characters; keep it under {MAX_DESCRIPTION} "
                   "(skill listings share one description budget; move rules into the body)")
    return name.group(1).strip("\"'") if name else None


def check_skills():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    for skill_dir in skill_dirs:
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            fail(skill_dir / "SKILL.md", "missing")
            continue
        name = parse_frontmatter(skill_file)
        if name is not None and name != skill_dir.name:
            fail(skill_file, f"name '{name}' != directory '{skill_dir.name}'")
        if f"skills/{skill_dir.name}/SKILL.md" not in readme:
            fail(ROOT / "README.md", f"does not list skill '{skill_dir.name}'")
        install = f"--skill {skill_dir.name} --global"
        if install not in readme:
            fail(ROOT / "README.md", f"lacks install command for '{skill_dir.name}'")
    known = {p.name for p in skill_dirs}
    for listed in re.findall(r"\(skills/([^/)]+)/SKILL\.md\)", readme):
        if listed not in known:
            fail(ROOT / "README.md", f"lists nonexistent skill '{listed}'")


def check_evals():
    for path in SKILLS.glob("*/evals.json"):
        check_eval_json(path, path.parent.name)
    for path in SKILLS.glob("*/evals/evals.json"):
        check_eval_json(path, path.parent.parent.name)
    for case in SKILLS.glob("*/evals/*/case.yaml"):
        case_dir = case.parent
        if not (case_dir / "prompt.md").is_file():
            fail(case, "case has no prompt.md")
        graders = list((case_dir / "graders").glob("*.md"))
        if not graders:
            fail(case, "case has no graders/*.md")
        text = case.read_text(encoding="utf-8")
        script = re.search(r"^\s*scaffold_script:\s*(\S+)", text, re.M)
        if script and not (case_dir / script.group(1)).is_file():
            fail(case, f"scaffold_script '{script.group(1)}' not found")


def check_eval_json(path, skill):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(path, f"invalid JSON: {exc}")
        return
    if data.get("skill_name") != skill:
        fail(path, f"skill_name '{data.get('skill_name')}' != '{skill}'")
    evals = data.get("evals")
    if not isinstance(evals, list) or not evals:
        fail(path, "evals must be a non-empty list")
        return
    seen = set()
    for item in evals:
        ident = item.get("id")
        if ident in seen:
            fail(path, f"duplicate eval id {ident}")
        seen.add(ident)
        for key in ("prompt", "expected_output"):
            if not str(item.get(key, "")).strip():
                fail(path, f"eval {ident} lacks {key}")
        for rel in item.get("files", []):
            if not (path.parent / rel).exists() and not (ROOT / rel).exists():
                fail(path, f"eval {ident} references missing file '{rel}'")


LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def check_links():
    for path in tracked_text_files():
        if path.suffix != ".md":
            continue
        in_fence = False
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
            if in_fence:
                continue
            for target in LINK.findall(line):
                if re.match(r"[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                    continue
                relative = unquote(target.split("#", 1)[0])
                if relative and not (path.parent / relative).exists():
                    fail(path, f"line {number}: broken link '{target}'")


PRIVATE_PATTERNS = [
    (re.compile(r"(?<![\w.])/(?:home|Users)/(?!<|\$|\{|user\b|you\b|name\b|example\b)[A-Za-z][\w.-]*/"), "absolute personal home path"),
    (re.compile(r"\b(?:10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2})\b"), "private network address"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key block"),
    (re.compile(r"[\w.+-]+@(?!example\.(?:com|org|net)\b)[\w-]+\.[A-Za-z]{2,}"), "email address"),
]
# Allowlisted literal matches (public contact data intentionally in the repo).
PRIVATE_ALLOW = set()


def check_privacy():
    for path in tracked_text_files():
        if path.suffix not in {".md", ".json", ".yaml", ".yml", ".sh", ".py", ".toml", ".txt"}:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for pattern, label in PRIVATE_PATTERNS:
                for match in pattern.finditer(line):
                    if match.group(0) in PRIVATE_ALLOW:
                        continue
                    fail(path, f"line {number}: possible {label}: '{match.group(0)}'")


# Backticked kebab-case words in skills that are not skill names (tools, CSS
# properties, flags, example identifiers). Add here only after confirming the
# word is not meant to be a skill.
NON_SKILL_TOKENS = {
    "aarch64-unknown-linux-gnu", "agent-workspace-linux", "aria-describedby",
    "aria-live",
    "cargo-zigbuild", "computer-use-linux", "continue-on-error", "data-label",
    "dbus-run-session", "font-display", "kit-go", "kscreen-doctor", "omarchy-apple-dev",
    "data-sveltekit-noscroll", "data-sveltekit-reset",
    "payment-service", "pending-legal", "pkg-config", "prefers-color-scheme", "svelte-check",
    "prefers-reduced-motion", "react-native-screens", "scroll-region",
    "wl-copy", "xdg-desktop-portal",
}
SKILL_TOKEN = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`")


def deprecated_skills():
    found = set()
    for skill_file in SKILLS.glob("*/SKILL.md"):
        match = re.search(r"^description:\s*>-?\n\s+Deprecated\b", skill_file.read_text(encoding="utf-8"), re.M)
        if match:
            found.add(skill_file.parent.name)
    return found


def check_skill_references():
    known = {p.name for p in SKILLS.iterdir() if p.is_dir()}
    deprecated = deprecated_skills()
    for path in sorted(SKILLS.glob("*/SKILL.md")) + sorted(SKILLS.glob("*/references/*.md")):
        owner = path.relative_to(SKILLS).parts[0]
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for name in SKILL_TOKEN.findall(line):
                if name in NON_SKILL_TOKENS:
                    continue
                if name not in known:
                    fail(path, f"line {number}: `{name}` is not a skill in this repository; "
                               "fix the name, or add it to NON_SKILL_TOKENS if it is not a skill")
                elif name in deprecated and owner not in deprecated and "deprecated" not in line.lower():
                    fail(path, f"line {number}: refers to deprecated skill `{name}`; "
                               "use its replacement (see docs/deprecations.md)")


# Generic design skills must not ship a house palette. Named opt-in styles such
# as control-room-design may. One measured example (a single hex in prose) is
# not a palette.
GENERIC_DESIGN_SKILLS = (
    "design-system-definition",
    "reference-driven-design",
    "interface-redesign",
    "user-experience-design",
    "html-deck",
)
NEW_PRODUCT_SKILLS = (
    "design-system-definition",
    "reference-driven-design",
)
NEW_PRODUCT_MARKERS = (
    "existing brand",
    "Dribbble",
    "Pinterest",
    "at least two distinct directions",
)
CONTROL_ROOM_PALETTE = frozenset({
    "172338",
    "241c19",
    "33251b",
    "f2c230",
    "315582",
    "6fc3ff",
    "21180d",
})
HEX_COLOR = re.compile(r"#([0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b")
TOKEN_HEX = re.compile(r"--[A-Za-z0-9-]+:\s*#[0-9A-Fa-f]{3,8}\b")
DEFAULT_FONT = re.compile(r'Inter,\s*"Segoe UI"')
PALETTE_HEX_LIMIT = 4
TEXT_SUFFIXES = {".md", ".json", ".css", ".yaml", ".yml"}


def normalized_hex(value):
    text = value.lower()
    if len(text) == 3:
        expanded = []
        for character in text:
            expanded.append(character)
            expanded.append(character)
        return "".join(expanded)
    if len(text) == 8:
        return text[:6]
    return text


def generic_palette_issues(text):
    issues = []
    found = []
    for match in HEX_COLOR.finditer(text):
        found.append(normalized_hex(match.group(1)))
    reported = set()
    for value in found:
        if value in CONTROL_ROOM_PALETTE and value not in reported:
            issues.append(f"control-room palette color #{value}")
            reported.add(value)
    distinct = set(found)
    if len(distinct) >= PALETTE_HEX_LIMIT:
        issues.append(f"prescribed palette ({len(distinct)} distinct hex colors)")
    if TOKEN_HEX.search(text):
        issues.append("hex color assigned to a design token")
    if DEFAULT_FONT.search(text):
        issues.append('default font stack Inter, "Segoe UI"')
    return issues


def new_product_rule_issues(text):
    issues = []
    for marker in NEW_PRODUCT_MARKERS:
        if marker not in text:
            issues.append(f"missing new-product rule {marker!r}")
    if "choose a sensible default" in text:
        issues.append("still tells the agent to choose a sensible default")
    if "it governs this one too" in text:
        issues.append("still lets another surface govern without an existing brand")
    return issues


def assert_design_default_detector():
    script = ROOT / "scripts" / "validate_repo.py"
    palette = "\n".join([
        "--canvas: #172338;",
        "--panel: #241c19;",
        "--accent: #f2c230;",
        "--cyan: #6fc3ff;",
    ])
    if not generic_palette_issues(palette):
        fail(script, "detector missed a hardcoded default palette")
    example = "1px #E4E4E7 dividers instead of card shadows"
    if generic_palette_issues(example):
        fail(script, "detector flagged a single measurement example")
    if not new_product_rule_issues("Research Dribbble before choosing."):
        fail(script, "detector accepted text with no new-product rule")
    complete = (
        "existing brand. Dribbble. Pinterest. "
        "at least two distinct directions."
    )
    if new_product_rule_issues(complete):
        fail(script, "detector rejected a complete new-product rule")


def check_generic_design_defaults():
    assert_design_default_detector()
    for skill in GENERIC_DESIGN_SKILLS:
        skill_dir = SKILLS / skill
        for path in sorted(skill_dir.rglob("*")):
            if not path.is_file():
                continue
            if path.suffix not in TEXT_SUFFIXES:
                continue
            text = path.read_text(encoding="utf-8")
            for issue in generic_palette_issues(text):
                fail(path, issue)
    for skill in NEW_PRODUCT_SKILLS:
        path = SKILLS / skill / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        for issue in new_product_rule_issues(text):
            fail(path, issue)


def main():
    check_skills()
    check_evals()
    check_links()
    check_privacy()
    check_skill_references()
    check_generic_design_defaults()
    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} problem(s) found")
        return 1
    print("repository checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
