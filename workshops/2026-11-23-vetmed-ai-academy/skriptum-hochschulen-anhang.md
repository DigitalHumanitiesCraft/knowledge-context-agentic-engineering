---
title: "Agentic Engineering für Hochschulen. Skriptum, Anhang und Glossar"
created: 2026-12-02
language: de
status: superseded
superseded-by: lecture-notes.md
---

## Anhang

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h7d955396c2cf445c_2_191)

Der Anhang reicht über die Hands-ons der Woche hinaus. Hier findest du weiterführendes Material, drei lokale Workflows für Daten, die deinen Rechner nicht verlassen sollen, und einen Ausblick auf die Entwicklung der Frontier-LLMs.

Alles, was Claude Code liest, geht an den Anbieter des LLM. Für Mails mit Personenbezug, interne Dokumente oder Aufnahmen von Besprechungen verarbeiten die drei Workflows die Daten deshalb mit Code und einem lokalen LLM auf deinem Rechner, und erst ein geprüftes Ergebnis geht an einen Cloud-Agent weiter. Das lokale LLM läuft über Ollama, ein Programm, das LLMs auf den eigenen Rechner lädt und dort ausführt. Jeder Workflow ist eine Pipeline, eine Folge von Programmschritten, in der jeder Schritt das Ergebnis des vorigen weiterverarbeitet. Er liegt als Skill im Repository `knowledge-context-agentic-engineering` und läuft zuerst mit fiktiven Testdaten. Bevor Claude etwas installiert, erklärt es dir, was die Pipeline tut, was fehlt und wie viel Platz es braucht, und wartet auf deine Freigabe. Mit vertraulichen eigenen Daten führst du die Befehle selbst in deinem Terminal aus. Claude nennt dir dann nur Befehlszeilen und Pfade und liest ein Ergebnis erst, wenn du es ihm übergibst. Die genannten LLMs und Werkzeuge entsprechen dem Stand vom November 2026.

### Weiterführendes Material

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_215)

Diese Links führen über die Woche hinaus, zu einem ausgebauten AI Harness, zu zwei Repositories von Digital Humanities Craft, zu LLMs mit offenen Gewichten (Open Models) und zu Arbeitsmustern für Informationsberufe. Die Adresse der letzten Sammlung nennt GLAM, also Galerien, Bibliotheken, Archive und Museen. Die Links geben den Stand vom November 2026 wieder.

- Ein Beispiel für AI Harness Engineering: https://steiners-harness-setup.surge.sh
- Grounded Vault: https://dhcraft.org/grounded-vault (Repository: https://github.com/DigitalHumanitiesCraft/grounded-vault)
- Research Mission Control: https://github.com/DigitalHumanitiesCraft/research-mission-control
- How Open Models Win Against OpenAI and Anthropic (Video): https://youtu.be/zsO5RktNB7k
- van Strien, Daniel (2026): AI Design Patterns for Information Professionals. https://danielvanstrien.xyz/ai-patterns-for-glam/

### Mails anonymisieren

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_220)

Eine Anfrage mit Excel-Anhang soll ein Cloud-Agent bearbeiten, ohne Namen und Adressen darin zu sehen. Hier lernst du einen Workflow, der die Mail auf deinem Rechner bereinigt, bevor sie weitergeht. Code und lokales LLM teilen sich die Arbeit, und geprüft wird zweimal, zuerst vom Code und danach von dir.

1. `redact_mail.py` ersetzt Adressen, Telefonnummern und Namen in den Kopfzeilen der Mail und behält aus der Tabelle nur freigegebene Spalten.
2. Das lokale LLM `qwen3.5:9b` über Ollama nennt im Freitext Namen und Sätze über Personen als JSON, einem Textformat aus Feldern mit Namen und Wert. Der Code ersetzt genau diese Stellen.
3. Derselbe Code sucht danach erneut nach Mustern, nach Namen aus der Mitarbeiterliste und nach den entfernten Werten.
4. Du liest die Freigabevorlage mit allen entfernten Stellen. Sie enthält die Originalstellen und bleibt deshalb auf deinem Rechner.
5. Der Cloud-Agent erhält nur die bereinigte Mail und Tabelle.

Prompt:

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/mail-anonymisieren/SKILL.md. Installiere nichts ohne meine Freigabe.
```

Klonen heißt, eine Kopie des Repositorys auf deinen Rechner zu holen (Skill auf GitHub: https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/mail-anonymisieren, Website: https://dhcraft.org/knowledge-context-agentic-engineering/).

Danach prüfst du:

- Claude hat erklärt, was installiert werden müsste und wie viel Platz das braucht, und hat auf deine Freigabe gewartet.
- In der Freigabevorlage der Testmail sind alle Stellen über Personen entfernt, und der Inhalt der Mail ist sonst erhalten.

Für eine eigene Mail legst du nach dem Muster von `pruefliste.json` eine Prüfliste mit den Namen und Angaben an, die du in der Mail kennst. Ohne sie laufen nur die allgemeinen Prüfungen. Den Aufruf führst du selbst in deinem Terminal aus, und der Schalter `--out` zeigt dabei auf einen Ordner außerhalb des Repositorys. Sonst überschreibt der Lauf die versionierten Ergebnisse der Testmail, und schon die Anzeige der Änderungen mit `git diff` brächte Claude die Originalstellen.

### PDF zu Markdown

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_236)

Markdown drückt Überschriften, Listen und Tabellen mit wenigen Zeichen im Klartext aus, und ein Agent kann es mit wenigen Tokens lesen. Hier lernst du einen Workflow, der PDF, DOCX und Scans offline in Markdown umwandelt. Geprüft wird an „Northwind Traders | VT-07“, einem fiktiven Testdokument, dessen Inhalt bekannt ist, sodass sich messen lässt, was vollständig ankam und was verloren ging.

1. `convert.py` übergibt die Dokumente an Docling. Das Programm erkennt Layout, Lesereihenfolge und Tabellen, bei Scans mit OCR, der Texterkennung in Bildern, auch den Text, und schreibt Markdown (Auer et al. 2024).
2. `check_output.py` vergleicht das Ergebnis mit dem Original und schreibt einen Prüfbericht.
3. Ein eigenes Dokument liest du nach der Umwandlung selbst, weil es dafür keine Referenz gibt.

Aus dem Testdokument entsteht etwa dieses Markdown:

```markdown
## 2 Grundsätze

1. Kundendaten werden nur in freigegebene Werkzeuge eingegeben.
2. Jedes KI-Ergebnis wird vor der Weitergabe von einem Menschen geprüft.

## 3 Datenklassen und erlaubte Werkzeuge

| Datenklasse | Beispiele | …
|---|---|…
| Öffentlich | Produktkatalog, … | …
```

Im Test kamen Überschriften, Liste und Tabelle vollständig an, und Kopf- und Fußzeilen wie „Seite 1 von 2“ waren entfernt. Im Spaltensatz rutschte eine Überschrift zwischen die Spalten, und vom Scan erkannte die Standard-OCR 69 % der Wörter. Deutsche Scans liest die Standard-OCR schlecht.

Prompt:

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/pdf-zu-markdown/SKILL.md. Installiere nichts ohne meine Freigabe.
```

Den Skill findest du auf GitHub unter https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/pdf-zu-markdown.

Ob ein eigenes Dokument vertraulich ist, entscheidest du. Ein Dokument, das ohnehin an Claude gehen darf, wandelt ihr wie das Testdokument um. Ein vertrauliches Dokument wandelst du selbst in deinem Terminal um, mit `--out` auf einen Ordner außerhalb des Repositorys, und entscheidest nach dem Lesen, was davon an Claude geht. Die Konsole zeigt den Dateinamen an, deshalb benennst du ein Dokument mit vertraulichem Namen vor dem Lauf um.

### Sprache zu Text

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_273)

Nach einer Besprechung brauchst du Stichpunkte und offene Aufgaben, und die Aufnahme soll deinen Rechner nicht verlassen. Hier lernst du einen Workflow, der lokal transkribiert und zusammenfasst. Die Testaufnahme ist ein synthetisches Gespräch von einer Minute.

1. `transkribiere.py` schreibt die Aufnahme lokal mit der Spracherkennung Whisper large-v3-turbo mit.
2. Eine Namensliste mit den Eigennamen der Besprechung, im Test „Chai, Côte de Blaye, Northwind Traders“, gibst du der Transkription mit, damit sie diese richtig schreibt.
3. Das Transkript enthält Zeitmarken. `pruefe.py` misst im Test 5,4 % Wortfehler.
4. `zusammenfassen.py` lässt `qwen3.5:9b` über Ollama Stichpunkte und offene Aufgaben schreiben.
5. Du prüfst die Zusammenfassung am Transkript.

Prompt:

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/sprache-zu-text/SKILL.md. Installiere nichts ohne meine Freigabe.
```

Den Skill findest du auf GitHub unter https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/sprache-zu-text.

Den letzten Schritt brauchst du, weil eine Zusammenfassung Fehler enthalten kann, die kein Messwert des Transkripts erfasst. Im Test ergänzte das LLM eine Frist „bis Montag“, die im Gespräch nicht vorkommt. Sie fällt nur auf, wenn du die Zusammenfassung Satz für Satz am Transkript liest. Whisper trennt außerdem keine Sprecher, und synthetische Stimmen sind sauberer als echte Aufnahmen, sodass eine echte Besprechung vermutlich mehr Wortfehler ergibt. Eine eigene Aufnahme transkribierst du selbst in deinem Terminal, mit `--out` auf einen Ordner außerhalb des Repositorys.

### Frontier-LLMs amplifizieren computergestützte Wissensarbeit

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h7d955396c2cf445c_2_136)

Diese Folie blickt über die Woche hinaus auf die Entwicklung der Frontier-LLMs, der jeweils leistungsfähigsten LLMs der großen Anbieter. Sie vertritt die Einschätzung, dass Recursive Self-Improvement sehr wahrscheinlich ist. Gemeint ist, dass AI hilft, leistungsfähigere AI zu entwickeln, die wiederum die weitere Entwicklung vorantreibt. Für diese Einschätzung stellt die Folie Benchmarks, Forschungsresultate und Sicherheitsvorfälle, Texte zur These selbst sowie Interviews und Literatur zusammen. Hier findest du diese Quellen geordnet, damit du die Einschätzung selbst nachprüfen kannst.

Benchmarks sind standardisierte Tests für LLMs. Sie zeigen, wie gut ein LLM bestimmte Aufgaben löst und wo es Fehler macht, und automatisch prüfbare Ergebnisse helfen beim Training und bei der Bewertung. Die Folie nennt diese Benchmarks:

- METR Time Horizons
- SimpleBench
- ARC-AGI-3
- Terminal-Bench und SWE-bench

Dazu verlinkt sie https://github.com/storytold/photocraft und https://rea.tools.

Als Forschungsresultate und Sicherheitsvorfälle nennt die Folie OpenAI und Mathematik, OpenAI und Navier–Stokes sowie den OpenAI–HuggingFace-Vorfall und Agent Swarms. Sie zeigen Fähigkeiten und Kontrollprobleme unter konkreten Bedingungen. Ob sich diese Befunde auf andere Aufgaben und Umgebungen übertragen lassen, bleibt nach der Folie selbst zu prüfen.

Zur These des Recursive Self-Improvement verweist die Folie auf diese Texte:

- Naam (2026): Where’s the “intelligence explosion”?
- AI 2027
- 80,000 Hours: AGI timelines

Interviews und Videos zu AI-Fortschritt und Risiken:

- Bill Gates im Gespräch mit Ezra Klein: Bill Gates’s Blunt Warning on A.I.
- Barack Obama: KI-Fortschritt und Kontrollrisiken
- Geoffrey Hinton im Gespräch mit NDTV: “We’re Making Alien Beings”
- Rutger Bregman: Why Smart People Keep Getting AI Wrong
- Prof. Dr. Bauckhage, übernimmt die KI die Weltherrschaft? (Universität Bonn)

Weiterführende Literatur und Einordnung:

- Center for AI Safety et al. (2026): A benchmark of expert-level academic questions to assess AI capabilities
- DorFuchs (2026): OpenAIs KI hat 10 offene Matheprobleme gelöst
- AI Explained (2026): What AI Researchers Saw, Before Their Demand to ‘Pace’ AI. Opus 5.5: How Close Are We to Automated AI Research? AI is getting a little out of control
- Patel (2026): The Rise and Fall of Agent Civilizations

Für weitere Videos verweist die Folie auf die kuratierte Playlist des Autors.

## Glossar

Das Glossar fasst die Begriffe des Skriptums in alphabetischer Ordnung zusammen. Jeder Eintrag nennt zuerst den Gedanken, dann ein Beispiel aus dem Dienstplan einer Abteilung, die ihre Dienste in einer Excel-Liste führt und daraus eine Übersicht im Browser haben möchte, und zuletzt, wozu du den Begriff brauchst.

### Agentic Engineering

Agentic Engineering heißt, Software mit Hilfe von Coding Agents zu entwickeln (Willison 2025). Für die Wissensarbeit kommt Knowledge Engineering dazu. Für den Dienstplan legst du fest, welche Angaben der Liste die Übersicht zeigen soll und welche Dateien der Agent ändern darf, und du siehst nach, ob die fertige Übersicht jeden Dienst richtig anzeigt. Der Begriff hält fest, wo die Verantwortung liegt, denn der Mensch bestimmt Anforderungen und Handlungsspielraum und verantwortet die Prüfung.

### Agentic Review

Ein Agentic Review ist die Untersuchung eines Ergebnisses durch einen zweiten Agenten mit frischem Kontext gegen benannte Kriterien. Ein zweiter Agent, der nur deine Anforderungen und die fertige Übersicht kennt, sucht etwa nach Diensten, die fehlen oder doppelt erscheinen. Du setzt ihn ein, um Fehler zu finden, die dem bauenden Agenten in seinem eigenen Verlauf entgehen. Er findet Fehler und beweist nichts. Ein LLM-as-a-Judge bewertet dagegen nur vorgelegte Ausgaben und untersucht nichts, deshalb werden die beiden nicht gleichgesetzt.

### AI Agent

Ein AI Agent ist ein LLM, das in einer Schleife Werkzeuge benutzt, um ein Ziel zu erreichen (nach Willison, 2025). Du sagst „Baue mir aus der Liste eine Übersicht“, und der Agent öffnet die Datei, schreibt eine Seite, startet sie und sieht nach, ob sie läuft. Mit dem Begriff unterscheidest du, was ein Agent tut und was ein Chat tut. Ein Agent handelt, ein Chat antwortet.

### AI Harness

Der AI Harness ist die Software um das LLM herum, die die Agentenschleife ausführt, Kontext und Werkzeuge bereitstellt und Grenzen durchsetzt. Schlägt das LLM vor, die Dienstplan-Liste zu lesen, öffnet Claude Code als Harness die Datei, nachdem es geprüft hat, ob der Zugriff im Arbeitsordner erlaubt ist. Den Begriff brauchst du, wenn du fragst, was ein Werkzeug darf, denn Werkzeuge führt der Harness aus und nie das LLM selbst.

### Anweisungsdatei (CLAUDE.md, AGENTS.md)

Die Anweisungsdatei sagt dem Agenten, wie er in diesem Projekt arbeiten soll. In der CLAUDE.md deines Dienstplan-Ordners steht etwa, für wen die Übersicht gedacht ist und dass echte Dienstpläne nicht in den Ordner gehören. Was jede Session wissen muss, schreibst du einmal hinein, weil der Harness die Datei zu Beginn jeder Session lädt.

### Context Engineering

Context Engineering heißt, dafür zu sorgen, dass der Agent zur richtigen Zeit das Richtige vor sich hat. Soll der Agent die Anzeige der Nachtdienste korrigieren, gibst du ihm die Anforderungen dazu und einige Zeilen der Beispielliste und lässt das Protokoll der Abteilungssitzung weg. Du wählst damit aus und ordnest an, was ein Agent für eine Aufgabe bekommt, während das Aufschreiben und Verdichten selbst zu Knowledge Engineering gehört.

### Context Window

Das Context Window ist alles, was das LLM in diesem Moment vor sich hat. Steht die Abmachung, dass Bereitschaftsdienste eigens markiert werden, nur in einer frühen Nachricht einer langen Session, kann Claude sie übersehen, steht sie in einem Wissensdokument, kann es sie jederzeit neu lesen. Aus dem Training weiß das LLM viel, über dein Projekt aber nur, was im Context Window liegt, genau gefasst im begrenzten Arbeitsbereich mit der Eingabe und den bisher erzeugten Tokens, und deshalb schreibst du Dauerhaftes in Dateien. „Aufmerksamkeitsspanne“ ist ein Bild dafür, dass ein LLM Inhalte in langen Kontexten schlechter nutzt, und es ermüdet dabei nicht wie ein Mensch.

### Destillieren

Destillieren heißt, aus einer Arbeitsphase das Bleibende herauszuziehen und aufzuschreiben. Wurde in einer Session geklärt, dass Teilzeitkräfte freitags nicht eingeplant werden, hältst du diese Regel in einem Wissensdokument fest. So geht eine Klärung nicht verloren, wenn die Session endet oder ihr Verlauf zusammengefasst wird.

### Fachliches Urteil

Das fachliche Urteil ist deine Entscheidung, ob das Ergebnis für deine Arbeit stimmt und brauchbar ist. Du legst die Übersicht neben die Liste und entscheidest, ob deine Abteilung damit die Woche planen kann. Diesen letzten Prüfschritt übernimmt kein Test und kein zweiter Agent, weil nur du weißt, wofür die Übersicht gebraucht wird. In der Forschung heißt es Scholarly Validation, der Name außerhalb der Forschung ist noch offen.

### Hook

Ein Hook ist ein Programm, das bei bestimmten Ereignissen automatisch läuft und eine Aktion sperren kann. Im Arbeitsordner weist der Hook `guard.ps1` ab, wenn Claude eine Datei außerhalb des Ordners öffnen will, etwa den echten Dienstplan auf dem Abteilungslaufwerk. Was immer gelten muss, setzt ein Hook durch, weil der Agent ihn nicht überreden kann. Ein Hook kann auch erinnern oder protokollieren, und er schützt nur den Weg, an den er gebunden ist.

### Jagged Intelligence

LLMs sind in manchen Aufgaben sehr stark und scheitern an scheinbar leichteren. Claude baut dir in wenigen Minuten eine übersichtliche Wochenansicht und zählt dann die Dienste einer Person falsch zusammen. Weil man vom einen nicht auf das andere schließen kann, erinnert dich der Begriff daran, jedes Ergebnis dort zu prüfen, wo es für deine Aufgabe zählt. „Jagged Alien Intelligences“ ist ein Bild und wird als Zitat geführt.

### Knowledge Engineering

Knowledge Engineering heißt, das Wissen eines Projekts ausdrücklich aufzuschreiben, zu ordnen und zu pflegen, sodass Menschen und AI Agents damit arbeiten können. Für den Dienstplan hältst du fest, was jede Spalte der Liste bedeutet und welche Dienstarten die Übersicht unterscheiden muss, und Destillieren und Kuratieren gehören dazu. Auf dieses Wissen greift jede neue Session zurück, und du kannst es einer Kollegin übergeben. Die Literatur bestimmt Knowledge Engineering als Disziplin, die Prozesse entwickelt und pflegt, in denen Wissen erzeugt und angewendet wird (Allen, Stork und Groth, 2023), die Fassung des Skriptums ist eine projektbezogene Präzisierung des Autors.

### Kuratieren

Kuratieren heißt, das Aufgeschriebene zu überarbeiten, sobald man es besser weiß. Zeigt die Prüfung, dass Feiertage in der Liste eine eigene Markierung haben, korrigierst du die Beschreibung der Daten. Spätere Sessions bauen auf den Wissensdokumenten auf, und ein veralteter Satz darin führt den Agenten in die falsche Richtung.

### Large Language Model (LLM)

Ein LLM ist ein neuronales Netz, das an sehr viel Text gelernt hat, vorherzusagen, wie ein Text weitergeht. Seine Antworten hat niemand programmiert, sie ergeben sich aus dem Training. Es schlägt dabei nirgends nach. Fragst du, welche Ruhezeit zwischen zwei Diensten an deiner Hochschule gilt, bekommst du eine flüssige Antwort, auch wenn das LLM die Dienstvereinbarung deiner Hochschule nie gesehen hat. Der Begriff erklärt, warum eine Antwort flüssig klingen und trotzdem falsch sein kann.

### Permission Mode

Der Permission Mode legt fest, was der Agent ohne Rückfrage tun darf. Im Modus Manual fragt Claude, bevor es die Seite der Übersicht ändert, im Modus Accept edits ändert es sie ohne Rückfrage. Damit stimmst du ab, wie oft du gefragt wirst, und je seltener das geschieht, desto wichtiger werden die Grenzen, die in jedem Modus gelten.

### Promptotype

Ein Promptotype ist ein Zwischenstand deines Projekts, der vollständig ist. Der Promptotype des Dienstplans umfasst die lauffähige Übersicht im Browser, die Beispielliste, aus der sie gebaut wurde, die Wissensdokumente und die Prüfungen. Mit dem Begriff weißt du, was zu einem Stand gehört, den du weitergeben kannst, denn die lauffähige Fassung allein wäre nur ein Prototyp.

### Promptotyping

Promptotyping ist eine Arbeitspraxis, in der du zuerst aufschreibst, was du über deine Aufgabe und deine Daten weißt, und ein Agent daraus etwas baut, das du prüfst. Bevor Claude die Übersicht baut, beschreibst du die Abteilung, die Spalten der Liste und ein erstes brauchbares Ergebnis, und nach jedem Schritt prüfst du die Übersicht an der Liste. Der Begriff benennt, was zu Agentic Engineering hinzukommt. Eine Wissensbasis über Daten und Fach wächst mit der Arbeit und steuert den Agenten, die Daten sind Teil des Ergebnisses, und über die Abnahme entscheidet ein fachliches Urteil, ob das Ergebnis den Quellen und dem Zweck gerecht wird. Das Verhältnis der beiden Begriffe ist noch offen, und das Skriptum verwendet diese vorläufige Fassung.

### Skill

Ein Skill ist ein aufgeschriebener Arbeitsablauf in einer `SKILL.md`, den der Agent erst lädt, wenn er ihn braucht. Ein Skill könnte festhalten, wie die Übersicht jeden Monat aus der neuen Liste erzeugt und geprüft wird. Einen wiederkehrenden Ablauf beschreibst du so nur einmal, und er belegt das Context Window erst, wenn er gebraucht wird. Ein Skill ist ein Verfahren, das die Wissensbasis liest, und gehört nicht zu ihr.

### Subagent

Ein Subagent ist ein zweiter Agent, dem ein Agent eine abgegrenzte Aufgabe überträgt. Während Claude an der Übersicht arbeitet, recherchiert ein Subagent etwa die Regeln deiner Hochschule zu Ruhezeiten. Er arbeitet in einem eigenen Context Window und gibt nur sein Ergebnis zurück, sodass Suchtreffer und Zwischenschritte das Context Window des ersten Agenten nicht füllen. Das ist eine Arbeitsdefinition, denn die Literatur kennt dazu bisher nur Herstellerdokumentation.

### Token

Ein Token ist das Stück Text, mit dem ein LLM rechnet, meist ein Wort oder Wortteil. Liest Claude die ganze Dienstplan-Liste ein, zählt jeder Eintrag in Tokens, und eine lange Liste belegt entsprechend viel Platz. Platz und Kosten werden in Tokens gemessen, deshalb schätzt du mit dem Begriff ein, was eine Aufgabe verbraucht.

### Tool Use

Das LLM fordert ein Werkzeug an, der Harness führt es aus und gibt das Ergebnis zurück. Um die Liste zu lesen, fordert das LLM das Lesewerkzeug mit dem Dateinamen an, Claude Code öffnet die Datei und legt dem LLM den Inhalt vor. Im Verlauf erscheint jeder solche Tool Call einzeln, und daran siehst du, was der Agent tatsächlich getan hat.

### Verification

Verification ist eine Prüfung gegen eine Regel, die vorher feststeht, etwa ein Test oder eine Schemaprüfung. Ein Test prüft etwa, ob die Übersicht für eine Beispielwoche genau so viele Dienste zeigt, wie die Liste enthält, und auch eine Prüfung von Hand nach festem Kriterium zählt mit. Das Ergebnis hängt an der Regel und nicht an einem Urteil, deshalb zeigt Verification verlässlich, ob eine festgelegte Eigenschaft erfüllt ist, und lässt die Brauchbarkeit dem fachlichen Urteil. Ob der festgelegte Maßstab oder die deterministische Ausführung Verification bestimmt, ist noch offen.

### Vibe Coding

Vibe Coding heißt, zu nehmen, was der Agent liefert, ohne den Code zu lesen. Die Übersicht öffnet sich und sieht ordentlich aus, und du übernimmst sie, ohne nachzusehen, ob sie die Dienste aus der Liste liest oder fest in die Seite geschrieben hat. Du schaust dabei nur, ob es läuft (Karpathy, 2025), und mit dem Begriff erkennst du, wann deine Arbeit noch keine Prüfung enthält.

### Wissensbasis des Projekts

Die Wissensbasis ist die Sammlung der Wissensdokumente eines Projekts, im Ordner `knowledge/`. Im Dienstplan-Projekt liegen dort etwa `project.md`, `data.md`, `specification.md` und `journal.md`. Von dort geht der Agent in jeder neuen Session aus.

### Wissensdokument

Ein Wissensdokument ist eine kurze Markdown-Datei im Projekt, in der steht, was du und der Agent über die Aufgabe wissen müssen. Es entsteht durch Destillieren und wird kuratiert, sobald du es besser weißt, und daran erkennst du es gegenüber einer losen Notiz. `data.md` beschreibt etwa die Spalten der Dienstplan-Liste und vermerkt, dass die Bedeutung eines Kürzels noch mit der Abteilungsleitung zu klären ist. Seine Aussagen bleiben auf Belege rückführbar, Annahmen und Unsicherheiten sind benannt, sodass der Agent und du darauf aufbauen könnt. Der Begriff ist eine Arbeitsdefinition des Autors und kommt aus seiner Arbeit an Semantic Markdown.
