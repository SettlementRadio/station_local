"""`make music-tag` — the resolution rule, which is where a wrong licence would come from.

No test writes a tag. ffmpeg and ffprobe are two calls §29 does not want a test of, and the write
already refuses to replace a file whose audio checksum or tags did not survive the copy — a check
that runs on every one of the 500 files rather than once in CI.

What is worth testing is D-062's resolution: a song's `take:` block first, the album's
`generation:` block for anything null there. That rule is the only reason 45 files can be tagged
from four metadata blocks — 104 of them as of M-30 — and getting it wrong writes a
plausible-looking wrong licence period
into a file that will one day be all the evidence there is (COMMISSION.md §9).

The tests that read the real lyrics files do so because the shape M-17 fixed is what this reads and
a change to it should turn something red here rather than at 02:00.

The last block is M-51's: the licence period a take claims has to be the right shape, have evidence
behind it and name the month the take was made in. Those are counted in `check.py`; they are tested
here because this is the file about where a wrong licence comes from.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from station.music import check, tag, writing

ROOT = Path(__file__).resolve().parents[2]
MUSIC = ROOT / "music"

ALBUM = {
    "model_version": "v5.5",
    "licence_period": "suno-pro-2026-08",
    "generated_on": "2026-08-15",
    "ai_generated": True,
}


def _album_file(
    generation: dict[str, object] | None, take: dict[str, object] | None
) -> dict[str, object]:
    """One lyrics file cut down to the fields tagging reads."""
    song: dict[str, object] = {"id": "s_0001", "title": "Meet Me at Noon", "track_number": 1}
    if take is not None:
        song["take"] = take
    return {"album": {"id": "al_001"}, "generation": generation, "songs": [song]}


def _one(generation: dict[str, object] | None, take: dict[str, object] | None) -> tag.Song:
    parsed = tag._AlbumFile.model_validate(_album_file(generation, take))
    return tag._album_songs(MUSIC, Path("al_001.yaml"), parsed)[0]


def test_the_album_block_fills_in_what_the_take_leaves_null() -> None:
    """The shape the pilot is actually written in: one sitting, one band, four values recorded once."""
    song = _one(ALBUM, {"attempts": 1, "model_version": None, "file": "music/audio/x/01.mp3"})
    assert song.provenance.tags() == {
        "AI_GENERATED": "true",
        "AI_MODEL_VERSION": "v5.5",
        "LICENCE_PERIOD": "suno-pro-2026-08",
        "GENERATION_DATE": "2026-08-15",
    }


def test_the_song_wins_where_it_says_something() -> None:
    """A song re-generated later carries its own model and date — that is why D-062 reads it first."""
    song = _one(
        ALBUM,
        {"model_version": "v6.0", "generated_on": "2026-09-02", "file": "music/audio/x/01.mp3"},
    )
    assert song.provenance.model_version == "v6.0"
    assert song.provenance.generated_on == "2026-09-02"
    assert song.provenance.licence_period == "suno-pro-2026-08"  # still the album's


def test_an_unquoted_yaml_date_and_a_quoted_one_are_the_same_tag() -> None:
    """YAML reads `2026-08-15` as a date object and `'2026-08-15'` as text. One day, one tag."""
    loaded = yaml.safe_load("generated_on: 2026-08-15")
    assert tag._Block.model_validate(loaded).generated_on == "2026-08-15"


def test_a_song_that_cannot_say_what_it_was_made_under_fails_loudly() -> None:
    """§25: never silently produce nothing. An untagged file is a file nobody may broadcast."""
    with pytest.raises(tag.TagError, match="licence_period"):
        _one({"model_version": "v5.5"}, {"generated_on": "2026-08-15", "file": "a/01.mp3"})


def test_a_take_declared_not_machine_generated_is_refused() -> None:
    """Writing `AI_GENERATED=false` into a Suno take would be a compliance lie, not a tag."""
    with pytest.raises(tag.TagError, match="ai_generated"):
        _one({**ALBUM, "ai_generated": False}, {"file": "a/01.mp3"})


def test_a_song_with_no_take_yet_is_not_a_song_to_tag() -> None:
    """Lyrics are written before the Suno sitting; a song with no take has no file to write into."""
    parsed = tag._AlbumFile.model_validate(_album_file(ALBUM, None))
    assert tag._album_songs(MUSIC, Path("al_001.yaml"), parsed) == []


def test_every_filed_take_resolves_to_four_values() -> None:
    """The real files, in the shape al_001.yaml fixes: every take can name its own licence.

    The count is derived rather than written down — it was 45 at M-18 and grows with every Suno
    card — but the invariant does not move: a take that cannot say what it was made under is a take
    nobody may broadcast (§9).
    """
    filed = [
        song
        for path in sorted((MUSIC / writing.LYRICS_DIR).glob("*.yaml"))
        for song in yaml.safe_load(path.read_text(encoding="utf-8"))["songs"]
        if song.get("take") and song["take"].get("file")
    ]
    songs = tag.load_songs(MUSIC)
    assert len(songs) == len(filed) > 0
    assert all(len(song.provenance.tags()) == len(tag.TAG_KEYS) for song in songs)


def test_every_take_points_at_a_file_under_the_audio_root() -> None:
    """A path resolved from the wrong root would report forty-five files waiting for audio."""
    audio = (MUSIC / tag.AUDIO_DIR).resolve()
    assert all(audio in song.path.resolve().parents for song in tag.load_songs(MUSIC))


# --- the licence invariants that are arithmetic (M-51) ------------------------------------------
#
# M-40's rule is prose and was missed once. A period is `<vendor>-<tier>-<YYYY>-<MM>` (D-098 moved
# that here from a `startswith("suno-")` that passed `suno-x`), it names a file in
# `music/licence-evidence/`, and it is the month in the take's own `suno_created`.

EVIDENCE = ("2026-08-suno-terms.pdf", "2026-09-suno-licence-note.md")


def _licence(
    tmp_path: Path, period: str, created: str | None, evidence: tuple[str, ...] = EVIDENCE
) -> str:
    """One take on one album, against an evidence folder holding `evidence` and nothing else."""
    take: dict[str, object] = {
        "file": "music/audio/x/01.mp3",
        "licence_period": period,
        "suno_created": created,
    }
    lyrics = tmp_path / "music" / tag.LYRICS_DIR
    lyrics.mkdir(parents=True)
    (lyrics / "al_001.yaml").write_text(yaml.safe_dump(_album_file(ALBUM, take)))
    (tmp_path / "music" / check.EVIDENCE_DIR).mkdir()
    for name in evidence:
        (tmp_path / "music" / check.EVIDENCE_DIR / name).write_text("")
    return "\n".join(problem.line() for problem in check.check_licences(tmp_path))


def test_every_filed_take_claims_its_own_month_with_evidence_behind_it() -> None:
    """The one that runs on the real thing: `make check` is red whenever this is not empty."""
    problems = check.check_licences(ROOT)
    assert not problems, "a take claims a licence it cannot show:\n" + "\n".join(
        p.line() for p in problems
    )


def test_a_take_in_the_month_it_claims_with_evidence_reports_nothing(tmp_path: Path) -> None:
    assert _licence(tmp_path, "suno-pro-2026-08", "2026-08-15T10:00:00Z") == ""


def test_augusts_period_on_a_september_take_is_named(tmp_path: Path) -> None:
    """The mistake `al_102`'s copied `generation:` block would have made, silently (D-098)."""
    found = _licence(tmp_path, "suno-pro-2026-08", "2026-09-01T11:29:55Z")
    assert found.startswith("al_001: track 1 (s_0001")
    assert "created 2026-09-01T11:29:55+00:00" in found


@pytest.mark.parametrize(
    ("period", "created", "prefix"),
    [
        ("suno-pro-2026-10", "2026-10-02T09:00:00Z", "2026-10-suno-"),
        ("udio-pro-2026-09", "2026-09-02T09:00:00Z", "2026-09-udio-"),
    ],
)
def test_a_period_with_no_evidence_file_is_named(
    tmp_path: Path, period: str, created: str, prefix: str
) -> None:
    """The vendor is part of the prefix: Suno's September terms are not another generator's."""
    found = _licence(tmp_path, period, created)
    assert found == (
        f'al_001: track 1 (s_0001 "Meet Me at Noon") claims {period}, '
        f"and no file in music/licence-evidence/ begins {prefix}"
    )


def test_a_note_is_evidence_enough_without_a_pdf_of_its_own(tmp_path: Path) -> None:
    """2026-09's evidence is August's PDF, named by September's note — a correct state (D-098)."""
    only_note = ("2026-09-suno-licence-note.md",)
    assert _licence(tmp_path, "suno-pro-2026-09", "2026-09-04T15:23:35Z", only_note) == ""


@pytest.mark.parametrize("period", ["banana", "suno-x", "suno-pro-2026-13"])
def test_a_period_that_is_not_the_shape_is_named(tmp_path: Path, period: str) -> None:
    assert "which is not <vendor>-<tier>-<YYYY>-<MM>" in _licence(tmp_path, period, None)


def test_a_take_with_no_creation_time_cannot_prove_its_month(tmp_path: Path) -> None:
    assert "records no suno_created" in _licence(tmp_path, "suno-pro-2026-08", None)


def test_a_missing_evidence_folder_stops_the_check_rather_than_passing_it(tmp_path: Path) -> None:
    (tmp_path / "music").mkdir()
    with pytest.raises(check.CheckError, match="licence-evidence"):
        check.check_licences(tmp_path)
