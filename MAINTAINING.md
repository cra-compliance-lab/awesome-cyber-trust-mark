# Maintaining this list

Part of [Awesome Cyber Trust Mark](README.md). This page is for the maintainer and for contributors who change facts.

## The rule

**No sentence and no image should become wrong only because time passes.** They are meant to change when the program changes.

- **Dates mark events, not the present.** Write "ioXt Alliance since April 2026", not "currently ioXt Alliance".
- **Deadlines are facts without tense.** Write "Reply comment deadline: 2027-01-07". It stays right after the day has passed.
- **No "as of", "today", "currently", "so far" or "you are here"**, in pages or in images. The same goes for a statement that only holds while a deadline is still ahead, such as "open for comment".
- **One coverage line** says how far the list reaches: "Covers FCC actions up to DA ...". It is written in three places: the top of the README, the newest line of the [update log](UPDATES.md), and `assets/src/diagram.css`, which prints it in the footer of every diagram.
- **Update dates live in one place:** the update log.

The rule has a cost. A reader cannot see when the list was last checked. The coverage line answers a different question, namely which FCC action is the latest one reflected. So the list is only as good as the maintainer's attention to new FCC actions.

## What prompts an update

| Event | Pages to change | Images to redraw |
|---|---|---|
| Any new FCC action in PS Docket No. 23-239 | README: coverage line, timeline table, "Official FCC sources"; `docs/program-status.md`; `UPDATES.md` | `timeline` (a new dated step); all diagrams if the coverage line changes |
| The FCC changes its program page | `docs/scope.md` (the quotations and the version of the page); every statement sourced to the page in the README status table, `docs/program-status.md` and both FAQ files | `what-is-certified` if the covered or excluded products change |
| The FCC seeks comment on the technical requirements, or adopts them | README status table and "Technical requirements"; `docs/program-status.md`; `docs/manufacturer-readiness-checklist.md` (Step 4 and Step 6); both FAQ files | `how-it-works`, `timeline` |
| Final rules on label design, renewal or post-market surveillance | README status table; `docs/program-status.md`; the checklist (Step 5); both FAQ files; `docs/glossary.md` | `how-it-works`, `timeline` |
| A label administrator is approved, receives final approval or withdraws | README status table and the alternative text of the first diagram; `docs/program-status.md`; both FAQ files | `how-it-works` |
| The first testing laboratory is recognized | README introduction, status table and the alternative text of the first diagram; `docs/program-status.md`; the checklist ("What not to do yet"); both FAQ files | `how-it-works`, `timeline` |
| The Lead Administrator or an accreditation body changes | README key terms, status table and the alternative text of the first diagram; `docs/program-status.md`; `docs/glossary.md`; both FAQ files | `how-it-works`, `timeline` |
| The FCC opens product applications | README introduction and status table; `docs/program-status.md`; the checklist; both FAQ files | `timeline` |
| A new filing by the Lead Administrator | README: coverage line, timeline table, "Technical requirements"; `docs/program-status.md`. If the recommended profile is replaced: the checklist, both FAQ files and `docs/glossary.md` | `timeline` if the recommended profile is replaced |
| A new comment round, or reply comments | `docs/da-26-1162-comment-map.md` or a new map; README "Start here" and "Guides"; `docs/program-status.md`; both FAQ files | none |
| The scope of the program changes | `docs/scope.md`, with a quotation for every statement; README key terms; the checklist (Step 1); both FAQ files | `what-is-certified` |

The Chinese pages and images (`*.zh-Hant.*`) change together with the English ones. The table is a guide, not a guarantee: search the repository for the old wording as well.

## Steps for an update

1. Read the source document itself, not a summary of it.
2. In `tools/facts.json`, change the texts of each fact that changed. Put the new wording in `say`. Put in `retired` only wording that states the old situation as the present one, for example "none recognized". Do not retire a name or a date that stays true as history, such as "ioXt Alliance" or "2027-01-07".
3. Run `python3 tools/check_consistency.py`. It names each file that lacks a new text or still holds a retired one. It does not find other ways of saying the same thing, so also search for the old wording yourself.
4. Change the pages. Give the source of every statement.
5. Change the diagram sources in `assets/src/`. If the coverage line changes, change it in `assets/src/diagram.css` and at the top of the README.
6. Run `python3 tools/render_images.py` and look at every image for overflowing or overlapping text.
7. Add one line to `UPDATES.md`.
8. Run the check again, then read the changed text once more for sentences that will go out of date by themselves. The check knows only a list of common words for that.

## Tools

- `tools/render_images.py` renders the diagrams from `assets/src/` and the social card. It needs a Chromium-based browser and the Pillow package.
- `tools/check_consistency.py` is a safety net, not a proof. It checks four things:
  - that every text listed in `tools/facts.json` is present in the file named for it, and that no text listed as retired is left in a page or an image source (the update log and this page are left out, because they record history);
  - that pages and image sources do not use one of a fixed list of time-bound words, in English and Chinese;
  - that every relative link and every anchor resolves;
  - that the section sign is not used.
