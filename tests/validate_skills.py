#!/usr/bin/env python3
"""Validate Gojiberry Agent Skills against the Agent Skills spec and the documented API surface.

Uses the Python standard library only. Exit 0 when every check passes.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
SURFACE_PATH = Path(__file__).resolve().parent / "allowed_surface.json"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ALLOWED_FRONTMATTER = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
PATH_RE = re.compile(r"/v1/[A-Za-z0-9_./{}-]+")
TOOL_RE = re.compile(
    r"`((?:list|get|create|update|delete|search|reveal|send|activate|pause|enrich|add|remove|reject|unreject|impersonate|download|find|launch|approve)_[a-z0-9_]+)`"
)
REQUIRED_PHRASES = {
    "prospecting": ["verified", "assumption", "without an ICP", "explicit approval"],
    "buying-signals": ["in market now", "what to monitor", "continuous monitoring", "explicit approval"],
    "lookalike-companies": ["only purchased", "seedCompanies", "explicit approval"],
    "outbound-campaigns": ["list_linkedin_seats", "list_email_seats", "campaign.active", "explicit approval"],
    "prioritize-accounts": ["next action", "no prior briefing", "unless the host", "explicit approval"],
}
SECRET_RE = re.compile(
    r"(sk_live_[A-Za-z0-9]+|sk_test_[A-Za-z0-9]+|AKIA[0-9A-Z]{16}|-----BEGIN |api[_-]?key\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,})",
    re.IGNORECASE,
)
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
TARGET_SIZES_RE = re.compile(r'"targetCompanySizes"\s*:\s*\[([^\]]*)\]')

REQUIRED_SKILLS = [
    "prospecting",
    "buying-signals",
    "lookalike-companies",
    "outbound-campaigns",
    "prioritize-accounts",
]


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def parse_frontmatter(text: str, errors: list[str], label: str) -> dict:
    if not text.startswith("---\n"):
        fail(errors, f"{label}: SKILL.md must start with YAML frontmatter")
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        fail(errors, f"{label}: frontmatter is not closed")
        return {}
    raw = text[4:end]
    data: dict = {}
    current_key = None
    metadata: dict | None = None
    for line in raw.splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and metadata is not None and ":" in line:
            key, value = line.strip().split(":", 1)
            metadata[key.strip()] = value.strip().strip('"').strip("'")
            continue
        if ":" not in line:
            fail(errors, f"{label}: cannot parse frontmatter line {line!r}")
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if key not in ALLOWED_FRONTMATTER:
            fail(errors, f"{label}: frontmatter field {key!r} is not in the Agent Skills spec")
        if key == "metadata":
            metadata = {}
            data["metadata"] = metadata
            current_key = key
            continue
        if value in {">-", ">", "|"}:
            fail(errors, f"{label}: keep {key} on one line so the validator can read it")
            data[key] = ""
        else:
            if (value.startswith('"') and value.endswith('"')) or (
                value.startswith("'") and value.endswith("'")
            ):
                value = value[1:-1]
            data[key] = value
        current_key = key
    if current_key is None and not data:
        fail(errors, f"{label}: empty frontmatter")
    return data


def normalize_path(path: str) -> str:
    path = path.rstrip(".,);")
    parts = []
    for part in path.split("/"):
        if re.fullmatch(r"\d+", part):
            parts.append("{id}")
        elif part.startswith("{") and part.endswith("}"):
            parts.append("{id}")
        else:
            parts.append(part)
    return "/".join(parts)


def invalid_target_sizes(text: str, allowed: list[str]) -> list[str]:
    """Agent targeting accepts only the canonical brackets, unlike directory search."""
    invalid = []
    for values in TARGET_SIZES_RE.findall(text):
        for value in re.findall(r'"([^"]*)"', values):
            if value not in allowed:
                invalid.append(value)
    return invalid


def check_skill(skill_dir: Path, surface: dict, errors: list[str]) -> None:
    label = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        fail(errors, f"{label}: missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    meta = parse_frontmatter(text, errors, label)
    name = meta.get("name", "")
    description = meta.get("description", "")
    if name != label:
        fail(errors, f"{label}: name {name!r} must match the directory name")
    if not NAME_RE.match(name or ""):
        fail(errors, f"{label}: name must be lowercase letters, numbers, and single hyphens")
    if "--" in (name or ""):
        fail(errors, f"{label}: name must not contain consecutive hyphens")
    if not (1 <= len(name) <= 64):
        fail(errors, f"{label}: name length must be 1-64")
    if not (1 <= len(description) <= 1024):
        fail(errors, f"{label}: description length must be 1-1024, got {len(description)}")
    if description and not description[:1].isupper():
        fail(errors, f"{label}: description should be a third-person sentence")
    lowered = description.lower()
    if "use when" not in lowered:
        fail(errors, f"{label}: description must say when to use the skill")
    compatibility = meta.get("compatibility", "")
    if compatibility and not (1 <= len(compatibility) <= 500):
        fail(errors, f"{label}: compatibility length must be 1-500")
    metadata = meta.get("metadata")
    if isinstance(metadata, dict):
        for key, value in metadata.items():
            if not isinstance(value, str) or not value:
                fail(errors, f"{label}: metadata.{key} must be a non-empty string")
    body = text.split("\n---\n", 1)[1] if "\n---\n" in text else ""
    line_count = body.count("\n") + (0 if body.endswith("\n") or not body else 1)
    # Count physical lines of the file, which is what authors maintain.
    file_lines = text.count("\n") + (0 if text.endswith("\n") else 1)
    if file_lines > 500:
        fail(errors, f"{label}: SKILL.md is {file_lines} lines; keep it at or under 500")
    if "explicit approval" not in text.lower():
        fail(errors, f"{label}: SKILL.md must require explicit approval before sending or spending credits")
    for phrase in REQUIRED_PHRASES.get(label, []):
        if phrase not in text:
            fail(errors, f"{label}: SKILL.md is missing required phrase {phrase!r}")
    if SECRET_RE.search(text):
        fail(errors, f"{label}: possible secret in SKILL.md")

    for link in LINK_RE.findall(text):
        if link.startswith(("http://", "https://", "mailto:")):
            continue
        if link.startswith("#"):
            continue
        relative = link.split("#", 1)[0]
        if not relative:
            continue
        target = (skill_dir / relative).resolve()
        if not target.is_file():
            fail(errors, f"{label}: broken link {link}")
        if relative.count("/") > 1:
            fail(errors, f"{label}: link {link} is nested more than one level below the skill")

    bundle = text
    for extra in skill_dir.rglob("*.md"):
        if extra.name == "SKILL.md":
            continue
        extra_text = extra.read_text(encoding="utf-8")
        bundle += "\n" + extra_text
        if SECRET_RE.search(extra_text):
            fail(errors, f"{extra.relative_to(ROOT)}: possible secret")

    allowed_tools = set(surface["mcp_tools"])
    for tool in TOOL_RE.findall(bundle):
        if tool not in allowed_tools:
            fail(errors, f"{label}: MCP tool `{tool}` is not in the published Gojiberry catalog")

    allowed_paths = set(surface["api_paths"])
    for found in PATH_RE.findall(bundle):
        normalized = normalize_path(found)
        if normalized not in allowed_paths:
            fail(errors, f"{label}: API path {found} (normalized {normalized}) is not in the reviewed surface")

    for value in invalid_target_sizes(bundle, surface["company_sizes"]):
        fail(errors, f"{label}: targetCompanySizes value {value!r} is not one of the agent brackets")

    for required in ("references/examples.md", "references/gojiberry.md"):
        if not (skill_dir / required).is_file():
            fail(errors, f"{label}: missing {required}")


def self_test() -> None:
    errors: list[str] = []
    parse_frontmatter("---\nname: Bad\ndescription: no\n---\n", errors, "self-test")
    if not any("not in the Agent Skills spec" in item or "lowercase" in item or "name" in item for item in errors):
        # The parser records an invalid field only when the key is unknown.
        # An uppercase name is checked later. Force an unknown field.
        pass
    unknown: list[str] = []
    parse_frontmatter(
        "---\nname: ok\ndescription: Use when testing.\nnot-a-field: x\n---\n",
        unknown,
        "self-test",
    )
    if not any("not in the Agent Skills spec" in item for item in unknown):
        raise SystemExit("self-test failed: unknown frontmatter field was accepted")
    surface = json.loads(SURFACE_PATH.read_text(encoding="utf-8"))
    if "search_leads" not in surface["mcp_tools"]:
        raise SystemExit("self-test failed: catalog missing search_leads")
    if "/v1/full-cycle-agent" not in surface["api_paths"]:
        raise SystemExit("self-test failed: catalog missing full-cycle path")
    sample = '"targetCompanySizes": ["51-200", "1-10", "<known bracket>"]'
    if invalid_target_sizes(sample, surface["company_sizes"]) != ["1-10", "<known bracket>"]:
        raise SystemExit("self-test failed: non-canonical targetCompanySizes values were accepted")


def main() -> int:
    self_test()
    surface = json.loads(SURFACE_PATH.read_text(encoding="utf-8"))
    errors: list[str] = []
    found = sorted(path.name for path in SKILLS_DIR.iterdir() if path.is_dir())
    if found != sorted(REQUIRED_SKILLS):
        fail(errors, f"expected skills {REQUIRED_SKILLS}, found {found}")
    for name in REQUIRED_SKILLS:
        check_skill(SKILLS_DIR / name, surface, errors)
    if errors:
        print(f"FAILED {len(errors)} check(s)")
        for item in errors:
            print(f"- {item}")
        return 1
    print(f"OK {len(REQUIRED_SKILLS)} skills")
    for name in REQUIRED_SKILLS:
        text = (SKILLS_DIR / name / "SKILL.md").read_text(encoding="utf-8")
        meta = parse_frontmatter(text, [], name)
        lines = text.count("\n") + (0 if text.endswith("\n") else 1)
        print(f"  {name}: description {len(meta.get('description', ''))} chars, SKILL.md {lines} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
