# Maintaining this list

Part of [Awesome Cyber Trust Mark](README.md). This page is for the maintainer and for contributors who change facts.

## The rule

**No sentence and no image should become wrong only because time passes.** They change when the program changes.

- **Dates mark events, not the present.** Write "ioXt Alliance since April 2026", not "currently ioXt Alliance".
- **Deadlines are facts without tense.** Write "Reply comment deadline: 2027-01-07". It stays right after the day has passed.
- **No "as of", "today", "currently", "so far" or "you are here"**, in pages or in images.
- **One coverage line** says how far the list reaches: "Covers FCC actions up to DA ...". It is written in two places, the top of the README and `assets/src/diagram.css`, which prints it in the footer of every diagram.
- **Update dates live in one place:** the [update log](UPDATES.md).

## What prompts an update

| Event | Pages to change | Images to redraw |
|---|---|---|
| Any new FCC action in PS Docket No. 23-239 | README: coverage line, timeline table, "Official FCC sources"; `docs/program-status.md`; `UPDATES.md` | `timeline` (a new dated step); all diagrams if the coverage line changes |
| The FCC seeks comment on the technical requirements, or adopts them | README status table and "Technical requirements"; `docs/program-status.md`; `docs/manufacturer-readiness-checklist.md` (Step 4 and Step 6); both FAQ files | `how-it-works`, `timeline` |
| Final rules on label design, renewal or post-market surveillance | README status table; `docs/program-status.md`; the checklist (Step 5); both FAQ files; `docs/glossary.md` | `how-it-works`, `timeline` |
| A label administrator is approved, receives final approval or withdraws | README status table; `docs/program-status.md`; both FAQ files | `how-it-works` |
| The first testing laboratory is recognized | README introduction and status table; `docs/program-status.md`; the checklist ("What not to do yet"); both FAQ files | `how-it-works`, `timeline` |
| The Lead Administrator or an accreditation body changes | README key terms and status table; `docs/program-status.md`; `docs/glossary.md`; both FAQ files | `how-it-works`, `timeline` |
| The FCC opens product applications | README introduction and status table; `docs/program-status.md`; the checklist; both FAQ files | `timeline`, `how-it-works` |
| A new filing by the Lead Administrator | README: coverage line, "Technical requirements"; the checklist if the recommended profile changes | none |
| A new comment round, or reply comments | `docs/da-26-1162-comment-map.md` or a new map; README "Start here" and "Guides" | none |
| The scope of the program changes | `docs/scope.md`, with a quotation for every statement | `what-is-certified` |

The Chinese pages and images (`*.zh-Hant.*`) change together with the English ones.

## Steps for an update

1. Read the source document itself, not a summary of it.
2. Change `tools/facts.json` to the new wording of each fact that changed, and move the old wording to `retired`.
3. Run `python3 tools/check_consistency.py`. It lists every file that still carries the old wording.
4. Change the pages. Give the source of every statement.
5. Change the diagram sources in `assets/src/`. If the coverage line changes, change it in `assets/src/diagram.css` and at the top of the README.
6. Run `python3 tools/render_images.py` and look at every image for overflowing or overlapping text.
7. Add one line to `UPDATES.md`.
8. Run the check again. It must report nothing.

## Tools

- `tools/render_images.py` renders the diagrams from `assets/src/` and the social card. It needs a Chromium-based browser and the Pillow package.
- `tools/check_consistency.py` checks four things: that each changing fact reads the same everywhere (`tools/facts.json` is the map of where each fact is written), that no wording depends on the passage of time, that every relative link and anchor resolves, and that references are written as "Section 8.217" or "47 CFR 8.217".
