---
title: "Agentic Engineering für Hochschulen. Skriptum, Tag 1"
created: 2026-12-02
language: de
status: superseded
superseded-by: lecture-notes.md
---

## Tag 1

Nach diesem Tag hast du Claude Code eingerichtet, einen Arbeitsordner mit technisch begrenzten Zugriffen angelegt und dir deinen Use Case, die Aufgabe aus deiner Arbeit, von Claude zurückerklären lassen. Du kannst begründen, welche Rechte du einem AI Agent gibst. Du weißt, wie ein Large Language Model (LLM), das Sprachmodell hinter Chatbots wie ChatGPT oder Claude, Text erzeugt, was es kostet und wo es typischerweise Fehler macht. Am Ende läuft eine erste Webrecherche.

### Lernziele

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.acad_goals)

AI Literacy ist das Wissen, mit dem du AI-Werkzeuge einschätzt und sicher einsetzt. Agentic Engineering heißt, Software mit Hilfe von Coding Agents zu entwickeln (Willison 2025). Du gibst vor, was gebaut wird und was der Agent darf, und du prüfst, was er abliefert. Ein AI Agent ist ein LLM, das in einer Schleife Werkzeuge benutzt, um ein Ziel zu erreichen (Willison 2025). Du sagst etwa „Baue mir aus der Liste eine Übersicht“, und der Agent öffnet die Datei, schreibt eine Seite, startet sie und sieht nach, ob sie läuft. Ein Chat antwortet, ein Agent handelt, und deshalb achtest du bei ihm auf anderes. Claude Code von Anthropic ist ein solcher Agent.

Nach der Woche kannst du im Bereich AI Literacy

- die Zugriffsrechte eines AI Harness (Claude Code) festlegen
- die Eignung von LLMs (Large Language Models) für eine Aufgabe begründet einschätzen
- Aufgaben und Hintergrundwissen für LLMs strukturiert beschreiben
- vertrauliche Daten in der Arbeit mit LLMs schützen

und im Bereich Agentic Engineering

- einen eigenen Anwendungsfall schrittweise mit Claude Code umsetzen
- die Ergebnisse von Claude Code nachvollziehen und gezielt verbessern lassen
- Prüffälle für den eigenen Fall formulieren und anwenden
- die eigene Arbeit nachnutzbar dokumentieren

### Materialien

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h36558527d5928333_0_13)

Die Website wird laufend gepflegt und erweitert, ihr Glossar erklärt die Fachbegriffe. Zotero ist ein Programm zur Literaturverwaltung.

- Website mit allen Materialien: https://dhcraft.org/knowledge-context-agentic-engineering
- Glossar: https://dhcraft.org/knowledge-context-agentic-engineering/glossary.de.html
- Folien: https://chpollin.github.io/GM-DH
- Video-Playlist: https://www.youtube.com/playlist?list=PLXY4kw40KBaY
- YouTube-Kanal: https://www.youtube.com/@DigitalHumanitiesCraft
- Blog: https://dhcraft.org/excellence/blog
- Zotero-Bibliothek: https://www.zotero.org/groups/5319178/agki-dh
- Patreon: https://www.patreon.com/c/DigitalHumanitiesCraft

Zur Vorbereitung gehören die Claude Desktop App (https://claude.com/de/download) und das Dokument „Technical Preparation for Context, Knowledge and Agentic Engineering“.

### Claude Code in VS Code

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_309)

Claude Code arbeitet in einem Ordner auf deinem Computer, liest dort Dateien, legt neue an, ändert sie und führt Befehle aus (Anthropic 2026, Claude Code overview). Hier lernst du, wie du es startest. Sollen in einer Anmeldeliste doppelte Einträge gefunden werden, schreibt Claude ein kleines Programm, führt es aus und zeigt dir das Ergebnis, das du in der Datei nachprüfst.

Claude Code gibt es als CLI (Command Line Interface) für das Terminal, ein Fenster, in dem du dem Computer Befehle als Text eintippst. Für den Anfang genügen diese Befehle:

- `claude` startet Claude Code im aktuellen Ordner.
- `claude --version` zeigt die installierte Version.
- `claude update` aktualisiert Claude Code.

Bequemer ist Visual Studio Code (VS Code), ein kostenloser Editor von Microsoft für Textdateien und Code. Mit der Claude Code Extension, einem Zusatzpaket, siehst du dort Ordner, Dateien und das Gespräch mit Claude in einem Fenster (Anthropic 2026, Use Claude Code in VS Code). Claude Code arbeitet vom geöffneten Ordner aus, erreicht ohne weitere Einstellungen aber auch Dateien außerhalb. Deshalb sicherst du den Ordner in Hands-on 0 ab.

### Claude Code Desktop App und in der Cloud

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_339)

Die Claude Desktop App ist das Programm von Anthropic für Chat und Code. Hier lernst du, wie Claude Code dort und in der Cloud läuft und wie weit der Agent jeweils reicht. Im Bereich Code läuft Claude Code lokal, mit direktem Zugriff auf den Ordner, den du auswählst, als derselbe Agent wie in VS Code (Anthropic 2026, Use Claude Code Desktop).

Eine Cloud-Session läuft dagegen auf Servern von Anthropic und arbeitet weiter, wenn du den Laptop zuklappst. Eine Session ist ein zusammenhängendes Arbeitsgespräch mit Claude Code samt Verlauf. Die Cloud-Session arbeitet abgeschottet mit einem GitHub-Repository und kommt an deinen Computer nicht heran (Anthropic 2026, Use Claude Code in the cloud). Ein Repository ist ein Projektordner, dessen Fassungen das Programm Git festhält, GitHub stellt solche Ordner im Netz bereit. Mit Git arbeitest du ab Tag 4.

Lokal reicht der Agent so weit, wie du ihn begrenzt, in der Cloud so weit wie das Repository der Session. Für die Überarbeitung einer Projektwebsite eignet sich etwa eine Cloud-Session, und das Laufwerk mit Personalunterlagen bleibt außer Reichweite. In beiden Fällen läuft das LLM beim Anbieter, und alles, was Claude liest, geht an ihn.

### AI Governance

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.gv_gov2)
<!-- Folie 7 ohne Titel -->

Ob Prüfungsunterlagen in einen Chatbot kopiert werden dürfen, ist eine Frage der AI Governance. Sie legt fest, wer über den Einsatz von AI entscheidet, welche Regeln gelten und wie ihre Einhaltung überprüft wird (IEEE SA 2026). Hier lernst du die Fragen, die ein AI Agent zu Sichtbarkeit, Einstufung, Rechtsraum, Zugriff und Nachweis aufwirft (IBM Technology 2026, um Fragen zu AI Agents ergänzt):

- Wohin fließen Daten, welche Werkzeuge nutzt ein AI Agent?
- Wie sensibel sind die Daten?
- Wo werden Daten verarbeitet, wo läuft das LLM?
- Wer sieht welche Daten, was darf der Agent ohne Freigabe?
- Sind Datenflüsse und Tool-Aufrufe protokolliert?

Ein Tool-Aufruf, englisch Tool Call, ist ein einzelner Einsatz eines Werkzeugs, etwa eine Websuche. Die Matrix verbindet zwei der Fragen, den Zugriff des Agents und seine Autonomie, als eigene didaktische Einordnung in Anlehnung an Liu (2026) und NIST (2026).

| Zugriff ↓ Autonomie → | beraten | assistiert handeln | autonom handeln |
|---|---|---|---|
| kein Zugriff | Geringeres Aktionsrisiko | Ausführung beim Menschen | Auf Inhalte begrenzt |
| Projektordner | Leserechte prüfen | Konkrete Änderungen freigeben | Nur kontrolliert |
| weitreichend | Schon Lesen ist sensibel | Zugriff reduzieren | Keine pauschale Freigabe |

Ohne Zugriff führst du alles selbst aus, und offen bleibt vor allem die Vertraulichkeit des Hineinkopierten. Bei weitreichendem Zugriff auf Dateien, E-Mail oder Dienste kann schon das Lesen sensible Informationen offenlegen. Das konkrete Risiko hängt immer von Aufgabe, Daten und Schutzmaßnahmen ab.

### Claude Code in der Claude Desktop App

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_422)

Die Oberfläche von Claude Code in der Desktop App zeigt, woraus ein AI Agent besteht. Hier lernst du ihre Bedienelemente kennen. Ein Agent arbeitet in einer Schleife, der Agentenschleife. Das LLM schlägt einen Schritt vor, Claude Code führt ihn aus und legt dem LLM das Ergebnis vor. Soll Claude einen Ordner zusammenfassen, holt es zuerst die Dateiliste, liest dann Dateien und antwortet erst danach.

- Tool Use erscheint im Verlauf als Liste der Tool Calls. Darin fordert das LLM an, ein benanntes Werkzeug mit bestimmten Angaben auszuführen. Ausführen kann das nur die Anwendung oder der Anbieter.
- Slash Commands sind Befehle an Claude Code selbst und beginnen mit einem Schrägstrich, etwa `/context`.
- MCP, Connectors und Plugins binden externe Dienste an. MCP (Model Context Protocol) ist der Standard dafür.
- Die Modellwahl bestimmt das LLM, in dieser Schulung Claude Opus 5.5.
- Effort oder Reasoning steuert den Verarbeitungsaufwand des LLM vor der Antwort, hier low oder medium. Mehr Effort verbraucht mehr und garantiert kein richtiges Ergebnis.
- Der Permission Mode steht im Beispiel auf Auto (Abschnitt Permission Modes).
- Usage und Context Window zeigen, wie viel deines Nutzungskontingents verbraucht und wie voll das Context Window ist.
- Subscription zeigt dein Abo.

Weil jede Handlung des Agents durch Claude Code geht, kann Claude Code sie erlauben, nachfragen oder sperren. Dort setzen die Sperren aus Hands-on 0 an.

### AI Harnesses

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_131)

Claude Code ist kein Sprachmodell. Es ist das Programm, das zwischen dem LLM und deinem Computer sitzt, und so ein Programm heißt AI Harness. Hier lernst du, warum diese Unterscheidung wichtig ist. Das LLM kann nur Text erzeugen. Erst der Harness gibt ihm Werkzeuge. Er führt die Agentenschleife aus, legt dem LLM deine Dateien vor, führt die Befehle aus, die das LLM vorschlägt, und fragt dich vorher, wenn eine Freigabe nötig ist (Zhong und Zhu 2026). Deshalb kann dasselbe LLM in zwei verschiedenen Harnesses zu verschiedenen Ergebnissen kommen. Wählt deine Hochschule ein solches Werkzeug aus, ist also zu fragen, welches LLM darin arbeitet und was der Harness ihm erlaubt. Harnesses anderer Anbieter, etwa Codex von OpenAI, nennt die Folie.

Auch ein Personal AI Agent arbeitet in einem Harness, behält aber über einzelne Gespräche hinweg Kontext und betreut innerhalb vereinbarter Befugnisse längerfristig Aufgaben einer Person (Arbeitsdefinition in Anlehnung an Wu et al. 2026).

### Hands-on 0: Arbeitsordner anlegen und absichern

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.gv_start)

In diesem Hands-on richtest du einen Arbeitsordner ein, in dem Claude Code frei arbeiten darf und dessen Grenzen technisch durchgesetzt werden. Der Startordner ist für Windows gebaut und braucht Windows PowerShell 5.1, die Kommandozeile von Windows, dazu VS Code mit der Claude Code Extension und ein Claude-Konto mit Abo. Claude Code muss aktuell sein, weil ältere Versionen einen Teil der Schutzeinstellungen noch nicht kennen. Einen Teil der Grenzen setzt ein Hook durch, ein kleines Programm, das der Harness vor bestimmten Aktionen ausführt und das sie blockieren kann. Unter macOS bräuchtest du einen eigenen, gesondert geprüften Hook. Ein Prompt ist die Anweisung, die du Claude als Text eingibst.

1. Lade `kursprojekt.zip` herunter (Startordner für Windows: https://drive.google.com/file/d/1WQIQYHBnzb8-ZrYGi8agcDX8ZxHqBPU1/view).
2. Entpacke das ZIP an einem Ort, den du wiederfindest, etwa in deinem Benutzerordner. Im Ordner `kursprojekt` liegen die Datei `CLAUDE.md` und der Unterordner `.claude`.
3. Öffne `kursprojekt` in VS Code über Datei > Ordner öffnen. VS Code öffnet einen neuen Ordner im eingeschränkten Modus und zeigt oben einen Hinweis dazu. Bestätige dort, dass du dem Ordner vertraust, sonst startet die Extension nicht.
4. Öffne Claude Code in der Seitenleiste und melde dich an. Claude Code fragt beim ersten Start selbst noch einmal, ob du dem Ordner vertraust. Bestätige auch das.
5. Stelle Opus 5.5 Medium ein, also das LLM Claude Opus 5.5 mit Effort medium.
6. Gib den folgenden Prompt ein und lies jede Erklärung, bevor du bestätigst.

```
Verwende den entpackten Startordner mit .claude/hooks/guard.ps1, .claude/settings.json und CLAUDE.md. Fehlt eine Datei, halte an. Erkläre, welche Zugriffe vorgesehen sind. Prüfe mit harmlosen Testdateien je einen erlaubten und einen gesperrten Zugriff.
```

Danach prüfst du:

- Claude hat alle drei Dateien gefunden oder, falls eine fehlte, angehalten.
- Die Erklärung der Zugriffe stimmt mit dem überein, was der folgende Abschnitt zu `CLAUDE.md` und `settings.json` beschreibt.
- Der erlaubte Testzugriff hat funktioniert.
- Der gesperrte Testzugriff wurde tatsächlich abgewiesen, und Claude hat dir erklärt, was gesperrt wurde und warum.

### CLAUDE.md

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_586)

Im Startordner wirken zwei Dateien zusammen. Hier lernst du, warum ihr Unterschied für deine Sicherheit entscheidend ist. `CLAUDE.md` ist ein Text, den Claude Code zu Beginn jeder Session liest. `.claude/settings.json` enthält Einstellungen, die der Harness vor jeder Aktion anwendet. Die CLAUDE.md des Startordners beginnt so (Digital Humanities Craft 2026):

```markdown
# Arbeitsordner für die Schulung
Du arbeitest in einem Workshop der Schulung. Dieser
Ordner gehört einer Person, die hier mit dir einen
eigenen Use Case entwickelt. … Die Person hat keine
technische Ausbildung … Erkläre deshalb in einfachen
Worten, was du tust und warum, …

## Wissen im Ordner
Das Wissen zum Use Case liegt in `knowledge/`:
`project.md`, `data.md`, `specification.md`, `journal.md`
… Halte Erkenntnisse dort fest, bevor du den Code
änderst, und lies zu Beginn einer Sitzung das Journal.

## Daten
Alles, was du liest, geht an den Anbieter des LLM. …

## Was in diesem Ordner gilt
Du kannst in diesem Ordner frei arbeiten und im Web
suchen. Dateien außerhalb, Konnektoren (MCP) und der
Ordner `.claude` sind gesperrt, … Sperrt der Hook
etwas, erkläre der Person kurz, was und warum, statt
einen Umweg zu suchen. Bist du unsicher, ob eine
Aktion riskant ist, frag lieber nach.
```

Sie legt die Rolle von Claude fest, den Ort des Projektwissens, den Umgang mit Daten und die Grenzen des Ordners. Die Wissensdokumente sind `project.md` für Fall und Ziel, `data.md` für die Daten, `specification.md` für Anforderungen und Prüffälle und `journal.md` für den Stand der Arbeit. Die Einstellungen sehen so aus:

```json
{
  "permissions": {
    "blockReadsOutsideWorkingDirectories": true,
    "blockWritesOutsideWorkingDirectories": true,
    "deny": ["mcp__*", "Edit(/.claude/**)"]
  },
  "enableAllProjectMcpServers": false,
  "hooks": {
    "PreToolUse": [{
      "matcher": "*",
      "hooks": [{
        "type": "command",
        "command": "powershell.exe",
        "args": ["-NoProfile", "-NonInteractive",
          "-ExecutionPolicy", "Bypass", "-File",
          "${CLAUDE_PROJECT_DIR}/.claude/hooks/guard.ps1"],
        "onFailure": "block",
        "timeout": 30
      }]
    }]
  }
}
```

Die beiden `block…`-Einträge hindern die Dateiwerkzeuge von Claude Code daran, außerhalb des Arbeitsordners zu lesen oder zu schreiben. `deny` sperrt alle Konnektor-Werkzeuge (`mcp__*`) und jede Änderung im Ordner `.claude`, sodass Claude seine eigene Absicherung nicht umschreiben kann. `enableAllProjectMcpServers` auf `false` verhindert, dass Konnektoren sich automatisch einschalten. Unter `hooks` läuft vor jedem Tool Call das Skript `guard.ps1` und weist Dateipfade und Terminalbefehle ab, die aus dem Ordner hinausführen. Scheitert der Hook selbst, wird die Aktion blockiert (`onFailure`), und `timeout` begrenzt seine Laufzeit auf 30 Sekunden.

Eine Regel in der CLAUDE.md wirkt als Kontext. Claude befolgt sie meistens, aber nicht immer, weil ein LLM seine Ausgabe nach Wahrscheinlichkeiten erzeugt und ein gelesener Text der Regel widersprechende Anweisungen enthalten kann. Was immer gelten muss, setzen Einstellungen und Hook vor jeder Aktion technisch durch, gleichgültig, was das LLM vorschlägt.

Auch diese Sperre hat Grenzen. Der Hook liest Terminalbefehle als Text, und ein Skript, das einen Pfad erst beim Ausführen zusammensetzt, entgeht ihm. Über die erlaubte Websuche können Inhalte ins Web gelangen, und alles Gelesene geht ohnehin an den Anbieter des LLM. Die Absicherung begrenzt Versehen in einem Übungsordner, den Rechner isoliert sie nicht. Deshalb liegen im Ordner nur Beispieldaten oder erfundene Daten.

### Permission Modes und Autonomie in Claude Code

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_258)

Ein AI Agent erledigt viele kleine Schritte hintereinander, und du willst nicht jeden einzeln freigeben. Der Permission Mode legt fest, was Claude ohne Rückfrage tun darf (Anthropic 2026, Choose a permission mode). Hier lernst du die Modi kennen. Stell dir eine neue Kollegin vor, die dir anfangs jeden Brief zur Unterschrift vorlegt und später die Routinepost selbst erledigt. Im Modus Plan erkundet Claude das Projekt und plant die Umsetzung, ändert aber nichts. Im Modus Manual fragt es vor jeder Aktion, die du noch nicht erlaubt hast. Im Modus Accept edits ändert es Dateien und führt bestimmte Dateisystembefehle aus, ohne zu fragen. Im Modus Auto entscheidet es vieles selbst, und ein Klassifikator, ein eingebautes Prüfverfahren, hält riskante Aktionen an. Der Modus Bypass überspringt die meisten Freigabeprüfungen und gehört nur in eine isolierte Umgebung. Aktuelle Versionen von Claude Code beginnen eine neue Session im Modus Auto, den Modus wechselst du über die Auswahl unter dem Eingabefeld.

Je seltener du gefragt wirst, desto wichtiger werden die Grenzen, die in jedem Modus gelten, also Deny-Regeln und Hooks wie in deinem Arbeitsordner. Eine Sandbox begrenzt zusätzlich die Datei- und Netzwerkzugriffe von Befehlen, die der Agent im Terminal ausführt. Unter nativem Windows ist die eingebaute Sandbox von Claude Code nicht verfügbar, deshalb übernehmen im Arbeitsordner Einstellungen und Hook diese Aufgabe, so weit sie reichen. In der Matrix aus dem Abschnitt AI Governance entspricht der Modus der Spalte.

### So arbeiten wir diese Woche

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_500)

Die Hands-ons bauen Schritt für Schritt deinen eigenen Use Case auf. Hier lernst du die Arbeitsweise dahinter und die Vereinbarungen dafür. Promptotyping ist eine Arbeitspraxis, in der du zuerst aufschreibst, was du über deine Aufgabe und deine Daten weißt, und ein Agent daraus etwas baut, das du prüfst. Der Begriff kommt aus der Forschung, und dort lautet die genaue Fassung, dass Forschungsdaten und ihre Kontexte in Forschungsartefakte übersetzt werden, die zu den Fragen und Arbeitsweisen der Forschenden passen. Für eine Büroaufgabe heißt das, dass du deine Daten, etwa eine Excel-Liste von Raumbuchungen, und ihren Zweck so beschreibst, dass ein AI Agent daraus ein passendes Werkzeug baut.

Für alle Hands-ons gilt:

- Arbeite immer in deinem Ordner `kursprojekt`.
- Arbeite mit Beispieldaten oder erfundenen Daten. Echte oder sensible Daten bleiben außerhalb des Ordners.
- Lies mit, was Claude tut, bevor du etwas bestätigst.
- Frag nach, sobald dir etwas unklar ist, auch bei Claude selbst. Lieber eine Frage zu viel als eine zu wenig.

Nur im Ordner `kursprojekt` gelten die Sperren aus Hands-on 0. Beispieldaten brauchst du, weil die Sperren Grenzen haben und Gelesenes an den Anbieter geht, und eine Liste mit erfundenen Namen und Raumnummern reicht zum Entwickeln. Das Mitlesen ist deine wichtigste Kontrolle, denn einen unpassenden Schritt kannst du vor der Bestätigung noch abbrechen.

### Hands-on 1: Claude erklärt dir deinen Use Case

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_595)

Bevor Claude etwas baut, gibst du ihm deinen One-Pager und Beispieldaten und lässt dir den Use Case zurückerklären. Ein One-Pager beschreibt auf einer Seite Zielgruppe, Daten, ein erstes brauchbares Ergebnis und offene Punkte, im Prüfungsreferat etwa Raumpläne aus einer Excel-Liste von Anmeldungen, zuerst für einen einzelnen Prüfungstag. Was Claude missversteht oder vermisst, zeigt dir Lücken in deiner Beschreibung. Das Geklärte hältst du in der CLAUDE.md fest, damit jede spätere Session davon ausgeht.

1. Gib Prompt 1 ein und füge darunter den Text deines One-Pagers ein.
2. Claude legt die Ordner an und speichert den One-Pager in `knowledge`.
3. Kopiere deine Beispieldaten in den Ordner `data`.
4. Schreib „fertig“ und beantworte die Fragen von Claude.
5. Passt die Beschreibung, halte sie mit Prompt 2 in der CLAUDE.md fest.

Prompt 1:

```
Lege in diesem Ordner die Unterordner knowledge und data an. Speichere den folgenden Text als knowledge/one-pager.md. Meine Beispieldaten lege ich selbst in data. Wenn ich „fertig“ schreibe, lies beides und erklär mir in eigenen Worten, was ich vorhabe: für wen, mit welchen Daten und was am Ende herauskommen soll. Sag mir, was dir unklar ist oder fehlt, und stell mir dazu Fragen. Setz noch nichts um.
[hier den Text deines One-Pagers einfügen]
```

Prompt 2:

```
Ergänze die CLAUDE.md um einen kurzen Abschnitt zu meinem Use Case, so wie wir ihn eben geklärt haben: worum es geht, für wen und mit welchen Daten. Lass den Rest der Datei unverändert.
```

Danach prüfst du:

- Baut Claude trotz „Setz noch nichts um.“ schon etwas, sag ihm, dass es aufhören soll.
- Wo die Erklärung von Claude von deiner Absicht abweicht, liegt oft eine Lücke im One-Pager. Beantworte die Frage und ergänze den One-Pager.
- Prüf nach Prompt 2, dass der Rest der CLAUDE.md, insbesondere der Abschnitt zu den Grenzen, unverändert ist. Claude darf die CLAUDE.md ändern, weil sie außerhalb des gesperrten Ordners `.claude` liegt.

### Wissen sichern

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h12e2fdceb49c1c3a_3_20)

Was in einer Session geklärt wurde, steht zunächst nur im Verlauf. Eine neue Session kennt ihn nicht, und wird er zusammengefasst, können Details verloren gehen. Hier lernst du, wie Claude das Gelernte in die Wissensdokumente im Ordner `knowledge/` überführt, ähnlich einer Übergabenotiz für deine Urlaubsvertretung. Destillieren heißt, so zu schreiben, dass jede Unterscheidung, Bedingung und Unsicherheit erhalten bleibt, von der die spätere Umsetzung abhängt. Kuratieren heißt, die Dokumente zu korrigieren und zu ergänzen, sobald Prüfung oder Arbeit etwas Neues zeigen. In Promptotyping kommt eine Erkenntnis zuerst in das zuständige Wissensdokument, danach folgt der Code.

Am Ende eines Arbeitsschritts, und immer bevor du den Verlauf zusammenfassen lässt, verwendest du diese Prompts nacheinander:

```
Was haben wir alles gelernt? Liste und begründe. Wie können wir das gesamte Wissen in Wissensdokumente destillieren? Welche Wissensdokumente verwenden wir?
```

```
Arbeite nach Promptotyping. https://dhcraft.org/Promptotyping
```

```
Wie können wir das Wissen kuratieren?
```

Lies danach die Dokumente, die Claude angelegt oder ergänzt hat, und korrigiere, was dort falsch oder verkürzt steht, denn spätere Sessions bauen darauf auf.

### LLMs “verstehen”

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_619)

Ein LLM kann eine Dienstanweisung flüssig zusammenfassen und dabei eine Ausnahmeregel verdrehen. Ob es in einem menschlichen Sinn versteht, was es schreibt, ist ungeklärt, daher die Anführungszeichen. Die folgenden Abschnitte geben dir ein Arbeitsbild davon, wie ein LLM Text erzeugt, woher sein Wissen stammt, was es kostet und wo seine Grenzen liegen. Damit erkennst du, wo ein flüssiges Ergebnis nachzuprüfen ist.

### Context Window managen

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h12e2fdceb49c1c3a_3_27)

In einer langen Session verliert Claude irgendwann den Anfang aus dem Blick. Hier lernst du, woran das liegt und was du dagegen tust. Claude arbeitet mit einem begrenzten Arbeitsbereich, dem Context Window. Darin liegt alles, was Claude gerade vor sich hat, von der CLAUDE.md über deine Prompts und gelesene Dateien bis zu seinen eigenen Antworten. Gemessen wird es in Tokens, den Einheiten, in die ein LLM Text zerlegt, meist Wörter oder Wortteile. Es füllt sich schnell, weil der Harness dem LLM bei jedem Schritt der Agentenschleife den ganzen Verlauf wieder vorlegt. Je mehr darin liegt, desto unzuverlässiger nutzt Claude das Einzelne.

Für dich folgen daraus zwei Gewohnheiten. Was auf Dauer gelten soll, schreibst du in eine Datei im Projekt, denn eine Datei kann Claude jederzeit neu lesen. Und wenn Claude eine frühere Abmachung übersieht, beginnst du eine neue Session. Dabei helfen dir diese Slash Commands:

- `/context` zeigt, wie voll das Context Window ist und womit.
- `/compact` fasst den Verlauf zusammen. Projektanweisungen bleiben erhalten. Die zuletzt bearbeiteten Dateien liest Claude Code danach von selbst wieder ein. Was nur im Gespräch stand, kann dabei verloren gehen.

Deshalb gehst du so vor:

1. Gib `/context` ein und sieh nach, wie voll das Context Window ist.
2. Ist es weitgehend gefüllt, sichere das Wissen mit den Prompts aus dem Abschnitt Wissen sichern.
3. Prüfe die Wissensdokumente.
4. Gib `/compact` ein.

### Large Language Models (LLMs) und Chatbots

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_514)

Ein Chatbot ist die Anwendung, über die du mit einem oder mehreren LLMs sprichst. claude.ai ist ein Chatbot, Claude Opus 5.5 eines der LLMs darin. Hier lernst du, solche Begriffe auseinanderzuhalten und LLMs zu vergleichen. Jeder große Anbieter hat mehrere LLMs, die sich in Leistung, Geschwindigkeit und Preis unterscheiden, die Folie listet sie mit Stand November 2026.

ChatGPT ist ein Produkt, GPT eine Familie von LLMs, LLMs sind ein Teil von Machine Learning und dieses ein Teilgebiet von AI. Steht in einer Dienstvereinbarung „ChatGPT“, klärst du deshalb, ob das Produkt oder AI allgemein gemeint ist. Open Weights heißt, dass die Gewichte veröffentlicht sind, also die beim Training gelernten Zahlenwerte des LLM. Das ist weniger als ein vollständig offenes Open-Source-Projekt.

Artificial Analysis vergleicht LLMs nach „Intelligenz“, Geschwindigkeit und Kosten pro Aufgabe. Die besten LLMs mit offenen Gewichten, etwa GLM-5.3 und Kimi K3, lagen dort im Oktober 2026 hinter den führenden proprietären, also nicht offenen LLMs, kosteten pro Aufgabe aber deutlich weniger (Artificial Analysis 2026). Welches LLM passt, hängt also auch davon ab, wie viel Leistung die Aufgabe braucht und was sie kosten darf.

### Wie LLMs funktionieren

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_624)

LLMs betreiben Next Token Prediction. Hier lernst du, was das heißt und warum ein LLM nur weiß, was ihm vorgelegt wird. Auf Basis ihrer Trainingsdaten sagen LLMs das nächste Token einer Tokenfolge voraus, ihres Kontexts. Auf „Sehr geehrte“ folgt sehr wahrscheinlich „Damen und Herren“. Jedes vorhergesagte Token wird Teil des Kontexts für die nächste Vorhersage, deshalb heißt der Vorgang autoregressiv. Durch massive Skalierung, mit sehr vielen Trainingsdaten und sehr großen LLMs, entstehen daraus die beobachteten „schwach emergenten“ Eigenschaften. Ein LLM formt Texte um, schreibt Code oder formuliert Tool Calls, ohne dass ihm jede Fähigkeit einzeln beigebracht wurde.

Von einem Aufruf zum nächsten behält das LLM nichts. Was es „weiß“, steht in seinen Gewichten oder im Kontext, den der Harness ihm vorlegt. Was Claude über deinen Use Case wissen soll, muss deshalb über Verlauf, CLAUDE.md oder Wissensdokumente in den Kontext kommen. Ausführlicher erklären das Karpathy, 3Blue1Brown und Mollick (siehe Quellen).

### Tokenkosten und Subscriptions

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h318710e0a9968ff0_6_84)

Die Nutzung von LLMs bezahlst du über ein Abo oder nach Verbrauch. Hier erfährst du, wie beides funktioniert und warum Agents viel verbrauchen. Subscriptions, also Abos, bieten Zugang zu Anwendungen wie Claude Code und ein Nutzungskontingent, höhere Tarife unterscheiden sich durch Nutzungslimits, verfügbare LLMs und Zusatzfunktionen. Bei Anthropic kosteten die Abos für Claude Code am 10. November 2026 zwischen 20 und 200 USD im Monat, regionale Endpreise und Steuern können abweichen. Die Tarife anderer Anbieter nennt die Folie.

Die API-Nutzung wird nach Verbrauch abgerechnet. Eine API (Application Programming Interface) ist eine Schnittstelle, über die ein Programm ein LLM ohne Chatoberfläche aufruft. Bezahlt werden Input-Tokens für übergebene Inhalte und Output-Tokens für erzeugte Ausgaben, bei GPT-6.1 Sol in Standardverarbeitung 2 USD und 10 USD je Million. 20.000 Input- und 5.000 Output-Tokens kosten damit rechnerisch 0,09 USD, ohne zusätzliche Werkzeuggebühren. Ein einzelner Aufruf ist also billig, und Ausgabe ist teurer als Eingabe.

Agents brauchen aber viele LLM-Aufrufe, und weil der Harness jedes Mal den bisherigen Verlauf vorlegt, erhöhen lange Kontexte den Verbrauch. Erneute Versuche erhöhen ihn ebenso wie Subagents, weitere Agenten, die Claude für Teilaufgaben startet. Caching kann wiederverwendete Eingaben verbilligen, weil der Anbieter bereits verarbeitete Teile zwischenspeichert. Auch ein Abo erlaubt keine unbegrenzte Nutzung, deshalb behältst du die Anzeige von Usage im Blick.

### Pre-Training Wissen aus großen Datenmengen

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_632)

Ein LLM entsteht in zwei Trainingsphasen, dem Pre-Training und dem Post-Training. Hier lernst du, was jede Phase dem LLM mitgibt. Ein Merksatz fasst das Ergebnis des Pre-Trainings zusammen:

> „Large Language Models sind verlustbehaftete, probabilistische Kompressionen (‚.zip‘) möglichst vieler hochwertiger Textdaten.“

Im Pre-Training lernt das LLM in großen Rechenzentren aus sehr großen Textmengen Muster von Sprache und Fachwissen. Anders als eine ZIP-Datei gibt diese Kompression ihren Inhalt nicht exakt zurück. Häufiges bleibt gut erhalten, Seltenes nur ungefähr. Ein LLM kennt deshalb die allgemeine Logik einer Studienordnung, kann aber die Paragraphennummer einer Regel an deiner Hochschule falsch rekonstruieren. Solche Angaben gibst du ihm als Dokument mit oder lässt sie nachschlagen.

Im Post-Training lernt das LLM aus Beispielen und Feedback, etwa aus Bewertungen von Menschen (Reinforcement Learning from Human Feedback, RLHF), Anweisungen zu folgen und als Assistent zu antworten. Anbieter formen dabei auch seinen „Charakter“ und richten es mit Constitutional AI an schriftlichen Grundsätzen aus (Anthropic, Claude’s Character; Anthropic, Claude’s Constitution). Training für Reasoning und Tool Use legt die Grundlage für die Arbeit von Claude Code.

### Das Context Window managen

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_652)
<!-- Folie 22 ohne Titel laut Vorgabe, Arbeitsüberschrift aus dem Folientext -->

Hier lernst du, wie das LLM das Context Window nutzt und warum ein volles schaden kann. Eingabe und bisher erzeugte Tokens teilen sich denselben begrenzten Raum, und aus ihnen sagt das LLM das nächste Token voraus. Dazu setzt es jedes Token zu den übrigen in Beziehung. Dieses Verfahren heißt Self-Attention und gehört zur Transformer-Architektur heutiger LLMs (Vaswani et al. 2017).

In ein fiktives Context Window von 8000 Tokens passen 6000 Tokens Eingabe und 1500 Tokens Antwort, denn 6000 + 1500 < 8000. Bei 10000 Tokens Eingabe ist das Budget überschritten, denn 10000 + 1500 > 8000, und wie damit umgegangen wird, hängt von LLM und Harness ab. Reale Context Windows sind viel größer, füllen sich in einer langen Session aber ebenso.

Auch wenn das Budget reicht, kann ein volles Context Window schaden. Context Rot beschreibt, wie die Fähigkeit des LLM zum Abruf und zur Nutzung relevanter Informationen mit wachsender Tokenzahl abnehmen kann (Hong, Troynikov und Huber 2025). Für eine Frage zu einem Beschluss gibst du Claude deshalb vermutlich besser das betreffende Kapitel eines Sitzungsprotokolls als das ganze. Die Schritte dazu stehen unter Context Window managen.

### LLMs bzw. AI Agents als “Jagged Alien ‘Intelligences’”

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_642)

Ein LLM schreibt ein gut gegliedertes Protokoll und verzählt sich bei der Zahl der Anwesenden. Hier lernst du, warum seine Stärken und Schwächen schwer vorherzusagen sind. Die Fähigkeiten von LLMs und AI Agents sind ungleichmäßig verteilt und anders als menschliche. „Jagged“ meint dieses gezackte Profil, „Alien“ seine Fremdheit. Eine gute Leistung bei einer Aufgabe sagt deshalb nichts Sicheres über eine andere. Ein Feldexperiment mit Wissensarbeitenden hat diese gezackte Grenze untersucht (Dell’Acqua et al. 2026), Gans (2026) beschreibt sie formal.

Einige Eigenschaften liegen im LLM selbst. Es arbeitet probabilistisch, sodass dieselbe Frage verschiedene Antworten ergeben kann. Es kann konfabulieren, also plausibel klingende, erfundene Inhalte erzeugen, und es übernimmt Bias, Verzerrungen aus den Trainingsdaten. Seine internen Berechnungen bleiben als Blackbox kaum einsehbar. Rechenaufgaben übergibst du besser an ausführbaren Code. Sycophancy ist die Neigung, sich den Erwartungen der fragenden Person anzupassen, und auf „Das stimmt doch so, oder?“ folgt leicht eine Bestätigung. Schließlich deckt sich das „Weltmodell“ eines LLM nur teilweise mit menschlichem Weltwissen (Summerfield 2025).

Andere Eigenschaften entstehen in der Interaktion. Tool Use wie Websuche oder Programmieren erweitert, was ein Agent kann, und das Context Window wirkt als „Aufmerksamkeitsspanne“. Das ist ein Bild dafür, dass ein LLM Inhalte in langen Kontexten schlechter nutzt, es ermüdet nicht wie ein Mensch. Das Trainingswissen endet am Knowledge Cut-Off, und im Gebrauch lernt das LLM nichts dauerhaft dazu, Aktuelles kommt nur über Websuche oder Dateien in den Kontext. „Reasoning“ besteht aus „Thinking“ Tokens, die das LLM vor der Antwort zusätzlich erzeugt und deren Umfang der Effort steuert.

Für deine Arbeit heißt das, dass du ein Ergebnis dort prüfst, wo es für deine Aufgabe zählt, und Zahlen, Daten und Zitate an ihrer Quelle.

### Hands-on 2: Webrecherche zu deinem Use Case

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_114)

In diesem Hands-on lässt du Claude die Lücken, die Hands-on 1 gezeigt hat, im Web recherchieren. Claude verteilt die Arbeit auf zwei Subagents und legt die Quellen als Dateien im Ordner `sources/` ab, wo du sie prüfen kannst. Der Prompt hält Claude mehrmals an, damit du Fragen und Rechercheplan vor dem Start mitbestimmst.

1. Arbeite in derselben Session weiter, in der du deinen Ordner abgesichert und deinen Use Case geklärt hast. So kennt Claude deinen Use Case schon.
2. Kopiere den Prompt und schick ihn ab.
3. Wähle zwei oder drei der vorgeschlagenen Fragen aus.
4. Prüfe den Rechercheplan, den Claude daraufhin vorlegt, und schick den ersten Follow-Up-Prompt.
5. Beantworte die Rückfragen von Claude und gib die Recherche mit dem zweiten Follow-Up-Prompt frei.
6. Prüf an den Tool-Aufrufen, ob die Recherche begonnen hat, und lass sie weiterlaufen.

Prompt:

```
Ich möchte die Wissensbasis zu meinem Use Case ausbauen.
Schlag mir drei bis fünf offene Fragen vor, zu denen für meinen Use Case noch Wissen fehlt.
Warte, bis ich zwei oder drei ausgewählt habe. Beantworte dann die folgenden Fragen und warte auf mein OK:
Wie teilst du die Recherche auf 2 Subagents (max. 8 Quellen pro Agent) auf?
Mit welchen drei Kriterien prüfst du die Qualität einer Quelle?
Wie organisierst du die Quellen?
Nach meinem OK recherchierst du im Web. Dabei gilt:
Datum an der Quelle geprüft.
Je Quelle das Original in sources/ (Webseite als Text), benannt nach Herausgeber, Datum und Kurztitel.
Halte in sources/ in einer Liste zu jeder Datei den Link und das Abrufdatum fest.
```

Follow-Up-Prompts:

```
Können wir noch etwas optimieren? Liste und begründe! Definiere unser Ziel in einem Satz. Hast du noch konzeptuelle Fragen?
```

```
Übernimm die Verbesserungen und leg los!
```

Während die Subagents arbeiten, kannst du beobachten, welches LLM arbeitet, wie sich das Context Window füllt (`/context`) und wie die Tool Calls der Websuche erscheinen. Dass Suchanfragen den Ordner verlassen, gehört zu den Grenzen der Absicherung (Abschnitt CLAUDE.md).

Danach prüfst du:

- Passen die vorgeschlagenen Qualitätskriterien nicht zu deinem Fachgebiet, korrigiere sie, bevor du dein OK gibst.
- Die Prüfung des Datums an der Quelle kostet Zeit und verhindert, dass falsche Datumsangaben aus den Berichten der Subagents übernommen werden. Bestehe darauf.
- Öffne einige Dateien in `sources/` und vergleiche sie mit der Liste der Links und Abrufdaten.
- Sieh in der Anzeige von Usage nach, wie viel die Recherche verbraucht hat.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Anthropic (2026): Claude Code overview. https://code.claude.com/docs/en/overview
- Anthropic (2026): Use Claude Code in VS Code. https://code.claude.com/docs/en/vs-code
- Anthropic (2026): Use Claude Code Desktop. https://code.claude.com/docs/en/desktop
- Anthropic (2026): Use Claude Code in the cloud. https://code.claude.com/docs/en/claude-code-on-the-web
- Anthropic (2026): Choose a permission mode. https://code.claude.com/docs/en/permission-modes
- Anthropic: Claude’s Character. https://www.anthropic.com/research/claude-character
- Anthropic: Claude’s Constitution. https://www.anthropic.com/constitution
- Artificial Analysis (2026): LLM Leaderboard. https://artificialanalysis.ai
- Dell’Acqua, Fabrizio et al. (2026): Navigating the Jagged Technological Frontier. Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality. Organization Science 37, no. 2, 403–23. https://doi.org/10.1287/orsc.2025.21838
- Digital Humanities Craft (2026): Beispielkonfiguration für einen Schulungsordner.
- Digital Humanities Craft: Promptotyping. https://dhcraft.org/Promptotyping
- Gans, Joshua (2026): A Model of Artificial Jagged Intelligence. arXiv:2601.07573. https://doi.org/10.48550/arXiv.2601.07573
- Hong, Kelly, Anton Troynikov und Jeff Huber (2025): Context Rot. How Increasing Input Tokens Impacts LLM Performance. Chroma. https://research.trychroma.com/context-rot
- IBM Technology (2026): Video zu AI Governance, um Fragen zu AI Agents ergänzt. https://www.youtube.com/watch?v=jnP9AgtX0qo
- IEEE SA (2026): AI Ethics vs. AI Governance: What’s the Difference? https://standards.ieee.org/beyond-standards/ai-ethics-vs-ai-governance-whats-the-difference/
- Karpathy, Andrej: Deep Dive into LLMs like ChatGPT. https://youtu.be/7xTGNNLPyMI
- Liu, Jia An (2026): Engineering and Governing the Agent Harness. https://unu.edu/publication/engineering-and-governing-agent-harness-technology-and-policy-framework-runtime-layer
- Mollick, Ethan: Thinking Like an AI. A little intuition can help. https://www.oneusefulthing.org/p/thinking-like-an-ai
- National Institute of Standards and Technology (2026): Design Tenets for Agent Identity Management Systems. https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems
- OpenAI: GPT-6.1 Sol. https://developers.openai.com/api/docs/models/gpt-6.1-sol
- Summerfield, Christopher (2025): These Strange New Minds. How AI Learned to Talk and What It Means. Viking.
- 3Blue1Brown: But what is a GPT? Visual intro to transformers. Chapter 5, Deep Learning. https://youtu.be/wjZofJX0v4M
- Vaswani et al. (2017): Attention Is All You Need. https://arxiv.org/abs/1706.03762
- Wu et al. (2026): Avatar Intelligence. Amplifying Human Agency Through Persistent Personal Agents. https://arxiv.org/abs/2611.03092
- Zhong, Hailin, und Shengxin Zhu (2026): AI Harness Engineering. A Runtime Substrate for Foundation-Model Software Agents. https://doi.org/10.48550/arXiv.2605.13357
