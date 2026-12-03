---
title: "Agentic Engineering für Hochschulen. Skriptum, Kapitel 1 und 2"
created: 2026-12-02
language: de
status: draft
---

## 1. Einrichten und absichern

Nach diesem Kapitel hast du Claude Code gestartet und weißt, wann du lokal und wann in der Cloud arbeitest. Du hast einen Arbeitsordner angelegt, dessen Grenzen technisch durchgesetzt werden. Du kannst begründen, welche Rechte du einem AI Agent gibst, und du kennst die Permission Modes.

### Was du am Ende kannst

[Zur Folie „Lernziele“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.acad_goals)

Die Folie ordnet die Ziele zwei Bereichen zu. *AI Literacy* ist das Wissen, mit dem du AI-Werkzeuge einschätzt und sicher einsetzt. Zu ihr gehören diese Ziele:

- die Zugriffsrechte eines AI Harness (Claude Code) festlegen
- die Eignung von LLMs (Large Language Models) für eine Aufgabe begründet einschätzen
- Aufgaben und Hintergrundwissen für LLMs strukturiert beschreiben
- vertrauliche Daten in der Arbeit mit LLMs schützen

Claude Code ist ein AI Harness, also das Programm, in dem ein LLM arbeitet. Zu Agentic Engineering gehören diese Ziele:

- einen eigenen Anwendungsfall schrittweise mit Claude Code umsetzen
- die Ergebnisse von Claude Code nachvollziehen und gezielt verbessern lassen
- Prüffälle für den eigenen Fall formulieren und anwenden
- die eigene Arbeit nachnutzbar dokumentieren

Ein AI Agent führt Schritte aus, die du in einem Chat selbst erledigen müsstest. So ist auch das Bild auf der Folie entstanden. Dieses Bild hat Claude Opus 5.5 in Claude Code als Programmcode gezeichnet, gerendert, selbst geprüft und in drei Fassungen nach Feedback überarbeitet. Rendern heißt, aus dem Programmcode ein sichtbares Bild zu erzeugen. Selbst geprüft heißt hier, dass das gerenderte Bild dem LLM wieder vorgelegt wurde.

### Wo du alles findest

[Zur Folie „Materialien“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h36558527d5928333_0_13)

Die Folie nennt zuerst die Vorbereitung.

- Claude Desktop App: https://claude.com/de/download
- Technical Preparation for Context, Knowledge and Agentic Engineering: https://docs.google.com/presentation/d/19zybf1mABP3qM65GXv0xEGVososbhM03P9_INInYPj8/edit

Die Claude Desktop App ist das Programm von Anthropic für Chat und Code. Der Foliensatz zur Vorbereitung beschreibt, was vor dem ersten Hands-on installiert sein muss. Das übrige Material gehört zu Knowledge, Context and Agentic Engineering und wird laufend gepflegt und erweitert.

- Website mit allen Materialien: https://dhcraft.org/knowledge-context-agentic-engineering
- Glossar: https://dhcraft.org/knowledge-context-agentic-engineering/glossary.de.html
- Video-Playlist: https://www.youtube.com/playlist?list=PLXY4kw40KBaY
- YouTube-Kanal: https://www.youtube.com/@DigitalHumanitiesCraft
- Folien: https://chpollin.github.io/GM-DH
- Blog: https://dhcraft.org/excellence/blog
- Zotero-Bibliothek: https://www.zotero.org/groups/5319178/agki-dh
- Patreon: https://www.patreon.com/c/DigitalHumanitiesCraft

Was du auf der Website liest, kann neuer sein als dieses Skriptum. Zotero ist ein Programm zur Literaturverwaltung. In der Zotero-Bibliothek liegen die Texte, auf die sich das Material stützt.

### Claude Code starten

[Zur Folie „Claude Code in VS Code“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_309)

Hier lernst du, wo du Claude Code startest und worauf du achtest, wenn du lokal arbeitest.

Claude Code ist ein Programm von Anthropic. Es arbeitet in einem Ordner, liest dort Dateien, legt neue an, ändert sie und führt Befehle aus. Ein Chatbot wie claude.ai beantwortet deine Fragen im Gespräch. Was er vorschlägt, setzt du selbst um. Claude Code setzt es selbst um. Sollen in deiner Dienstplanliste doppelte Einträge gefunden werden, schreibt Claude ein kleines Programm, führt es aus und zeigt dir das Ergebnis. Du prüfst es dann in der Datei nach.

In der Schulung wurde mit Claude Code in VS Code auf dem eigenen Computer gearbeitet. Für das gemeinsame Lernen war das richtig, weil du dort jeden Schritt des Agents mitverfolgen kannst.

**Meine Empfehlung für die Arbeit danach: Arbeite mit Claude Code in der Cloud. Du startest es in der Claude Desktop App oder direkt im Browser unter claude.ai/code. Der Agent arbeitet dann in einer abgeschotteten Umgebung und kommt an deinen Computer und deine Laufwerke gar nicht heran.**

#### Mit Claude Code in der Cloud arbeiten

Eine *Session* ist ein zusammenhängendes Arbeitsgespräch mit Claude Code samt Verlauf. Eine Cloud-Session läuft auf Servern von Anthropic. Für die Cloud sprechen diese Gründe:

1. Im Browser genügt die Adresse claude.ai/code.
2. Die Session läuft weiter, wenn du das Fenster schließt. Du kannst später von einem anderen Gerät aus nachsehen.[^k1-1]
3. Die Grenze ist eingebaut. Befehle und Dateiänderungen laufen in einer abgeschotteten Umgebung, die Anthropic verwaltet.[^k1-2]

So startest du eine Cloud-Session:

1. Öffne im Browser claude.ai/code und meld dich mit deinem Konto bei Claude an. Alternativ öffnest du in der Claude Desktop App den Bereich „Code“. Dort ist die erste Einstellung unter dem Eingabefeld die Umgebung. Wähl eine Umgebung unter „Cloud“.
2. Verbinde beim ersten Mal dein GitHub-Konto. GitHub stellt Repositories im Netz bereit. Ein Repository ist ein Projektordner, dessen Fassungen das Programm Git festhält. Die Seite fordert dich zum Verbinden auf und schickt dich zu GitHub, wo du die Verbindung bestätigst. Für ein privates Repository installierst du dabei zusätzlich die Claude GitHub App für dieses Repository. Das ist eine Erweiterung bei GitHub, über die Claude auf das Repository zugreift.[^k1-3]
3. Wähl unter dem Eingabefeld ein Repository.
4. Wähl den Permission Mode, also die Einstellung, was Claude ohne Rückfrage tun darf. In der Cloud stehen „Auto“, „Accept edits“ und „Plan“ zur Auswahl.
5. Beschreib deine Aufgabe und schick sie ab.
6. Sieh zwischendurch nach, wie weit Claude ist. Das geht im Browser, in der Desktop App oder in der Claude-App auf dem Telefon.
7. Sieh dir am Ende die Änderungen an. Claude zeigt dir, welche Zeilen dazugekommen und welche weggefallen sind. Stimm ihnen zu, wenn sie passen. Übernommen werden sie über einen *Pull Request* bei GitHub, einen Änderungsvorschlag, den du dort ansiehst und annimmst.[^k1-4]

Dabei gelten diese Einschränkungen:

- Für ein Projekt, an dem du weiterarbeitest, braucht eine Cloud-Session ein Repository bei GitHub.[^k1-5] Hast du noch keines, arbeitest du lokal.
- Ins Repository kommen nur Beispieldaten, denn es liegt bei GitHub, und was Claude daraus liest, geht an Anthropic.

#### Lokal arbeiten und den Zugriff begrenzen

Lokal arbeitet Claude Code auf deinem Computer. Dann musst du selbst festlegen, wie weit es reicht. Beim Zugriff eines Agents lassen sich die Stufen kein Zugriff, Projektordner und weitreichend unterscheiden. Eine Cloud-Session liegt auf der Stufe Projektordner, denn sie erreicht nur die Repositories, die du ihr gibst.

Claude Code in VS Code arbeitet vom geöffneten Ordner aus. Ohne weitere Einstellungen liest es aber auch Dateien außerhalb dieses Ordners. Lesebefehle im Terminal laufen dabei in jedem Permission Mode ohne Rückfrage. Damit liegt es auf der Stufe „weitreichend“. Schon Lesen ist sensibel. Auf dieser Stufe gilt deshalb, den Zugriff zu reduzieren und keine pauschale Freigabe zu geben.

Du bittest Claude etwa, die Daten für deinen Dienstplan zusammenzusuchen. Auf der Suche öffnet Claude eine Datei im Nachbarordner, in der die Krankenstände der Abteilung stehen. Es ändert nichts an dieser Datei. Trotzdem ist ihr Inhalt an den Anbieter des LLM gegangen, denn alles, was Claude liest, wird dem LLM vorgelegt. Deshalb begrenzt du zuerst den Arbeitsordner technisch und stellst Claude erst danach die erste Aufgabe.

#### Terminal, VS Code und die Extension

Claude Code lässt sich auf mehreren Wegen bedienen. Der einfachste ist das Terminal. Das Terminal ist ein Fenster, in dem du dem Computer Befehle als Text eintippst. Claude Code CLI startest du im Terminal. CLI steht für *Command Line Interface*. Gemeint ist ein Programm, das du über getippte Befehle bedienst. Für den Anfang genügen diese Befehle:

- `claude` startet Claude Code im aktuellen Ordner.
- `claude --version` zeigt die installierte Version.
- `claude update` aktualisiert Claude Code.

Bequemer ist ein Editor, also ein Programm zum Bearbeiten von Textdateien, das dir Ordner und Dateien anzeigt. Visual Studio Code (VS Code) ist ein kostenloser Code-Editor von Microsoft.

Die Claude Code Extension ist ein Zusatzpaket, das VS Code um neue Funktionen ergänzt. Mit dieser Extension siehst du Ordner, Dateien und das Gespräch mit Claude in einem Fenster.

### Desktop App und Cloud im Vergleich

[Zur Folie „Claude Code Desktop App und in der Cloud“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_339)

Danach kannst du wählen, wo Claude Code außerhalb von VS Code läuft.

Im Bereich Code der Claude Desktop App läuft Claude Code lokal, mit direktem Zugriff auf deinen Ordner. Wählst du dort die Umgebung „Local“, arbeitet derselbe Agent wie in VS Code.[^k1-6] Er reicht so weit wie in VS Code, also so weit, wie du ihn begrenzt.

Eine Cloud-Session arbeitet in einer abgeschotteten Umgebung mit einem GitHub-Repository. Der Agent reicht dann so weit wie das Repository der Session. Willst du etwa die Projektwebsite deiner Abteilung überarbeiten lassen, eignet sich eine Cloud-Session. Das Laufwerk mit den Personalunterlagen bleibt dann außer Reichweite.

### Wer entscheidet, was ein Agent darf

[Zur Folie „AI Governance“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.gv_gov2)

Danach kennst du die Fragen, die du stellst, bevor ein Agent mit Daten arbeitet, und kannst einschätzen, wie viel Zugriff und Selbstständigkeit du ihm gibst.

**AI Governance** legt fest, wer über den Einsatz von AI entscheidet, welche Regeln gelten und wie ihre Einhaltung überprüft wird. Governance bedeutet Steuerung und Aufsicht. Ob du den Dienstplan mit den Namen deiner Kolleginnen in einen Chatbot kopieren darfst, ist eine Frage der AI Governance. Die Antwort gibt meist keine einzelne Person. Sie folgt aus den Regeln deiner Hochschule, etwa zum Datenschutz.

Die Folie stellt diese Fragen:

- Sichtbarkeit: Wohin fließen Daten, welche Werkzeuge nutzt ein AI Agent?
- Einstufung: Wie sensibel sind die Daten?
- Rechtsraum: Wo werden Daten verarbeitet, wo läuft das LLM?
- Zugriff: Wer sieht welche Daten, was darf der Agent ohne Freigabe?
- Nachweis: Sind Datenflüsse und Tool-Aufrufe protokolliert?

Ein *Tool Call*, auf der Folie Tool-Aufruf, ist ein einzelner Einsatz eines Werkzeugs durch den Agent, etwa eine Websuche oder das Öffnen einer Datei. Protokolliert heißt, dass festgehalten wird, welcher Tool Call wann geschah. Für den Dienstplan heißt das etwa, dass du weißt, ob Claude im Web gesucht hat und welche Dateien es geöffnet hat.

Die Tabelle fragt, worauf der Agent zugreifen kann und wie selbstständig er handelt.

| Zugriff ↓ Autonomie → | beraten | assistiert handeln | autonom handeln |
|---|---|---|---|
| kein Zugriff | Geringeres Aktionsrisiko | Ausführung beim Menschen | Auf Inhalte begrenzt |
| Projektordner | Leserechte prüfen | Konkrete Änderungen freigeben | Nur kontrolliert |
| weitreichend | Schon Lesen ist sensibel | Zugriff reduzieren | Keine pauschale Freigabe |

Autonomie heißt, wie viel der Agent ohne deine Freigabe tut. Beim Beraten schlägt er nur vor. Beim assistierten Handeln handelt er, und du gibst seine Schritte frei. Beim autonomen Handeln handelt er selbst.

Die erste Zeile betrifft einen Agent ohne Zugriff auf deine Dateien, etwa einen Chatbot, in den du Text kopierst. Er kann nichts an deinen Dateien anrichten, deshalb ist das Aktionsrisiko geringer. Was geschehen soll, führst du selbst aus. Handelt er autonom, bleibt sein Handeln auf die Inhalte begrenzt, die er erzeugt. Offen bleibt hier vor allem, wie vertraulich das ist, was du hineinkopierst.

Die zweite Zeile betrifft einen Agent, der in einem Projektordner arbeitet, etwa Claude Code in deinem abgesicherten Arbeitsordner oder in einer Cloud-Session. Schon beim Beraten prüfst du, was er in diesem Ordner lesen darf. Handelt er assistiert, gibst du konkrete Änderungen frei. Handelt er autonom, dann nur kontrolliert, also mit technischen Grenzen und mit einer Prüfung seiner Ergebnisse.

Die dritte Zeile betrifft einen Agent mit weitreichendem Zugriff auf Dateien, E-Mail oder Dienste. Hier ist schon das Lesen sensibel. Du reduzierst den Zugriff und gibst nichts pauschal frei.

Das konkrete Risiko hängt von Aufgabe, Daten und Schutzmaßnahmen ab. Ein Dienstplan mit erfundenen Namen ist auf derselben Stufe harmloser als einer mit echten.

### Die Oberfläche von Claude Code lesen

[Zur Folie „Claude Code in der Claude Desktop App“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_422)

An den Bedienelementen von Claude Code in der Desktop App siehst du, woraus ein AI Agent besteht.

Ein **AI Harness** ist die Software um ein LLM, die die Agentenschleife ausführt, Kontext und Werkzeuge bereitstellt und Grenzen durchsetzt. Ein AI Agent ist ein System, in dem ein LLM die nächsten Schritte plant und Werkzeuge nutzt, um ein vorgegebenes Ziel mit einem gewissen Maß an Autonomie zu verfolgen. Ein Agent arbeitet in einer Schleife, der Agentenschleife. Das LLM schlägt einen Schritt vor. Der Harness führt ihn aus und legt dem LLM das Ergebnis vor. Dann schlägt das LLM den nächsten Schritt vor. Soll Claude einen Ordner zusammenfassen, holt es zuerst die Liste der Dateien, liest dann einzelne Dateien und antwortet erst danach.

Die Folie benennt die Bedienelemente.

- Tool Use erscheint im Verlauf als Liste der Tool Calls, die das LLM anfordert und der Harness ausführt. Manche Werkzeuge wie die Websuche führt der Anbieter auf seinen Servern aus.
- *Slash Commands* (`/context`) sind Befehle an Claude Code selbst, die mit einem Schrägstrich beginnen. `/context` zeigt zum Beispiel, wie voll das Context Window ist.
- MCP, Connectors und Plugins binden externe Dienste an, etwa einen Kalender. MCP steht für Model Context Protocol, einen Standard für solche Anbindungen.
- Die Modellwahl (Opus 5.5) bestimmt, welches LLM arbeitet.
- Effort/Reasoning (low, medium) steuert, wie viel das LLM vor der Antwort verarbeitet. Mehr Effort verbraucht mehr Kontingent.
- Permission Mode (hier: Auto) legt fest, was Claude ohne Rückfrage tun darf.
- Usage & Context Window zeigt, wie viel deines Nutzungskontingents verbraucht ist und wie voll das Context Window ist, der begrenzte Arbeitsbereich des LLM.
- Subscription zeigt dein Abo.

Jede Handlung des Agents geht durch Claude Code. Deshalb kann Claude Code sie erlauben, nachfragen oder sperren. Dort setzen auch die Sperren eines abgesicherten Arbeitsordners an.

### Was ein AI Harness ist

[Zur Folie „AI Harnesses“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_131)

Hier lernst du, das LLM und das Programm, in dem es arbeitet, auseinanderzuhalten, wenn du ein solches Werkzeug auswählst oder einschätzt.

Ein AI Harness ist die Softwareumgebung eines AI Agents. Er führt die Agentenschleife aus, stellt Kontext und Werkzeuge bereit und kontrolliert Zugriffs- und Handlungsrechte. Harness ist das englische Wort für das Geschirr eines Zugpferds. Claude Code ist das Programm, das zwischen dem LLM und deinem Computer sitzt. Das LLM kann nur Text erzeugen. Erst der Harness gibt ihm Werkzeuge.

Daraus folgt, dass dasselbe LLM in zwei verschiedenen Harnesses zu verschiedenen Ergebnissen kommen kann. Wählt deine Hochschule ein solches Werkzeug aus, sind deshalb zwei Fragen zu stellen. Welches LLM arbeitet darin? Und was erlaubt der Harness ihm?

Die Folie nennt Harnesses mehrerer Anbieter.

- Claude Code: claude.ai/code
- Codex: chatgpt.com/codex
- Antigravity: antigravity.google.com
- Cursor: cursor.com
- Devin Desktop (vormals Windsurf): devin.ai/desktop
- Pi (Open Source): pi.dev
- OpenCode (Open Source): opencode.ai
- Manus: manus.im

Open Source heißt, dass der Programmcode offenliegt und von allen eingesehen werden kann.

Ein *Personal AI Agent* behält über einzelne Gespräche hinweg Kontext und betreut längerfristig Aufgaben einer Person. Innerhalb vereinbarter Befugnisse wird er selbstständig tätig. Seine technische Arbeitsumgebung ist ein AI Harness. Kontext behalten heißt, dass sein Harness Inhalte aus früheren Gesprächen speichert und dem LLM im nächsten Gespräch wieder vorlegt. Ein solcher Agent könnte etwa jeden Montag den Dienstplan der Woche mit den Urlaubsmeldungen abgleichen und dich auf Lücken hinweisen, ohne dass du ihn jedes Mal neu beauftragst. Die Folie nennt dazu diese Angebote:

- OpenAI dots: learn.chatgpt.com/docs/dots
- Grok Bot: x.ai/bot
- Claude Duet: claude.com/product/claude-duet
- Hermes Agent (Open Source): hermes-agent.nousresearch.com
- OpenClaw (Open Source): openclaw.ai

### Hands-on 0: Arbeitsordner anlegen und absichern

[Zur Folie „Hands-on 0: Arbeitsordner anlegen und absichern“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.gv_start)

Hier lernst du, einen Arbeitsordner einzurichten, in dem Claude Code frei arbeiten darf und dessen Grenzen technisch durchgesetzt werden.

Der Startordner ist für Windows gebaut. Er braucht Windows PowerShell 5.1. Das ist ein Programm, das im Terminal deine Befehle ausführt. Außerdem brauchst du VS Code mit der Claude Code Extension und ein Claude-Konto mit Abo. Wie du sie einrichtest, beschreibt das Dokument zur Vorbereitung. Claude Code muss aktuell sein, weil ältere Versionen einen Teil der Schutzeinstellungen noch nicht unterstützen.

Einen Teil der Grenzen setzt ein Hook durch. Ein **Hook** ist ein kleines Programm, das der Harness vor bestimmten Aktionen ausführt. Er kann die Aktion blockieren. Unter macOS greift der Hook des Startordners nicht. Ein geprüfter Hook für macOS liegt nicht vor.

1. Lad `kursprojekt.zip` herunter (Startordner für Windows: https://drive.google.com/file/d/1WQIQYHBnzb8-ZrYGi8agcDX8ZxHqBPU1/view).
2. Entpack das ZIP an einem Ort, den du wiederfindest, etwa in deinem Benutzerordner. Im Ordner `kursprojekt` liegen die Datei `CLAUDE.md` und der Unterordner `.claude`.
3. Öffne `kursprojekt` in VS Code über „Datei > Ordner öffnen“. VS Code öffnet einen neuen Ordner im eingeschränkten Modus und zeigt oben einen Hinweis dazu. Bestätige dort, dass du dem Ordner vertraust, sonst startet die Extension nicht.
4. Öffne Claude Code in der Seitenleiste und meld dich an. Claude Code fragt beim ersten Start selbst noch einmal, ob du dem Ordner vertraust. Bestätige auch das.
5. Stell „Opus 5.5 Medium“ ein, also das LLM Claude Opus 5.5 mit Effort medium.
6. Eine neue Session beginnt im Permission Mode „Auto“. Stell unter dem Eingabefeld „Manual“ ein. Dann fragt Claude vor Aktionen, die du noch nicht freigegeben hast.
7. Gib den folgenden Prompt ein und lies jede Erklärung, bevor du bestätigst.

```
Verwende den entpackten Startordner mit .claude/hooks/guard.ps1, .claude/settings.json und CLAUDE.md. Fehlt eine Datei, halte an. Erkläre, welche Zugriffe vorgesehen sind. Prüfe mit harmlosen Testdateien je einen erlaubten und einen gesperrten Zugriff.
```

Danach prüfst du:

- Claude hat alle drei Dateien gefunden oder, falls eine fehlte, angehalten.
- Die Erklärung der Zugriffe nennt den Arbeitsordner als freien Arbeitsbereich und die Websuche als erlaubt. Dateien außerhalb des Ordners, Konnektoren (MCP) und der Ordner `.claude` sind gesperrt.
- Der erlaubte Testzugriff hat funktioniert.
- Der gesperrte Testzugriff wurde tatsächlich abgewiesen, und Claude hat dir erklärt, was gesperrt wurde und warum.

### Die Anweisungsdatei CLAUDE.md

[Zur Folie „CLAUDE.md“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_586)

Danach kannst du an zwei Dateien des Startordners unterscheiden, welche Grenze technisch durchgesetzt wird und welche nur meistens eingehalten wird.

`CLAUDE.md` ist ein Text, den Claude Code zu Beginn jeder Session liest. `.claude/settings.json` enthält Einstellungen, die der Harness vor jeder Aktion anwendet. Die `CLAUDE.md` des Startordners beginnt so:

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

Die Datei bestimmt die Rolle von Claude, den Ort des Projektwissens, den Umgang mit Daten und die Grenzen des Ordners. Das Projektwissen liegt in vier Wissensdokumenten. `project.md` beschreibt Fall und Ziel. `data.md` beschreibt die Daten. `specification.md` hält Anforderungen und Prüffälle fest. `journal.md` hält den Stand der Arbeit fest.

Die Einstellungen sehen so aus:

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

- Die beiden `block…`-Einträge hindern die Dateiwerkzeuge von Claude Code daran, außerhalb des Arbeitsordners zu lesen oder zu schreiben. Sie gelten in jedem Permission Mode. Die Schreibsperre erfasst nur die Dateiwerkzeuge. Terminalbefehle prüft deshalb der Hook.
- `deny` sperrt alle Konnektor-Werkzeuge (`mcp__*`) und jede Änderung im Ordner `.claude` des Arbeitsordners. Das erschwert es Claude, die eigene Absicherung umzuschreiben.
- `enableAllProjectMcpServers` auf `false` verhindert, dass Konnektoren sich automatisch einschalten.
- Unter `hooks` läuft vor jedem Tool Call das Skript `guard.ps1`. Es weist Dateipfade und Terminalbefehle ab, die aus dem Ordner hinausführen.
- Scheitert der Hook selbst, wird die Aktion blockiert (`onFailure`). `timeout` begrenzt seine Laufzeit auf 30 Sekunden.

Eine Regel in der `CLAUDE.md` wirkt als Kontext. Das LLM richtet seine Ausgabe meistens nach ihr, aber nicht immer, weil es diese Ausgabe nach Wahrscheinlichkeiten erzeugt. Außerdem kann ein Text, den Claude liest, Anweisungen enthalten, die der Regel widersprechen. Was immer gelten muss, setzen deshalb Einstellungen und Hook vor jeder Aktion technisch durch, gleichgültig, was das LLM anfordert.

Auch diese Sperre hat Grenzen. Der Hook prüft nur, was im Befehl ausdrücklich steht. Schreibt Claude ein Programm, das sich den Weg zu einer Datei erst beim Ablauf zusammenbaut, erfasst der Hook diesen Weg nicht. Über die erlaubte Websuche können Inhalte ins Web gelangen, und alles Gelesene geht ohnehin an den Anbieter des LLM. Die Absicherung begrenzt also Versehen in einem Übungsordner, und im Ordner liegen deshalb nur Beispieldaten oder erfundene Daten.

### Permission Modes

[Zur Folie „Permission Modes und Autonomie in Claude Code“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_258)

Hier lernst du, wie du einstellst, was Claude ohne Rückfrage tun darf. Ein AI Agent erledigt viele kleine Schritte hintereinander, und du willst nicht jeden einzeln freigeben.

Der **Permission Mode** legt fest, welche Aktionen ein AI Agent ohne deine Freigabe ausführen darf. So bestimmst du, welche Schritte du selbst kontrollierst und welche automatisch ausgeführt werden. Stell dir eine neue Kollegin vor. Anfangs legt sie dir jeden Brief zur Unterschrift vor. Später erledigt sie die Routinepost selbst. Der Permission Mode ist die Einstellung, wie viel Routinepost Claude selbst erledigt. Die Folie ordnet die Modi von vielen zu wenigen manuellen Freigaben.[^k1-7]

- Plan erkundet das Projekt und plant die Umsetzung, bevor Änderungen erfolgen.
- Manual fragt vor Aktionen, die noch nicht freigegeben sind.
- Accept edits erlaubt Dateiänderungen und bestimmte Dateisystembefehle ohne Rückfrage.
- Auto genehmigt viele Aktionen automatisch. Ein Klassifikator prüft weitere Aktionen und kann sie blockieren.
- Bypass überspringt die meisten Freigabeprüfungen. Nur in einer isolierten Umgebung verwenden.

Ein Klassifikator ist ein eingebautes Prüfverfahren, das eine Aktion vor der Ausführung einordnet. Eine isolierte Umgebung ist vom übrigen Computer abgetrennt.

Welcher Modus eingestellt ist, zeigt die Auswahl unter dem Eingabefeld, und dort wechselst du ihn auch. Für den Dienstplan könntest du etwa im Modus „Plan“ beginnen, den Plan lesen und erst dann in einen Modus wechseln, in dem Claude Dateien ändert.

Deny-Regeln und geeignete Hooks können bestimmte Aktionen unabhängig vom gewählten Modus blockieren. Eine Deny-Regel ist ein Eintrag unter `deny` in der `settings.json`, der eine Aktion grundsätzlich verbietet. Je seltener du gefragt wirst, desto wichtiger werden diese Grenzen, wie im Startordner `kursprojekt`.

Shell-Befehle sind die Befehle, die der Agent im Terminal ausführt. Eine **Sandbox** begrenzt zusätzlich die Datei- und Netzwerkzugriffe von Shell-Befehlen. Sie ist ein abgegrenzter Bereich, aus dem solche Befehle nicht hinausreichen. Die eingebaute Sandbox von Claude Code läuft unter macOS, Linux und WSL2, einer Linux-Umgebung innerhalb von Windows. Unter Windows ohne WSL2 laufen Befehle ohne Sandbox. Dort übernehmen deshalb im Arbeitsordner Einstellungen und Hook diese Aufgabe, so weit sie reichen.

Der Permission Mode bestimmt also die Autonomie, wie selbstständig Claude handelt. Den Zugriff bestimmen Arbeitsordner, Einstellungen und Hook.

## 2. Der eigene Anwendungsfall

Nach diesem Kapitel hast du deinen eigenen Use Case in den Arbeitsordner gebracht und ihn dir von Claude zurückerklären lassen. Ein *Use Case* ist die Aufgabe aus deiner Arbeit, für die du ein Werkzeug bauen lässt. Du weißt, wie du das Geklärte in Wissensdokumenten sicherst, damit eine spätere *Session* darauf aufbauen kann.

### Arbeitsregeln für die Hands-ons

[Zur Folie „So arbeiten wir diese Woche“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_500)

Die Hands-ons bauen Schritt für Schritt deinen eigenen Use Case auf, mit Promptotyping. Promptotyping ist eine Arbeitspraxis, in der du zuerst aufschreibst, was du über deine Aufgabe und deine Daten weißt, ein Agent daraus etwas baut und du es prüfst. Du beschreibst etwa deine Excel-Liste mit dem Dienstplan, wer sie liest und welche Übersicht im Browser entstehen soll.

Für alle Hands-ons gilt:

- Arbeite immer in deinem Ordner `kursprojekt`.
- Arbeite mit Beispieldaten oder erfundenen Daten, nicht mit echten oder sensiblen.
- Lies mit, was Claude tut, bevor du etwas bestätigst.

Nur im Ordner `kursprojekt` gelten die Sperren des Startordners. Außerhalb davon reicht Claude weiter.

Beispieldaten brauchst du, weil die Sperren Grenzen haben.

Das Mitlesen ist deine wichtigste Kontrolle. Einen unpassenden Schritt kannst du vor der Bestätigung noch abbrechen.

Frag nach, sobald dir etwas unklar ist. Das gilt auch gegenüber Claude selbst.

### Hands-on 1: Claude erklärt dir deinen Use Case

[Zur Folie „Hands-on 1: Claude erklärt dir deinen Use Case“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_595)

Hier lernst du, Claude deinen One-Pager und Beispieldaten zu geben und dir deinen Use Case zurückerklären zu lassen, bevor Claude etwas baut.

Für dieses Hands-on brauchst du einen *One-Pager*. Das ist ein kurzer Text von höchstens einer Seite über dein Vorhaben. Er sagt, für wen das Werkzeug ist, mit welchen Daten es arbeitet, was ein erstes brauchbares Ergebnis wäre und was noch offen ist. Schreib ihn, bevor du beginnst. Für den Dienstplan könnte darin stehen, dass die Übersicht zuerst nur eine einzelne Woche zeigt.

1. Gib Prompt 1 ein und füge darunter den Text deines One-Pagers ein.
2. Claude legt die Ordner an und speichert den One-Pager in `knowledge`.
3. Kopier deine Beispieldaten in den Ordner `data`.
4. Schreib „fertig“ und beantworte die Fragen von Claude. Baut Claude trotz „Setz noch nichts um.“ schon etwas, sag ihm, dass es aufhören soll.
5. Passt die Beschreibung, halt sie mit Prompt 2 in der `CLAUDE.md` fest. Claude Code liest sie zu Beginn jeder späteren Session.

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

- Wo die Erklärung von Claude von deiner Absicht abweicht, liegt oft eine Lücke im One-Pager. Beantworte die Frage und ergänz den One-Pager.
- Prüf nach Prompt 2, dass der Rest der `CLAUDE.md` unverändert ist, vor allem der Abschnitt zu den Grenzen. Claude darf die `CLAUDE.md` ändern, weil sie außerhalb des gesperrten Ordners `.claude` liegt.

### Wissen sichern

[Zur Folie „Wissen sichern“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h12e2fdceb49c1c3a_3_20)

Hier lernst du, wie Claude das Gelernte einer Session in die Wissensdokumente im Ordner `knowledge/` überführt. Das ähnelt einer Übergabenotiz für deine Urlaubsvertretung.

Was in einer Session geklärt wurde, steht zunächst nur im Verlauf. Einer neuen Session liegt dieser Verlauf nicht vor. Wird er zusammengefasst, können Details verloren gehen. Deshalb gehört das Wichtige in Dateien.

Destillieren heißt, so zu schreiben, dass jede Unterscheidung, Bedingung und Unsicherheit erhalten bleibt, von der die spätere Umsetzung abhängt. Steht im Verlauf etwa, dass Teilzeitkräfte im Dienstplan nur vormittags eingetragen werden, muss diese Bedingung im Wissensdokument stehen. **Kuratieren** heißt, die Dokumente zu korrigieren und zu ergänzen, sobald Prüfung oder Arbeit etwas Neues zeigen. In Promptotyping kommt eine Erkenntnis zuerst in das zuständige Wissensdokument. Danach folgt der Code.

Am Ende eines Arbeitsschritts verwendest du diese Prompts nacheinander. Das gilt auch, bevor du den Verlauf mit `/compact` zusammenfassen lässt.

```
Was haben wir alles gelernt? Liste und begründe. Wie können wir das gesamte Wissen in Wissensdokumente destillieren? Welche Wissensdokumente verwenden wir?
```

```
Arbeite nach Promptotyping. https://dhcraft.org/Promptotyping
```

```
Wie können wir das Wissen kuratieren?
```

Lies danach die Dokumente, die Claude angelegt oder ergänzt hat. Korrigier, was dort falsch oder verkürzt steht, denn spätere Sessions bauen darauf auf.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder, die Seiten „Use Claude Code Desktop“ und „Use Claude Code in the cloud“ den Stand vom Dezember 2026.

- Anthropic (2026): Claude Code overview. https://code.claude.com/docs/en/overview
- Anthropic (2026): Use Claude Code in VS Code. https://code.claude.com/docs/en/vs-code
- Anthropic (2026): Use Claude Code Desktop. https://code.claude.com/docs/en/desktop
- Anthropic (2026): Use Claude Code in the cloud. https://code.claude.com/docs/en/claude-code-on-the-web
- Anthropic (2026): Get started with Claude Code in the cloud. https://code.claude.com/docs/en/web-quickstart
- Anthropic (2026): Choose a permission mode. https://code.claude.com/docs/en/permission-modes
- Digital Humanities Craft (2026): Beispielkonfiguration für einen Schulungsordner.
- Digital Humanities Craft (o. J.): Promptotyping. https://dhcraft.org/Promptotyping
- IBM Technology (2026): Video zu AI Governance. https://www.youtube.com/watch?v=jnP9AgtX0qo
- IEEE SA (2026): AI Ethics vs. AI Governance: What’s the Difference? https://standards.ieee.org/beyond-standards/ai-ethics-vs-ai-governance-whats-the-difference/
- Liu, Jia An (2026): Engineering and Governing the Agent Harness. https://unu.edu/publication/engineering-and-governing-agent-harness-technology-and-policy-framework-runtime-layer
- National Institute of Standards and Technology (2026): Design Tenets for Agent Identity Management Systems. https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems
- Wu et al. (2026): Avatar Intelligence. Amplifying Human Agency Through Persistent Personal Agents. https://arxiv.org/abs/2611.03092
- Zhong, Hailin, und Shengxin Zhu (2026): AI Harness Engineering. A Runtime Substrate for Foundation-Model Software Agents. https://doi.org/10.48550/arXiv.2605.13357

[^k1-1]: Anthropic (2026), Use Claude Code in the cloud. Cloud-Sessions stehen laut dieser Seite in den Tarifen Pro, Max, Ultra und Team zur Verfügung, in Enterprise mit bestimmten Sitzen.

[^k1-2]: Anthropic (2026), Use Claude Code in the cloud, Abschnitt „Security and isolation“. Auch aus dieser Umgebung spricht Claude Code mit der Schnittstelle von Anthropic. Daten können sie auf diesem Weg also verlassen.

[^k1-3]: Anthropic (2026), Get started with Claude Code in the cloud.

[^k1-4]: Anthropic (2026), Use Claude Code in the cloud.

[^k1-5]: Anthropic (2026), Use Claude Code in the cloud. Aus dem Terminal lässt sich auch ein lokales Repository ohne GitHub hochladen, und im Browser lässt sich eine Session ohne Repository beginnen. Damit deine Arbeit als Projekt erhalten bleibt, brauchst du GitHub.

[^k1-6]: Anthropic (2026), Use Claude Code Desktop.

[^k1-7]: In der Oberfläche heißen manche Modi anders als auf der Folie. In VS Code heißt Accept edits „Edit automatically“, und Bypass heißt überall „Bypass permissions“.
