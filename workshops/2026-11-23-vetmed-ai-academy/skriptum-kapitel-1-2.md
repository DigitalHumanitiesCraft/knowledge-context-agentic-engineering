---
title: "Agentic Engineering für Hochschulen. Skriptum, Kapitel 1 und 2"
created: 2026-12-02
language: de
status: draft
---

## 1. Einrichten und absichern

Nach diesem Kapitel hast du Claude Code gestartet und weißt, wann du lokal und wann in der Cloud arbeitest. Du hast einen Arbeitsordner angelegt, dessen Grenzen technisch durchgesetzt werden, und kannst begründen, welche Rechte du einem AI Agent gibst.

### Was du am Ende kannst

[Zur Folie „Lernziele“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.acad_goals)

Die Lernziele gliedern sich in zwei Bereiche. *AI Literacy* ist das Wissen, mit dem du AI-Werkzeuge einschätzt und sicher einsetzt. Dazu gehören diese Ziele:

- die Zugriffsrechte eines AI Harness (Claude Code) festlegen
- die Eignung von LLMs (Large Language Models) für eine Aufgabe begründet einschätzen
- Aufgaben und Hintergrundwissen für LLMs strukturiert beschreiben
- vertrauliche Daten in der Arbeit mit LLMs schützen

*Agentic Engineering* ist die Arbeit, mit einem AI Agent eine Anwendung zu bauen. Dazu gehören diese Ziele:

- einen eigenen Anwendungsfall schrittweise mit Claude Code umsetzen
- die Ergebnisse von Claude Code nachvollziehen und gezielt verbessern lassen
- Prüffälle für den eigenen Fall formulieren und anwenden
- die eigene Arbeit nachnutzbar dokumentieren

Was ein AI Agent leistet, zeigt schon das Bild auf der Folie. Claude Opus 5.5 hat es in Claude Code als Programmcode gezeichnet, daraus ein sichtbares Bild erzeugt, dieses Bild selbst angesehen und es in drei Fassungen nach Feedback überarbeitet. In einem Chat hättest du jeden dieser Schritte selbst ausführen müssen.

### Wo du alles findest

[Zur Folie „Materialien“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h36558527d5928333_0_13)

Zur Vorbereitung gehören:

- Claude Desktop App: https://claude.com/de/download
- Technical Preparation for Context, Knowledge and Agentic Engineering: https://docs.google.com/presentation/d/19zybf1mABP3qM65GXv0xEGVososbhM03P9_INInYPj8/edit

Die Claude Desktop App ist das Programm von Anthropic für Chat und Code. Der Foliensatz zur Vorbereitung beschreibt, was vor dem ersten Hands-on installiert sein muss. Das übrige Material gehört zum Projekt Knowledge, Context and Agentic Engineering und wird laufend erweitert:

- Website mit allen Materialien: https://dhcraft.org/knowledge-context-agentic-engineering
- Glossar: https://dhcraft.org/knowledge-context-agentic-engineering/glossary.de.html
- Video-Playlist: https://www.youtube.com/playlist?list=PLXY4kw40KBaY
- YouTube-Kanal: https://www.youtube.com/@DigitalHumanitiesCraft
- Folien: https://chpollin.github.io/GM-DH
- Blog: https://dhcraft.org/excellence/blog
- Zotero-Bibliothek: https://www.zotero.org/groups/5319178/agki-dh
- Patreon: https://www.patreon.com/c/DigitalHumanitiesCraft

Was du auf der Website liest, kann neuer sein als dieses Skriptum. In der Zotero-Bibliothek, einer gemeinsamen Literaturverwaltung, liegen die Texte, auf die sich das Material stützt.

### Claude Code starten

[Zur Folie „Claude Code in VS Code“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_309)

Anders als ein Chatbot setzt Claude Code selbst um, was es vorschlägt. Es arbeitet in einem Ordner, liest dort Dateien, legt neue an, ändert sie und führt Befehle aus. Ein Chatbot wie claude.ai antwortet dir dagegen nur im Gespräch, und was er vorschlägt, setzt du selbst um. Sollen in deiner Dienstplanliste doppelte Einträge gefunden werden, schreibt Claude ein kleines Programm, führt es aus und zeigt dir das Ergebnis, das du dann in der Datei nachprüfst.

In der Academy haben wir mit Claude Code in VS Code auf dem eigenen Computer gearbeitet, weil du dort jeden Schritt des Agents mitverfolgen kannst.

**Meine Empfehlung für die Arbeit danach: Arbeite mit Claude Code in der Cloud. Du startest es in der Claude Desktop App oder direkt im Browser unter claude.ai/code. Der Agent arbeitet dann in einer abgeschotteten Umgebung und kommt an deinen Computer und deine Laufwerke gar nicht heran.**

#### Mit Claude Code in der Cloud arbeiten

In der Cloud läuft deine *Session*, also dein zusammenhängendes Arbeitsgespräch mit Claude Code samt Verlauf, auf Servern von Anthropic. Dafür sprechen drei Gründe:

1. Im Browser genügt die Adresse claude.ai/code.
2. Die Session läuft weiter, wenn du das Fenster schließt, und du kannst später von einem anderen Gerät aus nachsehen.[^k1-1]
3. Die Grenze ist eingebaut. Befehle und Dateiänderungen laufen in einer abgeschotteten Umgebung, die Anthropic verwaltet.[^k1-2]

So startest du eine Cloud-Session:

1. Öffne im Browser claude.ai/code und meld dich mit deinem Konto bei Claude an. Alternativ öffnest du in der Claude Desktop App den Bereich „Code“ und wählst unter dem Eingabefeld eine Umgebung unter „Cloud“.
2. Verbinde beim ersten Mal dein GitHub-Konto. GitHub ist ein Dienst, der Repositories im Netz bereitstellt, und ein Repository ist ein Projektordner, dessen Fassungen das Programm Git festhält. Die Seite schickt dich zu GitHub, wo du die Verbindung bestätigst. Für ein privates Repository installierst du dabei die Claude GitHub App, über die Claude auf dieses Repository zugreift.[^k1-3]
3. Wähl unter dem Eingabefeld ein Repository.
4. Wähl den Permission Mode, also was Claude ohne Rückfrage tun darf. In der Cloud stehen „Auto“, „Accept edits“ und „Plan“ zur Auswahl.
5. Beschreib deine Aufgabe und schick sie ab.
6. Sieh zwischendurch nach, wie weit Claude ist, im Browser, in der Desktop App oder in der Claude-App auf dem Telefon.
7. Sieh dir am Ende die Änderungen an. Claude zeigt dir, welche Zeilen dazugekommen und welche weggefallen sind. Übernommen werden sie über einen *Pull Request*, einen Änderungsvorschlag bei GitHub, den du dort ansiehst und annimmst.[^k1-4]

Dabei gelten zwei Einschränkungen:

- Für ein Projekt, an dem du weiterarbeitest, braucht eine Cloud-Session ein Repository bei GitHub.[^k1-5] Hast du noch keines, arbeitest du lokal.
- Ins Repository kommen nur erfundene oder sicher veröffentlichte Daten, denn es liegt bei GitHub, und was Claude daraus liest, geht an Anthropic.

#### Lokal arbeiten und den Zugriff begrenzen

Arbeitet Claude Code lokal auf deinem Computer, legst du selbst fest, wie weit es reicht. Beim Zugriff eines Agents lassen sich drei Stufen unterscheiden, kein Zugriff, Projektordner und weitreichend. Eine Cloud-Session liegt auf der Stufe Projektordner, denn sie erreicht nur die Repositories, die du ihr gibst.

Claude Code in VS Code liegt ohne weitere Einstellungen auf der Stufe „weitreichend“. Es arbeitet zwar vom geöffneten Ordner aus, liest aber auch Dateien außerhalb davon, und Lesebefehle im Terminal laufen in jedem Permission Mode ohne Rückfrage. Schon Lesen ist sensibel. Auf dieser Stufe gilt deshalb, den Zugriff zu reduzieren und keine pauschale Freigabe zu geben.

Du bittest Claude etwa, die Daten für deinen Dienstplan zusammenzusuchen. Auf der Suche öffnet es eine Datei im Nachbarordner, in der die Krankenstände der Abteilung stehen. Es ändert nichts daran, trotzdem ist ihr Inhalt an den Anbieter des LLM gegangen, denn alles, was Claude liest, wird dem LLM vorgelegt. Deshalb begrenzt du zuerst den Arbeitsordner technisch und stellst Claude erst danach die erste Aufgabe.

#### Terminal, VS Code und die Extension

Claude Code lässt sich auf mehreren Wegen bedienen, am einfachsten im Terminal, einem Fenster, in dem du dem Computer Befehle als Text eintippst. Dort läuft Claude Code als CLI, kurz für *Command Line Interface*, also als Programm, das du über getippte Befehle bedienst. Für den Anfang genügen drei Befehle:

- `claude` startet Claude Code im aktuellen Ordner.
- `claude --version` zeigt die installierte Version.
- `claude update` aktualisiert Claude Code.

Bequemer ist ein Editor, ein Programm, das dir Ordner und Dateien anzeigt und Textdateien bearbeiten lässt. Visual Studio Code (VS Code) ist ein kostenloser Editor von Microsoft. Mit der Claude Code Extension, einem Zusatzpaket für VS Code, siehst du Ordner, Dateien und das Gespräch mit Claude in einem Fenster.

### Desktop App und Cloud im Vergleich

[Zur Folie „Claude Code Desktop App und in der Cloud“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_339)

Außerhalb von VS Code kannst du Claude Code lokal in der Desktop App oder in der Cloud laufen lassen. Im Bereich Code der Claude Desktop App läuft es mit der Umgebung „Local“ auf deinem Computer, mit direktem Zugriff auf deinen Ordner. Dort arbeitet derselbe Agent wie in VS Code und reicht so weit, wie du ihn begrenzt.[^k1-6]

Eine Cloud-Session arbeitet dagegen in einer abgeschotteten Umgebung und reicht nur so weit wie das GitHub-Repository der Session. Willst du etwa die Projektwebsite deiner Abteilung überarbeiten lassen, eignet sich eine Cloud-Session, und das Laufwerk mit den Personalunterlagen bleibt außer Reichweite.

### Wer entscheidet, was ein Agent darf

[Zur Folie „AI Governance“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.gv_gov2)

Bevor ein Agent mit Daten arbeitet, klärt **AI Governance**, wer über den Einsatz von AI entscheidet, welche Regeln gelten und wie ihre Einhaltung überprüft wird. Governance bedeutet Steuerung und Aufsicht. Ob du den Dienstplan mit den Namen deiner Kolleginnen in einen Chatbot kopieren darfst, ist eine solche Frage. Die Antwort gibt meist keine einzelne Person, sie folgt aus den Regeln deiner Hochschule, etwa zum Datenschutz.

AI Governance beantwortet diese Fragen:

- Sichtbarkeit: Wohin fließen Daten, welche Werkzeuge nutzt ein AI Agent?
- Einstufung: Wie sensibel sind die Daten?
- Rechtsraum: Wo werden Daten verarbeitet, wo läuft das LLM?
- Zugriff: Wer sieht welche Daten, was darf der Agent ohne Freigabe?
- Nachweis: Sind Datenflüsse und Tool-Aufrufe protokolliert?

Ein Tool-Aufruf ist ein einzelner Einsatz eines Werkzeugs durch den Agent, etwa eine Websuche oder das Öffnen einer Datei. Protokolliert heißt, dass festgehalten wird, welcher Aufruf wann geschah. Für den Dienstplan weißt du dann, ob Claude im Web gesucht hat und welche Dateien es geöffnet hat.

Wie viel du einem Agent erlaubst, hängt von zwei Dingen ab, worauf er zugreifen kann und wie selbstständig er handelt:

| Zugriff ↓ Autonomie → | beraten | assistiert handeln | autonom handeln |
|---|---|---|---|
| kein Zugriff | Geringeres Aktionsrisiko | Ausführung beim Menschen | Auf Inhalte begrenzt |
| Projektordner | Leserechte prüfen | Konkrete Änderungen freigeben | Nur kontrolliert |
| weitreichend | Schon Lesen ist sensibel | Zugriff reduzieren | Keine pauschale Freigabe |

Autonomie heißt, wie viel der Agent ohne deine Freigabe tut. Beim Beraten schlägt er nur vor, beim assistierten Handeln handelt er und du gibst seine Schritte frei, beim autonomen Handeln handelt er selbst.

Ohne Zugriff auf deine Dateien, etwa als Chatbot, in den du Text kopierst, kann ein Agent an deinen Dateien nichts anrichten, deshalb ist das Aktionsrisiko geringer. Was geschehen soll, führst du selbst aus, und handelt er autonom, bleibt sein Handeln auf die Inhalte begrenzt, die er erzeugt. Offen bleibt hier vor allem, wie vertraulich das ist, was du hineinkopierst.

Arbeitet ein Agent in einem Projektordner, etwa Claude Code in einem begrenzten Arbeitsordner oder in einer Cloud-Session, prüfst du schon beim Beraten, was er in diesem Ordner lesen darf. Handelt er assistiert, gibst du konkrete Änderungen frei. Handelt er autonom, dann nur kontrolliert, also mit technischen Grenzen und mit einer Prüfung seiner Ergebnisse.

Hat ein Agent weitreichenden Zugriff auf Dateien, E-Mail oder Dienste, ist schon das Lesen sensibel. Du reduzierst dann den Zugriff und gibst nichts pauschal frei.

Das konkrete Risiko hängt außerdem von Aufgabe, Daten und Schutzmaßnahmen ab. Ein Dienstplan mit erfundenen Namen ist auf derselben Stufe harmloser als einer mit echten.

### Die Oberfläche von Claude Code lesen

[Zur Folie „Claude Code in der Claude Desktop App“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_422)

An den Bedienelementen von Claude Code in der Desktop App siehst du, woraus ein AI Agent besteht.

Den Ablauf aus dem Einstieg, in dem das LLM eine Aktion anfordert und Claude Code sie ausführt, nennt man **Agentenschleife**. In der Oberfläche siehst du jeden Durchlauf als Werkzeugaufruf im Verlauf. Soll Claude einen Ordner zusammenfassen, stehen dort nacheinander das Auflisten der Dateien, das Lesen einzelner Dateien und am Ende die Antwort.

In der Oberfläche von Claude Code siehst du:

- den Verlauf mit allen **Werkzeugaufrufen**. Manche Werkzeuge, etwa die Websuche, führt der Anbieter auf seinen eigenen Servern aus.
- **Slash Commands**, also Befehle an Claude Code selbst, die mit einem Schrägstrich beginnen. `/context` zeigt zum Beispiel, wie voll das Context Window ist.
- **MCP** und **Connectors**, über die Claude externe Dienste erreicht, etwa den Kalender, in dem die Dienste deiner Abteilung stehen. MCP steht für Model Context Protocol, einen Standard für solche Anbindungen.
- **Plugins**, also fertige Pakete, die Claude Code um Befehle, Arbeitsabläufe oder Anbindungen erweitern.
- die **Modellwahl**, etwa Opus 5.5, die bestimmt, welches LLM arbeitet.
- den **Effort**, der festlegt, wie gründlich das LLM vor seiner Antwort durchdenkt, was zu tun ist. Mehr Effort verbraucht mehr von deinem Nutzungskontingent.
- den **Permission Mode**, der festlegt, was Claude ohne Rückfrage tun darf.
- die Anzeige von **Usage** und **Context Window**. Sie zeigt, wie viel deines Kontingents verbraucht ist und wie voll das Context Window ist, der begrenzte Arbeitsbereich des LLM.
- dein Abo unter **Subscription**.

Weil jede Aktion des Agents über Claude Code läuft, kann Claude Code sie erlauben, vorher bei dir nachfragen oder sperren. Deshalb lassen sich Grenzen für den Agent direkt in Claude Code festlegen, etwa dass er nur in einem bestimmten Ordner lesen und schreiben darf.

### Was ein AI Harness ist

[Zur Folie „AI Harnesses“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_131)

Ein Werkzeug wie Claude Code besteht aus zwei Teilen, die du auseinanderhältst, wenn du es auswählst oder einschätzt, dem LLM und der Software um es herum. Das LLM kann nur Text erzeugen. Erst der **AI Harness** gibt ihm Werkzeuge, führt die Agentenschleife aus und legt fest, worauf es zugreifen und was es tun darf. Harness ist das englische Wort für das Geschirr eines Zugpferds, das die Kraft des Pferdes nutzbar macht und sie zugleich lenkt.

Ein LLM erzeugt seine Ausgabe nach Wahrscheinlichkeiten, deshalb antwortet schon dasselbe LLM auf dieselbe Aufgabe nicht jedes Mal gleich, und verschiedene LLMs antworten verschieden. Der Harness verändert das Ergebnis zusätzlich, weil er dem LLM Werkzeuge, Anweisungen und Dateien gibt und bestimmte Aktionen zulässt oder sperrt. Wählt deine Hochschule ein solches Werkzeug aus, stellst du deshalb zwei Fragen. Welches LLM arbeitet darin, und was erlaubt ihm der Harness?

Harnesses gibt es von mehreren Anbietern:

- Claude Code: claude.ai/code
- Codex: chatgpt.com/codex
- GitHub Copilot von Microsoft, im Agent Mode von VS Code und als Copilot CLI: github.com/features/copilot
- Antigravity: antigravity.google.com
- Cursor: cursor.com
- Devin Desktop (vormals Windsurf): devin.ai/desktop
- Pi (Open Source): pi.dev
- OpenCode (Open Source): opencode.ai
- Manus: manus.im

Bei den Angeboten mit dem Zusatz Open Source liegt der Programmcode offen. Jede und jeder kann ihn einsehen und so prüfen, was der Harness mit deinen Daten tut.

Ein *Personal AI Agent* arbeitet über längere Zeit für eine Person und wird innerhalb vereinbarter Befugnisse selbst tätig, ohne dass sie ihn jedes Mal neu beauftragt. Auch er läuft in einem AI Harness, der Inhalte aus früheren Gesprächen speichert und dem LLM im nächsten Gespräch wieder vorlegt. Ein solcher Agent könnte etwa jeden Montag den Dienstplan der Woche mit den Urlaubsmeldungen abgleichen und dich auf Lücken hinweisen. Angebote dieser Art sind:

- OpenAI dots: learn.chatgpt.com/docs/dots
- Grok Bot: x.ai/bot
- Claude Duet: claude.com/product/claude-duet
- Hermes Agent (Open Source): hermes-agent.nousresearch.com
- OpenClaw (Open Source): openclaw.ai

### Hands-on 0: Arbeitsordner anlegen und absichern

[Zur Folie „Hands-on 0: Arbeitsordner anlegen und absichern“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.gv_start)

Im ersten Hands-on richtest du einen Arbeitsordner ein, in dem Claude Code frei arbeiten darf, aus dem es aber nicht hinauskommt. Versucht es, eine Datei außerhalb des Ordners zu öffnen oder zu ändern, lehnt Claude Code die Aktion selbst ab, auch wenn das LLM sie anfordert. Der Startordner dafür ist für Windows gebaut und braucht Windows PowerShell 5.1. PowerShell ist das Programm, das unter Windows die Befehle versteht und ausführt, die im Terminal eingetippt werden, sei es von dir oder von Claude Code. Auf jedem Windows-Rechner ist es schon vorhanden. Außerdem brauchst du VS Code mit der Claude Code Extension, ein Claude-Konto mit Abo und eine aktuelle Version von Claude Code, weil ältere Versionen einen Teil der Schutzeinstellungen nicht unterstützen. Wie du alles einrichtest, beschreibt der Foliensatz zur Vorbereitung.

Einen Teil dieser Grenzen setzt ein **Hook** durch, ein kleines Programm, das der Harness bei bestimmten Ereignissen ausführt, etwa vor einer Aktion, und das die Aktion blockieren kann. Der Hook des Startordners ist für Windows geschrieben und unter macOS nicht geprüft. Weil der Startordner jede Aktion sperrt, bei der der Hook scheitert, ist er auf einem Mac so nicht verwendbar.

1. Lad `kursprojekt.zip` herunter, den Startordner für Windows: https://drive.google.com/file/d/1WQIQYHBnzb8-ZrYGi8agcDX8ZxHqBPU1/view
2. Entpack das ZIP an einem Ort, den du wiederfindest, etwa in deinem Benutzerordner. Im Ordner `kursprojekt` liegen dann die Datei `CLAUDE.md` und der Unterordner `.claude`.
3. Öffne `kursprojekt` in VS Code über „Datei > Ordner öffnen“. VS Code öffnet einen neuen Ordner im eingeschränkten Modus und zeigt oben einen Hinweis. Bestätige dort, dass du dem Ordner vertraust, sonst startet die Extension nicht.
4. Öffne Claude Code in der Seitenleiste und meld dich an. Beim ersten Start fragt auch Claude Code, ob du dem Ordner vertraust. Bestätige das ebenfalls.
5. Stell „Opus 5.5 Medium“ ein, also das LLM Claude Opus 5.5 mit Effort medium.
6. Stell unter dem Eingabefeld den Permission Mode „Manual“ ein. Eine neue Session beginnt in „Auto“. Mit „Manual“ fragt Claude, bevor es Dateien ändert oder Befehle ausführt, die du noch nicht freigegeben hast.
7. Gib den folgenden Prompt ein. Er lässt Claude prüfen, ob die drei Schutzdateien des Startordners vorhanden sind und wirken. Lies jede Erklärung, bevor du bestätigst.

```
Verwende den entpackten Startordner mit .claude/hooks/guard.ps1, .claude/settings.json und CLAUDE.md. Fehlt eine Datei, halte an. Erkläre, welche Zugriffe vorgesehen sind. Prüfe mit harmlosen Testdateien je einen erlaubten und einen gesperrten Zugriff.
```

Danach prüfst du:

- Claude hat alle drei Dateien gefunden oder, falls eine fehlte, angehalten.
- Die Erklärung nennt den Arbeitsordner als freien Arbeitsbereich und die Websuche als erlaubt. Gesperrt sind Dateien außerhalb des Ordners, Connectors (MCP) und der Ordner `.claude`.
- Der erlaubte Testzugriff hat funktioniert.
- Der gesperrte Testzugriff wurde tatsächlich abgewiesen, und Claude hat erklärt, was gesperrt wurde und warum.

### Die Anweisungsdatei CLAUDE.md

[Zur Folie „CLAUDE.md“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_586)

Im Startordner liegen zwei Dateien, die Claude Code Grenzen setzen. Die `CLAUDE.md` ist ein Text, den Claude Code zu Beginn jeder Session liest und dem das LLM meistens folgt. Die Datei `.claude/settings.json` enthält Einstellungen, die der Harness vor jeder Aktion anwendet, gleichgültig, was das LLM anfordert. Die `CLAUDE.md` des Startordners beginnt so:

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

Die `CLAUDE.md` legt fest, welche Rolle Claude hat, wo das Projektwissen liegt, wie mit Daten umzugehen ist und was im Ordner gilt. Das Projektwissen ist nach Promptotyping geordnet, der Arbeitspraxis dieses Skriptums, in der du zuerst aufschreibst, was du über Aufgabe und Daten weißt, bevor ein Agent daraus etwas baut. Dafür gibt es vier Textdateien. `project.md` beschreibt Fall und Ziel, `data.md` die Daten, `specification.md` Anforderungen und Prüffälle und `journal.md` den Stand der Arbeit.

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

- Die beiden `block…`-Einträge verhindern in jedem Permission Mode, dass die Dateiwerkzeuge von Claude Code außerhalb des Arbeitsordners lesen oder schreiben. Unter Windows gilt das für beide nur bei den Dateiwerkzeugen, Terminalbefehle prüft deshalb der Hook. Die Schreibsperre schützt außerdem die Einstellungsdateien von Claude Code selbst, auch innerhalb des Ordners.
- `deny` sperrt alle Werkzeuge der Connectors (`mcp__*`) und jede Änderung im Ordner `.claude`. So kann Claude die eigene Absicherung nicht ohne Weiteres umschreiben.
- `enableAllProjectMcpServers` auf `false` verhindert, dass sich Connectors automatisch einschalten.
- Unter `hooks` läuft vor jedem Werkzeugaufruf das Skript `guard.ps1`. Es weist Dateipfade und Terminalbefehle ab, die aus dem Ordner hinausführen.
- `onFailure` auf `block` sorgt dafür, dass eine Aktion blockiert wird, wenn der Hook selbst scheitert, und `timeout` begrenzt seine Laufzeit auf 30 Sekunden.

Eine Regel in der `CLAUDE.md` wirkt als Kontext. Das LLM richtet seine Ausgabe meistens nach ihr, aber nicht immer, weil es diese Ausgabe nach Wahrscheinlichkeiten erzeugt. Außerdem kann ein Text, den Claude liest, Anweisungen enthalten, die der Regel widersprechen. Was immer gelten muss, setzen deshalb Einstellungen und Hook vor jeder Aktion technisch durch, gleichgültig, was das LLM anfordert.

Der Hook prüft nur, was im Befehl ausdrücklich steht, und hat deshalb Grenzen. Schreibt Claude ein Programm, das sich den Weg zu einer Datei erst beim Ablauf zusammenbaut, erfasst der Hook diesen Weg nicht. Über die erlaubte Websuche können Inhalte ins Web gelangen, und alles Gelesene geht ohnehin an den Anbieter des LLM. Die Absicherung begrenzt also Versehen in einem Übungsordner. Während der Entwicklung liegen im Ordner deshalb nur erfundene Daten oder Daten, die sicher schon veröffentlicht sind und deren Lizenz die Nutzung erlaubt, etwa die Kennzahlen der Wissensbilanz auf der Website deiner Hochschule.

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

Die Befehle, die der Agent im Terminal ausführt, laufen unter Windows ohne die eingebaute Sandbox von Claude Code, einen abgegrenzten Bereich, aus dem Befehle nicht hinausreichen, und im Arbeitsordner begrenzen deshalb Einstellungen und Hook ihren Zugriff, so weit sie reichen.

Der Permission Mode bestimmt also die Autonomie, wie selbstständig Claude handelt. Den Zugriff bestimmen Arbeitsordner, Einstellungen und Hook.

## 2. Der eigene Anwendungsfall

Nach diesem Kapitel hast du deinen eigenen Use Case in den Arbeitsordner gebracht und ihn dir von Claude zurückerklären lassen. Ein *Use Case* ist die Aufgabe aus deiner Arbeit, für die du ein Werkzeug bauen lässt. Du weißt, wie du das Geklärte in Wissensdokumenten sicherst, damit eine spätere *Session* darauf aufbauen kann.

### Arbeitsregeln für die Hands-ons

[Zur Folie „So arbeiten wir diese Woche“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_500)

In den Hands-ons baust du Schritt für Schritt deinen eigenen Use Case auf, mit Promptotyping, einer Arbeitspraxis, in der du zuerst aufschreibst, was du über Aufgabe und Daten weißt, etwa über deine Excel-Liste mit dem Dienstplan, bevor ein Agent daraus etwas baut und du es prüfst.

Für alle Hands-ons gilt:

- Arbeite immer in deinem Ordner `kursprojekt`.
- Arbeite mit Beispieldaten oder erfundenen Daten, nicht mit echten oder sensiblen.
- Lies mit, was Claude tut, bevor du etwas bestätigst.

Die Sperren des Startordners gelten nur im Ordner `kursprojekt`, außerhalb davon reicht Claude weiter. Weil auch diese Sperren Grenzen haben, nimmst du während der Entwicklung erfundene oder sicher schon veröffentlichte Daten, deren Lizenz die Nutzung erlaubt. Echte, unveröffentlichte Daten kommen erst beim Testen des fertigen Werkzeugs dazu, und dann in einem eigenen Ordner, in dem Claude Code nicht arbeitet. Wer mitliest, kann einen unpassenden Schritt vor der Bestätigung noch abbrechen. Frag nach, sobald dir etwas unklar ist, auch bei Claude selbst.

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
