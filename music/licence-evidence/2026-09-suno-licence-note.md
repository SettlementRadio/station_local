# Suno licence — what applies to the songs generated 2026-09

> **September has two documents, split by date, under one licence period** (D-117).
>
> - **2026-09-01 and 2026-09-02** — the **March 26, 2026** revision, captured as
>   `2026-08-suno-terms.pdf`. Fifty-two songs. The reading is the 2026-08 note.
> - **From 2026-09-03** — the **August 10, 2026** revision, effective 2026-09-03, captured as
>   `2026-09-suno-terms.pdf` (24 pages, taken 2026-09-06). Fifteen songs so far. The reading is
>   below, and **it changes what a usable take is**.
>
> Both record `licence_period: suno-pro-2026-09`. Every take carries its own `suno_created`, so which
> document covers it is never in doubt.

**What is outstanding:** nothing for the sixty-seven songs filed. **From 2026-10-01**, capture that
month's terms before generating, as `2026-10-suno-terms.pdf`, and compare them with this revision.

| | |
|---|---|
| Evidence files | `2026-08-suno-terms.pdf` for 09-01 … 09-02 · `2026-09-suno-terms.pdf` from 09-03 |
| Source | <https://suno.com/terms> |
| Dates of last revision, as stated on each page | **March 26, 2026** · **August 10, 2026**, effective **September 3, 2026** |
| Covers generation month | 2026-09 |
| Songs generated under March 26 | **52** — on 2026-09-01, `s_0796` (track 1 of `al_098`, regenerated after the dispatch proved it had never been made) and all five of `al_102`; on 2026-09-02, all 46 of `al_103`, `al_104` and `al_140` … `al_143`, filed at M-34 |
| Songs generated under August 10 | **15** — on 2026-09-04, all six of `al_144`, all six of `al_145` and tracks 1–3 of `al_146`, downloaded 2026-09-10 and filed at M-36 |
| Model version used | v5.5 — for the fifteen, Suno's credential names the build `chirp-fenix-t4`, and `s_1180`'s `chirp-fenix-t4-d213-g-il` |
| Subscription tier at generation | **Pro** — confirmed by the operator 2026-09-01 and again 2026-09-10 for the fifteen |
| Remix features | **disabled** — confirmed by the operator 2026-09-01 and 2026-09-10 |
| How the fifteen were obtained | **Suno's own download button, inside the Pro monthly allowance** (operator, 2026-09-10) |
| Downloads left in the month | **5** after the fifteen (operator, 2026-09-10) |
| Content credential | **all fifteen carry a C2PA manifest signed by *Suno Content Credentials*, valid**, and are kept exactly as downloaded (D-117) |
| `licence_period` recorded in the lyrics files | `suno-pro-2026-09` |
| Complete? | **Yes for all sixty-seven** |

---

## From 2026-09-03 — the August 10, 2026 revision

*Read from `2026-09-suno-terms.pdf` against the March text, by a non-lawyer. The PDF governs.*

### Ownership — unchanged in substance

> **Pro and Premier Accounts:** Subject to your compliance with these Terms of Service, if you are
> a user who has subscribed to the Pro or Premier paid tier of the Service, Suno hereby assigns to
> you all of its right, title and interest in and to any Output owned by Suno and generated from
> Submissions made by you through the Service, provided such Output will remain subject to these
> Terms of Service including any applicable commercial use restrictions. Due to the nature of
> machine learning, Suno makes no representation or warranty to you that any copyright will vest
> in any Output.

The Pro assignment stands and the no-warranty sentence stands. Two things moved: the March words
*"during the term of your paid-tier subscription"* are gone, and the assignment is now expressly
**subject to the commercial-use restrictions** below. Free and Basic stay personal and
non-commercial. A new sentence confirms you keep ownership of what you submit — the lyrics and
prompts are yours, and Suno takes only a licence to them.

### Commercial use now depends on the download — new

> **Permitted Commercial Use:** You may commercially exploit Output solely to the extent it adheres
> to Suno's Conditions of Access and Use as outlined above provided you have obtained a permitted
> download of that Output in accordance with the download allocations for your applicable service
> tier (each, a "Download"). You may not commercially exploit Output that has not been downloaded by
> you through an approved channel under these Terms of Service. The number of Downloads you are
> permitted per month depends on your service tier, as set out at https://suno.com/account, which
> may be updated from time to time.

**This is the clause that changes the work.** A take generated on Pro is not usable because it was
generated on Pro; it is usable because it was **downloaded through Suno's channel inside the month's
allowance**. Recording or stream-ripping is expressly prohibited. The allowance is shown on the
account page and can change, and the terms say the rights in a Download already obtained are
**perpetual and not affected** by later exhausting or changing the allotment.

**In practice:** the allowance is now the budget. Five downloads were left in September after the
fifteen, and 85 songs are still owed — so a sitting should generate no more keepers than can be
downloaded that month, and a take not yet downloaded is not yet a take.

### Metadata and fingerprints — new

> You agree not to remove, alter, obscure or circumvent any fingerprint, watermark or metadata Suno
> appends to an Output for the purpose of concealing or misrepresenting the provenance, service
> tier, or status of that Output. You may edit, process, or convert the format of an Output you are
> otherwise permitted to use to the extent such use is incidental. […] We reserve the right to
> append a fingerprint, watermark, or metadata indicating the applicable service tier of an Output
> and whether such Output was a permitted Download.

The prohibition is qualified by purpose, and incidental processing — mixing, level, format — is
allowed. But **the fifteen already carry exactly this metadata**: a C2PA content credential signed by
Suno at the moment of download, naming the creation time, the Suno id and a Suno fingerprint.
`make music-tag`'s remux would have deleted it, and any in-place write breaks its signature. So the
files are kept as downloaded and nothing is written into them (D-117). **The credential is also the
best evidence this station has that each take was a permitted download.**

### Remix — unchanged

A Remix is a joint work and personal, non-commercial only, **"regardless of your subscription tier
or whether the Remix is a permitted Download"**, and the new text adds that nothing in the
permitted-use paragraph makes a Remix commercial. Remixing stays off.

### Other changes worth knowing, none of which bears on this catalogue

- **Third-party platforms.** A platform's refusal of a use does not revoke what Suno granted, and
  rights holders may collect revenue on distribution through third-party platforms — worth
  remembering for the YouTube relay in phase J.
- **Continued use is acceptance**; a user who rejects a revision must close the account before
  renewal or within thirty days of the effective date.
- **Disputes.** A longer arbitration agreement — a signed written notice and sixty days of informal
  resolution before arbitration, mass-arbitration procedures, Massachusetts law, a one-year limit
  on claims — and the class-action and jury waivers. Intellectual-property claims are outside
  arbitration.
- **Age and eligibility**, trial billing, Suno Chat's permitted use, and a generic payment
  processor where the March text named Stripe.

**Still silent on the vendor's litigation with major labels**, as the March text was.

---

## Why the first period is not a formality

**2026-08's capture recorded a banner on Suno's own page: _"Our terms are changing soon. See here to
view the new terms."_** That change arrived on 2026-09-03 and it was substantive — which is exactly
why COMMISSION §9 files evidence **per generation period** rather than once per project, and why
the fifty-two songs of 2026-09-01/02 are read against the March document and the fifteen after them
against the August one.

**What is not in doubt for the fifty-two:** the operator confirmed the account was on **Pro** with
**remixing disabled** on 2026-09-01 and unchanged on 2026-09-02, and both days fall before the
2026-09-03 change, so `2026-08-suno-terms.pdf` — captured 2026-08-15 while it was in force — is their
document.

## The one album that spans two periods

`al_098` *The Room at Terrace Road* is the only record in the catalogue whose tracks were made in
two different licence periods. Track 1 was regenerated on 2026-09-01 after `make music-dispatch`
proved it had never been generated at all (D-097); tracks 2–13 were made on 2026-08-30. The album's
`generation:` block states `suno-pro-2026-08` and **track 1's own `take:` block overrides it with
`suno-pro-2026-09`**, which is D-062's resolution order — the song's block first, the album's for
anything null in it. Each mp3 carries the period it was actually made under in its own tags, which
is what §9 asks for and what a hand-off will read.

## Cross-references

- `music/licence-evidence/2026-08-suno-licence-note.md` — the reading of the March 26 revision
- `music/licence-evidence/2026-08-suno-terms.pdf` — the March 26 revision
- `music/licence-evidence/2026-09-suno-terms.pdf` — the August 10 revision, in force from 2026-09-03
- COMMISSION.md §9 — what actually applies, and why it is captured per period
- DECISIONS.md D-117 — signed files are kept as downloaded; September keeps one licence period
- `music/MUSIC_TASKS.md`, M-40 — the card that owns this folder
