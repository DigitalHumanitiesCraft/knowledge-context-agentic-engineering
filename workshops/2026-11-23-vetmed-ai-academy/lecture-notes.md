---
title: "Lecture Notes (AI Academy 2026)"
workshop: 2026-11-23-vetmed-ai-academy
created: 2026-08-20
updated: 2026-12-02
language: en
authors: [Christopher Pollin]
generated-with: Claude Code (Claude Fable 5.2)
status: draft
related: [profile.md, skriptum-machart.md, deck-korrekturliste.md, skriptum-quellenstand.md]
---

# Lecture Notes (AI Academy 2026)

The lecture notes of this instance are the German Skriptum. This file says where its parts lie and which files in this folder are superseded.

## Current version

The Skriptum is written in eight Markdown files and joined in this order.

1. [`skriptum-einstieg.md`](skriptum-einstieg.md)
2. [`skriptum-kapitel-1-2.md`](skriptum-kapitel-1-2.md)
3. [`skriptum-kapitel-3.md`](skriptum-kapitel-3.md)
4. [`skriptum-kapitel-4.md`](skriptum-kapitel-4.md)
5. [`skriptum-kapitel-5-6.md`](skriptum-kapitel-5-6.md)
6. [`skriptum-kapitel-7-8.md`](skriptum-kapitel-7-8.md)
7. [`skriptum-kapitel-9.md`](skriptum-kapitel-9.md)
8. [`skriptum-anhang-glossar.md`](skriptum-anhang-glossar.md)

The reading copy is the author's Google Doc [AI Academy 2026](https://docs.google.com/document/d/19GK-L-_rCM-du4ZglYihHIMDLDo5eyQO-pHpBZbjSP0/edit?tab=t.cgv5b3m9e30v), tab „AI Academy 2026“. The author decided on 2 December 2026 that this is the only document of the Skriptum, so its link stays the same across builds. The Markdown files are the source of truth, and a build replaces the whole text of the tab.

## Building the reading copy

The steps and the import behaviour below were observed on 2 December 2026 with the Google Drive and Google Docs connectors of the agent environment.

1. Run `python build_skriptum_html.py <output.html> skriptum-platzhalter.json` followed by the eight files in the order above. The script needs the Python package `markdown`. It reports the placeholders it could not place and the elements left without a style, and both lists have to be empty.
2. Serve the folder of the HTML file on localhost, open the page in the browser, select and copy all of it, then select all in the tab of the author's document and paste. The document is editable through its link in the browser profile the agent uses. The Drive connector can only create a new document from the HTML file and cannot replace the content of an existing one, which is why the text goes in through the browser.
3. Set a page break before each chapter heading through the Docs connector, because neither the paste nor an import keeps page breaks from the style rules.
4. Check fonts, boxes and page breaks on the structure the Docs connector returns. A screenshot of the whole document timed out.

What the paste and an import through Drive keep and drop:

- Styles written onto the element are kept, a style sheet is not relied on.
- A font is kept when the element names exactly one family. A list with fallbacks arrives as Arial.
- Borders and backgrounds of plain blocks are dropped, so quotes, code and the questions to the author are one-cell tables.
- Footnotes arrive as a numbered list headed „Anmerkungen“ at the end of each file's part and are no native footnotes.

The colours and fonts follow the DHCraft design tokens named in the docstring of the script.

## Working files

- [`skriptum-machart.md`](skriptum-machart.md) holds the binding rules of the text (structure, terms, footnotes, the title list and the fixed content of single sections).
- [`skriptum-platzhalter.json`](skriptum-platzhalter.json) holds open questions to the author, keyed by section heading. The build inserts each one after its heading. It is empty since 3 December 2026.
- [`build_skriptum_html.py`](build_skriptum_html.py) joins the files into one styled HTML file for the import into Google Docs. Its docstring describes the call.
- [`deck-korrekturliste.md`](deck-korrekturliste.md) collects what the Skriptum found on the slides. The slides themselves are changed only by the author.
- [`skriptum-pruefbefunde-2026-12-02.md`](skriptum-pruefbefunde-2026-12-02.md) holds the reports of two independent readers of the version of 2 December 2026 (errors of fact, redundancies, inconsistencies, breaches of the rules, comprehensibility, gaps). They are findings of agents and no checked facts.
- [`skriptum-auftrag-ueberarbeitung.md`](skriptum-auftrag-ueberarbeitung.md) is the common brief of the rework that followed those findings and the author's decisions on emphasis and slide sentences.
- [`skriptum-auftrag-kuerzung.md`](skriptum-auftrag-kuerzung.md) is the brief of the cut pass of the same day: what is cut, what stays, and the statements about Claude Code that were checked against its documentation.
- [`skriptum-quellenstand.md`](skriptum-quellenstand.md) names the sources of the slides that were not read in full and the statements about software that were not checked.
- [`begriffsmodell-entwurf.md`](begriffsmodell-entwurf.md) and [`begriffsblatt.md`](begriffsblatt.md) document the term round of 2 December 2026. Where they differ from `skriptum-machart.md`, the latter holds.

## Superseded drafts

Two earlier versions remain in the folder with `status: superseded` until the author decides on their deletion.

- `skriptum-entwurf.md`, the first version of 28 November 2026, structured by course days.
- `skriptum-hochschulen-einstieg.md`, `skriptum-hochschulen-tag1.md` to `-tag5.md` and `skriptum-hochschulen-anhang.md`, the generalised version by days.

## Relation to the teaching line

The module selection of this instance is documented in [`profile.md`](profile.md). The Full Lecture Notes of the teaching line live at [`../../script/full-lecture-notes-de.md`](../../script/full-lecture-notes-de.md). The Skriptum is written from the slides of the week and has not been reconciled with them.
