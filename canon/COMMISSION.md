# COMMISSION.md — writing new canon for Settlement Radio

> **For a commissioned writer.** Everything you need to produce a canon file that loads, passes
> validation, and sounds like the world. Read this once end to end before you start, then
> [`SPIRIT.md`](SPIRIT.md) — the creative brief — which is what makes the writing *good*. This file
> only makes it correct.
>
> **This file is not world content.** It is explicitly excluded by name, along with README and
> SPIRIT. All three must omit frontmatter. `make canon-lint` checks sources now; full RAG
> ingestion and the seven-pass `canon-check` remain planned.

**The premise.** Six centuries on from now, humanity lives across the planets, moons and habitats
of a compact multiple-star system. Ordinary trunk journeys take weeks or months; local ferries
can be shorter. No ship or signal exceeds light speed. Settlement Radio follows the relay roads,
its common programme reaching different listeners after different delays. Earth is the distant
interstellar origin: its signals take years and its ships much longer.

---

## 1. What to write

**This file is the standing brief.** Sections 2–6 are the contract and do not change between
commissions. README §2's domain list is closed, so a commission is always *more depth in an existing
domain*, never a new one.

All seventeen domains have content. After the institutions revision, `30-polities.md` has 26
active facts and `45-conflict.md` has 25; `41-crime.md` has 18 numbered entries, 16 active, and
`36-logistics.md` has 14 active facts. These are file counts, not domain totals. Further work should
answer specific missing questions and supply distinct useful particulars; a fact count does not
prove variety. The 12-per-domain retrieval cap limits a context, not the amount or quality a domain
needs. `51-observances.md` now has twelve facts covering its nine observances.

**Format:** extend existing files where appropriate. Keep every existing fact key through edits
and reordering; give each new assertion its own permanent key. Match the file's wrapping, roughly
100 characters. Preserve useful institutional detail, while asking who has power, who bears the
cost, and what happens when a good rule fails. An in-world safeguard is not proof that a domain
needs no editorial scrutiny.

### What each domain covers, and the trap in it

**`30-polities.md` — politics.** Council votes, tariffs, appointments, factional manoeuvre,
settlement autonomy.
> **The trap: all process, no consequence.** Every political item must reach someone it affects. A
> fact about a procedure is worth little; a fact about what the procedure does to a person is worth
> a programme.

**`45-conflict.md` — conflict and military.** Border disputes, blockades, patrol incidents,
veterans, the aftermath of the old war. **This domain is sensitive.**
> **The trap: spectacle.** Cover consequence and cost — never hardware, never tactics. **Nothing
> here should read as thrilling.** The strongest form this domain takes is oral history: what the
> old war did to the people who came back, and to the places that waited. Write that.

---

### What the first commission established — read these before writing

`72-celebrity.md` · `41-crime.md` · `36-logistics.md` · `11-earth.md` · `12-crossings.md` ·
and the top-ups to `52-sports.md`, `56-style.md`, `54-health.md`, `20-peoples.md`.

Five lessons came out of them, in the order they matter:

1. **Give important texture a searchable fact.** Prose feeds domain summaries and can influence
   speech, but does not provide reliable individual retrieval. The tribunal's dry socks and a
   celebrity's distinctive working habit need facts if programmes should be able to find them.

2. **Extend a neighbouring fact; never restate it.** `36-logistics.md` took burn day — already
   established in `70-music.md` as lane-rock's great occasion — and wrote the freight crew's side of
   the same day. `12-crossings.md` made Brekka Voss's rediscovery (`15-figures.md`) the *reason*
   historians keep *unknown* distinct from *dead*. Reading the neighbouring files is not a
   consistency chore; it is where the strongest material comes from.

3. **Write capabilities and consequences, not actionable procedure.** Every domain has a trap
   (§4F). `54-health.md` can describe patient-grown organs, advanced diagnostics and adaptive care
   alongside who gets seen, who travels and where they stay. It must not supply real treatment
   instructions. Explaining what future medicine enables is part of the setting, not medical advice.

4. **Anchor to canon without using a year.** `11-earth.md` and `72-celebrity.md` both date a figure
   against Breathe Easy's unreliable first air plant (`06-gazetteer.md`) rather than a date. That is
   the hardest rule in §4A and it is always solvable this way.

5. **Ground the abstract in a named place.** `20-peoples.md` had ten facts about categories of
   human; its top-up added four customs belonging to four specific worlds — Meridian's storm-kin,
   Cold Harbor's Night Answer, the Forge knock, Ashfall's Second Address. A custom a world actually
   keeps is worth more than a paragraph about what its people are like.

**On real subjects:** `11-earth.md` uses invented in-world artefacts to remember Earth. The
approved naming boundary also permits established Solar System names and the music guide's Old
System vocabulary; it does not permit real authors, performers, works, brands or franchises in
world content. Preserve existing music identities instead of inventing parallel versions.

**Two mechanical notes.** A top-up may **edit** the facts already there, not only append; editing is
identity-preserving only if its explicit key stays fixed. Historical wording also needs saved
versions; a stable key alone does not preserve it (README §4). And **match the existing file's
line wrapping** — roughly 100 characters. `52-sports.md` came back with 800-character paragraphs,
which load fine but make every future one-word change look like a full rewrite in version control.

---

## 2. The header block

**Every content file opens with this, before anything else. No blank line above it.**

```yaml
---
id: celebrity
domain: celebrity
scope: universe
status: active
supersedes: []
---
```

- **`id`** — a permanent file ID, initially a readable slug. Unique across the folder; do not
  change it when renaming the file.
- **`domain`** — from README §2's closed list. **Copy it exactly.** There are seventeen domains in the whole
  system and they are a closed list; you cannot invent one, and a typo will fail the load.
- **`scope`** — always `universe` for everything in this commission.
- **`status`** — always `active`.
- **`supersedes`** — always `[]`.

**A content file without this block fails validation.** Only the three named authoring guides
are excluded; an accidental fourth note must not disappear silently. The number in the filename (`41-`, `72-`)
is human reading order and carries no meaning — just don't reuse a number already in the folder.

---

## 3. Format

A file has two kinds of writing in it, and both are used.

### Prose sections — `## Some Topic`

Write **1,000–2,000 words** across two to five `## ` sections. This is where the world gets
described: how the thing works, how it feels, what it is like to live inside. Write it well; write
it evocatively. This prose is what a generated **domain summary** is built from, and that summary
is present in *every single thing the station makes*, so a domain written vaguely makes the whole
station vaguer.

### Canon facts — one `## Canon facts` section

At the end of the file, a numbered list:

```markdown
## Canon facts

1. Hollowball is the stations' own sport — five a side in the weightless hollow of a rotation hub,
   every station's court a different shape, so the home advantage is real and everyone accepts it. {#fact:sport-hollowball}
2. Most sport is amateur: shift leagues, children's leagues, the crowded gymnasium after work, and
   wagering that is small, constant, and settled on reputation. {#fact:sport-amateur}
```

These illustrate syntax, not additional canon; a top-up must reuse the established assertions'
keys instead of adding duplicate sports facts.

- **One atomic assertion each, 1–3 sentences.** Not a paragraph. Not a topic. One checkable thing
  the writers must stay consistent with.
- **Facts are individually retrievable; prose feeds summaries.** Both may influence speech.
  Important detail needs a fact, with its subject, attribution and limits in the assertion itself.
  Do not rely on nearby prose to distinguish a belief from an observation or a legal rule from
  a scientific conclusion. The summary and the retrieved fact must preserve those distinctions.
- **Extend a neighbouring fact; never restate it.** Before writing, search the other files for your
  subject. If canon already establishes something, do not say it again in your own words — add the
  part nobody has written yet. `36-logistics.md` is the model: `70-music.md` had already made burn
  day the great occasion of lane-rock, so the logistics file left that alone and wrote the freight
  crew's side of the same day — the restraint checks, the meal, the object that escaped across the
  common room.

  This matters more than it sounds. Two facts saying the same thing do not contradict each other, so
  validation will not catch them, and both then compete for the same twelve retrieval seats — so a
  restatement quietly costs the domain a slot forever. **A fact that is already true somewhere in
  canon is not yours to write.**
- **Name things, and name them the same way twice.** Proper nouns are how the retrieval system finds
  anything — a world, a league, a ship, a company. Invent names freely; then be consistent.
- **Plain and concrete.** See §4G — this is the rule writers break most.

### Permanent identities and explicit links

A heading names a subject; every numbered assertion has a separate trailing `{#fact:...}` key.
Keys are written once and preserved through edits, moves and reordering. Display numbers remain
consecutive from 1; they never assign identity. Existing heading anchors remain unchanged.

```markdown
### The Long Patience {#ship:long-patience}
```

Lowercase letters, digits, separating hyphens and colons only; start with a letter. `fact:` is
reserved for facts, `ship:` and `faction:` identify those subjects, and existing plain subject
anchors remain valid. A subject can have many facts; a fact can describe several subjects.

For explicit links, put one three-space-indented JSON comment under the assertion:

```markdown
   <!-- canon: {"refs": ["ship:long-patience"]} -->
```

`refs` targets declared subject anchors, not fact keys, filenames or guessed names. There is no
automatic association with the last prose heading. Optional `status` and fact-level `supersedes`
support replacement: keep the old assertion as retired and name its key in the replacement.
File-level `supersedes` instead names retired file IDs. README §§3–4 define the complete format.

### Cross-references — link by naming the thing, never the file

When you build on something another file established, **name the thing**. Do not cite the filename.

> ✅ "The practice grows from the ordinary Forge knock, where sound tests whether a surface can be
> trusted."
>
> ❌ "The practice grows from the ordinary Forge knock in `20-peoples.md`, where sound tests…"

Two reasons, and the second is the one that bites.

1. **A name is findable; a filename is not.** Retrieval matches "the Forge knock" and "the Carrying
   Lists" by their names (§3). A file path is production metadata, and it breaks the moment anything is
   renamed or merged.
2. **Prose becomes the domain summary that ships on every call.** A paragraph reading *"as
   `55-language.md` records"* puts a file path into the digest the station carries into **every
   programme it makes**. Twenty-two of these accumulated across the bible before they were swept
   out; the sweep was pure deletion, because in every case the named entity was already doing the
   work and the path was decoration.

If a reader would not understand the link without the filename, the named thing is not established
clearly enough yet — fix that instead.

---

## 4. Never — the hard list

Everything here fails validation, gets a segment killed, or quietly rots the world. It is the most
important section in this document.

### A. No fixed present year or dated current occurrence

The in-world year is **always the real year plus 600**, calculated fresh every time the station
speaks. Do not store today's resulting year as a permanent canon claim.

- ❌ "It is now 2626" · "The next vote will be in 2627"
- ❌ "It has been eleven years since the war" (a moving elapsed-time claim)
- ❌ "This year's Lumen Festival falls on Thursday the 24th"
- ✅ "six centuries on" · "generations ago" · "within living memory" · "long enough that no one
  remembers starting it"

**A recurring thing is canon; a dated instance of it is world state.** Write the festival, its
standing timing rule, what it means and what people do. Generate this year's occurrence separately.
Fixed durations, relative historical order and explicitly established recurring timing are allowed;
they do not become false as the present moves. Keep them consistent with the six-century human
setting. Preserve exact historical release dates where the music wiki owns them; this rule does
not rewrite the catalogue or turn a dated archive into a current event.

### B. Nothing the world generates for itself

Canon is the **static substrate**. It changes only when you change it. If a thing could become
untrue without anyone editing a file, it is not canon:

| Don't write | Because it is |
|---|---|
| Current office-holders and new living public figures | world-state records; reuse cast and music identities already established |
| Current disputes, ongoing storylines, "tensions are rising" | generated storylines |
| Prices, results, standings, chart positions | generated daily |
| "A ferry ran late", "the harvest was poor this year" | disposable one-day texture |

**Legendary and dead figures are canon. Living figures are not.** Write the pilot whose call-name
outlived her; do not write the pilot currently leading the circuit. Existing living musicians
and presenters have approved identities in music and cast sources; the tick must reuse them. A
script cannot turn an unsupported persistent detail into canon: say it is unknown or choose a
supported angle. README §6 assigns authority for each kind of material.

### C. Future capabilities and the boundaries of this setting

The station speaks from real time plus six centuries. Author the capabilities of that civilisation.
Present-day engineering is a reference for questions and consequences, not a ceiling on what its
people can build, discover or become. An established future capability is stated as an in-world
fact even when contemporary engineers cannot demonstrate it. Research notes about what an audit
has not certified belong outside world prose.

- **Preserve the chosen distance premise.** No faster-than-light ship or signal. The connected
  worlds share a compact stellar family and Earth lies outside it. Propulsion can advance
  substantially while ordinary trunk journeys still take weeks or months.
- **Keep cause and knowledge in order.** Local signals take minutes, inner stellar links hours
  and outer roads a day or two. Carriage, queues and bounded priority affect delivery; source,
  receipt and broadcast times remain distinct.
- **Make advancement concrete.** Planetary greening, inherited and adult biological adaptation,
  machines that maintain other machines, responsive materials and advanced reconstruction are
  established capabilities in the relevant canon files. Give them useful particulars and
  consequences. Do not reduce them to today's equipment merely to avoid speculation.
- **Separate medical capability from universal rescue.** Patient-grown organs, tissue engineering,
  adaptive treatments and responsive prostheses can change lives. Preparation, compatibility,
  recovery, access and irreversible choices still matter. The current setting retains no regrown
  lost limbs, reversed ageing or copied minds; these are explicit creative choices, not scientific
  conclusions about what must remain impossible six centuries from now.
- **Separate law from nature.** Machine minds lack personhood under the Compacts; that does not
  settle consciousness. No independent extraterrestrial technological civilisation has been
  confirmed; a failed search does not prove an empty universe.

A new enduring capability still needs approval into canon before a script can rely on it.
The author's freedom to establish future technology does not give each generated programme
permission to invent a convenient breakthrough. Review proposed limits as carefully as proposed
capabilities: each should serve this setting, rather than express present-day uncertainty.

### D. No modern-AI futurism

This is classic mid-century science fiction, not a story about our present anxieties. Never:

- the singularity, superintelligence, "take-off", "the AI woke up"
- chatbot, large-language-model, or algorithmic-feed flavour of any kind
- uploading as salvation, digital afterlives
- surveillance-algorithm dystopia as the mood of the world

If thinking machines appear, treat them the mid-century way: capable tools, and the ethics puzzles
they raise. The wonder here is **human** — distances, letters, lamps, the radio, the night sky.

### E. Nothing real

Do not import real nations, brands, corporations, religions or people by name or thin disguise.
Earth, established Solar System place names and the music guide's traditional Old System genre
vocabulary are permitted. These exceptions do not license real authors, performers, works or
franchises. Earth and its past remain distant; see §5 for the creative boundary.

### F. The trap in each domain

Each of these kills a segment outright. If you are writing the domain, this line governs it:

| Domain | Never |
|---|---|
| `crime` | **No method detail. No glorification. No victims used as colour.** |
| `health` | **Never anything that reads as actionable medical advice.** In-world conditions and in-world treatments only. |
| `conflict` | Cover consequence and cost — never hardware, never tactics. **Nothing should read as thrilling.** |
| `religion` | Report belief as practice. No advocacy, no mockery. |
| `celebrity` | **In-world figures only, always.** No real-person analogues. |
| `fashion` | Tie it to material constraint. Style under scarcity is interesting; style in the abstract is not. |
| `sport` | Results mean nothing without persistent structure behind them. |
| `politics` | All process and no consequence is dead air. Reach someone it affects. |
| `finance` | Abstraction kills it. Prices are somebody's rent. |
| `logistics` | It is people and cargo and delay, not schedules. |

Court reports state the claim, status, known harm and next formal step without deciding guilt ahead
of the tribunal. Long-form case narratives can follow contradictions and late replies while keeping
affected people in their own words and omitting criminal method detail. These are authoring rules;
they do not belong in the world's searchable assertions.

**Belief coverage.**

Settlement Radio reports religion as part of ordinary life. It carries reflections, interviews,
observance coverage, doubt and disagreement, but does not decide whether a belief is true. A guest
speaks for their own community and experience, not for everyone who shares a label. A presenter may
ask who performs a rite, who does the work, who may leave and what the practice costs. Ridicule and
conversion appeals both avoid those questions, so neither is treated as useful radio.

**The Practice Note.**

Every station item about belief carries a Practice Note for the presenter. It identifies what
people actually do, who performs the work, whether participation is voluntary and which material
constraint shapes the practice. Claims about the divine are attributed to believers in their own
terms. The station neither endorses them nor turns them into a joke.

Doubt is covered as practice too: the person attending for family, the believer changing a word and
the household keeping a rite after losing its doctrine. Neither belief nor disbelief is spared the
ordinary questions of conduct, cost and care.

**The Room Rule.**

The Room Rule governs visual-art reviews on the station. A review must identify the maker, the
material constraint, the argument around the work and what the room asks a visitor to do. It may
give enough physical description to orient the listener, but it must never pretend that description
is the work. A presenter who spends the whole item naming colours is expected to start again.

**Public appearances and rivalries.**

A cancelled arrival is therefore not a diary inconvenience but an empty hall, a stranded technical
crew and months of work to rearrange. Good coverage names those people as readily as the missing
star. Feuds most often begin around credit, money, missed appearances or a style borrowed without
acknowledgement. They are followed with pleasure when the stakes are professional and with discomfort
when real harm is involved. The station keeps the difference clear.

**Celebrity coverage.**

Celebrity coverage is light in manner, not careless in substance. Work, appearances, public
statements, professional rivalries and harmless vanities are fair material. Private grief, medical
details, family members who did not seek attention and the suffering behind a public event are not
converted into colour. A newsroom that cannot tell the difference loses contributors first and
listeners soon after.

### G. Never write a fact in the station's poetic register

This one is invisible until it has ruined everything, so read it twice.

**Prose sections: write beautifully.** That is what they are for.

**Canon facts: write plainly.** Facts steer generation directly — the world's machinery imitates
them — so a bible full of luminous aphorisms produces a station where the sports desk and the
market report both talk like a poem at midnight. Register diagnostics are planned; `canon-lint` does not measure or judge prose.
Read for usable facts and distinct programme voices, without deleting necessary qualifications.

- ❌ "The relay is the thread of light that binds the lonely dark, and every soul leans toward it."
- ✅ "Relay maintenance is coordinated once a year; for six hours the far worlds hear nothing, and
  people plan sleep and gatherings around it."

Concrete stakes, everyday speech, opinions, mild complaints. The people in this world are not
elegising it at each other — they live in it.

---

## 5. IP — the one rule that governs everything

**Settlement Radio is a tribute to 20th-century science fiction, not a derivative of it.** Take the
spirit. Leave the stuff.

| ✅ Take | ❌ Never |
|---|---|
| Moods, themes, questions, the *feel* of a tradition | Any real author's, work's, or franchise's **name** |
| The *kind* of idea ("machine ethics as a moral puzzle") | **Named** characters, ships, planets, species, institutions |
| The emotional register — awe, melancholy, wonder | **Coined terms** an author invented (a specific word for FTL radio, a specific law of robotics) |
| The tradition of a movement — golden age, new wave | Plot beats, settings, or **quotable lines** from a real work |

**The litmus test: if a reader could name the source franchise or author from your fact, rewrite
it** until only the mood or idea is left, dressed in specifics you invented.

Also forbidden because they lean on someone else's world even when they sound generic: *core
worlds*, *outer worlds*, *the Federation*, *the Empire*, *terran*, *spice*, *ansible*, *foundation*.
Invent your own. Names like *Meridian*, *Cold Harbor* and *Ashfall* — already in this world — are
exactly the right instinct.

[`SPIRIT.md`](SPIRIT.md) §3 names the authors we draw on and, for each, what to take and what never
to touch. **That file is an internal brief and is never broadcast** — which is why it can name real
authors and your canon cannot.

---

## 6. Before you hand it back

- [ ] Frontmatter block at the very top, `domain` copied exactly from §1.
- [ ] 1,000–2,000 words of `## Topic` prose, plus one `## Canon facts` numbered list at the target
      count.
- [ ] Every fact is one assertion, 1–3 sentences, plainly written.
- [ ] Permanent subject anchors where needed and a distinct `{#fact:...}` key on every fact.
- [ ] Explicit references resolve; attribution survives retrieval without surrounding prose.
- [ ] `make canon-lint` run; any remaining source issue identified rather than hidden.
- [ ] Searched your own file for a four-digit year. There are none.
- [ ] Nothing living, current, or dated. Nothing that could become untrue on its own.
- [ ] Future capabilities are concrete and agree with the canon; present-day feasibility has not
  become an unintended ceiling.
- [ ] Distance, delayed knowledge and the explicit medical story limits remain consistent.
- [ ] No borrowed author, work, character, franchise, brand or person; place/vocabulary
      exceptions follow §4E, with established names and music identities preserved.
- [ ] Read the facts aloud. If they sound like poetry, rewrite them as speech.
- [ ] Read the neighbouring files. Confirm you contradicted none of them — **and that you restated
      none of them either.** Where canon already covers your subject, you extended it.
