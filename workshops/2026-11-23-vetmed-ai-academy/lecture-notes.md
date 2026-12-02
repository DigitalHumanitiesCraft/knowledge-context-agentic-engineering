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

The reading copy for the author is the Google Doc [AI Academy 2026 Skriptum](https://docs.google.com/document/d/1EKI8TrWTNshRALs_H1XS9VE3ZgR1sBuTl3QN-uAyWD8/edit). It is private, built from the files above and replaced by a new document on every rebuild, so this link changes with each build. The Markdown files are the source of truth.

## Working files

- [`skriptum-machart.md`](skriptum-machart.md) holds the binding rules of the text (structure, terms, footnotes, the title list and the fixed content of single sections).
- [`skriptum-platzhalter.json`](skriptum-platzhalter.json) holds the open questions to the author, keyed by section heading. The build inserts each one after its heading.
- [`build_skriptum_html.py`](build_skriptum_html.py) joins the files into one styled HTML file for the import into Google Docs. Its docstring describes the call.
- [`deck-korrekturliste.md`](deck-korrekturliste.md) collects what the Skriptum found on the slides. The slides themselves are changed only by the author.
- [`skriptum-quellenstand.md`](skriptum-quellenstand.md) names the sources of the slides that were not read in full and the statements about software that were not checked.
- [`begriffsmodell-entwurf.md`](begriffsmodell-entwurf.md) and [`begriffsblatt.md`](begriffsblatt.md) document the term round of 2 December 2026. Where they differ from `skriptum-machart.md`, the latter holds.

## Superseded drafts

Two earlier versions remain in the folder with `status: superseded` until the author decides on their deletion.

- `skriptum-entwurf.md`, the first version of 28 November 2026, structured by course days.
- `skriptum-hochschulen-einstieg.md`, `skriptum-hochschulen-tag1.md` to `-tag5.md` and `skriptum-hochschulen-anhang.md`, the generalised version by days.

## Relation to the teaching line

The module selection of this instance is documented in [`profile.md`](profile.md). The Full Lecture Notes of the teaching line live at [`../../script/full-lecture-notes-de.md`](../../script/full-lecture-notes-de.md). The Skriptum is written from the slides of the week and has not been reconciled with them.
