"""Read explicit source identities without guessing them from changing prose or list positions."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import yaml
from pydantic import ValidationError

from station.canon.models import Anchor, Document, Fact, FactMetadata, Header, Status

ANCHOR = re.compile(r"\{#([^}\n]+)\}")
HEADING = re.compile(r"^#{2,6}\s+(.+)$")
NUMBER = re.compile(r"^(\d+)\.\s+(.*)$")
METADATA = re.compile(r"^\s*<!-- canon: (.+) -->\s*$")


class SourceError(ValueError):
    """A source cannot be interpreted safely; the error identifies the offending line."""

    def __init__(self, line: int, detail: str) -> None:
        self.line = line
        super().__init__(detail)


def normalise_text(text: str) -> str:
    """Line wrapping is not a new assertion; qualifiers and wording remain significant."""
    return " ".join(text.split())


def _unique_pairs(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate metadata key {key!r}")
        result[key] = value
    return result


def _header(lines: list[str]) -> tuple[Header, int]:
    if not lines or lines[0] != "---":
        raise SourceError(1, "world content needs YAML frontmatter; only named guides are excluded")
    try:
        end = lines.index("---", 1)
        raw = "\n".join(lines[1:end])
        node = yaml.compose(raw)
        if not isinstance(node, yaml.MappingNode):
            raise ValueError("frontmatter must be a mapping")
        if any(not isinstance(key, yaml.ScalarNode) for key, _ in node.value):
            raise ValueError("frontmatter keys must be scalars")
        keys = [key.value for key, _ in node.value]
        if len(keys) != len(set(keys)):
            raise ValueError("duplicate frontmatter key")
        header = Header.model_validate(yaml.safe_load(raw))
    except (ValueError, yaml.YAMLError) as exc:
        raise SourceError(1, f"invalid frontmatter: {exc}") from None
    if (header.scope == "station") != (header.station_id is not None):
        raise SourceError(1, "station scope requires station_id; universe scope must omit it")
    return header, end + 1


def _anchors(lines: list[str], offset: int) -> list[Anchor]:
    found: list[Anchor] = []
    for index, line in enumerate(lines, offset + 1):
        anchors = ANCHOR.findall(line)
        if "{#" not in line:
            continue
        marker = ANCHOR.search(line)
        if (
            not HEADING.match(line)
            or len(anchors) != 1
            or marker is None
            or marker.end() != len(line)
        ):
            raise SourceError(index, "subject anchors belong at the end of a prose heading")
        if anchors[0].startswith("fact:"):
            raise SourceError(index, "fact: identifies a numbered assertion, not a heading")
        title = ANCHOR.sub("", line).lstrip("# ").strip()
        try:
            found.append(Anchor(key=anchors[0], title=title, line=index))
        except ValidationError as exc:
            raise SourceError(index, f"invalid subject anchor: {exc}") from None
    return found


def _fact(block: list[str], line: int, number: int, status: Status) -> Fact:
    text_lines: list[str] = []
    metadata = FactMetadata()
    seen_metadata = False
    for index, content in enumerate(block):
        match = METADATA.fullmatch(content)
        if match:
            if seen_metadata:
                raise SourceError(line + index, "a fact has at most one canon metadata comment")
            try:
                raw = json.loads(match[1], object_pairs_hook=_unique_pairs)
                metadata = FactMetadata.model_validate(raw)
            except ValueError as exc:
                raise SourceError(line + index, f"invalid fact metadata: {exc}") from None
            seen_metadata = True
        elif "<!--" in content or "-->" in content:
            raise SourceError(
                line + index, "only a complete single-line canon metadata comment is allowed"
            )
        else:
            text_lines.append(content)
    body = "\n".join(text_lines).strip()
    keys = ANCHOR.findall(body)
    marker = ANCHOR.search(body)
    if (
        len(keys) != 1
        or not keys[0].startswith("fact:")
        or marker is None
        or marker.end() != len(body)
    ):
        raise SourceError(line, "each numbered assertion needs one trailing {#fact:permanent-key}")
    text = ANCHOR.sub("", body).strip()
    if "{#" in text or not text:
        raise SourceError(line, "empty assertion or malformed anchor")
    if text.startswith("**") and text.endswith("**"):
        text = text[2:-2]
    text = normalise_text(text)
    if not text:
        raise SourceError(line, "empty assertion")
    effective_status: Status = "retired" if status == "retired" else (metadata.status or "active")
    try:
        return Fact(
            key=keys[0],
            text=text,
            text_hash=hashlib.sha256(text.encode()).hexdigest(),
            line=line,
            number=number,
            refs=metadata.refs,
            supersedes=metadata.supersedes,
            status=effective_status,
        )
    except ValidationError as exc:
        raise SourceError(line, f"invalid fact identity: {exc}") from None


def _facts(lines: list[str], offset: int, header: Header) -> list[Fact]:
    facts: list[Fact] = []
    block: list[str] = []
    start = offset + 1
    number = 0
    for index, line in enumerate(lines, offset + 1):
        match = NUMBER.match(line)
        if match:
            if block:
                facts.append(_fact(block, start, number, header.status))
            number = int(match[1])
            if number != len(facts) + 1:
                raise SourceError(
                    index, "fact numbering must be consecutive from 1; IDs do not change"
                )
            block, start = [match[2]], index
        elif line.strip():
            if not block or not line.startswith("   ") or HEADING.match(line.lstrip()):
                raise SourceError(
                    index, "fact continuation lines need three spaces; no prose after the list"
                )
            block.append(line.strip())
        elif block:
            block.append("")
    if block:
        facts.append(_fact(block, start, number, header.status))
    return facts


def read_document(path: Path, root: Path) -> Document:
    """Preserve headings even in a factless file so coverage loss cannot hide its subjects."""
    raw_source = path.read_bytes()
    source = raw_source.decode("utf-8")
    lines = source.splitlines()
    header, body_start = _header(lines)
    sections = [i for i in range(body_start, len(lines)) if lines[i] == "## Canon facts"]
    if len(sections) > 1:
        raise SourceError(sections[1] + 1, "only one Canon facts section is allowed")
    fact_start = sections[0] if sections else len(lines)
    prose_lines = lines[body_start:fact_start]
    anchors = _anchors(prose_lines, body_start)
    start = next(
        (i for i, line in enumerate(prose_lines) if line.startswith("## ")), len(prose_lines)
    )
    prose = ANCHOR.sub("", "\n".join(prose_lines[start:])).strip()
    facts = _facts(lines[fact_start + 1 :], fact_start + 1, header) if sections else []
    return Document(
        path=path.relative_to(root).as_posix(),
        source_hash=hashlib.sha256(raw_source).hexdigest(),
        header=header,
        prose=prose,
        anchors=anchors,
        facts=facts,
        has_fact_section=bool(sections),
    )
