"""Deterministic source checks only: no search, model verdict, database or prose grading."""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping
from pathlib import Path

from station.canon.models import CoreSource, Document, Issue, Report
from station.canon.parse import SourceError, read_document

GUIDES = frozenset({"README.md", "SPIRIT.md", "COMMISSION.md"})
CORE_FILES = ("STATION.md", "TIME.md")


def load_core(root: Path) -> list[CoreSource]:
    """This allowlist prevents a commissioning brief from becoming a generation instruction."""
    result = []
    for name in CORE_FILES:
        path = root / "core" / name
        text = path.read_bytes().decode("utf-8")
        if not text.strip():
            raise SourceError(1, f"empty Tier 0 file: core/{name}")
        result.append(CoreSource(path=f"core/{name}", text=text))
    return result


def _read(root: Path, issues: list[Issue]) -> tuple[list[Document], list[str]]:
    documents: list[Document] = []
    excluded = []
    for path in sorted((root / "canon").rglob("*.md")):
        relative = path.relative_to(root).as_posix()
        try:
            if path.parent == root / "canon" and path.name in GUIDES:
                excluded.append(relative)
                if path.read_text(encoding="utf-8").startswith("---\n"):
                    issues.append(
                        Issue(
                            path=relative,
                            code="GUIDE_HEADER",
                            detail="authoring guides must not declare world-content frontmatter",
                        )
                    )
                continue
            documents.append(read_document(path, root))
        except SourceError as exc:
            issues.append(Issue(path=relative, line=exc.line, code="PARSE", detail=str(exc)))
        except (OSError, UnicodeError) as exc:
            issues.append(Issue(path=relative, code="READ", detail=str(exc)))
    if not documents:
        issues.append(
            Issue(path="canon", code="EMPTY_CORPUS", detail="no readable world-content files")
        )
    return documents, excluded


def _duplicates(values: list[str], path: str, line: int) -> list[Issue]:
    return [
        Issue(
            path=path, line=line, code="DUPLICATE", detail=f"identity or reference repeated: {key}"
        )
        for key, count in Counter(values).items()
        if count > 1
    ]


def _cycles(edges: dict[str, list[str]]) -> set[str]:
    """An invalid replacement cycle must not turn a later historical lookup into a loop."""
    cyclic: set[str] = set()
    for origin, targets in edges.items():
        pending = list(targets)
        seen: set[str] = set()
        while pending:
            key = pending.pop()
            if key == origin:
                cyclic.add(origin)
            if key not in seen:
                seen.add(key)
                pending.extend(edges.get(key, []))
    return cyclic


def _replacements(
    key: str,
    targets: list[str],
    statuses: Mapping[str, str],
    path: str,
    line: int,
) -> list[Issue]:
    issues = _duplicates(targets, path, line)
    for target in targets:
        if target == key or target not in statuses:
            detail = f"replacement target must be a different declared identity: {target}"
        elif statuses[target] != "retired":
            detail = f"replacement target is still active: {target}"
        else:
            continue
        issues.append(Issue(path=path, line=line, code="SUPERSEDES", detail=detail))
    return issues


def _links(documents: list[Document]) -> list[Issue]:
    files = {doc.header.id: doc.header.status for doc in documents}
    facts = {fact.key: fact.status for doc in documents for fact in doc.facts}
    subjects = {anchor.key: doc.header.status for doc in documents for anchor in doc.anchors}
    issues = _duplicates([doc.header.id for doc in documents], "canon", 1)
    identities = [anchor.key for doc in documents for anchor in doc.anchors]
    identities += [fact.key for doc in documents for fact in doc.facts]
    issues += _duplicates(identities, "canon", 1)
    for doc in documents:
        issues += _replacements(doc.header.id, doc.header.supersedes, files, doc.path, 1)
        for fact in doc.facts:
            issues += _duplicates(fact.refs, doc.path, fact.line)
            issues += _replacements(fact.key, fact.supersedes, facts, doc.path, fact.line)
            for ref in fact.refs:
                if ref not in subjects:
                    issues.append(
                        Issue(
                            path=doc.path,
                            line=fact.line,
                            code="REFERENCE",
                            detail=f"unknown subject anchor {ref}; refs do not point to facts or guessed names",
                        )
                    )
                elif fact.status == "active" and subjects[ref] != "active":
                    issues.append(
                        Issue(
                            path=doc.path,
                            line=fact.line,
                            code="REFERENCE",
                            detail=f"active assertion refers to retired subject {ref}",
                        )
                    )
    file_edges = {doc.header.id: doc.header.supersedes for doc in documents}
    fact_edges = {fact.key: fact.supersedes for doc in documents for fact in doc.facts}
    for key in sorted(_cycles(file_edges) | _cycles(fact_edges)):
        issues.append(
            Issue(path="canon", code="CYCLE", detail=f"supersession cycle includes {key}")
        )
    return issues


def check_sources(root: Path) -> Report:
    issues: list[Issue] = []
    documents, excluded = _read(root, issues)
    core: list[CoreSource] = []
    try:
        core = load_core(root)
    except (OSError, UnicodeError, SourceError) as exc:
        issues.append(Issue(path="core", code="CORE", detail=str(exc)))
    excluded += [
        path.relative_to(root).as_posix()
        for path in sorted((root / "core").glob("*.md"))
        if path.name not in CORE_FILES
    ]
    for doc in documents:
        if doc.header.status == "active" and not any(fact.status == "active" for fact in doc.facts):
            issues.append(
                Issue(
                    path=doc.path,
                    code="MISSING_FACTS",
                    detail="active content has no numbered active Canon facts; its details cannot enter Tier 2",
                )
            )
    return Report(
        documents=documents, core=core, excluded=excluded, issues=issues + _links(documents)
    )
