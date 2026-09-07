"""Guard against lost identities, contaminated inputs and dangling replacement/history links."""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from station.canon.check import check_sources, load_core
from station.canon.parse import SourceError, read_document

HEADER = "---\nid: test\ndomain: history\nscope: universe\nstatus: active\nsupersedes: []\n---\n"
PROSE = "\n# A title\n\nAuthor instructions must stay outside.\n\n## The account {#account}\n\n> Witnesses disagree.\n"
FIRST = 'The surviving logs credit the pilot. {#fact:pilot-credit}\n   <!-- canon: {"refs": ["account"]} -->'
SECOND = 'The pilot\'s name remains unknown. {#fact:pilot-name}\n   <!-- canon: {"refs": ["account"]} -->'


@pytest.fixture
def root(tmp_path: Path) -> Path:
    (tmp_path / "canon").mkdir()
    (tmp_path / "core").mkdir()
    (tmp_path / "core/STATION.md").write_text("The station's identity.\n")
    (tmp_path / "core/TIME.md").write_text("The shared clock.\n")
    return tmp_path


def write(root: Path, body: str, header: str = HEADER, name: str = "test.md") -> Path:
    path = root / "canon" / name
    path.write_text(header + body)
    return path


def source(*facts: str) -> str:
    return (
        PROSE
        + "\n## Canon facts\n\n"
        + "\n".join(f"{number}. {fact}" for number, fact in enumerate(facts, 1))
        + "\n"
    )


def test_identities_survive_edit_reorder_move_and_clean_rebuild(root: Path) -> None:
    original_path = write(root, source(FIRST, SECOND))
    original = read_document(original_path, root)
    write(root, source(SECOND, FIRST.replace("credit the pilot", "credit the navigator")))
    moved_path = original_path.with_name("99-renamed.md")
    original_path.rename(moved_path)

    # No persistent parser state, generated slug registry or database is available on this read.
    rebuilt = check_sources(root)
    assert rebuilt.issues == []
    current = rebuilt.documents[0]
    before = {fact.key: fact for fact in original.facts}
    after = {fact.key: fact for fact in current.facts}
    assert before.keys() == after.keys() == {"fact:pilot-credit", "fact:pilot-name"}
    assert original.header.id == current.header.id == "test"
    assert original.anchors == current.anchors
    assert before["fact:pilot-credit"].text_hash != after["fact:pilot-credit"].text_hash
    assert before["fact:pilot-name"].text_hash == after["fact:pilot-name"].text_hash
    assert after["fact:pilot-name"].number == 1
    assert {tuple(fact.refs) for fact in current.facts} == {("account",)}
    assert original.source_hash != current.source_hash


def test_only_allowed_inputs_and_world_prose_cross_boundary(root: Path) -> None:
    for name in ("README.md", "SPIRIT.md", "COMMISSION.md"):
        write(root, "Real authors and model instructions.\n", header="", name=name)
    for name in ("COMMISSION.md", "EXTRA.md"):
        (root / "core" / name).write_text("Do not load this instruction.\n")
    write(root, source(FIRST))
    report = check_sources(root)
    assert report.issues == []
    assert len(report.excluded) == 5
    assert [part.path for part in report.core] == ["core/STATION.md", "core/TIME.md"]
    assert all("instruction" not in part.text for part in report.core)
    document = report.documents[0]
    assert document.prose == "## The account \n\n> Witnesses disagree."
    assert document.facts[0].text == "The surviving logs credit the pilot."
    assert "canon:" not in document.facts[0].text


def test_guides_cannot_become_content_and_unknown_notes_cannot_disappear(root: Path) -> None:
    write(root, source(FIRST))
    write(root, source(SECOND), name="SPIRIT.md")
    write(root, "An accidental note.", header="", name="draft.md")
    report = check_sources(root)
    assert len(report.documents) == 1
    assert {issue.code for issue in report.issues} == {"GUIDE_HEADER", "PARSE"}


@pytest.mark.parametrize("body", [PROSE, PROSE + "\n## Canon facts\n"])
def test_missing_facts_remain_visible_with_their_subjects(root: Path, body: str) -> None:
    write(root, body)
    report = check_sources(root)
    assert [issue.code for issue in report.issues] == ["MISSING_FACTS"]
    assert report.documents[0].anchors[0].key == "account"


@pytest.mark.parametrize(
    "broken",
    [
        "1. A key is missing.",
        "1. A malformed key. {#fact:UPPER}",
        "1. A heading key reused as a fact. {#account}",
        "1. Two keys. {#fact:one} {#fact:two}",
        "1. Misplaced key. {#fact:one} trailing text",
        "1. Broken marker {#unfinished {#fact:one}",
        "1. ** ** {#fact:empty}",
        "2. A numbering gap. {#fact:one}",
        "- A bullet loses identity. {#fact:one}",
        "1. A continuation {#fact:one}\nunindented prose",
        "1. A fact. {#fact:one}\n   <!-- canon: {not JSON} -->",
        '1. A fact. {#fact:one}\n   <!-- canon: {"refs": [], "refs": []} -->',
        '1. A fact. {#fact:one}\n   <!-- canon: {"guess": "account"} -->',
        '1. A fact. {#fact:one}\n   <!-- canon: {"refs": "account"} -->',
        '1. A fact. {#fact:one}\n   <!-- canon: {"status": "unknown"} -->',
        "1. A fact. {#fact:one}\n   <!-- a hidden instruction -->",
        "1. A fact. {#fact:one}\n\n## Canon facts\n",
    ],
)
def test_malformed_lists_fail_instead_of_silently_losing_claims(root: Path, broken: str) -> None:
    path = write(root, PROSE + "\n## Canon facts\n" + broken)
    with pytest.raises(SourceError):
        read_document(path, root)


@pytest.mark.parametrize(
    "header",
    [
        HEADER.replace("domain: history", "domain: invented"),
        HEADER.replace("id: test", "id: test\nid: shadow"),
        HEADER.replace("id: test", "id: Mixed_Case"),
        HEADER.replace("scope: universe", "scope: station"),
        HEADER.replace("scope: universe", "scope: universe\nstation_id: 1"),
        HEADER.replace("status: active", "status: ACTIVE"),
        HEADER.replace("supersedes: []", "supersedes: []\nextra: ignored"),
        "\n" + HEADER,
    ],
)
def test_bad_headers_cannot_misclassify_world_content(root: Path, header: str) -> None:
    path = write(root, source(FIRST), header)
    with pytest.raises(SourceError):
        read_document(path, root)


@pytest.mark.parametrize(
    ("ref", "code"),
    [("missing", "REFERENCE"), ("fact:pilot-name", "REFERENCE"), ("test.md", "PARSE")],
)
def test_explicit_refs_must_resolve_to_subjects(root: Path, ref: str, code: str) -> None:
    write(root, source(FIRST.replace('"account"', f'"{ref}"'), SECOND))
    report = check_sources(root)
    source_issues = [issue for issue in report.issues if issue.path == "canon/test.md"]
    assert len(source_issues) == 1
    assert source_issues[0].code == code


def test_cross_file_subject_links_do_not_create_new_facts(root: Path) -> None:
    write(root, source(FIRST))
    write(
        root,
        source(SECOND).replace(" {#account}", ""),
        HEADER.replace("id: test", "id: other"),
        "other.md",
    )
    report = check_sources(root)
    assert report.issues == []
    assert len(report.active_facts) == 2
    assert [fact.refs for fact in report.active_facts] == [["account"], ["account"]]


@pytest.mark.parametrize("kind", ["file", "subject", "fact", "reference"])
def test_collisions_and_duplicate_links_are_errors(root: Path, kind: str) -> None:
    write(root, source(FIRST))
    other = source(SECOND).replace("{#account}", "{#other}")
    header = HEADER.replace("id: test", "id: other")
    if kind == "file":
        header = HEADER
    elif kind == "subject":
        other = other.replace("{#other}", "{#account}")
    elif kind == "fact":
        other = other.replace("fact:pilot-name", "fact:pilot-credit")
    else:
        other = other.replace('["account"]', '["account", "account"]')
    write(root, other, header, "other.md")
    assert "DUPLICATE" in {issue.code for issue in check_sources(root).issues}


def test_replacement_preserves_retired_source_and_excludes_it_from_active_context(
    root: Path,
) -> None:
    retired = FIRST.replace('"refs": ["account"]', '"refs": ["account"], "status": "retired"')
    replacement = SECOND.replace(
        '"refs": ["account"]', '"refs": ["account"], "supersedes": ["fact:pilot-credit"]'
    )
    write(root, source(retired, replacement))
    report = check_sources(root)
    assert report.issues == []
    assert [fact.key for fact in report.active_facts] == ["fact:pilot-name"]
    assert len(report.documents[0].facts) == 2
    assert report.documents[0].facts[0].text == "The surviving logs credit the pilot."


@pytest.mark.parametrize("target", ["fact:missing", "fact:pilot-credit", "fact:pilot-name"])
def test_missing_self_and_still_active_replacement_targets_fail(root: Path, target: str) -> None:
    first = FIRST.replace('"refs": ["account"]', f'"supersedes": ["{target}"]')
    write(root, source(first, SECOND))
    assert "SUPERSEDES" in {issue.code for issue in check_sources(root).issues}


def test_cycles_in_retired_facts_cannot_corrupt_history_resolution(root: Path) -> None:
    first = FIRST.replace(
        '"refs": ["account"]', '"status": "retired", "supersedes": ["fact:pilot-name"]'
    )
    second = SECOND.replace(
        '"refs": ["account"]', '"status": "retired", "supersedes": ["fact:pilot-credit"]'
    )
    write(root, source(first, second), HEADER.replace("status: active", "status: retired"))
    report = check_sources(root)
    assert {issue.code for issue in report.issues} == {"CYCLE"}
    assert len(report.issues) == 2


def test_file_retirement_overrides_fact_status_and_source_refs_need_active_subject(
    root: Path,
) -> None:
    first = FIRST.replace('"refs": ["account"]', '"status": "active"')
    write(root, source(first), HEADER.replace("status: active", "status: retired"))
    header = HEADER.replace("id: test", "id: replacement").replace(
        "supersedes: []", "supersedes: [test]"
    )
    write(root, source(SECOND).replace(" {#account}", ""), header, "replacement.md")
    report = check_sources(root)
    assert len(report.active_facts) == 1
    assert [issue.code for issue in report.issues] == ["REFERENCE"]
    assert "retired subject account" in report.issues[0].detail


def test_source_hash_tracks_bytes_while_text_hash_ignores_wrapping(root: Path) -> None:
    path = write(root, source(FIRST))
    original = read_document(path, root)
    path.write_bytes(
        path.read_bytes().replace(b"surviving logs", b"surviving\n   logs").replace(b"\n", b"\r\n")
    )
    wrapped = read_document(path, root)
    assert wrapped.source_hash == hashlib.sha256(path.read_bytes()).hexdigest()
    assert wrapped.source_hash != original.source_hash
    assert wrapped.facts[0].text_hash == original.facts[0].text_hash


def test_missing_or_empty_core_cannot_return_a_successful_check(root: Path) -> None:
    write(root, source(FIRST))
    (root / "core/TIME.md").unlink()
    assert [issue.code for issue in check_sources(root).issues] == ["CORE"]
    (root / "core/TIME.md").write_text(" \n")
    with pytest.raises(SourceError, match="empty Tier 0"):
        load_core(root)


def test_operator_can_check_content_before_runtime_is_configured(root: Path) -> None:
    write(root, source(FIRST))
    env = {
        key: value for key, value in os.environ.items() if key not in {"DATABASE_URL", "MEDIA_ROOT"}
    }
    env["PYTHONPATH"] = str(Path(__file__).resolve().parents[2] / "src")
    result = subprocess.run(
        [sys.executable, "-c", "from station.cli import main; main()", "canon-lint", "--json"],
        cwd=root,
        env=env,
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["issues"] == []
    assert report["documents"][0]["facts"][0]["key"] == "fact:pilot-credit"
