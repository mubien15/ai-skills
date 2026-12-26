#!/usr/bin/env python3
"""Read-only structural check for the portable skill package produced by Skill Designer."""
import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError:
    sys.exit("ERROR: PyYAML is required for structural validation; install scripts/requirements.txt in an isolated Python environment.")

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*(<[^>\n]+>|[^\s)]+)(?:\s+\"[^\"]*\")?\s*\)")
# Fences may be indented or follow a list marker, as in numbered instructions.
FENCE = re.compile(r"^\s*(?:(?:[-*+]|\d+[.)])\s+)?(`{3,}|~{3,})")
MENTION = re.compile(r"(?<![\w./-])(?:references|scripts|assets)/[\w./-]*\w\.\w+")
# https://agentskills.io/specification
SPEC_FIELDS = {"name", "description", "license", "compatibility", "allowed-tools", "metadata"}
LIMITS = {"description": 1024, "compatibility": 500}
MAX_TEXT = 2_000_000


def read_text(path):
    if path.stat().st_size > MAX_TEXT:
        raise ValueError("text file exceeds the 2 MB checker limit")
    return path.read_text(encoding="utf-8")


class UniqueSafeLoader(yaml.SafeLoader):
    """Use a real, safe YAML parser; reject duplicate or shadowed mapping keys."""

    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        mapping = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            try:
                if key in mapping:
                    raise ValueError(f"duplicate YAML key: {key!r}")
                mapping[key] = self.construct_object(value_node, deep=deep)
            except TypeError as exc:
                raise ValueError("YAML mapping key must be hashable") from exc
        return mapping


def read_mapping(text):
    try:
        fields = yaml.load(text, Loader=UniqueSafeLoader)
    except yaml.YAMLError as exc:
        raise ValueError(f"invalid YAML: {exc}") from exc
    if not isinstance(fields, dict) or not all(isinstance(key, str) for key in fields):
        raise ValueError("expected a YAML mapping with string keys")
    return fields


def frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("SKILL.md must begin with ---")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("missing closing frontmatter ---") from exc
    raw = read_mapping("\n".join(lines[1:end]) + "\n")
    fields = {key: value for key, value in raw.items() if key in SPEC_FIELDS}
    if not {"name", "description"} <= set(fields):
        raise ValueError("both name and description are required")
    for key, value in fields.items():
        if key == "metadata":
            if not isinstance(value, dict) or not all(
                isinstance(k, str) and isinstance(v, str) for k, v in value.items()
            ):
                raise ValueError("metadata must be a mapping from string keys to string values")
        elif not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key}: expected a nonempty string")
    if not NAME.fullmatch(fields["name"]) or len(fields["name"]) > 64:
        raise ValueError("name must use lowercase letters, digits and single hyphens; max 64 chars")
    for key, limit in LIMITS.items():
        if len(fields.get(key, "")) > limit:
            raise ValueError(f"{key} is {len(fields[key])} characters; the limit is {limit}")
    body = "\n".join(lines[end + 1:])
    if not body.strip():
        raise ValueError("skill instructions are empty")
    return fields, body, sorted(set(raw) - SPEC_FIELDS)


def links(text):
    fence = None
    for no, line in enumerate(text.splitlines(), 1):
        m = FENCE.match(line)
        if m:
            token = m.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence:
            continue
        line = re.sub(r"`[^`]*`", "", line)
        for m in LINK.finditer(line):
            yield no, m.group(1).strip("<>")


def check(root):
    errors, warnings = [], []
    if not root.is_dir():
        return ["not a skill directory"], warnings
    # The installer may link the explicitly selected skill directory to its
    # canonical copy. Still reject all symlinked resources inside the package.
    root = root.resolve()
    files = []
    for cur, dirs, names in os.walk(root, followlinks=False):
        for name in dirs[:]:
            p = Path(cur) / name
            if p.is_symlink():
                errors.append(f"{p.relative_to(root)}: symlink is not portable")
                dirs.remove(name)
            elif name in {".git", "__pycache__"}:
                dirs.remove(name)
        for name in names:
            p = Path(cur) / name
            if p.is_symlink() or not p.is_file():
                errors.append(f"{p.relative_to(root)}: symlink or non-regular file")
            else:
                files.append(p)
    skill = root / "SKILL.md"
    if skill not in files:
        errors.append("missing regular SKILL.md")
    else:
        try:
            fields, body, extra = frontmatter(read_text(skill))
            if fields["name"] != root.name:
                errors.append(f"SKILL.md: name must match folder name ({root.name})")
            if len(body.splitlines()) > 500:
                warnings.append("SKILL.md: more than 500 instruction lines; consider focused references")
            if extra:
                warnings.append(f"SKILL.md: host-specific field(s), may be rejected elsewhere: {', '.join(extra)}")
            if re.search("[<>]", fields["description"]):
                warnings.append("SKILL.md: angle brackets in the description are rejected by some hosts")
            for path in sorted(set(MENTION.findall(body))):
                if not (root / path).exists():
                    warnings.append(f"SKILL.md: mentions a file that is not in the package: {path}")
        except (OSError, UnicodeError, ValueError, RuntimeError) as exc:
            errors.append(f"SKILL.md: {exc}")

    for p in files:
        rel = p.relative_to(root)
        if p.suffix.lower() not in {".md", ".json"} and rel.as_posix() != "agents/openai.yaml":
            continue
        try:
            content = read_text(p)
            if rel.as_posix() == "agents/openai.yaml":
                agent = read_mapping(content)
                interface = agent.get("interface")
                if not isinstance(interface, dict):
                    raise ValueError("interface must be a YAML mapping")
                for field in ("display_name", "short_description", "default_prompt"):
                    if field in interface or field != "default_prompt":
                        value = interface.get(field)
                        if not isinstance(value, str) or not value.strip():
                            raise ValueError(f"interface.{field}: expected a nonempty string")
                continue
            if p.suffix.lower() == ".json":
                def invalid_constant(value):
                    raise ValueError(f"non-standard JSON constant: {value}")
                json.loads(content, parse_constant=invalid_constant)
                continue
            for no, target in links(content):
                u = urlsplit(target)
                if u.scheme or u.netloc or not u.path:
                    continue
                decoded = unquote(u.path)
                if Path(decoded).is_absolute():
                    errors.append(f"{rel}:{no}: absolute local link: {target}")
                    continue
                resolved = (p.parent / decoded).resolve()
                try:
                    resolved.relative_to(root)
                except ValueError:
                    errors.append(f"{rel}:{no}: link escapes skill folder: {target}")
                    continue
                if not resolved.exists():
                    errors.append(f"{rel}:{no}: missing local link: {target}")
        except (OSError, UnicodeError, ValueError, RuntimeError) as exc:
            errors.append(f"{rel}: {exc}")
    return sorted(set(errors)), sorted(set(warnings))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_folder", type=Path)
    args = parser.parse_args()
    errors, warnings = check(args.skill_folder)
    for msg in warnings:
        print(f"WARNING: {msg}")
    for msg in errors:
        print(f"ERROR: {msg}", file=sys.stderr)
    if errors:
        print(f"FAIL: {len(errors)} structural error(s), {len(warnings)} warning(s)", file=sys.stderr)
        return 1
    print(f"PASS: portable structural checks ({len(warnings)} warning(s)); behavior not evaluated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
