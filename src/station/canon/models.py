"""Separate a subject's name from the identities of the assertions made about it."""

from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

Domain = Literal[
    "politics",
    "finance",
    "sport",
    "conflict",
    "crime",
    "technology",
    "health",
    "art",
    "culture",
    "history",
    "religion",
    "celebrity",
    "fashion",
    "music",
    "logistics",
    "geography",
    "peoples",
]
Status = Literal["active", "retired"]
KEY_PATTERN = r"^[a-z][a-z0-9]*(?:[-:][a-z0-9]+)*$"
Key = Annotated[str, Field(pattern=KEY_PATTERN)]
FactKey = Annotated[str, Field(pattern=r"^fact:[a-z][a-z0-9]*(?:[-:][a-z0-9]+)*$")]


class SourceModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)


class Header(SourceModel):
    id: Annotated[str, Field(pattern=r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")]
    domain: Domain
    scope: Literal["universe", "station"]
    status: Status
    supersedes: list[str]
    station_id: Annotated[int, Field(gt=0)] | None = None


class FactMetadata(SourceModel):
    refs: list[Key] = Field(default_factory=list)
    supersedes: list[FactKey] = Field(default_factory=list)
    status: Status | None = None


class Anchor(SourceModel):
    key: Key
    title: str
    line: int


class Fact(SourceModel):
    key: FactKey
    text: str
    text_hash: str
    line: int
    number: int
    refs: list[Key]
    supersedes: list[FactKey]
    status: Status


class Document(SourceModel):
    path: str
    source_hash: str
    header: Header
    prose: str
    anchors: list[Anchor]
    facts: list[Fact]
    has_fact_section: bool


class CoreSource(SourceModel):
    path: str
    text: str


class Issue(SourceModel):
    path: str
    line: int = 1
    code: str
    detail: str


class Report(SourceModel):
    documents: list[Document]
    core: list[CoreSource]
    excluded: list[str]
    issues: list[Issue]

    @property
    def active_facts(self) -> list[Fact]:
        return [fact for doc in self.documents for fact in doc.facts if fact.status == "active"]
