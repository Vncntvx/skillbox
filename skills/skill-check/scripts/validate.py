#!/usr/bin/env python3
"""Validate skill directories against the Agent Skills specification.

The checker reads YAML frontmatter with a small built-in parser, so it needs
Python 3.9+ but no third-party packages. It reports errors, warnings, and
notes; errors mean the skill does not match the specification.

Usage:
    python3 validate.py skills/my-skill
    python3 validate.py skills/
    python3 validate.py --strict --json skills/my-skill
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SPEC_URL = "https://agentskills.io/specification"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
KNOWN_FIELDS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
}
PLACEHOLDER_RE = re.compile(
    r"(?i)\b(?:todo|tbd|placeholder|lorem ipsum|what this skill does|describe (?:what|the))\b"
    r"|待补充|待完善|示例描述"
)
TRIGGER_RE = re.compile(
    r"(?i)\b(?:use (?:this skill )?(?:when|for)|when to use|whenever|trigger(?:ed)?(?: by| with| on)?)\b"
    r"|适用于|用于|触发|当.{0,40}时"
)
LEVEL_ORDER = {"error": 0, "warn": 1, "note": 2}


@dataclass
class Issue:
    level: str
    field: str
    message: str
    hint: str = ""
    line: int | None = None


@dataclass
class Value:
    kind: str
    text: str = ""
    line: int = 0
    quoted: bool = False
    block: bool = False
    flow: bool = False
    yaml_type: str = "string"
    mapping: dict[str, Value] = field(default_factory=dict)
    items: list[Value] = field(default_factory=list)


@dataclass
class SkillResult:
    path: Path
    name: str | None = None
    issues: list[Issue] = field(default_factory=list)

    @property
    def errors(self) -> int:
        return sum(1 for issue in self.issues if issue.level == "error")

    @property
    def warnings(self) -> int:
        return sum(1 for issue in self.issues if issue.level == "warn")

    @property
    def notes(self) -> int:
        return sum(1 for issue in self.issues if issue.level == "note")


class FrontmatterParser:
    """Parse the small YAML subset used by skill frontmatter."""

    def __init__(self, lines: list[str], first_line: int) -> None:
        self.lines = lines
        self.first_line = first_line
        self.issues: list[tuple[int, str]] = []

    def parse(self) -> dict[str, Value]:
        data: dict[str, Value] = {}
        index = 0
        while index < len(self.lines):
            raw = self.lines[index]
            if self.blank(raw):
                index += 1
                continue
            if raw.startswith(" "):
                self.error(index, "unexpected indentation; expected a top-level field")
                index += 1
                continue
            key, rest = self.split_field(raw, index)
            if key is None:
                index += 1
                continue
            if key in data:
                self.error(index, f'duplicate field "{key}"')
            value, index = self.parse_value(rest, index, parent_indent=0)
            data[key] = value
        return data

    def blank(self, raw: str) -> bool:
        return not raw.strip() or raw.lstrip().startswith("#")

    def line_no(self, index: int) -> int:
        return self.first_line + index

    def error(self, index: int, message: str) -> None:
        self.issues.append((self.line_no(index), message))

    def indent(self, raw: str) -> int:
        return len(raw) - len(raw.lstrip(" "))

    def next_content(self, start: int) -> int | None:
        index = start
        while index < len(self.lines):
            if self.blank(self.lines[index]):
                index += 1
                continue
            return index
        return None

    def split_field(self, raw: str, index: int) -> tuple[str | None, str]:
        match = re.match(r"^([A-Za-z0-9_.-]+):(.*)$", raw)
        if not match:
            self.error(index, "expected 'field: value'")
            return None, ""
        return match.group(1), match.group(2).lstrip(" ")

    def parse_value(
        self, rest: str, index: int, parent_indent: int
    ) -> tuple[Value, int]:
        line = self.line_no(index)
        if not rest or rest.startswith("#"):
            following = self.next_content(index + 1)
            if following is not None and self.indent(self.lines[following]) > parent_indent:
                first = self.lines[following].lstrip()
                if first.startswith("-") or re.match(
                    r"^[A-Za-z0-9_.-]+:", first
                ):
                    return self.parse_block(following, parent_indent)
                return self.parse_indented_scalar(following, parent_indent)
            return Value("null", line=line, yaml_type="null"), index + 1

        if rest[0] in "|>":
            return self.parse_block_scalar(rest, index, parent_indent)

        if rest[0] in "\"'":
            return self.parse_quoted(rest, index)

        if rest[0] == "[":
            return Value("list", text=rest, line=line, flow=True, yaml_type="list"), index + 1

        if rest[0] == "{":
            return Value("map", text=rest, line=line, flow=True, yaml_type="map"), index + 1

        text = strip_plain_comment(rest)
        if re.search(r":(?:\s|$)", text):
            self.error(
                index,
                "plain values cannot contain ': ' or end with ':'; quote the value or use a block scalar",
            )
        following = index + 1
        while following < len(self.lines):
            raw = self.lines[following]
            if not raw.strip() or raw.lstrip().startswith("#"):
                break
            if self.indent(raw) <= parent_indent:
                break
            continuation = raw.strip()
            if re.match(r"^[A-Za-z0-9_.-]+:", continuation) or continuation.startswith("-"):
                break
            text = f"{text} {continuation}".strip()
            following += 1

        if not text:
            return Value("null", line=line, yaml_type="null"), following
        return (
            Value("string", text=text, line=line, yaml_type=infer_plain_type(text)),
            following,
        )

    def parse_block(self, index: int, parent_indent: int) -> tuple[Value, int]:
        first = self.lines[index]
        child_indent = self.indent(first)
        if child_indent <= parent_indent:
            return Value("null", line=self.line_no(index), yaml_type="null"), index
        if first[child_indent:].startswith("-"):
            return self.parse_list(index, child_indent)
        return self.parse_map(index, child_indent)

    def parse_indented_scalar(self, index: int, parent_indent: int) -> tuple[Value, int]:
        collected: list[str] = []
        cursor = index
        while cursor < len(self.lines):
            raw = self.lines[cursor]
            if not raw.strip():
                collected.append("")
                cursor += 1
                continue
            if self.indent(raw) <= parent_indent:
                break
            collected.append(raw)
            cursor += 1

        nonblank = [raw for raw in collected if raw.strip()]
        if not nonblank:
            return Value("null", line=self.line_no(index), yaml_type="null"), cursor
        content_indent = min(self.indent(raw) for raw in nonblank)
        content: list[str] = []
        for raw in collected:
            if not raw.strip():
                content.append("")
            elif len(raw) >= content_indent:
                content.append(raw[content_indent:])
            else:
                content.append(raw.lstrip(" "))
        text = fold_lines(content).strip()
        if not text:
            return Value("null", line=self.line_no(index), yaml_type="null"), cursor
        return (
            Value(
                "string",
                text=text,
                line=self.line_no(index),
                yaml_type=infer_plain_type(text),
            ),
            cursor,
        )

    def parse_list(self, index: int, child_indent: int) -> tuple[Value, int]:
        items: list[Value] = []
        line = self.line_no(index)
        cursor = index
        while cursor < len(self.lines):
            raw = self.lines[cursor]
            if self.blank(raw):
                cursor += 1
                continue
            indent = self.indent(raw)
            if indent < child_indent:
                break
            if indent > child_indent:
                self.error(cursor, "unexpected indentation in list")
                cursor += 1
                continue
            content = raw[child_indent:]
            if not content.startswith("-"):
                self.error(cursor, "expected a list item starting with '-'")
                cursor += 1
                continue
            item_text = content[1:].lstrip(" ")
            if not item_text or item_text.startswith("#"):
                following = self.next_content(cursor + 1)
                if following is not None and self.indent(self.lines[following]) > child_indent:
                    value, cursor = self.parse_block(following, child_indent)
                    items.append(value)
                else:
                    items.append(Value("null", line=self.line_no(cursor), yaml_type="null"))
                    cursor += 1
            elif item_text[0] in "|>":
                value, cursor = self.parse_block_scalar(item_text, cursor, child_indent)
                items.append(value)
            elif item_text[0] in "\"'":
                value, cursor = self.parse_quoted(item_text, cursor)
                items.append(value)
            else:
                text = strip_plain_comment(item_text)
                items.append(
                    Value(
                        "string",
                        text=text,
                        line=self.line_no(cursor),
                        yaml_type=infer_plain_type(text),
                    )
                )
                cursor += 1
                while cursor < len(self.lines):
                    nested = self.lines[cursor]
                    if self.blank(nested):
                        cursor += 1
                        continue
                    if self.indent(nested) > child_indent:
                        cursor += 1
                        continue
                    break
        return Value("list", line=line, yaml_type="list", items=items), cursor

    def parse_map(self, index: int, child_indent: int) -> tuple[Value, int]:
        mapping: Dict[str, Value] = {}
        line = self.line_no(index)
        cursor = index
        while cursor < len(self.lines):
            raw = self.lines[cursor]
            if self.blank(raw):
                cursor += 1
                continue
            indent = self.indent(raw)
            if indent < child_indent:
                break
            if indent > child_indent:
                self.error(cursor, "unexpected indentation in mapping")
                cursor += 1
                continue
            key, rest = self.split_field(raw[child_indent:], cursor)
            if key is None:
                cursor += 1
                continue
            if key in mapping:
                self.error(cursor, f'duplicate field "{key}"')
            value, cursor = self.parse_value(rest, cursor, parent_indent=child_indent)
            mapping[key] = value
        return Value("map", line=line, yaml_type="map", mapping=mapping), cursor

    def parse_block_scalar(
        self, header: str, index: int, parent_indent: int
    ) -> Tuple[Value, int]:
        match = re.match(r"^([|>])([0-9+-]*)\s*(?:#.*)?$", header)
        if not match:
            self.error(index, "invalid block scalar header")
            return (
                Value("string", line=self.line_no(index), block=True),
                index + 1,
            )
        style = match.group(1)
        modifiers = match.group(2) or ""
        indicator = next((int(char) for char in modifiers if char.isdigit()), None)
        chomp = "+" if "+" in modifiers else "-" if "-" in modifiers else ""

        cursor = index + 1
        collected: List[str] = []
        while cursor < len(self.lines):
            raw = self.lines[cursor]
            if not raw.strip():
                collected.append(raw)
                cursor += 1
                continue
            if self.indent(raw) <= parent_indent:
                break
            collected.append(raw)
            cursor += 1

        nonblank = [raw for raw in collected if raw.strip()]
        if not nonblank:
            text = ""
        else:
            if indicator is not None:
                content_indent = parent_indent + indicator
            else:
                content_indent = min(self.indent(raw) for raw in nonblank)
            content: List[str] = []
            for raw in collected:
                if not raw.strip():
                    content.append("")
                elif len(raw) >= content_indent:
                    content.append(raw[content_indent:])
                else:
                    content.append(raw.lstrip(" "))
            text = "\n".join(content) if style == "|" else fold_lines(content)
            if chomp == "-":
                text = text.rstrip("\n")
            elif chomp == "+":
                text += "\n"
            else:
                text = text.rstrip("\n") + ("\n" if text else "")

        return (
            Value("string", text=text, line=self.line_no(index), block=True),
            cursor,
        )

    def parse_quoted(self, rest: str, index: int) -> Tuple[Value, int]:
        quote = rest[0]
        buffer = rest
        cursor = index
        while True:
            end = find_quote_end(buffer, quote)
            if end is not None:
                raw = buffer[: end + 1]
                trailing = buffer[end + 1 :].strip()
                if trailing and not trailing.startswith("#"):
                    self.error(cursor, "unexpected text after quoted value")
                return (
                    Value(
                        "string",
                        text=decode_quoted(raw, quote),
                        line=self.line_no(index),
                        quoted=True,
                    ),
                    cursor + 1,
                )
            cursor += 1
            if cursor >= len(self.lines):
                self.error(index, "unterminated quoted value")
                return (
                    Value(
                        "string",
                        text=buffer[1:],
                        line=self.line_no(index),
                        quoted=True,
                    ),
                    cursor,
                )
            buffer += " " + self.lines[cursor].strip()


def fold_lines(lines: List[str]) -> str:
    parts: List[str] = []
    previous_text = False
    for line in lines:
        if not line:
            parts.append("\n")
            previous_text = False
        else:
            if previous_text:
                parts.append(" ")
            parts.append(line)
            previous_text = True
    return "".join(parts)


def find_quote_end(buffer: str, quote: str) -> Optional[int]:
    index = 1
    while index < len(buffer):
        char = buffer[index]
        if quote == '"':
            if char == "\\":
                index += 2
                continue
            if char == '"':
                return index
        else:
            if char == "'":
                if index + 1 < len(buffer) and buffer[index + 1] == "'":
                    index += 2
                    continue
                return index
        index += 1
    return None


def decode_quoted(raw: str, quote: str) -> str:
    if quote == "'":
        return raw[1:-1].replace("''", "'")
    try:
        return json.loads(raw)
    except Exception:
        return (
            raw[1:-1]
            .replace('\\"', '"')
            .replace("\\\\", "\\")
            .replace("\\n", "\n")
            .replace("\\t", "\t")
        )


def strip_plain_comment(text: str) -> str:
    if text.startswith("#"):
        return ""
    match = re.search(r"[ \t]#", text)
    if match:
        text = text[: match.start()]
    return text.strip()


def infer_plain_type(text: str) -> str:
    value = text.strip()
    lowered = value.lower()
    if not value or lowered in {"null", "~"}:
        return "null"
    if lowered in {"true", "false", "yes", "no", "on", "off"}:
        return "bool"
    if re.fullmatch(r"[-+]?(?:0|[1-9][0-9_]*)", value):
        return "int"
    if re.fullmatch(r"[-+]?(?:[0-9][0-9_]*)?\.[0-9_]+(?:[eE][-+]?[0-9]+)?", value):
        return "float"
    if re.fullmatch(r"[-+]?[0-9][0-9_]*\.(?:[eE][-+]?[0-9]+)?", value):
        return "float"
    if re.fullmatch(r"0x[0-9a-fA-F_]+", value) or re.fullmatch(r"0o[0-7_]+", value):
        return "int"
    return "string"


def is_name(value: str) -> bool:
    return bool(NAME_RE.fullmatch(value)) and len(value) <= 64


def validate_skill(skill_dir: Path) -> SkillResult:
    result = SkillResult(path=skill_dir)
    add = result.issues.append
    directory_name = skill_dir.name

    if not is_name(directory_name):
        add(
            Issue(
                "error",
                "directory",
                f'directory name "{directory_name}" must be 1-64 characters of '
                "lowercase letters, digits, and single hyphens.",
                hint="Rename the directory to a kebab-case ID, such as `pdf-processing`.",
            )
        )

    try:
        entries = os.listdir(skill_dir)
    except OSError as error:
        add(Issue("error", "file", f"cannot read the skill directory: {error}"))
        return result

    if "SKILL.md" not in entries:
        if any(entry.lower() == "skill.md" for entry in entries):
            add(
                Issue(
                    "error",
                    "file",
                    "the skill entry file must be named exactly `SKILL.md`; "
                    "skill discovery is case-sensitive.",
                    hint="Rename the file to `SKILL.md`.",
                )
            )
        else:
            add(
                Issue(
                    "error",
                    "file",
                    "`SKILL.md` is missing from the skill directory root.",
                    hint="Add `SKILL.md` with YAML frontmatter and Markdown instructions.",
                )
            )
        return result

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        add(Issue("error", "file", "`SKILL.md` must be a regular file."))
        return result

    try:
        text = skill_md.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        add(
            Issue(
                "error",
                "file",
                "`SKILL.md` must be UTF-8 encoded.",
                hint="Save the file as UTF-8 without a legacy code page.",
            )
        )
        return result
    except OSError as error:
        add(Issue("error", "file", f"cannot read `SKILL.md`: {error}"))
        return result

    lines = text.splitlines()
    if not lines or lines[0].rstrip() != "---":
        add(
            Issue(
                "error",
                "frontmatter",
                "`SKILL.md` must start with YAML frontmatter delimited by `---`.",
                hint="Put the frontmatter on the first line, before any heading or text.",
            )
        )
        return result

    closing = next(
        (index for index in range(1, len(lines)) if lines[index].rstrip() == "---"),
        None,
    )
    if closing is None:
        add(
            Issue(
                "error",
                "frontmatter",
                "the frontmatter is missing its closing `---`.",
                hint="Close the frontmatter with a line containing only `---`.",
            )
        )
        return result

    frontmatter_lines = lines[1:closing]
    body_start = closing + 1

    parser = FrontmatterParser(frontmatter_lines, first_line=2)
    data = parser.parse()
    for line, message in parser.issues:
        add(Issue("error", "frontmatter", message, line=line))

    name_value = data.get("name")
    parsed_name: Optional[str] = None
    if name_value is None or name_value.kind == "null":
        add(
            Issue(
                "error",
                "name",
                "`name` is required.",
                hint="Set `name` to the same kebab-case ID as the directory.",
            )
        )
    elif name_value.kind != "string":
        add(
            Issue(
                "error",
                "name",
                "`name` must be a string.",
                hint="Set `name` to the same kebab-case ID as the directory.",
            )
        )
    else:
        parsed_name = name_value.text.strip()
        result.name = parsed_name
        if name_value.yaml_type != "string":
            add(
                Issue(
                    "error",
                    "name",
                    f"`name` must be a string, not a YAML {name_value.yaml_type}.",
                    line=name_value.line,
                )
            )
        if not parsed_name:
            add(
                Issue(
                    "error",
                    "name",
                    "`name` must not be empty.",
                    hint="Set `name` to the same kebab-case ID as the directory.",
                )
            )
        elif not is_name(parsed_name):
            add(
                Issue(
                    "error",
                    "name",
                    f'`name` "{parsed_name}" must be 1-64 characters of lowercase '
                    "letters, digits, and single hyphens.",
                    hint="Use kebab-case, such as `pdf-processing`.",
                    line=name_value.line,
                )
            )
        if parsed_name and parsed_name != directory_name:
            add(
                Issue(
                    "error",
                    "name",
                    f'`name` is "{parsed_name}" but the directory is "{directory_name}".',
                    hint="Use the same kebab-case ID for the field and the directory.",
                    line=name_value.line,
                )
            )

    description_value = data.get("description")
    if description_value is None or description_value.kind == "null":
        add(
            Issue(
                "error",
                "description",
                "`description` is required.",
                hint="State what the skill does and when an agent should use it.",
            )
        )
    elif description_value.kind != "string":
        add(
            Issue(
                "error",
                "description",
                "`description` must be a string.",
                hint="State what the skill does and when an agent should use it.",
            )
        )
    else:
        description = description_value.text.strip()
        if description_value.yaml_type != "string":
            add(
                Issue(
                    "error",
                    "description",
                    f"`description` must be a string, not a YAML {description_value.yaml_type}.",
                    hint="Quote the value if it should remain text.",
                    line=description_value.line,
                )
            )
        if not description:
            add(
                Issue(
                    "error",
                    "description",
                    "`description` must not be empty.",
                    hint="State what the skill does and when an agent should use it.",
                )
            )
        else:
            if len(description) > 1024:
                add(
                    Issue(
                        "error",
                        "description",
                        f"`description` is {len(description)} characters; the maximum is 1024.",
                        hint="Move detail into the `SKILL.md` body or `references/`.",
                        line=description_value.line,
                    )
                )
            if len(description) < 20:
                add(
                    Issue(
                        "warn",
                        "description",
                        f"`description` is only {len(description)} characters.",
                        hint="State what the skill does and when to use it, with trigger keywords.",
                        line=description_value.line,
                    )
                )
            if PLACEHOLDER_RE.search(description):
                add(
                    Issue(
                        "warn",
                        "description",
                        "`description` still contains placeholder text.",
                        hint="Replace it with the real capability and trigger conditions.",
                        line=description_value.line,
                    )
                )
            if not TRIGGER_RE.search(description):
                add(
                    Issue(
                        "note",
                        "description",
                        "`description` has no obvious 'when to use' phrase.",
                        hint="Consider adding a clause such as 'Use when ...' or '适用于 ...'.",
                        line=description_value.line,
                    )
                )

    license_value = data.get("license")
    if license_value is not None and license_value.kind == "null":
        add(
            Issue(
                "warn",
                "license",
                "`license` is empty; omit the field or provide a value.",
            )
        )
    elif license_value is not None:
        if license_value.kind != "string" or license_value.yaml_type != "string":
            add(
                Issue(
                    "error",
                    "license",
                    "`license` must be a string.",
                    hint='Use a license name or a file path, such as "MIT" or "LICENSE.txt".',
                )
            )
        else:
            license_text = license_value.text.strip()
            if not license_text:
                add(
                    Issue(
                        "warn",
                        "license",
                        "`license` is empty; omit the field or provide a value.",
                    )
                )
            elif (
                "/" in license_text
                or "\\" in license_text
                or license_text.endswith((".md", ".txt", ".license"))
            ) and not (skill_dir / license_text).exists():
                add(
                    Issue(
                        "warn",
                        "license",
                        f"`license` references `{license_text}`, but the file does not exist.",
                        hint="Add the license file or use an SPDX license name.",
                    )
                )

    compatibility_value = data.get("compatibility")
    if compatibility_value is not None and compatibility_value.kind == "null":
        add(
            Issue(
                "warn",
                "compatibility",
                "`compatibility` is empty; omit the field or provide a value.",
            )
        )
    elif compatibility_value is not None:
        if (
            compatibility_value.kind != "string"
            or compatibility_value.yaml_type != "string"
        ):
            add(
                Issue(
                    "error",
                    "compatibility",
                    "`compatibility` must be a string.",
                    hint="Describe environment requirements, such as required tools.",
                )
            )
        else:
            compatibility = compatibility_value.text.strip()
            if not compatibility:
                add(
                    Issue(
                        "warn",
                        "compatibility",
                        "`compatibility` is empty; omit the field or provide a value.",
                    )
                )
            elif len(compatibility) > 500:
                add(
                    Issue(
                        "error",
                        "compatibility",
                        f"`compatibility` is {len(compatibility)} characters; the maximum is 500.",
                        hint="Keep only the environment requirements an agent needs.",
                        line=compatibility_value.line,
                    )
                )

    metadata_value = data.get("metadata")
    if metadata_value is not None and metadata_value.kind == "null":
        add(
            Issue(
                "warn",
                "metadata",
                "`metadata` is empty; omit the field or add values.",
            )
        )
    elif metadata_value is not None:
        if metadata_value.kind != "map":
            add(
                Issue(
                    "error",
                    "metadata",
                    "`metadata` must be a mapping of string keys to string values.",
                    hint="Use block-style `key: value` pairs.",
                )
            )
        elif metadata_value.flow:
            add(
                Issue(
                    "note",
                    "metadata",
                    "flow-style metadata was not deeply validated.",
                    hint="Use block-style `key: value` pairs so each value can be checked.",
                )
            )
        elif not metadata_value.mapping:
            add(
                Issue(
                    "warn",
                    "metadata",
                    "`metadata` is empty; omit the field or add values.",
                )
            )
        else:
            for key, value in metadata_value.mapping.items():
                if value.kind == "map":
                    add(
                        Issue(
                            "error",
                            "metadata",
                            f"`metadata.{key}` must be a string, not a mapping.",
                            hint="Use a flat mapping; metadata values are strings.",
                            line=value.line,
                        )
                    )
                elif value.kind == "list":
                    add(
                        Issue(
                            "error",
                            "metadata",
                            f"`metadata.{key}` must be a string, not a list.",
                            hint="Join the values into one string or move the list out of metadata.",
                            line=value.line,
                        )
                    )
                elif value.kind == "null":
                    add(
                        Issue(
                            "error",
                            "metadata",
                            f"`metadata.{key}` is empty; metadata values must be strings.",
                            hint="Add a string value or remove the key.",
                            line=value.line,
                        )
                    )
                elif value.yaml_type != "string":
                    add(
                        Issue(
                            "error",
                            "metadata",
                            f"`metadata.{key}` must be a string, not a YAML {value.yaml_type}.",
                            hint='Quote the value, for example version: "1.0".',
                            line=value.line,
                        )
                    )

    allowed_tools_value = data.get("allowed-tools")
    if allowed_tools_value is not None and allowed_tools_value.kind == "null":
        add(
            Issue(
                "warn",
                "allowed-tools",
                "`allowed-tools` is empty; omit the field or provide tool names.",
            )
        )
    elif allowed_tools_value is not None:
        if allowed_tools_value.kind == "list":
            add(
                Issue(
                    "error",
                    "allowed-tools",
                    "`allowed-tools` must be a space-separated string, not a list.",
                    hint="Write `allowed-tools: Read Grep`.",
                    line=allowed_tools_value.line,
                )
            )
        elif allowed_tools_value.kind != "string":
            add(
                Issue(
                    "error",
                    "allowed-tools",
                    "`allowed-tools` must be a space-separated string.",
                    hint="Write `allowed-tools: Read Grep`.",
                    line=allowed_tools_value.line,
                )
            )
        else:
            allowed_tools = allowed_tools_value.text.strip()
            if not allowed_tools:
                add(
                    Issue(
                        "warn",
                        "allowed-tools",
                        "`allowed-tools` is empty; omit the field or provide tool names.",
                    )
                )
            elif "," in allowed_tools:
                add(
                    Issue(
                        "warn",
                        "allowed-tools",
                        "`allowed-tools` should use spaces between tool names, not commas.",
                        hint="Write `allowed-tools: Read Grep`.",
                        line=allowed_tools_value.line,
                    )
                )

    for key in data:
        if key not in KNOWN_FIELDS:
            add(
                Issue(
                    "note",
                    key,
                    f"`{key}` is not defined by the Agent Skills specification.",
                    hint="Keep it only when the skill is intentionally agent-specific; other agents may ignore it.",
                    line=data[key].line,
                )
            )

    for dirpath, dirnames, filenames in os.walk(skill_dir):
        dirnames[:] = [
            name
            for name in dirnames
            if not name.startswith(".") and name not in SKIP_DIRS
        ]
        current = Path(dirpath)
        if current == skill_dir:
            continue
        for filename in filenames:
            if filename == "SKILL.md":
                nested = current / filename
                add(
                    Issue(
                        "warn",
                        "structure",
                        f"nested `SKILL.md` found at `{nested.relative_to(skill_dir)}`.",
                        hint="Move it under the repository's `skills/` directory; agents treat one directory as one skill.",
                    )
                )

    body = lines[body_start:]
    if not any(line.strip() for line in body):
        add(
            Issue(
                "note",
                "body",
                "`SKILL.md` has no instructions after the frontmatter.",
                hint="Add the workflow or guidance the agent should follow.",
            )
        )
    elif len(body) > 500:
        add(
            Issue(
                "note",
                "body",
                f"the body is {len(body)} lines; long bodies cost context when loaded.",
                hint="Move detailed reference material into `references/` and link it from `SKILL.md`.",
            )
        )

    return result


def collect_skill_dirs(inputs: List[str]) -> Optional[List[Path]]:
    directories: List[Path] = []
    for raw in inputs:
        path = Path(raw).expanduser()
        if not path.exists():
            print(f"error: path not found: {raw}", file=sys.stderr)
            return None
        if path.is_file():
            if path.name.lower() != "skill.md":
                print(
                    f"error: expected a `SKILL.md` file or a directory: {raw}",
                    file=sys.stderr,
                )
                return None
            directories.append(path.parent)
            continue
        if has_skill_md(path):
            directories.append(path)
            continue
        found = scan_skills(path)
        if not found:
            print(f"error: no `SKILL.md` found under {raw}", file=sys.stderr)
            return None
        directories.extend(found)

    unique: List[Path] = []
    seen = set()
    for directory in directories:
        try:
            key = directory.resolve()
        except OSError:
            key = directory
        if key not in seen:
            seen.add(key)
            unique.append(directory)
    return unique


def has_skill_md(directory: Path) -> bool:
    try:
        return any(entry.lower() == "skill.md" for entry in os.listdir(directory))
    except OSError:
        return False


def scan_skills(root: Path) -> List[Path]:
    found: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        try:
            depth = len(current.relative_to(root).parts)
        except ValueError:
            depth = 0
        if depth >= 6:
            dirnames[:] = []
        dirnames[:] = sorted(
            name
            for name in dirnames
            if not name.startswith(".") and name not in SKIP_DIRS
        )
        has_entry = any(name.lower() == "skill.md" for name in filenames) or any(
            name.lower() == "skill.md" for name in dirnames
        )
        if has_entry:
            if depth > 0:
                found.append(current)
            dirnames[:] = []
    return sorted(found, key=lambda path: str(path))


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(path)


def add_duplicate_warnings(results: List[SkillResult]) -> None:
    groups: Dict[str, List[SkillResult]] = {}
    for result in results:
        if result.name:
            groups.setdefault(result.name, []).append(result)
    for name, group in groups.items():
        if len(group) < 2:
            continue
        for result in group:
            others = [
                display_path(other.path) for other in group if other is not result
            ]
            result.issues.append(
                Issue(
                    "warn",
                    "name",
                    f'duplicate skill ID "{name}" also used by {", ".join(others)}.',
                    hint="Keep skill IDs unique; agents may load only one of them.",
                )
            )


def print_result(result: SkillResult) -> None:
    print(display_path(result.path))
    if not result.issues:
        print("  OK    frontmatter and directory layout match the specification.")
        return
    issues = sorted(
        result.issues,
        key=lambda issue: (
            LEVEL_ORDER.get(issue.level, 99),
            issue.line or 0,
            issue.field,
        ),
    )
    for issue in issues:
        label = {"error": "ERROR", "warn": "WARN ", "note": "NOTE "}.get(
            issue.level, issue.level.upper()
        )
        location = f" (SKILL.md:{issue.line})" if issue.line else ""
        print(f"  {label} {issue.field}{location}: {issue.message}")
        if issue.hint:
            print(f"        hint: {issue.hint}")


def result_payload(result: SkillResult) -> Dict[str, object]:
    return {
        "path": display_path(result.path),
        "name": result.name,
        "valid": result.errors == 0,
        "issues": [
            {
                "level": issue.level,
                "field": issue.field,
                "line": issue.line,
                "message": issue.message,
                "hint": issue.hint,
            }
            for issue in result.issues
        ],
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate skill directories against the Agent Skills specification.",
        epilog=f"Specification: {SPEC_URL}",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        metavar="PATH",
        help="skill directory, SKILL.md file, or a parent directory to scan",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit with status 1 when warnings are present",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print a machine-readable JSON report",
    )
    args = parser.parse_args(argv)

    directories = collect_skill_dirs(args.paths or ["."])
    if directories is None:
        return 2

    results = [validate_skill(directory) for directory in directories]
    add_duplicate_warnings(results)
    errors = sum(result.errors for result in results)
    warnings = sum(result.warnings for result in results)
    notes = sum(result.notes for result in results)

    if args.json:
        payload = {
            "spec": SPEC_URL,
            "skills": [result_payload(result) for result in results],
            "summary": {
                "skills": len(results),
                "errors": errors,
                "warnings": warnings,
                "notes": notes,
            },
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for index, result in enumerate(results):
            if index:
                print()
            print_result(result)
        print()
        print(
            f"Checked {len(results)} skill(s): "
            f"{errors} error(s), {warnings} warning(s), {notes} note(s)."
        )
        if errors:
            print("Fix errors before loading these skills in other agents.")
        elif args.strict and warnings:
            print("Strict mode: warnings are treated as failures.")
        elif warnings:
            print("No spec errors. Review warnings for portability and quality.")
        elif notes:
            print("No spec errors. Review notes for suggestions.")
        else:
            print("All checked skills match the Agent Skills specification.")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
