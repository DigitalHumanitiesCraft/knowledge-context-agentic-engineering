---
title: "Agentic Engineering für Hochschulen. Skriptum, Tag 1"
created: 2026-12-02
language: de
status: draft
---

## Tag 1

Nach diesem Tag hast du Claude Code eingerichtet, einen Arbeitsordner mit technisch begrenzten Zugriffen angelegt und dir deinen Use Case, also die Aufgabe aus deiner eigenen Arbeit, die du mit Claude Code umsetzen willst, von Claude zurückerklären lassen. Du kannst begründen, welche Rechte du einem AI Agent gibst, und du weißt, wie ein Large Language Model (LLM), das Sprachmodell hinter Chatbots wie ChatGPT oder Claude, Text erzeugt, was seine Nutzung kostet und wo es typischerweise Fehler macht. Am Ende läuft eine erste Webrecherche zu deinem Use Case.

### Lernziele

Die Schulung verfolgt Ziele in zwei Bereichen. AI Literacy ist das Wissen, mit dem du AI-Werkzeuge einschätzt und sicher einsetzt. Agentic Engineering ist die Praxis, eine Aufgabe von einem AI Agent umsetzen zu lassen, also von einem Programm, in dem ein LLM selbstständig Schritte plant und Werkzeuge bedient. Claude Code von Anthropic ist ein solcher Agent. Es ist zugleich ein AI Harness, die Software um das LLM, die festlegt, was es zu sehen bekommt und was es tun darf.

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

Alle Materialien der Schulung liegen auf einer Website, die laufend gepflegt und erweitert wird. Das Glossar dort erklärt die Fachbegriffe dieses Skriptums, und Zotero, ein Programm zur Literaturverwaltung, stellt eine öffentliche Bibliothek zum Thema bereit.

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

Claude Code arbeitet in einem Ordner auf deinem Computer, liest dort Dateien, legt neue an, ändert sie und führt Befehle aus (Anthropic 2026, Claude Code overview). Du kannst es etwa bitten, im Excel-Export einer Anmeldeliste doppelte Einträge zu finden. Claude schreibt dann ein kleines Programm, führt es aus und zeigt dir das Ergebnis, das du in der Datei selbst nachprüfen kannst.

Claude Code gibt es als CLI (Command Line Interface), ein Programm, das du im Terminal startest. Das Terminal ist ein Fenster, in dem du dem Computer Befehle als Text eintippst. Für den Anfang genügen dort drei Befehle:

- `claude` startet Claude Code im aktuellen Ordner.
- `claude --version` zeigt die installierte Version.
- `claude update` aktualisiert Claude Code.

Bequemer für den Einstieg ist Visual Studio Code (VS Code), ein kostenloser Code-Editor von Microsoft, also ein Programm zum Bearbeiten von Textdateien und Code. Die Claude Code Extension ist ein Zusatzpaket, das VS Code um Claude Code ergänzt (Anthropic 2026, Use Claude Code in VS Code). So siehst du Ordner, Dateien und das Gespräch mit Claude in einem Fenster und kannst jede Datei, die Claude anlegt oder ändert, gleich daneben öffnen.

VS Code öffnet immer einen Ordner, und Claude Code arbeitet von diesem Ordner aus. Ohne zusätzliche Einstellungen kann es aber auch Dateien außerhalb erreichen. Deshalb sicherst du den Ordner in Hands-on 0 ab, bevor du mit eigenen Inhalten arbeitest.

### Claude Code Desktop App und in der Cloud

Die Claude Desktop App ist das Programm von Anthropic für Chat und Code auf deinem Computer. Im Bereich Code läuft Claude Code lokal, mit direktem Zugriff auf den Ordner, den du auswählst (Anthropic 2026, Use Claude Code Desktop). Es ist derselbe Agent wie in VS Code, nur mit einer anderen Oberfläche.

Eine Cloud-Session läuft dagegen auf Servern von Anthropic statt auf deinem Computer. Eine Session ist ein zusammenhängendes Arbeitsgespräch mit Claude Code samt seinem Verlauf. Die Cloud-Session arbeitet weiter, wenn du den Laptop zuklappst. Sie arbeitet in einer eigenen, abgeschotteten Umgebung mit einem GitHub-Repository und kommt an deinen Computer nicht heran (Anthropic 2026, Use Claude Code in the cloud). Ein Repository ist ein Projektordner, dessen Fassungen das Programm Git festhält, und GitHub ist ein Dienst, der solche Repositories im Netz bereitstellt. Mit Git arbeitest du ab Tag 4.

Die beiden Varianten unterscheiden sich darin, wie weit der Agent reicht. Lokal reicht sein Zugriff so weit, wie du ihn begrenzt, in der Cloud so weit wie das Repository, das du der Session gibst. Eine Cloud-Session eignet sich etwa für eine längere Überarbeitung einer Projektwebsite, während das Laufwerk mit deinen Personalunterlagen außer Reichweite bleibt. „Lokal“ beschreibt dabei nur, wo der Agent Dateien öffnet und Befehle ausführt. Das LLM selbst läuft in beiden Fällen beim Anbieter, und alles, was Claude liest, geht an den Anbieter des LLM.

### AI Governance
<!-- Folie 7 ohne Titel -->

AI Governance legt fest, wer über den Einsatz von AI entscheidet, welche Regeln gelten und wie ihre Einhaltung überprüft wird (IEEE SA 2026). An deiner Hochschule kann das zum Beispiel regeln, ob Prüfungsunterlagen in einen Chatbot kopiert werden dürfen. Für die Arbeit mit einem AI Agent ergeben sich Fragen zu Sichtbarkeit, Einstufung, Rechtsraum, Zugriff und Nachweis (IBM Technology 2026, um Fragen zu AI Agents ergänzt):

- Wohin fließen Daten, welche Werkzeuge nutzt ein AI Agent?
- Wie sensibel sind die Daten?
- Wo werden Daten verarbeitet, wo läuft das LLM?
- Wer sieht welche Daten, was darf der Agent ohne Freigabe?
- Sind Datenflüsse und Tool-Aufrufe protokolliert?

Ein Tool-Aufruf ist ein einzelner Einsatz eines Werkzeugs durch den Agent, etwa eine Websuche oder das Lesen einer Datei. Zwei der Fragen lassen sich zu einer Matrix verbinden, nämlich auf welche Ressourcen ein Agent zugreifen darf und welche Schritte er ohne Rückfrage ausführt. Die Matrix ist eine eigene didaktische Einordnung in Anlehnung an Liu (2026) und NIST (2026).

| Zugriff ↓ Autonomie → | beraten | assistiert handeln | autonom handeln |
|---|---|---|---|
| kein Zugriff | Geringeres Aktionsrisiko | Ausführung beim Menschen | Auf Inhalte begrenzt |
| Projektordner | Leserechte prüfen | Konkrete Änderungen freigeben | Nur kontrolliert |
| weitreichend | Schon Lesen ist sensibel | Zugriff reduzieren | Keine pauschale Freigabe |

Ohne Zugriff erhält der Agent nur, was du ihm übergibst. Ein Chatbot, in den du einen Brieftext kopierst und um Verbesserung bittest, hat deshalb ein geringes Aktionsrisiko, denn ausführen musst du selbst. Die Vertraulichkeit des Hineinkopierten bleibt trotzdem eine Frage. Mit Zugriff auf einen Projektordner, wie in dieser Schulung, müssen schon die Leserechte passen, und Änderungen gibst du einzeln frei oder lässt sie nur kontrolliert automatisch laufen. Bei weitreichendem Zugriff auf Dateien, E-Mail oder Dienste kann bereits das Lesen sensible Informationen offenlegen. Dann reduzierst du den Zugriff zuerst auf das, was der Auftrag braucht, und erteilst keine pauschale Freigabe. Das konkrete Risiko hängt immer von Aufgabe, Daten und Schutzmaßnahmen ab.

### Claude Code in der Claude Desktop App

Die Oberfläche von Claude Code in der Desktop App macht sichtbar, woraus ein AI Agent besteht. Genauer gefasst ist ein AI Agent ein System, in dem ein LLM die nächsten Schritte plant und Werkzeuge nutzt, um ein vorgegebenes Ziel mit einem gewissen Maß an Autonomie zu verfolgen. Der AI Harness ist die Software um das LLM, die die Agentenschleife ausführt, Kontext und Werkzeuge bereitstellt und Grenzen durchsetzt (Zhong und Zhu 2026). In der Agentenschleife schlägt das LLM einen Schritt vor, der Harness führt ihn aus und legt dem LLM das Ergebnis für den nächsten Schritt wieder vor. Bittest du Claude, den Inhalt eines Ordners zusammenzufassen, lässt es sich zuerst die Dateiliste geben, liest dann eine Datei und schreibt erst danach die Antwort.

Die Bedienelemente entsprechen diesen Teilen:

- Tool Use erscheint im Verlauf als Liste der Werkzeugaufrufe. Bei einem solchen Tool Call formuliert das LLM die Anforderung, ein benanntes Werkzeug mit bestimmten Angaben auszuführen. Ausgeführt wird er von der Anwendung oder beim Anbieter, nie vom LLM selbst.
- Slash Commands sind Befehle an den Harness selbst, die mit einem Schrägstrich beginnen, etwa `/context`.
- MCP, Connectors und Plugins binden externe Dienste und Erweiterungen an. MCP (Model Context Protocol) ist der Standard, über den solche Konnektoren angeschlossen werden.
- Die Modellwahl bestimmt, welches LLM arbeitet, in dieser Schulung Claude Opus 5.5.
- Effort oder Reasoning steuert, wie viel Verarbeitungsaufwand das LLM vor der Antwort betreibt, hier low oder medium. Mehr Effort verbraucht mehr und garantiert kein richtiges Ergebnis.
- Der Permission Mode legt fest, was ohne deine Freigabe geschieht, etwa im Modus Auto.
- Usage und Context Window zeigen, wie viel deines Nutzungskontingents verbraucht ist und wie voll das Context Window ist, der begrenzte Arbeitsbereich, den das LLM auf einmal berücksichtigt.
- Subscription zeigt das Abo, über das du Claude nutzt.

Weil jede Handlung des Agents durch den Harness geht, kann der Harness sie erlauben, nachfragen oder sperren, und dort setzen Freigaben und Sperren an.

### AI Harnesses

Ein AI Harness ist die Softwareumgebung eines AI Agents, wie im vorigen Abschnitt beschrieben. Weil der Harness bestimmt, was das LLM vorgelegt bekommt und was der Agent tun darf, kann dasselbe LLM in zwei Harnesses zu unterschiedlichen Ergebnissen kommen. Neben Claude Code gibt es Harnesses anderer Anbieter, etwa Codex von OpenAI, Antigravity von Google oder Cursor, und Open-Source-Programme wie OpenCode. Die Folie nennt weitere. Vergleichst du zwei solche Werkzeuge, etwa für eine Beschaffung an deiner Hochschule, gehört deshalb neben dem LLM auch zur Prüfung, welche Rechte und welchen Kontext der Harness vergibt.

Davon zu unterscheiden ist der Personal AI Agent. Er behält über einzelne Gespräche hinweg Kontext und betreut längerfristig Aufgaben einer Person. Innerhalb vereinbarter Befugnisse wird er selbstständig tätig, und seine technische Arbeitsumgebung ist ein AI Harness. Diese Arbeitsdefinition lehnt sich an Wu et al. (2026) an. Der Harness beschreibt also die technische Ausführung und Kontrolle, der Personal AI Agent die dauerhafte Betreuung einer Person, etwa wenn er über Wochen deine Besprechungsnotizen pflegt und offene Punkte nachhält. Beispiele sind OpenAI dots, Claude Duet oder das Open-Source-Programm OpenClaw.

### Hands-on 0: Arbeitsordner anlegen und absichern

In diesem Hands-on richtest du einen Arbeitsordner ein, in dem Claude Code frei arbeiten darf und dessen Grenzen technisch durchgesetzt werden. Der Startordner ist für Windows gebaut und braucht Windows PowerShell 5.1, die Kommandozeile von Windows. Außerdem brauchst du VS Code mit der Claude Code Extension und ein Claude-Konto mit Abo. Unter macOS bräuchtest du einen eigenen, gesondert geprüften Hook. Ein Hook ist ein kleines Programm, das der Harness vor bestimmten Aktionen automatisch ausführt und das eine Aktion blockieren kann. Ein Prompt ist die Anweisung, die du Claude als Text eingibst.

1. Lade `kursprojekt.zip` herunter (Startordner für Windows: https://drive.google.com/file/d/1WQIQYHBnzb8-ZrYGi8agcDX8ZxHqBPU1/view).
2. Entpacke das ZIP an einem Ort, den du wiederfindest, etwa in deinem Benutzerordner. Im Ordner `kursprojekt` liegen die Datei `CLAUDE.md` und der Unterordner `.claude`.
3. Öffne `kursprojekt` in VS Code über Datei > Ordner öffnen. Fragt VS Code, ob du den Autoren vertraust, wähle Ja.
4. Öffne Claude Code in der Seitenleiste und melde dich an.
5. Stelle Opus 5.5 Medium ein, also das LLM Claude Opus 5.5 mit Effort medium.
6. Gib den folgenden Prompt ein und lies jede Erklärung, bevor du bestätigst.

```
Verwende den entpackten Startordner mit .claude/hooks/guard.ps1, .claude/settings.json und CLAUDE.md. Fehlt eine Datei, halte an. Erkläre, welche Zugriffe vorgesehen sind. Prüfe mit harmlosen Testdateien je einen erlaubten und einen gesperrten Zugriff.
```

Danach prüfst du vier Dinge:

- Claude hat alle drei Dateien gefunden oder, falls eine fehlte, angehalten.
- Die Erklärung der Zugriffe stimmt mit dem überein, was der folgende Abschnitt zu `CLAUDE.md` und `settings.json` beschreibt.
- Der erlaubte Testzugriff hat funktioniert.
- Der gesperrte Testzugriff wurde tatsächlich abgewiesen, und Claude hat dir erklärt, was gesperrt wurde und warum.

### CLAUDE.md

Im Startordner wirken zwei Arten von Dateien zusammen. `CLAUDE.md` ist ein Text, den Claude Code zu Beginn jeder Session liest. `.claude/settings.json` ist eine Einstellung, die der Harness vor jeder Aktion anwendet. Die CLAUDE.md gleicht der Einweisung, die eine neue Kollegin am ersten Tag bekommt, die Einstellungen gleichen den Schlüsseln, die man ihr aushändigt. Die CLAUDE.md des Startordners beginnt so (Digital Humanities Craft 2026):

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

Sie legt die Rolle von Claude fest, den Ort des Projektwissens, den Umgang mit Daten und die Grenzen des Ordners. Die vier Wissensdokumente sind `project.md` für Fall und Ziel, `data.md` für die Daten, `specification.md` für Anforderungen und Prüffälle und `journal.md` für den Stand der Arbeit. Die Einstellungen sehen so aus:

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

Die beiden `block…`-Einträge verhindern, dass die Dateiwerkzeuge von Claude Code außerhalb des Arbeitsordners lesen oder schreiben. Die Liste `deny` sperrt alle Konnektor-Werkzeuge (`mcp__*`) und jede Änderung im Ordner `.claude`, sodass Claude seine eigene Absicherung nicht umschreiben kann. Mit `enableAllProjectMcpServers` auf `false` werden Konnektoren nicht automatisch eingeschaltet. Der Abschnitt `hooks` lässt vor jedem Werkzeugaufruf das Skript `guard.ps1` in PowerShell laufen, das Dateipfade und Terminalbefehle abweist, die aus dem Ordner hinausführen. Scheitert der Hook selbst, wird die Aktion blockiert (`onFailure`), und `timeout` begrenzt seine Laufzeit auf 30 Sekunden.

Der Unterschied zwischen beiden Dateien ist für deine Sicherheit entscheidend. Eine Regel in der CLAUDE.md wirkt als Kontext. Claude befolgt sie meistens, aber nicht in jedem Fall, weil die Ausgabe eines LLM probabilistisch bleibt und ein gelesener Text Anweisungen enthalten kann, die der Regel widersprechen. Was immer gelten muss, setzen Einstellungen und Hook technisch durch, bevor eine Aktion ausgeführt wird, gleichgültig, was das LLM vorschlägt.

Auch diese technische Sperre hat Grenzen. Der Hook prüft eine Aktion vor ihrer Ausführung, sieht aber nicht alles. Er liest Terminalbefehle als Text, und ein Skript, das einen Pfad erst beim Ausführen zusammensetzt, entgeht ihm. Weil die Websuche erlaubt ist, können Inhalte aus dem Ordner außerdem ins Web gelangen, und alles, was Claude liest, geht ohnehin an den Anbieter des LLM. Die Absicherung begrenzt Versehen in einem Übungsordner, eine Isolation des Rechners leistet sie nicht. Deshalb liegen im Ordner nur Beispieldaten oder erfundene Daten.

### Permission Modes und Autonomie in Claude Code

Ein AI Agent führt viele Schritte hintereinander aus, und nicht jeden davon willst du einzeln freigeben. Der Permission Mode legt fest, welche Aktionen ein AI Agent ohne deine Freigabe ausführen darf. So bestimmst du, welche Schritte du selbst kontrollierst und welche automatisch ausgeführt werden (Anthropic 2026, Choose a permission mode). Das ähnelt einer neuen Mitarbeiterin, die anfangs jeden Brief zur Unterschrift vorlegt und später die Routinepost selbst erledigt. Die Modi in Claude Code, geordnet nach abnehmender Zahl manueller Freigaben:

- Plan erkundet das Projekt und plant die Umsetzung, bevor Änderungen erfolgen.
- Manual fragt vor Aktionen, die noch nicht freigegeben sind.
- Accept edits erlaubt Dateiänderungen und bestimmte Dateisystembefehle ohne Rückfrage.
- Auto genehmigt viele Aktionen automatisch. Ein Klassifikator, ein Prüfverfahren, das Aktionen als unbedenklich oder riskant einordnet, prüft weitere Aktionen und kann sie blockieren.
- Bypass überspringt die meisten Freigabeprüfungen und ist nur in einer isolierten Umgebung zu verwenden.

Je weiter unten ein Modus steht, desto seltener wirst du gefragt und desto wichtiger werden die Grenzen, die unabhängig vom Modus gelten. Deny-Regeln und geeignete Hooks, wie sie im Abschnitt CLAUDE.md beschrieben sind, blockieren bestimmte Aktionen in jedem Modus. Eine Sandbox begrenzt zusätzlich die Datei- und Netzwerkzugriffe von Shell-Befehlen, also von Befehlen, die der Agent im Terminal ausführt. Die eingebaute Sandbox von Claude Code ist unter nativem Windows nicht verfügbar, weshalb im Arbeitsordner Einstellungen und Hook diese Aufgabe übernehmen, so weit sie reichen. Als eigene Übertragung auf die Matrix aus dem Abschnitt AI Governance verschiebt der Modus die Spalte, also die Autonomie, während der Arbeitsordner die Zeile bestimmt, also den Zugriff.

### So arbeiten wir diese Woche

Die Hands-ons dieses Skriptums bauen Schritt für Schritt deinen eigenen Use Case auf und folgen dabei Promptotyping. Promptotyping ist eine Arbeitspraxis, in der Forschungsdaten und ihre Kontexte mit frontier LLM-Agents in Forschungsartefakte übersetzt werden, die den Zwecken und Arbeitsweisen der Forschenden entsprechen. Für eine Büroaufgabe heißt das, dass du deine Daten, etwa eine Excel-Liste von Raumbuchungen, und dein Wissen über ihren Zweck so beschreibst, dass ein AI Agent daraus ein Werkzeug baut, das zu deiner Arbeitsweise passt.

Für alle Hands-ons gelten vier Vereinbarungen:

- Arbeite immer in deinem Ordner `kursprojekt`.
- Arbeite mit Beispieldaten oder erfundenen Daten. Echte oder sensible Daten bleiben außerhalb des Ordners.
- Lies mit, was Claude tut, bevor du etwas bestätigst.
- Frag nach, sobald dir etwas unklar ist, auch bei Claude selbst. Lieber eine Frage zu viel als eine zu wenig.

Nur im Ordner `kursprojekt` gelten die Sperren aus Hands-on 0. Beispieldaten brauchst du, weil alles, was Claude liest, an den Anbieter des LLM geht und die Sperren Grenzen haben. Eine Liste mit erfundenen Namen und Raumnummern hat dieselbe Struktur wie die echte und reicht zum Entwickeln. Das Mitlesen ist deine wichtigste Kontrolle, denn einen Schritt, der nicht zu deiner Absicht passt, kannst du vor der Bestätigung noch abbrechen.

### Hands-on 1: Claude erklärt dir deinen Use Case

Bevor Claude etwas baut, gibst du ihm deinen One-Pager und Beispieldaten und lässt dir den Use Case in eigenen Worten zurückerklären. Ein One-Pager beschreibt auf einer Seite Zielgruppe, Daten, ein erstes brauchbares Ergebnis und offene Punkte. Im Prüfungsreferat könnte er etwa festhalten, dass aus einer Excel-Liste von Anmeldungen Raumpläne entstehen sollen und ein Plan für einen einzelnen Prüfungstag das erste Ergebnis ist. Was Claude missversteht oder vermisst, zeigt dir, was in deiner Beschreibung noch fehlt. Das geklärte Ergebnis hältst du in der CLAUDE.md fest, damit jede spätere Session davon ausgeht.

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

Was in einer Session geklärt wurde, steht zunächst nur im Gesprächsverlauf. Eine neue Session kennt diesen Verlauf nicht, und wenn ein langer Verlauf zusammengefasst wird, können Details verloren gehen. Deshalb lässt du Claude das Gelernte in Wissensdokumente im Ordner `knowledge/` überführen, die du und jede neue Session lesen können. Das entspricht der Übergabenotiz, die du vor dem Urlaub für deine Vertretung schreibst.

Dabei geht es um zwei Tätigkeiten. Destillieren heißt, das Gelernte so in Dokumente zu schreiben, dass jede Unterscheidung, Bedingung und Unsicherheit erhalten bleibt, von der die spätere Umsetzung abhängt. Kuratieren heißt, diese Dokumente zu korrigieren und zu ergänzen, sobald Prüfung oder Arbeit etwas Neues zeigen. In Promptotyping kommt eine Erkenntnis zuerst in das zuständige Wissensdokument, danach folgt der Code. Neben dem One-Pager aus Hands-on 1 sieht die CLAUDE.md dafür die vier Wissensdokumente `project.md`, `data.md`, `specification.md` und `journal.md` vor.

Am Ende eines Arbeitsschritts, und immer bevor du den Verlauf zusammenfassen lässt, verwendest du diese drei Prompts nacheinander:

```
Was haben wir alles gelernt? Liste und begründe. Wie können wir das gesamte Wissen in Wissensdokumente destillieren? Welche Wissensdokumente verwenden wir?
```

```
Arbeite nach der Promptotyping Methode. https://dhcraft.org/Promptotyping
```

```
Wie können wir das Wissen kuratieren?
```

Lies danach die Dokumente, die Claude angelegt oder ergänzt hat. Was dort falsch oder verkürzt steht, korrigierst du jetzt, denn spätere Sessions bauen darauf auf.

### LLMs “verstehen”

Ob ein LLM in einem menschlichen Sinn versteht, was es schreibt, ist ungeklärt, weshalb das Wort hier in Anführungszeichen steht. Für die Arbeit brauchst du ein Arbeitsbild davon, wie ein LLM Text erzeugt, woher sein Wissen stammt, was seine Nutzung kostet und wo seine Grenzen liegen. Dieses Bild erklärt, warum ein LLM eine Dienstanweisung flüssig zusammenfassen und dabei eine Ausnahmeregel verdrehen kann. Ein flüssiger Text belegt deshalb noch keinen richtigen Inhalt. Wer weiß, wie das LLM zu seiner Ausgabe kommt, erkennt, an welchen Stellen ein Ergebnis nachzuprüfen ist.

### Context Window managen

Das Context Window ist der begrenzte Arbeitsbereich des LLM, den der Abschnitt zur Desktop App schon erwähnt. Gemessen wird er in Tokens. Ein Token ist die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder ein Wortteil. In Claude Code füllt sich das Context Window in einer Session schnell, weil der Harness dem LLM bei jedem Schritt der Agentenschleife den ganzen bisherigen Verlauf wieder vorlegt, mit CLAUDE.md, deinen Prompts, gelesenen Dateien, Tool Calls und deren Ergebnissen. Das ähnelt einem Schreibtisch, auf dem jede Akte liegen bleibt, die du einmal aufgeschlagen hast.

Zwei Slash Commands helfen dir dabei:

- `/context` zeigt, wie voll das Context Window ist und womit.
- `/compact` fasst den Verlauf zusammen. Projektanweisungen bleiben erhalten. Benötigte Dateien liest der Agent bei Bedarf erneut.

Was nur im Gespräch stand und in keiner Datei, kann beim Zusammenfassen verloren gehen. Deshalb sicherst du das Wissen, bevor du `/compact` verwendest.

1. Gib `/context` ein und sieh nach, wie voll das Context Window ist.
2. Ist es weitgehend gefüllt, sichere das Wissen mit den Prompts aus dem Abschnitt Wissen sichern.
3. Prüfe die Wissensdokumente.
4. Gib `/compact` ein.

### Large Language Models (LLMs) und Chatbots

Ein LLM erzeugt Text, und ein Chatbot ist die Anwendung, über die du mit einem oder mehreren LLMs sprichst. claude.ai ist ein Chatbot, Claude Opus 5.5 eines der LLMs, die dort arbeiten. Die großen Anbieter, darunter Anthropic, Google und OpenAI, haben jeweils mehrere LLMs im Angebot, die sich in Leistung, Geschwindigkeit und Preis unterscheiden. Die Folie listet sie mit Stand November 2026.

Im Alltag werden ChatGPT, AI, GPT, Machine Learning und LLM oft gleichgesetzt. ChatGPT ist ein Produkt, GPT eine Familie von LLMs, LLMs sind ein Teil von Machine Learning und dieses ein Teilgebiet von AI. Wer in einer Dienstvereinbarung „ChatGPT“ liest, sollte deshalb klären, ob das Produkt oder AI allgemein gemeint ist. Auch bei der Offenheit ist zu unterscheiden. Open Weights heißt, dass die Gewichte veröffentlicht sind, also die beim Training gelernten Zahlenwerte des LLM. Das ist weniger als ein vollständig offenes Open-Source-Projekt.

Artificial Analysis vergleicht LLMs nach „Intelligenz“, Geschwindigkeit und Kosten pro Aufgabe und führt für LLMs mit offenen Gewichten eine eigene Rangliste. Deren Spitzenreiter wie GLM-5.3 und Kimi K3 lagen im Oktober 2026 hinter den führenden proprietären LLMs, kosteten pro Aufgabe aber deutlich weniger (Artificial Analysis 2026). Welches LLM für eine Aufgabe geeignet ist, hängt also auch davon ab, wie viel Leistung die Aufgabe braucht und was sie kosten darf.

### Wie LLMs funktionieren

LLMs betreiben Next Token Prediction. Auf Basis ihrer Trainingsdaten sagen sie das nächste Token einer Tokenfolge voraus, und diese Folge ist ihr Kontext. Beginnt ein Text mit „Sehr geehrte“, ist „Damen und Herren“ eine sehr wahrscheinliche Fortsetzung. Jedes vorhergesagte Token wird Teil des Kontexts für die nächste Vorhersage, weshalb man den Vorgang autoregressiv nennt.

Durch massive Skalierung, also mit sehr vielen Trainingsdaten und sehr großen LLMs, entstehen aus diesem einfachen Mechanismus die beobachteten „schwach emergenten“ Eigenschaften. Ein LLM formt Texte um, schreibt Code oder formuliert einen Tool Call, ohne dass ihm jede dieser Fähigkeiten einzeln beigebracht wurde.

Von einem Aufruf zum nächsten behält das LLM nichts. Was es „weiß“, steht entweder in seinen Gewichten oder im Kontext, den der Harness ihm vorlegt. Alles, was Claude über deinen Use Case wissen soll, muss deshalb im Kontext stehen, über den Verlauf, die CLAUDE.md oder die Wissensdokumente. Deshalb sicherst du Wissen in Dateien. Ausführlicher erklären das Karpathy (Deep Dive into LLMs like ChatGPT), 3Blue1Brown (But what is a GPT?) und Mollick (Thinking Like an AI).

### Tokenkosten und Subscriptions

Die Nutzung von LLMs wird auf zwei Arten bezahlt. Subscriptions, also Abos, bieten Zugang zu Anwendungen wie Claude Code und ein Nutzungskontingent. Höhere Tarife unterscheiden sich durch Nutzungslimits, verfügbare LLMs und Zusatzfunktionen. Bei Anthropic kosteten die Abos für Claude Code am 10. November 2026 zwischen 20 und 200 USD im Monat, und die Folie nennt auch die Tarife von OpenAI und Google. Regionale Endpreise und Steuern können abweichen.

Die zweite Art ist die API-Nutzung. Eine API (Application Programming Interface) ist eine Schnittstelle, über die ein Programm ein LLM direkt aufruft, ohne Chatoberfläche. Sie wird nach Verbrauch abgerechnet, getrennt nach Input-Tokens für übergebene Inhalte und Output-Tokens für erzeugte Ausgaben. Für GPT-6.1 Sol bei Standardverarbeitung kostete eine Million Input-Tokens 2 USD und eine Million Output-Tokens 10 USD. 20.000 Input- und 5.000 Output-Tokens kosten damit rechnerisch 0,09 USD, ohne zusätzliche Werkzeuggebühren. Ein einzelner Aufruf ist also billig, und Ausgabe ist teurer als Eingabe.

Bei Agents summiert sich das, weil sie viele LLM-Aufrufe brauchen. Da der Harness bei jedem Schritt den bisherigen Verlauf wieder vorlegt, erhöhen lange Kontexte den Verbrauch, ebenso Subagents und erneute Versuche. Wiederverwendete Eingaben können durch Caching günstiger werden, weil der Anbieter bereits verarbeitete Teile zwischenspeichert. Ein Abo bedeutet keine unbegrenzte Nutzung, deshalb behältst du die Anzeige von Usage und Context Window im Blick.

### Pre-Training Wissen aus großen Datenmengen

Ein LLM entsteht in zwei Trainingsphasen, dem Pre-Training und dem Post-Training. Ein Merksatz fasst das Ergebnis des Pre-Trainings zusammen:

> „Large Language Models sind verlustbehaftete, probabilistische Kompressionen (‚.zip‘) möglichst vieler hochwertiger Textdaten.“

Im Pre-Training lernt das LLM aus sehr großen Textmengen Muster von Sprache und Fachwissen, verarbeitet in großen Rechenzentren. Anders als eine echte ZIP-Datei gibt diese Kompression ihren Inhalt nicht exakt zurück. Häufiges ist gut erhalten, Seltenes und sehr Spezielles nur ungefähr. Ein LLM kennt deshalb die allgemeine Logik einer Studienordnung, kann aber die Paragraphennummer einer bestimmten Regel an deiner Hochschule falsch rekonstruieren. Solche Angaben gibst du ihm als Dokument mit oder lässt sie nachschlagen.

Im Post-Training erhält das LLM Fähigkeiten und Verhalten. Durch Lernen aus Beispielen und Feedback wird es darauf ausgerichtet, Anweisungen zu folgen und als Assistent zu antworten. Reinforcement Learning from Human Feedback (RLHF) nutzt Bewertungen von Menschen, um bevorzugte Antworten zu verstärken. Anbieter formen auch den „Charakter“ eines LLM, also sein Auftreten im Gespräch, bewusst (Anthropic, Claude’s Character). Constitutional AI richtet das Verhalten an schriftlich festgelegten Grundsätzen aus (Anthropic, Claude’s Constitution). Training für Reasoning und Tool Use bringt dem LLM bei, vor der Antwort Zwischenschritte zu erzeugen und Tool Calls zu formulieren, auf denen die Arbeit von Claude Code beruht.

### Das Context Window managen
<!-- Folie 22 ohne Titel laut Vorgabe, Arbeitsüberschrift aus dem Folientext -->

Im Context Window teilen sich Eingabe und Ausgabe denselben begrenzten Raum. Es enthält die Eingabe und die bisher erzeugten Tokens. Über Self-Attention, das Verfahren der Transformer-Architektur heutiger LLMs, mit dem jedes Token zu den übrigen Tokens der Folge in Beziehung gesetzt wird, nutzt das LLM diese Tokens, um das nächste Token vorherzusagen (Vaswani et al. 2017).

Ein Beispiel mit einem fiktiven Context Window von 8000 Tokens zeigt die Rechnung. 6000 Tokens Eingabe und 1500 Tokens Antwort passen gemeinsam hinein, denn 6000 + 1500 < 8000. Bei 10000 Tokens Eingabe und 1500 Tokens Antwort ist das Budget überschritten, denn 10000 + 1500 > 8000. Wie ein überschrittenes Tokenbudget behandelt wird, hängt von LLM und Harness ab. Reale Context Windows sind viel größer, aber in einer langen Session sammeln sich Verlauf, gelesene Dateien und Werkzeugausgaben schnell an.

Ein volles Context Window kann auch dann schaden, wenn das Budget noch reicht. Context Rot beschreibt, wie die Fähigkeit des LLM zum Abruf und zur Nutzung relevanter Informationen mit wachsender Tokenzahl im Context Window abnehmen kann (Hong, Troynikov und Huber 2025). Willst du eine Frage zu einem Beschluss klären, ist es deshalb vermutlich besser, Claude das betreffende Kapitel eines langen Sitzungsprotokolls zu geben als das ganze Protokoll. Beschränke das Context Window auf das, was die aktuelle Aufgabe braucht, und verwende dafür die Schritte aus dem Abschnitt Context Window managen.

### LLMs bzw. AI Agents als “Jagged Alien ‘Intelligences’”

Die Fähigkeiten von LLMs und AI Agents sind ungleichmäßig verteilt und unterscheiden sich von menschlichen Fähigkeiten. „Jagged“ meint das gezackte Fähigkeitenprofil, „Alien“ seine Fremdheit. Ein LLM löst manche schwierige Aufgabe souverän und scheitert an einer scheinbar leichten. Es schreibt etwa ein gut gegliedertes Protokoll und verzählt sich bei der Zahl der Anwesenden. Eine gute Leistung bei einer Aufgabe sagt deshalb nichts Sicheres über eine andere. Ein Feldexperiment mit Wissensarbeitenden hat diese gezackte Grenze untersucht (Dell’Acqua et al. 2026), Gans (2026) beschreibt sie in einem formalen Modell.

Einige Eigenschaften liegen im LLM selbst. Es arbeitet probabilistisch, sodass dieselbe Frage verschiedene Antworten ergeben kann. Es kann konfabulieren, also plausibel klingende, erfundene Inhalte erzeugen, und es übernimmt Bias, Verzerrungen aus seinen Trainingsdaten. Als Blackbox bleiben seine internen Berechnungen kaum einsehbar. Ob ein LLM rechnen kann, ist eine gute Prüffrage, denn Rechenaufgaben übergibst du besser an ausführbaren Code und prüfst das Ergebnis. Sycophancy ist die Neigung, sich den Annahmen und Erwartungen der fragenden Person anzupassen. Fragst du „Das stimmt doch so, oder?“, bekommst du leicht eine Bestätigung. Schließlich hat ein LLM eine andere Art von „Weltmodell“, denn was es über die Welt gelernt hat, deckt sich nur teilweise mit menschlichem Weltwissen (Summerfield 2025).

Andere Eigenschaften entstehen in der Interaktion. Tool Use wie Websuche oder Programmieren erweitert, was ein Agent kann. Das Context Window wirkt als „Aufmerksamkeitsspanne“. Das Trainingswissen endet an einem Zeitpunkt, dem Knowledge Cut-Off, und im Gebrauch lernt das LLM nichts dauerhaft dazu. Aktuelles kommt nur über Websuche oder Dateien in den Kontext. „Reasoning“ besteht aus „Thinking“ Tokens, die das LLM vor der Antwort zusätzlich erzeugt und die der Effort aus dem Abschnitt zur Desktop App steuert.

Für deine Arbeit heißt das, dass du ein Ergebnis an der Stelle prüfst, an der es für deine Aufgabe zählt, und Zahlen, Daten und Zitate an ihrer Quelle.

### Hands-on 2: Webrecherche zu deinem Use Case

In diesem Hands-on lässt du die Lücken, die Hands-on 1 gezeigt hat, von Claude im Web recherchieren. Die Arbeit verteilt Claude auf zwei Subagents, also weitere Agenten, die es für Teilaufgaben startet und deren Ergebnisse es zusammenführt. Die Quellen landen als Dateien im Ordner `sources/`, wo du sie prüfen kannst. Der Prompt hält Claude an mehreren Stellen an, damit du Fragen und Rechercheplan vor dem Start mitbestimmst.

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

Während die Subagents arbeiten, kannst du an deiner Session beobachten, welches LLM arbeitet, wie sich das Context Window füllt (`/context`) und wie die Tool Calls der Websuche im Verlauf erscheinen. Dass Suchanfragen den Ordner verlassen, gehört zu den Grenzen, die der Abschnitt CLAUDE.md beschreibt.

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
