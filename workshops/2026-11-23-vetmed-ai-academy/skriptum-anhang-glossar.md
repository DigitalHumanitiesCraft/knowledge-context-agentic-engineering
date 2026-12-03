---
title: "Agentic Engineering für Hochschulen. Skriptum, Anhang und Glossar"
created: 2026-12-02
language: de
status: draft
---

## Anhang

[Zur Folie „Anhang“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h7d955396c2cf445c_2_191)

Mit drei lokalen Workflows verarbeitest du Daten, die deinen Rechner nicht verlassen sollen.

Alles, was Claude Code liest, geht an den Anbieter des LLM. Für Mails mit Personenbezug, interne Dokumente oder Aufnahmen von Besprechungen verarbeiten die drei Workflows die Daten deshalb mit Code und einem lokalen LLM auf deinem Rechner. Erst ein geprüftes Ergebnis geht an einen Cloud-Agent weiter. Das lokale LLM läuft über Ollama. Das ist ein Programm, das LLMs auf den eigenen Rechner lädt und dort ausführt.

Jeder Workflow ist eine *Pipeline*. Eine Pipeline ist eine Folge von Programmschritten, in der jeder Schritt das Ergebnis des vorigen weiterverarbeitet. Jeder Workflow liegt als Skill im Repository `knowledge-context-agentic-engineering` und läuft zuerst mit fiktiven Testdaten. Bevor Claude etwas installiert, erklärt es dir, was die Pipeline tut, was fehlt und wie viel Platz sie braucht. Installiert wird erst nach deiner Freigabe. Mit vertraulichen eigenen Daten führst du die Befehle selbst in deinem Terminal aus. Claude nennt dir dann nur Befehlszeilen und Pfade und liest ein Ergebnis erst, wenn du es ihm übergibst.

### Weiterführendes Material

[Zur Folie „Weiterführendes Material“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_215)

Ein Video der Liste handelt von *Open Models*, also LLMs mit *Open Weights*. Ihre Gewichte, die Zahlenwerte aus dem Training, sind veröffentlicht, sodass man sie herunterladen und auf eigenen Rechnern betreiben kann. Die Adresse der Sammlung zu Informationsberufen nennt GLAM, also Galerien, Bibliotheken, Archive und Museen.

- Ein Beispiel für AI Harness Engineering: https://steiners-harness-setup.surge.sh
- Grounded Vault: https://dhcraft.org/grounded-vault (Repository: https://github.com/DigitalHumanitiesCraft/grounded-vault)
- Research Mission Control: https://github.com/DigitalHumanitiesCraft/research-mission-control
- How Open Models Win Against OpenAI and Anthropic (Video): https://youtu.be/zsO5RktNB7k
- van Strien, Daniel (2026): AI Design Patterns for Information Professionals. https://danielvanstrien.xyz/ai-patterns-for-glam/

Die Videos des Autors zu diesen Themen findest du auf seinem YouTube-Kanal „Digital Humanities Craft“ unter https://www.youtube.com/@DigitalHumanitiesCraft.

### Mails anonymisieren

[Zur Folie „Mails anonymisieren“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_220)

Dieser Workflow bereinigt eine Mail auf deinem Rechner, bevor ein Cloud-Agent sie bearbeitet. Im Beispiel ist das eine Anfrage mit Excel-Anhang, deren Namen und Adressen nicht an den Cloud-Agent gehen sollen. Code und lokales LLM teilen sich die Arbeit. Geprüft wird zweimal, zuerst vom Code und danach von dir.

1. `redact_mail.py` ersetzt Adressen, Telefonnummern und Namen in den Kopfzeilen der Mail und behält aus der Tabelle nur freigegebene Spalten.
2. Das lokale LLM `qwen3.5:9b`, ein LLM mit offenen Gewichten, das klein genug für einen gewöhnlichen Rechner ist, gibt über Ollama die Namen und Sätze über Personen im Freitext als JSON aus, einem Textformat aus Feldern mit Namen und Wert. Der Code ersetzt genau diese Stellen.
3. Derselbe Code sucht danach erneut nach Mustern, also nach Zeichenfolgen, die wie eine Mailadresse oder Telefonnummer aufgebaut sind. Außerdem sucht er nach Namen aus der angehängten Tabelle und nach den entfernten Werten.
4. Du liest die Freigabevorlage mit allen entfernten Stellen. Sie enthält die Originalstellen und bleibt deshalb auf deinem Rechner.
5. Der Cloud-Agent erhält nur die bereinigte Mail und Tabelle.

Prompt:

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/mail-anonymisieren/SKILL.md. Installiere nichts ohne meine Freigabe.
```

Klonen heißt, eine Kopie des Repositorys auf deinen Rechner zu holen. Den Skill findest du auf GitHub unter https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/mail-anonymisieren, die Website des Repositorys unter https://dhcraft.org/knowledge-context-agentic-engineering/.

Danach prüfst du:

- Claude hat erklärt, was installiert werden müsste und wie viel Platz das braucht, und hat auf deine Freigabe gewartet.
- In der Freigabevorlage der Testmail sind alle Stellen über Personen entfernt, und der Inhalt der Mail ist sonst erhalten.

Für eine eigene Mail legst du nach dem Muster von `pruefliste.json` eine Prüfliste mit den Namen und Angaben an, die du in der Mail kennst. Ohne sie laufen nur die allgemeinen Prüfungen. Den Aufruf führst du selbst in deinem Terminal aus. Der Schalter `--out` ist eine Angabe beim Aufruf und legt fest, wohin das Ergebnis geschrieben wird. Lass ihn auf einen Ordner außerhalb des Repositorys zeigen. Sonst überschreibt der Lauf die Ergebnisse der Testmail. Git zeigt diese Änderung dann an, und wer sie ansieht, liest die Originalstellen mit. Lässt du Claude die Änderung anzeigen, gehen die Originalstellen an den Anbieter des LLM.

### PDF zu Markdown

[Zur Folie „PDF zu Markdown“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_236)

Dieser Workflow wandelt PDF, DOCX und Scans offline in Markdown um. Markdown drückt Überschriften, Listen und Tabellen mit wenigen Zeichen im Klartext aus, und ein Agent kann es mit wenigen Tokens lesen. Geprüft wird an „Northwind Traders | VT-07“. Das ist ein fiktives Testdokument, dessen Inhalt bekannt ist. So lässt sich messen, was vollständig ankam und was verloren ging.

1. `convert.py` übergibt die Dokumente an Docling. Das Programm erkennt Layout, Lesereihenfolge und Tabellen und schreibt Markdown. Bei Scans erkennt es mit OCR, der Texterkennung in Bildern, auch den Text.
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

Im Test kamen Überschriften, Liste und Tabelle vollständig an, Kopf- und Fußzeilen wie „Seite 1 von 2“ waren entfernt. Spaltensatz heißt, dass der Text in mehreren Spalten nebeneinander steht. Dort rutscht eine Überschrift zwischen die Spalten. Vom Scan erkennt die Standard-OCR 69 % der Wörter.

Prompt:

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/pdf-zu-markdown/SKILL.md. Installiere nichts ohne meine Freigabe.
```

Den Skill findest du auf GitHub unter https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/pdf-zu-markdown.

Ob ein eigenes Dokument vertraulich ist, entscheidest du. Ein Dokument, das ohnehin an Claude gehen darf, lässt du wie das Testdokument von Claude umwandeln. Ein vertrauliches Dokument wandelst du selbst in deinem Terminal um, mit `--out` auf einen Ordner außerhalb des Repositorys. Nach dem Lesen entscheidest du, was davon an Claude geht. Die Konsolenausgabe enthält keinen Text aus dem Dokument, nennt aber seinen Dateinamen. Ist schon der Name vertraulich, benennst du das Dokument vor dem Lauf um, damit du Claude die Konsolenausgabe weitergeben kannst.

### Sprache zu Text

[Zur Folie „Sprache zu Text“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_273)

Dieser Workflow transkribiert eine Besprechung lokal und fasst daraus Stichpunkte und offene Aufgaben zusammen. Die Aufnahme verlässt deinen Rechner nicht. Die Testaufnahme ist ein synthetisches Gespräch von einer Minute.

1. `transkribiere.py` schreibt die Aufnahme lokal mit der Spracherkennung Whisper large-v3-turbo mit. Whisper ist ein Programm, das gesprochene Sprache in Text umwandelt, und large-v3-turbo ist eine seiner Fassungen.
2. Eine Namensliste mit den Eigennamen der Besprechung, im Test „Chai, Côte de Blaye, Northwind Traders“, gibst du der Transkription mit, damit sie diese richtig schreibt.
3. Das Transkript enthält Zeitmarken. `pruefe.py` misst im Test 5,4 % Wortfehler.
4. `zusammenfassen.py` lässt das lokale LLM `qwen3.5:9b` über Ollama Stichpunkte und offene Aufgaben schreiben.
5. Du prüfst die Zusammenfassung am Transkript.

Prompt:

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/sprache-zu-text/SKILL.md. Installiere nichts ohne meine Freigabe.
```

Den Skill findest du auf GitHub unter https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/sprache-zu-text.

Im Test ergänzte das LLM eine Frist „bis Montag“, die im Gespräch nicht vorkommt. Eine Zusammenfassung kann Fehler enthalten, die kein Messwert des Transkripts erfasst. Die erfundene Frist fällt nur auf, wenn du die Zusammenfassung Satz für Satz am Transkript liest. Whisper trennt außerdem keine Sprecher. Synthetische Stimmen sind sauberer als echte Aufnahmen, sodass eine echte Besprechung vermutlich mehr Wortfehler ergibt. Eine eigene Aufnahme transkribierst du selbst in deinem Terminal, mit `--out` auf einen Ordner außerhalb des Repositorys.

### Ausblick auf die Wissensarbeit

[Zur Folie „Frontier-LLMs amplifizieren computergestützte Wissensarbeit“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h7d955396c2cf445c_2_136)

Mit den geordneten Quellen dieser Folie prüfst du ihre Einschätzung der *Frontier-LLMs* selbst nach. Frontier-LLMs sind die jeweils leistungsfähigsten LLMs, und was sie können, ändert sich von Jahr zu Jahr.

*Recursive Self-Improvement* ist sehr wahrscheinlich. Recursive Self-Improvement bedeutet, dass AI hilft, leistungsfähigere AI zu entwickeln, die wiederum die weitere Entwicklung vorantreibt.

*Benchmarks* sind standardisierte Tests für LLMs. Sie zeigen, wie gut ein LLM bestimmte Aufgaben löst und wo es Fehler macht. Automatisch prüfbare Ergebnisse helfen beim Training und bei der Bewertung. An den Ergebnissen dieser Benchmarks verfolgst du, wie schnell die Fähigkeiten der Frontier-LLMs wachsen:

- METR Time Horizons
- SimpleBench
- ARC-AGI-3
- Terminal-Bench, SWE-bench

Zwei Projekte, die du dir zu diesen Fähigkeiten ansehen kannst, liegen unter https://github.com/storytold/photocraft und https://rea.tools.

Forschungsresultate und Sicherheitsvorfälle zeigen Fähigkeiten und Kontrollprobleme unter konkreten Bedingungen. Ihre Übertragbarkeit bleibt zu prüfen. Übertragbarkeit heißt, ob ein Befund auch für andere Aufgaben und Umgebungen gilt. Diese Fälle eignen sich, um eine solche Prüfung selbst zu üben:

- OpenAI und Mathematik
- OpenAI und Navier–Stokes
- OpenAI–HuggingFace-Vorfall und Agent Swarms

Ob und wann Recursive Self-Improvement einsetzt, prüfst du an diesen Texten, die sich mit der These auseinandersetzen:

- Naam (2026), Where’s the “intelligence explosion”?
- AI 2027
- 80,000 Hours: AGI timelines

Wie Personen aus Technik, Politik und Wissenschaft den Fortschritt und seine Risiken einschätzen, hörst du in diesen Interviews und Videos:

- Bill Gates im Gespräch mit Ezra Klein: Bill Gates’s Blunt Warning on A.I.
- Barack Obama: KI-Fortschritt und Kontrollrisiken
- Geoffrey Hinton im Gespräch mit NDTV: “We’re Making Alien Beings”
- Rutger Bregman: Why Smart People Keep Getting AI Wrong
- Prof. Dr. Bauckhage, übernimmt die KI die Weltherrschaft? | Uni Bonn

Zum Weiterlesen und Einordnen dieser Fälle eignen sich:

- Center for AI Safety et al. (2026): A benchmark of expert-level academic questions to assess AI capabilities
- DorFuchs (2026): OpenAIs KI hat 10 offene Matheprobleme gelöst
- AI Explained (2026): What AI Researchers Saw, Before Their Demand to ‘Pace’ AI, Opus 5.5: How Close Are We to Automated AI Research?, AI is getting a little out of control
- Patel (2026): The Rise and Fall of Agent Civilizations

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Auer, Christoph et al. (2024): Docling Technical Report. https://arxiv.org/abs/2408.09869
- Digital Humanities Craft (2026): Knowledge, Context and Agentic Engineering. Repository https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering, Website https://dhcraft.org/knowledge-context-agentic-engineering/
- Digital Humanities Craft (o. J.): YouTube-Kanal. https://www.youtube.com/@DigitalHumanitiesCraft
- Digital Humanities Craft (2026): Skill Mails anonymisieren. https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/mail-anonymisieren
- Digital Humanities Craft (2026): Skill PDF zu Markdown. https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/pdf-zu-markdown
- Digital Humanities Craft (2026): Skill Sprache zu Text. https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/sprache-zu-text
- storytold (o. J.): Photocraft. https://github.com/storytold/photocraft
- rea.tools (o. J.): rea.tools. https://rea.tools

## Glossar

Das Glossar führt die Begriffe der Folien und des Skriptums in alphabetischer Ordnung, jeweils mit der Bestimmung, die auch im Text gilt.

### Abnahmetest

Ein Abnahmetest ist eine Prüfung, bei der ein Agent nur Spezifikation und Seite kennt, Aufgaben im Browser erledigt und berichtet, wo es hakt. Von deinem Projekt liegen im Context Window des Agent dabei nur Spezifikation und Seite.

### Agent Team

Ein Agent Team besteht aus einer Session als Team Lead und weiteren eigenständigen Sessions, die sich über eine gemeinsame Aufgabenliste und direkte Nachrichten selbst abstimmen. Bei Subagents läuft dagegen jede Abstimmung über den Hauptagent.

### Agentenschleife

Die Agentenschleife ist der wiederholte Ablauf, in dem das LLM eine Aktion anfordert, Claude Code sie ausführt und dem LLM das Ergebnis vorlegt. Jeder Durchlauf erscheint in der Oberfläche als Werkzeugaufruf im Verlauf.

### Agentic Engineering

Agentic Engineering ist der Oberbegriff dreier Disziplinen, Context Engineering, Harness Engineering und Loop Engineering. Die Tabelle der Folie ordnet jeder Disziplin Bausteine und Fragen zu.

### AGENTS.md und CLAUDE.md

AGENTS.md und CLAUDE.md sind Markdown-Dateien mit dauerhaften Anweisungen für einen AI Agent, etwa zum Projektzweck, zu Arbeitsregeln und mit Verweisen auf Wissen. Welche Datei wann geladen wird, hängt vom Harness ab. Claude Code lädt die CLAUDE.md zu Beginn jeder Session.

### AI Agent

Ein AI Agent ist ein System, in dem ein LLM für ein vorgegebenes Ziel Schritt für Schritt die nächste Aktion auswählt und dafür Werkzeuge nutzt.

### AI Governance

AI Governance legt fest, wer über den Einsatz von AI entscheidet, welche Regeln gelten und wie ihre Einhaltung überprüft wird.

### AI Harness

Ein AI Harness ist die Software um das LLM, die ihm Werkzeuge gibt, die Agentenschleife ausführt und festlegt, worauf es zugreifen und was es tun darf. Claude Code ist ein AI Harness.

### Commit

Ein Commit ist ein festgehaltener Stand mit kurzer Nachricht. Du kommst zu jedem Stand zurück.

### Connector

Ein Connector, deutsch Konnektor, ist eine eingerichtete Anbindung, über die Claude Code einen anderen Dienst erreicht, etwa einen Kalender oder ein Mailpostfach. Die meisten Connectors nutzen dafür MCP.

### Context Engineering

Context Engineering fragt, was der Agent vor sich hat. Dazu gehören die Anweisungsdatei und die Wissensdokumente, Memory und Skills.

### Context Rot

Context Rot beschreibt, wie die Fähigkeit des LLMs zum Abruf und zur Nutzung relevanter Informationen mit wachsender Tokenzahl im Context Window abnehmen kann.

### Context Window

Das Context Window ist der begrenzte Arbeitsbereich des LLMs. Es enthält die Eingabe und die bisher erzeugten Tokens.

### Datenprüfung

Die Datenprüfung prüft die Daten, bevor sie angezeigt werden, und meldet als Warnung, was fehlt oder nicht stimmt.

### Effort

Der Effort legt fest, wie gründlich das LLM vor seiner Antwort durchdenkt, was zu tun ist. Mehr Effort verbraucht mehr von deinem Nutzungskontingent.

### Frontier-LLM

Ein Frontier-LLM gehört zu den jeweils leistungsfähigsten LLMs. Was diese LLMs können, ändert sich von Jahr zu Jahr.

### Harness Engineering

Harness Engineering gestaltet die Umgebung, in der der Agent arbeitet. Dazu gehören der Harness selbst, seine Werkzeuge, Konnektoren, Subagents und Hooks.

### Hook

Ein Hook ist ein kleines Programm, das der Harness bei bestimmten Ereignissen ausführt, etwa vor einer Aktion, und das die Aktion blockieren kann. Er läuft außerhalb des LLM und wirkt deshalb immer, anders als eine Regel in der CLAUDE.md.

### Issue

Ein Issue ist eine Aufgabe im Repository, mit Beschreibung, Checkliste und Kommentaren.

### Jaggedness

Jaggedness heißt ein gezacktes Fähigkeitenprofil. Bei einem LLM liegen hohe Spitzen und tiefe Einschnitte dicht nebeneinander, und seine Lücken liegen an anderen Stellen, als du sie bei einem Menschen erwarten würdest. Eine gute Leistung bei einer Aufgabe sagt deshalb wenig Sicheres über eine andere.

### Knowledge Engineering

Knowledge Engineering heißt, Projektwissen ausdrücklich aufzuschreiben und zu pflegen, sodass andere es lesen, kritisieren und fortführen können. Dazu gehören Begriffe, Regeln, Entscheidungen, Einschränkungen und Unsicherheiten. Aufgeschrieben wird, was der Zweck der Arbeit verlangt.

### Kuratieren

Kuratieren umfasst Auswählen, Prüfen, Ordnen und Erschließen, Kontextualisieren, Korrigieren, Ergänzen, Aussortieren und Erhalten.

### LLM (Large Language Model)

Ein LLM ist ein KI-Modell, das an sehr vielen Texten trainiert wurde und Text erzeugt, indem es fortsetzt, wie ein Text wahrscheinlich weitergeht. LLMs betreiben Next Token Prediction. Auf Basis ihrer Trainingsdaten sagen sie das nächste Token einer Tokenfolge voraus (~ Kontext).

### Loop Engineering

Loop Engineering betrifft Arbeit, die ohne dich läuft, also Loops und Workflows. Jeder Lauf beginnt dabei mit eigenem Kontext.

### Map of Content (MOC)

Eine Map of Content (MOC) ist eine Notiz, die Links auf verwandte Notizen ordnet und beim Navigieren hilft.

### Markdown

Markdown ist eine leichtgewichtige Auszeichnungssprache, die Dokumentstruktur in Klartext ausdrückt.

### MCP

MCP (Model Context Protocol) ist ein offener Standard, über den ein LLM an andere Programme und Datenquellen angeschlossen wird, etwa Datenbanken, Dateien oder einen Kalender.

### Memory

Memory gibt einem LLM ein „Gedächtnis“ über einzelne Gespräche hinaus. Das System speichert selbst Notizen zu Vorlieben, Korrekturen und Vorhaben, laufend oder nach Gesprächsende, und liest sie in späteren Sessions wieder ein.

### One-Pager

Ein One-Pager ist ein kurzer Text von höchstens einer Seite, der sagt, für wen das Werkzeug ist, mit welchen Daten es arbeitet und was ein erstes brauchbares Ergebnis wäre.

### Permission Mode

Der Permission Mode legt fest, welche Aktionen ein AI Agent ohne deine Freigabe ausführen darf.

### Prompt Injection

Eine Prompt Injection liegt vor, wenn Text aus einer Webseite oder einem Bild in dasselbe Context Window wie dein Auftrag gelangt und das LLM ihn wie einen Teil deines Auftrags behandelt. So kann solcher Text deine Anweisung überschreiben.

### Promptotyping

Promptotyping ist eine Arbeitspraxis, in der du zuerst aufschreibst, was du über deine Aufgabe und deine Daten weißt, und ein Agent daraus etwas baut, das du prüfst.

### Push und Pull

Push lädt deine Commits auf GitHub oder GitLab, Pull holt neue Stände.

### RAG (Retrieval-Augmented Generation)

RAG gibt einem LLM Zugriff auf eigene Dokumente, etwa Word-, PowerPoint- oder Excel-Dateien, die einmal aufbereitet und in einem Suchspeicher abgelegt werden.

### Repository

Ein Repository ist ein Projektordner, dessen Fassungen das Programm Git festhält. Eine Kopie davon kann auf GitHub liegen und mit deinem Rechner abgeglichen werden.

### Sandbox

Eine Sandbox begrenzt zusätzlich die Datei- und Netzwerkzugriffe von Shell-Befehlen, also von Befehlen, die der Agent im Terminal ausführt. Die eingebaute Sandbox von Claude Code ist unter nativem Windows nicht verfügbar.

### Second Brain

Ein Second Brain ist eine persönliche, digitale Wissenssammlung, in der du Notizen, Ideen und Quellen so ablegst und verknüpfst, dass du sie später wiederfindest und weiterverwendest.

### Session

Eine Session ist eine zusammenhängende Unterhaltung mit Claude Code, die mit einem eigenen Context Window beginnt. Was eine frühere Session erarbeitet hat, liegt ihr nur vor, wenn es in Dateien wie der CLAUDE.md oder den Wissensdokumenten steht.

### Skill

Ein Skill ist ein aufgeschriebener Arbeitsablauf in einer Datei SKILL.md, den Claude Code bei Bedarf lädt.

### Subagent

Ein Subagent ist ein AI Agent, dem ein anderer Agent eine abgegrenzte Aufgabe überträgt. Er arbeitet in einem eigenen Context Window und gibt sein Ergebnis an den Hauptagent zurück.

### System Prompt

Ein System Prompt ist ein Text des Anbieters, den das LLM vor deiner ersten Nachricht erhält. Ein System Prompt steht am Anfang jeder Unterhaltung in claude.ai, in den Desktop-Apps und in den mobilen Apps.

### Test

Ein Test prüft, ob das Programm macht, was es soll. Er vergleicht ein Ergebnis mit einer Erwartung und ist grün oder rot.

### Token

Ein Token ist die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder Wortteil. Kosten und Context Window werden in Tokens gemessen.

### Tool Use

Bei Tool Use formuliert das LLM einen Werkzeugaufruf, etwa für eine Websuche oder das Lesen einer Datei. Der AI Harness führt den Aufruf aus und gibt das Ergebnis an das LLM zurück.

### User Story

Eine User Story beschreibt eine Funktion aus der Sicht der Person, die sie nutzt.

### Vault

Ein Vault ist der Ordner, den Obsidian als Sammlung deiner Notizen öffnet, samt seinen Unterordnern. Obsidian speichert jede Notiz darin als Markdown-Datei, die auch Claude Code lesen und bearbeiten kann.

### Vibe Coding

Vibe Coding heißt, zu nehmen, was der Agent liefert, ohne den Code zu lesen, und nur zu schauen, ob es läuft.

### Webserver

Ein Webserver ist ein Programm, das die Dateien eines Ordners an den Browser gibt.

### Werkzeugaufruf

Ein Werkzeugaufruf, englisch Tool Call, ist der Text, mit dem das LLM ein Werkzeug und die Angaben für dessen Aufruf nennt. Der Harness führt den Aufruf aus und legt dem LLM das Ergebnis vor.

### Wissensdokument

Ein Wissensdokument ist eine kurze Markdown-Datei im Ordner `knowledge/`. Darin steht, was du über deine Aufgabe und deine Daten aufgeschrieben hast und was der Agent bei der Arbeit lesen soll.
