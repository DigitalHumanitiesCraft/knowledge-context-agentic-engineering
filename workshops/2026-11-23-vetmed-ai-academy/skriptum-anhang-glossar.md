---
title: "Agentic Engineering für Hochschulen. Skriptum, Anhang und Glossar"
created: 2026-12-02
language: de
status: draft
---

## Anhang

[Zur Folie „Anhang“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h7d955396c2cf445c_2_191)

Der Anhang reicht über die Hands-ons hinaus. Hier findest du weiterführendes Material, drei lokale Workflows für Daten, die deinen Rechner nicht verlassen sollen, und einen Ausblick auf die Entwicklung der Frontier-LLMs.

Alles, was Claude Code liest, geht an den Anbieter des LLM. Für Mails mit Personenbezug, interne Dokumente oder Aufnahmen von Besprechungen verarbeiten die drei Workflows die Daten deshalb mit Code und einem lokalen LLM auf deinem Rechner. Erst ein geprüftes Ergebnis geht an einen Cloud-Agent weiter. Das lokale LLM läuft über Ollama. Das ist ein Programm, das LLMs auf den eigenen Rechner lädt und dort ausführt.

Jeder Workflow ist eine Pipeline. Eine Pipeline ist eine Folge von Programmschritten, in der jeder Schritt das Ergebnis des vorigen weiterverarbeitet. Jeder Workflow liegt als Skill im Repository `knowledge-context-agentic-engineering` und läuft zuerst mit fiktiven Testdaten. Bevor Claude etwas installiert, erklärt es dir, was die Pipeline tut, was fehlt und wie viel Platz es braucht. Dann wartet es auf deine Freigabe. Mit vertraulichen eigenen Daten führst du die Befehle selbst in deinem Terminal aus. Claude nennt dir dann nur Befehlszeilen und Pfade und liest ein Ergebnis erst, wenn du es ihm übergibst.[^ka-1]

### Weiterführendes Material

[Zur Folie „Weiterführendes Material“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_215)

Diese Links führen über das Skriptum hinaus. Sie zeigen einen ausgebauten AI Harness, zwei Repositories von Digital Humanities Craft, LLMs mit offenen Gewichten (Open Models) und Arbeitsmuster für Informationsberufe. Die Adresse der letzten Sammlung nennt GLAM, also Galerien, Bibliotheken, Archive und Museen.[^ka-2]

- Ein Beispiel für AI Harness Engineering: https://steiners-harness-setup.surge.sh
- Grounded Vault: https://dhcraft.org/grounded-vault (Repository: https://github.com/DigitalHumanitiesCraft/grounded-vault)
- Research Mission Control: https://github.com/DigitalHumanitiesCraft/research-mission-control
- How Open Models Win Against OpenAI and Anthropic (Video): https://youtu.be/zsO5RktNB7k
- van Strien, Daniel (2026): AI Design Patterns for Information Professionals. https://danielvanstrien.xyz/ai-patterns-for-glam/

### Mails anonymisieren

[Zur Folie „Mails anonymisieren“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_220)

Eine Anfrage mit Excel-Anhang soll ein Cloud-Agent bearbeiten, ohne Namen und Adressen darin zu sehen. Hier lernst du einen Workflow, der die Mail auf deinem Rechner bereinigt, bevor sie weitergeht. Code und lokales LLM teilen sich die Arbeit. Geprüft wird zweimal, zuerst vom Code und danach von dir.

1. `redact_mail.py` ersetzt Adressen, Telefonnummern und Namen in den Kopfzeilen der Mail und behält aus der Tabelle nur freigegebene Spalten.
2. Das lokale LLM `qwen3.5:9b` über Ollama nennt im Freitext Namen und Sätze über Personen als JSON, einem Textformat aus Feldern mit Namen und Wert. Der Code ersetzt genau diese Stellen.
3. Derselbe Code sucht danach erneut nach Mustern, nach Namen aus der Mitarbeiterliste und nach den entfernten Werten.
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

Für eine eigene Mail legst du nach dem Muster von `pruefliste.json` eine Prüfliste mit den Namen und Angaben an, die du in der Mail kennst. Ohne sie laufen nur die allgemeinen Prüfungen. Den Aufruf führst du selbst in deinem Terminal aus. Der Schalter `--out` zeigt dabei auf einen Ordner außerhalb des Repositorys. Sonst überschreibt der Lauf die versionierten Ergebnisse der Testmail, und schon die Anzeige der Änderungen mit `git diff` brächte Claude die Originalstellen.

### PDF zu Markdown

[Zur Folie „PDF zu Markdown“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_236)

Markdown drückt Überschriften, Listen und Tabellen mit wenigen Zeichen im Klartext aus, und ein Agent kann es mit wenigen Tokens lesen. Hier lernst du einen Workflow, der PDF, DOCX und Scans offline in Markdown umwandelt. Geprüft wird an „Northwind Traders | VT-07“. Das ist ein fiktives Testdokument, dessen Inhalt bekannt ist. So lässt sich messen, was vollständig ankam und was verloren ging.

1. `convert.py` übergibt die Dokumente an Docling. Das Programm erkennt Layout, Lesereihenfolge und Tabellen und schreibt Markdown. Bei Scans erkennt es mit OCR, der Texterkennung in Bildern, auch den Text.[^ka-3]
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

> Überschriften, Liste und Tabelle vollständig, Kopf- und Fußzeilen entfernt. Im Spaltensatz rutscht eine Überschrift zwischen die Spalten, vom Scan erkennt die Standard-OCR 69 % der Wörter.

Im Test kamen also Überschriften, Liste und Tabelle vollständig an. Kopf- und Fußzeilen wie „Seite 1 von 2“ waren entfernt. Spaltensatz heißt, dass der Text in mehreren Spalten nebeneinander steht. Deutsche Scans liest die Standard-OCR schlecht.

Prompt:

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/pdf-zu-markdown/SKILL.md. Installiere nichts ohne meine Freigabe.
```

Den Skill findest du auf GitHub unter https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/pdf-zu-markdown.

Ob ein eigenes Dokument vertraulich ist, entscheidest du. Ein Dokument, das ohnehin an Claude gehen darf, wandelt ihr wie das Testdokument um. Ein vertrauliches Dokument wandelst du selbst in deinem Terminal um, mit `--out` auf einen Ordner außerhalb des Repositorys. Nach dem Lesen entscheidest du, was davon an Claude geht. Die Konsole zeigt den Dateinamen an. Ein Dokument mit vertraulichem Namen benennst du deshalb vor dem Lauf um.

### Sprache zu Text

[Zur Folie „Sprache zu Text“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_273)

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

> Im Test ergänzte das LLM eine Frist „bis Montag“, die im Gespräch nicht vorkommt.

Den letzten Schritt brauchst du deshalb. Eine Zusammenfassung kann Fehler enthalten, die kein Messwert des Transkripts erfasst. Die erfundene Frist fällt nur auf, wenn du die Zusammenfassung Satz für Satz am Transkript liest. Whisper trennt außerdem keine Sprecher. Synthetische Stimmen sind sauberer als echte Aufnahmen, sodass eine echte Besprechung vermutlich mehr Wortfehler ergibt. Eine eigene Aufnahme transkribierst du selbst in deinem Terminal, mit `--out` auf einen Ordner außerhalb des Repositorys.

### Ausblick auf die Wissensarbeit

[Zur Folie „Frontier-LLMs amplifizieren computergestützte Wissensarbeit“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h7d955396c2cf445c_2_136)

Diese Folie blickt auf die Entwicklung der Frontier-LLMs. Das sind die jeweils leistungsfähigsten LLMs der großen Anbieter. Hier findest du die Quellen der Folie geordnet, damit du ihre Einschätzung selbst nachprüfen kannst.

> Recursive Self-Improvement ist sehr wahrscheinlich

> Recursive Self-Improvement bedeutet: AI hilft, leistungsfähigere AI zu entwickeln, die wiederum die weitere Entwicklung vorantreibt.

Die Folie vertritt also die Einschätzung, dass sich die Entwicklung der AI selbst beschleunigt. Dafür stellt sie Benchmarks, Forschungsresultate und Sicherheitsvorfälle, Texte zur These selbst sowie Interviews und Literatur zusammen.

> Benchmarks sind standardisierte Tests für LLMs. Sie zeigen, wie gut ein LLM bestimmte Aufgaben löst und wo es Fehler macht. Automatisch prüfbare Ergebnisse helfen beim Training und bei der Bewertung.

Die Folie nennt diese Benchmarks:

- METR Time Horizons
- SimpleBench
- ARC-AGI-3
- Terminal-Bench, SWE-bench

Dazu verlinkt sie https://github.com/storytold/photocraft und https://rea.tools.

> Forschungsresultate und Sicherheitsvorfälle zeigen Fähigkeiten und Kontrollprobleme unter konkreten Bedingungen. Ihre Übertragbarkeit bleibt zu prüfen.

Als Beispiele nennt die Folie:

- OpenAI und Mathematik
- OpenAI und Navier–Stokes
- OpenAI–HuggingFace-Vorfall und Agent Swarms

Übertragbarkeit heißt, ob ein Befund auch für andere Aufgaben und Umgebungen gilt. Das musst du für jeden dieser Fälle selbst prüfen.

Zur These des Recursive Self-Improvement verweist die Folie auf diese Texte:

- Naam (2026), Where’s the “intelligence explosion”?
- AI 2027
- 80,000 Hours: AGI timelines

Interviews und Videos zu AI-Fortschritt und Risiken:

- Bill Gates im Gespräch mit Ezra Klein: Bill Gates’s Blunt Warning on A.I.
- Barack Obama: KI-Fortschritt und Kontrollrisiken
- Geoffrey Hinton im Gespräch mit NDTV: “We’re Making Alien Beings”
- Rutger Bregman: Why Smart People Keep Getting AI Wrong
- Prof. Dr. Bauckhage, übernimmt die KI die Weltherrschaft? | Uni Bonn

Weiterführende Literatur und Einordnung:

- Center for AI Safety et al. (2026): A benchmark of expert-level academic questions to assess AI capabilities
- DorFuchs (2026): OpenAIs KI hat 10 offene Matheprobleme gelöst
- AI Explained (2026): What AI Researchers Saw, Before Their Demand to ‘Pace’ AI, Opus 5.5: How Close Are We to Automated AI Research?, AI is getting a little out of control
- Patel (2026): The Rise and Fall of Agent Civilizations

Für weitere Videos verweist die Folie auf eine Playlist des Autors.[^ka-4]

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Auer, Christoph et al. (2024): Docling Technical Report. https://arxiv.org/abs/2408.09869
- Digital Humanities Craft (2026): Knowledge, Context and Agentic Engineering. Repository https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering, Website https://dhcraft.org/knowledge-context-agentic-engineering/
- Skill Mails anonymisieren. https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/mail-anonymisieren
- Skill PDF zu Markdown. https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/pdf-zu-markdown
- Skill Sprache zu Text. https://github.com/DigitalHumanitiesCraft/knowledge-context-agentic-engineering/tree/main/local-workflows/sprache-zu-text
- Photocraft. https://github.com/storytold/photocraft
- rea.tools. https://rea.tools

## Glossar

Das Glossar führt die Begriffe der Folien in alphabetischer Ordnung. Jeder Eintrag nennt den Satz der Folie, wo sie einen hat, erklärt den Begriff in einem Satz und nennt den Abschnitt, der ihn ausführlich behandelt.

### Abnahmetest

„Ein Agent kennt nur Spezifikation und Seite, erledigt Aufgaben im Browser und berichtet, wo es hakt.“ Ein Abnahmetest prüft also, ob eine Person die Anwendung ohne Vorwissen bedienen kann. Der Begriff wird im Abschnitt „Programm, Daten und Bedienung prüfen“ erklärt.

### Agent Team

„Ein Team Lead verteilt die Arbeit an eigenständige Sessions, die sich über eine gemeinsame Aufgabenliste und direkte Nachrichten selbst abstimmen.“ Anders als Subagents stimmen sich die Mitglieder eines Agent Teams untereinander ab, und die Funktion ist experimentell. Der Begriff wird im Abschnitt „Agent Teams und Workflows“ erklärt.

### Agentic Engineering

Auf der Folie ist Agentic Engineering der Oberbegriff für drei Disziplinen, Context Engineering, Harness Engineering und Loop Engineering.[^ka-5] Der Begriff wird im Abschnitt „Agentic Engineering“ erklärt.

### AGENTS.md und CLAUDE.md

„Markdown-Dateien mit dauerhaften Anweisungen für einen AI Agent: Projektzweck, Arbeitsregeln, Verweise auf Wissen.“ Claude Code lädt die CLAUDE.md zu Beginn jeder Session, und welche Datei ein anderer Harness wann lädt, hängt nach der Folie von diesem Harness ab. Die Begriffe werden in den Abschnitten „Die Anweisungsdatei CLAUDE.md“ und „AGENTS.md und CLAUDE.md“ erklärt.

### AI Agent

„Ein LLM-basierter AI Agent ist ein System, das für ein vorgegebenes Ziel schrittweise die nächsten Aktionen auswählt.“ Dafür ruft er Werkzeuge auf und nutzt deren Ergebnisse für den nächsten Schritt. Der Begriff wird im Abschnitt „AI Agent und Tool Use“ erklärt.

### AI Governance

„AI Governance legt fest, wer über den Einsatz von AI entscheidet, welche Regeln gelten und wie ihre Einhaltung überprüft wird.“ Für die Arbeit mit einem Agent heißt das vor allem festzulegen, worauf er zugreifen und wie selbstständig er handeln darf. Der Begriff wird im Abschnitt „Wer entscheidet, was ein Agent darf“ erklärt.

### AI Harness

„Ein AI Harness ist die Softwareumgebung eines AI Agents. Er führt die Agentenschleife aus, stellt Kontext und Werkzeuge bereit und kontrolliert Zugriffs- und Handlungsrechte.“ Claude Code ist ein solcher Harness, und er führt die Werkzeuge aus, die das LLM anfordert. Der Begriff wird im Abschnitt „Was ein AI Harness ist“ erklärt.

### Commit

„Commit: ein festgehaltener Stand mit kurzer Nachricht. Du kommst zu jedem Stand zurück.“ Mit Commits hältst du jeden funktionierenden Stand deines Ordners in Git fest. Der Begriff wird im Abschnitt „Git und GitHub“ erklärt.

### Context Engineering

Context Engineering fragt, was der Agent vor sich hat, also Projektdateien, Memory und Skills.[^ka-6] Der Begriff wird im Abschnitt „Agentic Engineering“ erklärt.

### Context Rot

„Context Rot beschreibt, wie die Fähigkeit des LLMs zum Abruf und zur Nutzung relevanter Informationen mit wachsender Tokenzahl im Context Window abnehmen kann.“ Wichtiges gehört deshalb in Dateien, die der Agent bei Bedarf neu liest, statt nur in eine frühe Nachricht einer langen Session. Der Begriff wird im Abschnitt „Das Context Window managen“ erklärt.

### Context Window

„Das Context Window ist der begrenzte Arbeitsbereich des LLMs. Es enthält die Eingabe und die bisher erzeugten Tokens.“ Über dein Projekt weiß das LLM nur, was gerade im Context Window liegt. Der Begriff wird in den Abschnitten „Das Context Window im Überblick“ und „Das Context Window managen“ erklärt.[^ka-7]

### Datenprüfung

„Prüft die Daten, bevor sie angezeigt werden, und meldet als Warnung, was fehlt oder nicht stimmt.“ Eine Datenprüfung meldet etwa einen Dienst ohne Datum, bevor die Übersicht ihn falsch anzeigt. Der Begriff wird im Abschnitt „Programm, Daten und Bedienung prüfen“ erklärt.

### Harness Engineering

Harness Engineering gestaltet die Umgebung, in der der Agent arbeitet, also den Harness mit seinen Werkzeugen, Konnektoren, Subagents und Hooks.[^ka-6] Der Begriff wird im Abschnitt „Agentic Engineering“ erklärt.

### Hook

„Deny-Regeln und geeignete Hooks können bestimmte Aktionen unabhängig vom gewählten Modus blockieren.“ Ein Hook ist ein Programm, das bei bestimmten Ereignissen außerhalb des LLM läuft und eine Aktion sperren, an etwas erinnern oder sie protokollieren kann.[^ka-8] Der Begriff wird in den Abschnitten „Hands-on 0: Arbeitsordner anlegen und absichern“ und „Agentic Engineering“ erklärt.

### Issue

„Ein Issue ist eine Aufgabe im Repository, mit Beschreibung, Checkliste und Kommentaren.“ Mit Issues hältst du offene Aufgaben deines Projekts dort fest, wo auch der Code liegt. Der Begriff wird im Abschnitt „Aufgaben als Issues festhalten“ erklärt.

### Jaggedness

„Jaggedness: gezacktes Fähigkeitenprofil“. LLMs sind in manchen Aufgaben sehr stark und scheitern an scheinbar leichteren, deshalb schließt du vom einen nicht auf das andere.[^ka-9] Der Begriff wird im Abschnitt „Wo LLMs stark sind und wo sie scheitern“ erklärt.

### Kuratieren

„Kuratieren = Auswählen, Prüfen, Ordnen und erschließen, Kontextualisieren, korrigieren, ergänzen, aussortieren und erhalten“. Du überarbeitest damit deine Wissensdokumente immer wieder, weil LLMs nach der Folie immer Rauschen erzeugen. Der Begriff wird in den Abschnitten „Wissen sichern“ und „Follow-up-Prompts“ erklärt.

### LLM (Large Language Model)

„LLMs betreiben Next Token Prediction. Auf Basis ihrer Trainingsdaten sagen sie das nächste Token einer Tokenfolge voraus (~ Kontext).“ Ein LLM schlägt beim Antworten nirgends nach, deshalb kann eine flüssige Antwort falsch sein. Der Begriff wird im Abschnitt „Wie ein LLM Text erzeugt“ erklärt.

### Loop Engineering

Loop Engineering betrifft Arbeit, die ohne dich läuft, also Loops und Workflows, bei denen jeder Lauf seinen eigenen Kontext hat.[^ka-6] Der Begriff wird im Abschnitt „Agentic Engineering“ erklärt.

### Map of Content (MOC)

„Eine Map of Content (MOC) ist eine Notiz, die Links auf verwandte Notizen ordnet und beim Navigieren hilft.“ Für einen Agent ist die MOC der Einstiegspunkt, von dem aus er den Links zu den Dokumenten folgt, die er braucht. Der Begriff wird im Abschnitt „Aufbau des Vaults“ erklärt.

### Markdown

„Markdown ist eine leichtgewichtige Auszeichnungssprache, die Dokumentstruktur in Klartext ausdrückt.“ Eine Überschrift schreibst du etwa mit `#` am Zeilenanfang, und das kostet ein LLM weniger Tokens als dieselbe Struktur in einem Word-Dokument. Der Begriff wird im Abschnitt „Markdown und Tokens“ erklärt.

### MCP

„MCP ist ein offener Standard, über den ein LLM an andere Programme und Datenquellen angeschlossen wird, etwa Datenbanken, Dateien oder einen Kalender.“ Einen Konnektor über MCP freizugeben ist deshalb eine Entscheidung über Zugriff. Der Begriff wird im Abschnitt „Model Context Protocol (MCP)“ erklärt.

### Memory

„Memory gibt einem LLM ein ‚Gedächtnis‘ über einzelne Gespräche hinaus.“ Weil Memory nur als Kontext wirkt und außerhalb deines Projektordners liegt, gehört dauerhaftes Wissen vermutlich besser in ein Wissensdokument, das du selbst liest und prüfst. Der Begriff wird im Abschnitt „Model Context Protocol (MCP)“ erklärt.

### Permission Mode

„Der Permission Mode legt fest, welche Aktionen ein AI Agent ohne deine Freigabe ausführen darf.“ Je weniger du selbst freigibst, desto wichtiger werden Grenzen, die in jedem Modus gelten, etwa Deny-Regeln und Hooks. Der Begriff wird im Abschnitt „Permission Modes“ erklärt.

### Prompt Injection

„Text auf einer Webseite oder in einem Bild kann deine Anweisung überschreiben (Prompt Injection).“ Ein Agent, der fremde Inhalte liest, folgt dann womöglich Anweisungen, die nicht von dir stammen. Der Begriff wird im Abschnitt „Computer Use“ erklärt.

### Promptotyping

Promptotyping ist eine Arbeitspraxis, in der du zuerst aufschreibst, was du über deine Aufgabe und deine Daten weißt, ein Agent daraus etwas baut und du das Ergebnis an deinen Daten prüfst.[^ka-10] Der Begriff wird in den Abschnitten „Promptotyping im Überblick“ und „Promptotyping“ erklärt.

### Push und Pull

„Push lädt deine Commits auf GitHub oder GitLab, Pull holt neue Stände.“ So gleichst du die Stände deines Rechners mit dem Repository auf GitHub ab. Die Begriffe werden in den Abschnitten „Git und GitHub“ und „Stände abgleichen und Konflikte lösen“ erklärt.

### RAG (Retrieval-Augmented Generation)

„RAG gibt einem LLM Zugriff auf eigene Dokumente, etwa Word-, PowerPoint- oder Excel-Dateien, die einmal aufbereitet und in einem Suchspeicher abgelegt werden.“ Wie gut die Antworten werden, hängt davon ab, wie gut die Dokumente aufbereitet sind. Der Begriff wird im Abschnitt „Model Context Protocol (MCP)“ erklärt.

### Repository

Ein Repository ist ein Ordner, dessen Stände Git festhält, und auf GitHub liegt eine Kopie davon, die du mit anderen Rechnern abgleichst.[^ka-11] Der Begriff wird in den Abschnitten „Git und GitHub“ und „Hands-on 5: GitHub einrichten“ erklärt.

### Sandbox

„Eine Sandbox begrenzt zusätzlich die Datei- und Netzwerkzugriffe von Shell-Befehlen.“ Shell-Befehle sind Befehle, die der Agent im Terminal ausführt, und die eingebaute Sandbox von Claude Code steht nach der Folie unter nativem Windows nicht zur Verfügung. Der Begriff wird im Abschnitt „Permission Modes“ erklärt.

### Second Brain

„Ein Second Brain ist eine persönliche, digitale Wissenssammlung, in der du Notizen, Ideen und Quellen so ablegst und verknüpfst, dass du sie später wiederfindest und weiterverwendest.“ Dein Projekt-Vault ist die kleinste Form davon. Der Begriff wird im Abschnitt „Die Vorlage Second Brain Vault“ erklärt.

### Skill

„Ein Skill hält einen Arbeitsablauf fest, den Claude jedes Mal gleich ausführt.“ Claude kennt zuerst nur Name und Beschreibung eines Skills und lädt die Anleitung erst, wenn sie gebraucht wird. Der Begriff wird im Abschnitt „Skills“ erklärt.

### Subagent

„Ein Subagent ist ein AI Agent, dem ein anderer Agent eine abgegrenzte Aufgabe überträgt. Er arbeitet in einem eigenen Context Window und gibt sein Ergebnis an den beauftragenden Agent zurück.“ So füllen Suchtreffer und Zwischenschritte das Context Window des beauftragenden Agenten nicht. Der Begriff wird in den Abschnitten „Subagents“ und „Agent Teams und Workflows“ erklärt.

### System Prompt

„Ein System Prompt steht am Anfang jeder Unterhaltung in claude.ai, in den Desktop-Apps und in den mobilen Apps.“ Anthropic gibt Claude darin aktuelle Informationen und fördert bestimmtes Verhalten. Der Begriff wird im Abschnitt „System Prompts von Claude“ erklärt.

### Test

„Prüft, ob das Programm macht, was es soll. Er vergleicht ein Ergebnis mit einer Erwartung und ist grün oder rot.“ Ein Test für den Dienstplan vergleicht etwa die Zahl der Dienste in der Übersicht mit der Zahl in der Liste. Der Begriff wird im Abschnitt „Programm, Daten und Bedienung prüfen“ erklärt.

### Token

„Ein Token ist die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder Wortteil.“ Kosten und Platz im Context Window werden in Tokens gemessen. Der Begriff wird im Abschnitt „Markdown und Tokens“ erklärt.

### Tool Use

„Bei Tool Use formuliert das LLM einen Werkzeugaufruf, etwa für eine Websuche oder das Lesen einer Datei. Der AI Harness führt den Aufruf aus und gibt das Ergebnis an das LLM zurück.“ Im Verlauf von Claude Code siehst du jeden Werkzeugaufruf einzeln und damit, was der Agent tatsächlich getan hat. Der Begriff wird im Abschnitt „AI Agent und Tool Use“ erklärt.

### User Story

„Eine User Story beschreibt eine Funktion aus der Sicht der Person, die sie nutzt.“ Sie folgt dem Muster „Als <Rolle> möchte ich <Funktion>, damit <Nutzen>“. Der Begriff wird im Abschnitt „Epics und User Stories“ erklärt.

### Vault

„Obsidian ist eine Notiz- und Wissensmanagement-Anwendung, die Notizen als Markdown-Dateien in einem lokalen Ordner speichert, dem Vault.“ In deinem Projekt ist der Ordner `knowledge/` der Vault, den Obsidian und Claude Code gemeinsam nutzen. Der Begriff wird im Abschnitt „Agentisches Wissensmanagement“ erklärt.

### Vibe Coding

Beim Vibe Coding wechseln Prompt, Generieren und Iterieren einander ab, und was der Agent liefert, wird übernommen, ohne dass jemand es versteht, plant, testet oder validiert.[^ka-12] Der Begriff wird im Abschnitt „Vibe Coding und Agentic Engineering“ erklärt.

### Webserver

„Ein Webserver ist ein Programm, das die Dateien eines Ordners an den Browser gibt.“ Für die Prototypen läuft er auf deinem eigenen Rechner und wird über `start.bat` gestartet. Der Begriff wird im Abschnitt „Lokaler Webserver und start.bat“ erklärt.

### Wissensdokument

Ein Wissensdokument ist eine kurze Markdown-Datei im Ordner `knowledge/`, in der steht, was du und der Agent über die Aufgabe wissen müssen.[^ka-13] Der Begriff wird in den Abschnitten „Wissen sichern“ und „Ein Wissensdokument im Vault“ erklärt.

[^ka-1]: Die genannten LLMs und Werkzeuge entsprechen dem Stand vom November 2026.

[^ka-2]: Die Links geben den Stand vom November 2026 wieder.

[^ka-3]: Die Folie stützt die Beschreibung von Docling auf Auer et al. (2024).

[^ka-4]: Der Link zur Playlist ist auf der Folie „Materialien“ abgeschnitten. Die Playlist ist deshalb hier nicht verlinkt.

[^ka-5]: Die Folie zeigt Agentic Engineering als Tabelle ohne Definitionssatz. Die Erläuterung stammt vom Skriptum.

[^ka-6]: Die Folie „Agentic Engineering“ nennt die Disziplin nur als Zeile einer Tabelle. Die Erläuterung stammt vom Skriptum und fasst die Bausteine und Fragen dieser Zeile zusammen.

[^ka-7]: Andere Folien sprechen vom Context Window als „Textumfang“ oder als „Aufmerksamkeitsspanne“. Das Skriptum folgt der Bestimmung als begrenzter Arbeitsbereich.

[^ka-8]: Die Folien definieren Hook nicht. Die Erläuterung stammt vom Skriptum und folgt der Zeile „Hooks“ der Tabelle auf der Folie „Agentic Engineering“.

[^ka-9]: Die Folie nennt den Begriff nur. Die Erläuterung stammt vom Skriptum.

[^ka-10]: Die Folien definieren Promptotyping nicht und nennen es an zwei Stellen „Methode“. Die Erläuterung stammt vom Skriptum und folgt der Festlegung als Arbeitspraxis.

[^ka-11]: Die Folien verwenden den Begriff, ohne ihn zu definieren. Die Erläuterung stammt vom Skriptum.

[^ka-12]: Die Folie stellt Vibe Coding mit dem Kreislauf Prompt, Generieren, Iterieren dem Ablauf Verstehen, Planen, Ausführen, Testen, Validieren gegenüber, den sie Agentic Engineering nennt, und hat keinen Definitionssatz. Die Erläuterung stammt vom Skriptum. Als Quelle des Begriffs verlinkt die Folie einen Beitrag von Karpathy auf X.

[^ka-13]: Die Folien verwenden den Begriff, ohne ihn zu definieren. Die Erläuterung stammt vom Skriptum.
