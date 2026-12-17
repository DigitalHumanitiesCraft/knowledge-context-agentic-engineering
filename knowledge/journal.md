---
title: Journal
project:
  name: knowledge-context-agentic-engineering
  repository: https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering
method:
  name: Promptotyping
  url: https://dhcraft.org/Promptotyping/
template:
  name: Vorlage Journal
  version: 0.4
  url: https://dhcraft.org/Promptotyping/promptotyping-document/journal
  alias: https://dhcraft.org/Promptotyping/#promptotyping-document-journal
status: active
created: 2026-08-20
updated: 2026-12-17
language: en
authors: [Christopher Pollin]
generated-with: Claude Code and Codex
related: [INDEX.md, terms.md]
---

# Journal

This journal records what is open and what changed. Entries before December 2026 are readable at commit `628397a`.

## Open

- Skriptum of the AI Academy, waiting on the author (state of 2026-12-02). Source: the eight files named in `workshops/2026-11-23-vetmed-ai-academy/lecture-notes.md` at the commit of this handoff, and the tab of his Google Doc „AI Academy 2026“ linked there, which holds the build of 2 December since his decision that it is the only document of the Skriptum. He accepts the text section by section by listening, so a sample goes to him as plain text and names document, chapter and section.
  - Two samples were put to him on 2 December and are unanswered: chapter 3, section „Was es heißt, dass ein LLM ‚versteht‘“, and chapter 5, section „Was technisch gilt und was nur geschrieben steht“.
  - Decisions the agent took on 3 December when the author asked to finish the Skriptum, each open to his correction: no sentence on how participants stay in contact after the week, the order of the chapters and the chapter on the own use case unchanged, no row for Knowledge Engineering in the table of Agentic Engineering, the file selection in the browser as the one way to the data, and Knowledge Engineering as the only term added to the glossary. The larger cuts named in the entry of 2 December were not made.
  - A paragraph on how the Skriptum came about, to replace the removed note on the working version. It was proposed on 2 December and not adopted, so it is not in the text.
  - Removal candidates, each needing his word: in his Drive the four documents from the builds of 2 December, among them „AI Academy 2026 Skriptum“, which the text in his own document replaces. On his instruction to clean up they were moved on 2 December into one Drive folder whose name marks it for deletion, because the connector cannot trash files. Deleting that folder is his step. The outline drafts still lie in the root folder.
  - The tag of the taught state `2026-11-23-vetmed-ai-academy`, which joins RD-016. The folder stays in the tree while the Skriptum is written in it.
  - Whether the Skriptum becomes a registered `lecture_notes` surface of the instance, and with which sharing of the Google Doc.
- Skriptum of the AI Academy, next steps for the session that continues it (handed over 2026-12-02). Start from `lecture-notes.md` in the workshop folder, then `skriptum-machart.md`, whose rules bind every change to the text.
  - The tab of his Google Doc holds the build of the reworked text since 3 December. After a change to the chapter files the route is: build with `build_skriptum_html.py`, serve the page on localhost, copy it in the browser, paste it over the content of the tab, read the Doc back, then set the spacing of the table of contents, the links of its entries to their headings, keep-with-next on headings and page breaks before chapters through the Docs connector. A change of a few sentences can instead go into the tab through requests of the Docs connector computed from the structure it returns, as on 3 December, when the Doc is afterwards compared with the chapter files.
  - After further accepted samples, go through the slide deck of the week slide by slide including its images, sharpen the text against it and rebuild the reading copy. This pass was commissioned by the author on 2 December and has not begun. The Skriptum currently follows the generalised deck that its section links name.
  - Run `curate review` on the revised Skriptum with a fresh context. Two independent readers reviewed the version before the last revision, none the version after it.
  - Check the statements about software listed in `skriptum-quellenstand.md` in a real session of Claude Code and against the documentation, first among them that Claude Code in VS Code reads files outside the opened folder without further settings, because the reasoning of Hands-on 0 rests on it.
  - Slide titles are aligned to the headings of the Skriptum only after the author has read the headings; the slides are changed by him or on his explicit instruction, and findings go to `deck-korrekturliste.md`.
  - The course versions for students described at the end of `skriptum-machart.md` follow later.

## Entries

### 2026-12-17 Teaching site retired, repository reduced to teaching material

- Trigger: the author had never really used the site, was never satisfied with it as a training hub, and decided to delete it after its knowledge was secured.
- Removed: the GitHub Pages site with both glossary pages and its generator, the video and workshop registers, the module cut, the text export of the slides, the Research Mission Control stream, the project, design, specification, governance and plan documents, all drafts, the superseded versions of the Skriptum, and the folders of the Heidelberg and Göttingen workshops.
- Kept: the current Skriptum of the AI Academy, the material of the KUG, CLARIAH-AT and Uni for Life workshops, both Lecture Notes, the local workflows and the glossary `terms.md`, because published and submitted texts cite this repository.
- Evidence: commit `628397a` is the last complete state. Older entries of this journal and paths named in dated files resolve there.

### 2026-12-03 Second revision pass of the whole Skriptum, written into the Doc

- Trigger: the author asked to find the remaining redundancies, improve wording and write the whole Skriptum into his Google Doc.
- Decided: the text he accepted paragraph by paragraph (start through the settings list of the CLAUDE.md section) stays unchanged. The rest was revised by four writers under the merge plan plus today's lessons: plain explanation of technical words at first use, no abstract formulae, no term before its introduction, Connector throughout, Hauptagent, „Wissensdokument“ only from chapter 4.
- Corrected: `.obsidian/` is created by Obsidian when the folder is opened as a vault, not by the agent.
- Open: Kuratieren is defined differently in chapter 2 and chapter 4; the Teilzeit example has three variants; „Konnektor“ remains in the CLAUDE.md file excerpt and the K4 table (verbatim file and slide wording, deck finding); Session, Usage, Subscription and Modellwahl are bold in K1 without a glossary entry or vice versa; footnote k4-2 and the managed-settings statement in K8 are unchecked against the documentation.
- Changed: all chapter files, commit c453e1f; the Doc tab, pasted from the build and post-processed (TOC links to headings, TOC spacing, keep-with-next on all headings, page breaks before chapters).
- Evidence: build 32656 words, 144 sections, 0 unstyled tags; read-back of the Doc shows the same word sequence as the build apart from tokenisation, 198 headings with keep-with-next, 11 page breaks, 91 TOC links, 81 slide links.

### 2026-12-03 Section headings link to their slides

- Trigger: the author asked for the slide link on the heading itself instead of the mark „Folie ↗“ beside it.
- Decided: the heading text is the link and keeps heading colour and font without underline.
- Changed: `build_skriptum_html.py`, `skriptum-machart.md` (section Ein Abschnitt), the reading paragraph in `skriptum-einstieg.md`, and the tab of the Google Doc in place through the Docs connector.
- Evidence: the build asserts one slide link per slide marker and no nested link, and a read-back of the Doc shows every slide heading linked on its full title, no mark left and no underline.

### 2026-12-03 Questions to the author closed in the Skriptum

- Trigger: the author asked to finish the Skriptum in his Google Doc. The ten questions of `skriptum-platzhalter.json` and the recommendations put to him on 2 December had stayed unanswered.
- Found: every footnote reference and back reference in the Doc was a link to the local address of the build, because the paste turns the anchors of a served page into absolute links. Two addresses at the end of a footnote had taken the non-breaking space before the back reference into the link.
- Decided: the questions are closed along the recommendations of 2 December, listed under Open as decisions of the agent.
- Changed: the chapter files name the address of the preparation deck and of GitHub Desktop, a prompt that builds the first prototype before the follow-up prompts, the one-pager and `project.md` beside the folder structure of the slide, the removal of the backup copy after Hands-on 6 and a glossary entry on Knowledge Engineering after `knowledge/terms.md`. `skriptum-platzhalter.json` is empty. `build_skriptum_html.py` writes footnote references as plain numbers and drops the back references before it links addresses.
- Evidence: the build reports no placeholder and no unstyled element. The text read back from the Doc after the requests holds no question box, no link to the local address and no back reference, and a sentence-by-sentence comparison with the chapter files leaves only footnote numbers and code blocks, which the two forms write differently.

### 2026-12-03 Reworked Skriptum pasted into the author's Google Doc

- Trigger: the author opened the browser profile kept for this work and asked for the paste.
- Found: the first read-back showed headings with a slide link carrying the address and a fragment of markup as visible text. `linkify` had wrapped the address inside the slide marker in a link of its own, and the checks of the day before had only counted the slide marks.
- Corrected: the slide marker in `build_skriptum_html.py` holds an index into a list of addresses, and the build asserts that no marker is left, that every slide mark is one well-formed link and that no link is nested.
- Changed: the corrected build replaced the content of the tab; the entries of the table of contents link to their headings, headings keep with the following paragraph, and the chapters after the first start on a new page.
- Evidence: the structure returned by the Docs connector after the last request shows the heading counts of the build, a slide mark for every section with a slide, the yellow question boxes of `skriptum-platzhalter.json`, no marker and no visible markup, keep-with-next on every heading and a page break before every chapter heading after the first.

### 2026-12-02 Skriptum of the AI Academy reworked and shortened

- Trigger: the author asked for a text that is more compact and shorter without becoming dense, for a real compact table of contents, for every bare web address to be a link, and for sentences to go that only say what the reader need not do.
- Found: the two reader reports in `skriptum-pruefbefunde-2026-12-02.md`, and a check of the statements about Claude Code against its documentation, whose result stands in `skriptum-auftrag-kuerzung.md` and `skriptum-quellenstand.md`.
- Changed: all eight chapter files in two passes (the rework after `skriptum-auftrag-ueberarbeitung.md`, then the cut pass after `skriptum-auftrag-kuerzung.md`), `build_skriptum_html.py` (table of contents in two columns with one line per section, bare addresses become links), `skriptum-platzhalter.json`, `deck-korrekturliste.md`, the sample in `skriptum-machart.md`, `skriptum-quellenstand.md` and `lecture-notes.md`.
- Corrected: statements on the starting Permission Mode, reading outside the working folder, the reach of the write lock, the sandbox under Windows, `AGENTS.md`, `/compact`, `/memory`, the start of a subagent and `/effort ultracode` now follow the documentation as read on that day.
- Evidence: against the commit before, the headings, link lines, code blocks and table rows of all eight files are unchanged apart from the title of the document, no block quote remains, every bold core term stands once, and the build runs without unstyled tags or unused placeholders. The cut pass removed far less than the quarter the brief named as a guide, because prompts, code, steps, slide sentences and warnings were protected.
- Rejected: cutting whole explanatory sections to reach the guide value, which is a decision on content and lies with the author.

### 2026-12-02 Skriptum of the AI Academy handed to the VetMedUni

- Trigger: the author sent his mail to the VetMedUni with the links to his Google Doc „AI Academy 2026“ and to the deck of the week, and asked for everything to be cleaned up.
- Decided by the author on the same evening: sentences of the slides stand verbatim in running text and no longer in quote boxes, boxes remain for prompts and code, core terms of the glossary are bold once in their defining sentence, English technical terms are italic at first use per chapter, the slide link sits behind the section title, and the line spacing is tighter.
- Changed: `skriptum-machart.md` (sections Ein Abschnitt and Auszeichnung), `build_skriptum_html.py` (slide link merged into the heading, list and box spacing, headings kept with their text), `lecture-notes.md`, and the new files `skriptum-pruefbefunde-2026-12-02.md` and `skriptum-auftrag-ueberarbeitung.md`.
- Evidence: the build runs on the committed chapter files without unstyled tags and sets the slide mark at every section that has a link line; `python scripts/build_glossary.py --check` passes.
- Open at this commit: the rework of the eight chapter files after the brief is running and is not part of it, so the Doc still shows the version with quote boxes.

### 2026-12-02 corrected | The Skriptum stands in the author's own Google Doc

- **Trigger:** the author asked why a second document existed and decided that his document „AI Academy 2026“ is the only one.
- **Found:** the Drive connector creates a document from the built HTML file and cannot replace the content of an existing one; the separate document was a workaround.
- **Changed:** the built page was served on localhost, copied in the browser and pasted over the whole text of the tab „AI Academy 2026“; page breaks before the chapter headings were set through the Docs connector. `lecture-notes.md` names his document and this way of building.
- **Evidence:** the structure returned by the Docs connector after the paste shows the title and chapter headings of the build, the fonts Sora, Instrument Sans and Consolas, and the boxes of quotes, code and questions in the numbers the build reports; the request for the page breaks returned without errors and was not read back. The earlier text of the tab remains in the version history of the document.

### 2026-12-02 curated and handed over | Skriptum strand, register and profile of the AI Academy

- **Trigger:** end of the session that rewrote the Skriptum; the author asked for curation, distillation and handoff.
- **Found:** the register and the profile still described the AI Academy as planned although the week was taught from 23 to 27 November 2026; the journal entry of the rewrite stood at the end of the file instead of at the head of the entries; how the reading copy in Google Docs is built was recorded only in the docstring of the build script and in the session.
- **Corrected:** `data/workshops.json` and `profile.md` name the instance as delivered, the profile's materials table points to the Skriptum files, and its module selection is marked as written before the week. The entry of the rewrite moved to its place.
- **Changed:** `lecture-notes.md` gained the section on building the reading copy, with the import behaviour observed on 2 December 2026; `plan.md` gained the Skriptum in its active sequence; `## Open` gained the two points on the Skriptum.
- **Evidence:** `python scripts/build_glossary.py --check` exits with 0. Curation ran against the project only (agent, Claude Code). No review by a fresh context read the revised Skriptum, and no statement was grounded against outside sources beyond those named in `skriptum-quellenstand.md`.

### 2026-12-02 rewritten | Skriptum of the VetMed AI Academy by topic

- **Source:** the generalised slide deck of the week, the author's instructions of 2 December 2026 on structure, terms, footnotes and cross references, and two independent reader reviews of the previous version.
- **Target:** `workshops/2026-11-23-vetmed-ai-academy/`, with the eight Skriptum files, `skriptum-machart.md`, `skriptum-platzhalter.json`, `build_skriptum_html.py`, `deck-korrekturliste.md`, `skriptum-quellenstand.md` and `lecture-notes.md`.
- **Result:** the Skriptum is structured by topic with one section per slide, carries a table of contents instead of cross references, resolves anthropomorphic verbs and keeps footnotes only for sources read in full. The two earlier versions by course days are marked `superseded`. `lecture-notes.md` points to the current files and to the private Google Doc built from them.
- **Verification:** the build reports no unused placeholders and no unstyled elements; fonts, boxes and page breaks of the Google Doc were checked on its exported structure. Sources not read in full and unchecked statements about software are listed in `skriptum-quellenstand.md`. The author's acceptance of the text, the reconciliation with the deck of the week including its images, the event status in `data/workshops.json` and the release remain open.
