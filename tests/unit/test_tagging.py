"""`station/tagging.py` — the one rule here that decides whether a file gets written at all.

From September 2026 Suno signs every download with a C2PA content credential held in the ID3 tag,
and the signature covers the whole file: ffmpeg's remux drops it, and even adding four frames in
place breaks its hash (D-117). So a file carrying one is never written, and the check has to run
before anything else touches the file.

No test writes a tag or calls ffmpeg (see `test_music_tag.py`). These build the first bytes of an
mp3 by hand, which is all `sealed` reads, and prove that a sealed file comes back byte-identical.
"""

from __future__ import annotations

from pathlib import Path

from station import tagging

PROVENANCE = tagging.Provenance(
    licence_period="suno-pro-2026-09",
    generated_on="2026-09-04",
    model_version="v5.5",
    ai_generated=True,
)
AUDIO = b"\xff\xfb\x90\x64" + bytes(400)  # an mp3 frame header, then silence standing in for audio


def _syncsafe(size: int) -> bytes:
    """ID3v2's tag size: four bytes of seven bits each."""
    return bytes((size >> shift) & 0x7F for shift in (21, 14, 7, 0))


def _frame(frame_id: bytes, body: bytes) -> bytes:
    """One ID3v2.4 frame: id, syncsafe size, two flag bytes, body."""
    return frame_id + _syncsafe(len(body)) + b"\x00\x00" + body


def _mp3(tmp_path: Path, frames: bytes, after: bytes = AUDIO) -> Path:
    path = tmp_path / "take.mp3"
    path.write_bytes(b"ID3\x04\x00\x00" + _syncsafe(len(frames)) + frames + after)
    return path


def _manifest() -> bytes:
    """A `GEOB` frame shaped like Suno's: encoding, MIME, filename, description, then the store."""
    return _frame(b"GEOB", b"\x03application/c2pa\x00c2pa\x00c2pa manifest store\x00jumb")


def test_a_file_carrying_a_content_credential_is_sealed(tmp_path: Path) -> None:
    assert tagging.sealed(_mp3(tmp_path, _frame(b"TIT2", b"\x031171\x00") + _manifest()))


def test_a_sealed_file_is_left_byte_for_byte_as_it_was(tmp_path: Path) -> None:
    """The seal is checked before any read or write — no ffprobe, no ffmpeg, no temp copy."""
    path = _mp3(tmp_path, _manifest())
    before = path.read_bytes()
    assert tagging.apply(path, PROVENANCE) == (tagging.SEALED, tagging.SEALED_NOTE)
    assert path.read_bytes() == before
    assert sorted(p.name for p in tmp_path.iterdir()) == ["take.mp3"]


def test_an_ordinary_tag_is_not_sealed(tmp_path: Path) -> None:
    """Every file filed before September 2026 has a tag and no credential, and is tagged as before."""
    assert not tagging.sealed(_mp3(tmp_path, _frame(b"TXXX", b"\x03comment\x00made with suno")))


def test_the_bytes_only_count_inside_the_tag(tmp_path: Path) -> None:
    """The same bytes in the audio after the tag must not seal a file by accident."""
    path = _mp3(tmp_path, _frame(b"TIT2", b"\x031171\x00"), after=AUDIO + b"application/c2pa")
    assert not tagging.sealed(path)


def test_a_file_with_no_id3_tag_is_not_sealed(tmp_path: Path) -> None:
    path = tmp_path / "bare.mp3"
    path.write_bytes(AUDIO)
    assert not tagging.sealed(path)
