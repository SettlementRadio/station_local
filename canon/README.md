# canon/ — the world bible

Markdown is the authored source of truth; the planned database projection is derived. Read
[`SPIRIT.md`](SPIRIT.md) for the product's idea and its debt to twentieth-century science fiction,
then this contract for the source format. [`COMMISSION.md`](COMMISSION.md) is the writer's brief.
These are the only three canon authoring guides.

**Available now:** `make canon-lint` reads the sources and checks their structure and explicit
links. **Not built:** `canon-check`, `canon-sync`, domain-summary generation and production
retrieval. The tiers below describe their required inputs, not a running RAG pipeline.

## 1. Content membership and the file shape

The loader explicitly excludes `canon/README.md`, `canon/SPIRIT.md` and `canon/COMMISSION.md`.
They must not carry frontmatter. Every other Markdown file under `canon/` must be world content
with this header at the very start; an accidental note or missing header is an error, never a
silent omission. Keep other working notes outside this folder.

```yaml
---
id: economy
domain: finance
scope: universe
status: active
supersedes: []
---
```

`id` is a permanent, globally unique file ID, independent of the filename. Lowercase letters,
digits and separating hyphens only, starting with a letter. `domain` is from §2. `scope` is
`universe` or `station`; station scope requires a positive integer `station_id`, and universe
scope omits it. `status` is `active` or `retired`. `supersedes` is a list of **file IDs** this file
replaces, not fact keys; each target must exist and be retired. Unknown or duplicate header
fields fail validation.

The numeric filename prefix is human reading order. Renaming a file does not rename its `id`
or any fact or subject within it. Several files may share a domain.

After the header, put the document title and any authoring preface **before the first `## `
heading**. World prose starts at that heading and ends at `## Canon facts`; the numbered list
is the last section. No authoring instructions, filenames or generation machinery belong in
either world prose or active facts. Quoted beliefs and sayings inside world prose remain content.

**Tier 0 has a separate allowlist:** `core/STATION.md`, then `core/TIME.md`, whole and verbatim.
`core/COMMISSION.md` and any other files in `core/` are excluded. Adding a file never silently
enlarges the station's instructions. Cast cards and programme register rules have their own
explicit selection (ARCHITECTURE §5); none of these is a retrieved canon fact.

## 2. The seventeen domains — a closed list

> `politics` · `finance` · `sport` · `conflict` · `crime` · `technology` · `health` · `art` ·
> `culture` · `history` · `religion` · `celebrity` · `fashion` · `music` · `logistics` ·
> `geography` · `peoples`

Use one per file. `PROGRAMMING.md` §3 defines their editorial uses. The planned domain summaries
and retrieval diversity cap use this same list; adding a domain is a product decision.

## 3. Fact identity and subject identity

A fact is one independently usable assertion, usually 1–3 sentences. Keep the qualifications
needed to understand it. Split unrelated claims; do not split an assertion from its attribution.

| Identity | Source syntax | Purpose |
|---|---|---|
| File ID | `id: economy` in frontmatter | Stable document identity |
| Subject anchor | `### The Frontier League {#faction:frontier-league}` | An entity or topic described in prose |
| Fact key | `{#fact:polities-022}` at the end of a numbered assertion | Permanent identity of one assertion |
| Text hash | Computed SHA-256 of the assertion with whitespace normalised | Detect a wording change; never used as identity |

**Every fact has an explicit key.** The parser never invents one from the subject, heading,
filename, list number or text. Existing numeric suffixes were assigned once during migration;
they are now opaque names. Reordering or inserting facts changes display numbers, never keys.
Preserve keys through edits, moves and a rebuild from Markdown alone. New descriptive keys such
as `fact:port-claim-restitution` are welcome. Never reuse a retired key for a different assertion.

Subject anchors and fact keys start with a lowercase letter and use lowercase letters, digits,
hyphens and colons as separators. `fact:` is reserved for assertions. `faction:` and `ship:`
identify those subjects; existing plain subject anchors remain valid. All subject anchors and
fact keys must be unique across the corpus. A heading anchor is **not** an assertion.

An optional, three-space-indented JSON comment attaches structured metadata to a fact:

```markdown
22. **The Pairing Ledger publishes linked bargains among the Frontier League, Core Consolidationists,
    and Betweeners' Rights, so a settlement can see what tariff, appointment, standards concession,
    or relay repair was traded for its caucus's support.** {#fact:polities-022}
    <!-- canon: {"refs": ["the-pairing-ledger", "faction:frontier-league", "faction:core-consolidationists", "faction:betweeners-rights"]} -->
```

`refs` names explicitly declared **subject anchors** anywhere in the corpus. One subject can have
many facts, and one fact can refer to several subjects. There is no inheritance from the nearest
heading: the list is at the end of the file. Write the subject's name in the assertion too, so it
makes sense when retrieved alone. Metadata is removed from the assertion text before hashing or
embedding. Links support integrity and later joins; they do not consume retrieval seats.

The only metadata fields are `refs`, `supersedes` (lists, default empty) and `status` (`active` or
`retired`, default inherited from the file). A retired file retires all its facts regardless of
their local status. Use valid JSON on one line, with no duplicate fields. Continuation lines
require at least three spaces. Number the list consecutively from 1, including retired entries.

**Current migration limits:** all existing assertions have keys; existing subject anchors are
preserved. Explicit links are curated, not inferred from every capitalised name. A missing link
does not mean the assertion has no subject. `canon-lint` checks declared links, not every name in
natural language; settlement, music and figure database joins remain future ingestion work.

## 4. Versions, replacement and historical evidence

An edit to the same assertion keeps its key and changes its text hash. A genuinely different
assertion gets a new key. To replace one, retain the old assertion with `"status": "retired"`
and put its key in the new fact's `"supersedes"` list. Targets must exist, be retired and differ
from the replacement; cycles and duplicate targets fail. File replacement uses the analogous
frontmatter fields, but targets file IDs. Retired blocks or retired files stay in source so a
clean rebuild can recover their identities and links.

Update active world prose when retiring or replacing an assertion: it remains an independent
summary input. Retiring a fact does not automatically remove the same claim from a prose paragraph.

A stable key alone does **not** preserve old wording. The planned sync must retain immutable
fact versions, source snapshots and the exact assembled context used for a broadcast. Historical
coverage uses that saved version or the actual recorded quote. Following a supersession chain to
today's text would rewrite what the station once knew; it is never historical rendering.

The parser reports each file's SHA-256 over its original bytes, as well as each fact's text hash.
A source snapshot must identify the files actually used, including local uncommitted edits;
a Git commit alone is insufficient. Snapshot storage, version persistence and broadcast linkage
are not implemented by the source checker.

## 5. Prose, facts and attribution

| Source | Planned use | Consequence |
|---|---|---|
| Active world prose | Tier 1: a reviewed summary for each domain, shipped on every call | Shapes both claims and tone on air |
| Active numbered assertions | Tier 2: hybrid search, reranking, at most 12 facts per domain | Specific details can be retrieved individually |
| Guides and authoring prefaces | Writer instructions only | Never summarised, embedded or sent as world knowledge |
| Retired content | Historical evidence only | Never current context |

Both prose and facts can influence what is said. A detail buried in prose has no reliable
individual retrieval path and may be lost in compression; it is not protected from being spoken.
Promote important particulars to the fact list, and review summaries for lost constraints,
attribution and voice. Repetition between a prose explanation and its fact is useful; competing
facts that merely restate each other waste retrieval capacity.

**Attribution travels with the assertion.** Write “the Children of the Signal hold that…” or
“the surviving logs credit…” when reporting belief, legend or disputed memory. State who claims
what, what the evidence permits and what remains unknown. A legal classification does not settle
consciousness; a legend is not confirmed history. Neither a heading, a contextual prefix nor
nearby prose may supply the only qualifier. Preserve qualifiers during summaries and generation;
do not reward their removal as a reduction in hedging.

**Future facts are facts within the fiction.** The setting is real time plus six centuries.
Established capabilities can exceed contemporary engineering and biology. State what the
fictional civilisation can do, alongside the costs or boundaries needed to understand it.
Do not attach a present-day feasibility disclaimer to an established capability or infer a
prohibition from what today's science has not demonstrated. Distinguish chosen setting limits
from scientific uncertainty within the story; new persistent capabilities still follow §6's
authoring authority.

When correcting an overrestrictive assertion, repair its active prose as well as its fact.
Retain the prior wording in history, and use explicit retirement/replacement when the claim is
replaced. Review parsed active facts for positive future capability, not just a list of things
that cannot happen. Source checks do not measure that editorial balance.

Plain, concrete facts support distinct daytime, news and night registers. Rich prose and mature
wonder still belong here. The source checker does not judge literary quality or prove a summary
preserves the product's DNA; those require reading and, when available, listening.

## 6. Who may establish what

| Material | Authority and boundary |
|---|---|
| Lasting geography, institutions, recurring customs, historical figures | Operator-authored canon; proposed persistent additions return to source review |
| Station identity and clock | The two allowed core files; the year offset remains `real year + 600` |
| Presenter identity and speech | Approved cast cards; no independent biography invented by a script |
| Artists, bands, repertoire, dates, playability | Existing music wiki and derived catalogue identities; canon supplies cultural context and reuses those identities |
| Living public figures, current offices, dated occurrences | Planned world-state records, reusing known identities; the tick may evolve events within canon's limits |
| Transitions, jokes and incidental colour | A script may phrase and connect supported material; it may not invent a persistent institution, technical capability, biography, result or historical claim |

An annual observance is canon; this year's occurrence is a beat. Living artists already established
in the music wiki are not replaced by newly invented tick figures. Factions and ships have subject
anchors and associated facts, not one fact standing in for a whole entity. Settlements and figures
will also have database rows where joins require them; source-to-row mapping must be explicit.

When evidence is absent, say it is unknown, preserve an attributed disagreement or choose another
supported angle. Retrieval silence is not permission to invent a fact. Current world records must
distinguish when something happened from when the station could know it. A late-arriving report
cannot support an earlier broadcast merely because a nightly batch already generated its text.

## 7. Checks available now and checks still planned

`make canon-lint` is read-only and model-free. It checks the two core inputs, explicit guide
exclusion, frontmatter, fact sections and numbering, ID syntax and uniqueness, explicit subject
references, retirement and supersession integrity. It reports file/line diagnostics and exits
nonzero on any issue. `make canon-lint JSON=1` emits the parsed sources and diagnostics as JSON.

`make check` covers code formatting, lint, typing, module sizes and unit tests, including parser
regressions, then runs `station canon-lint` against the current corpus as its last step. A source
issue fails the gate. Passing establishes structural validity, not semantic completeness.

The full seven-pass `canon-check` remains planned (ARCHITECTURE §7): source parsing, contradiction
review, summary review, wider entity resolution, originality screening, register diagnostics and
timeline review. No model pass, Git hook, database sync, embedding, summary generation, retrieval
score or broadcast-quality verdict is supplied by `canon-lint`. Do not label a source-coverage
comparison Recall@10 or Recall@40; those need the running retriever and fixed relevance judgements.

## 8. Current coverage and writer's checklist

| File | Domain | File | Domain |
|---|---|---|---|
| `05-worlds.md` | geography | `50-daily-life.md` | culture |
| `06-gazetteer.md` | geography | `51-observances.md` | culture |
| `10-history.md` | history | `52-sports.md` | sport |
| `11-earth.md` | history | `54-health.md` | health |
| `12-crossings.md` | history | `55-language.md` | culture |
| `15-figures.md` | history | `56-style.md` | fashion |
| `20-peoples.md` | peoples | `58-knowledge.md` | culture |
| `25-other-minds.md` | technology | `60-faith.md` | religion |
| `30-polities.md` | politics | `65-arts.md` | art |
| `35-economy.md` | finance | `70-music.md` | music |
| `36-logistics.md` | logistics | `72-celebrity.md` | celebrity |
| `40-law.md` | crime | `75-technology.md` | technology |
| `41-crime.md` | crime | `78-communication.md` | logistics |
| `45-conflict.md` | conflict | `80-cosmos.md` | geography |

All seventeen domains have content across 28 world files. The current corpus has 463 numbered
entries: 450 active and thirteen retained as retired history. The original identity migration's 381
keys remain. The foundation revision and its future-capability correction added 25 entries; the
institutions revision added 23 and retired six duplicates, production-only instructions or replaced
claims. The culture revision adds 14 entries and retires four production-only assertions; their
editorial requirements remain in COMMISSION §4F. Earlier assertion identities and retired wording remain available as historical evidence.
The observance/sport/music revision adds twenty entries and retires one song-authoring rule,
whose full wording is retained in music/COMMISSION. All nine observances now have explicitly linked
facts. Old System origin dates now sit at least two years before local issue (D-115); a clean
structural check does not verify that convention, which is an authoring rule. A domain count or a twelve-fact retrieval cap does not prove coverage or variety: check
the questions a programme needs to answer and the distinct particulars available to it.

- Keep frontmatter, subject anchors and permanent fact keys intact.
- Keep authoring instructions outside world prose and active assertions.
- Give important detail a searchable fact, with its subject and qualifications included.
- Declare explicit links where needed; read neighbouring files and reuse established identities.
- Run `make canon-lint` and resolve or explicitly record every remaining issue.
- Review the substance against `SPIRIT.md`: humane SF, material constraints, difference, uncertainty
  and earned hope, expressed through original people, places and things.
