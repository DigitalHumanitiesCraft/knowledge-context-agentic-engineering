---
title: "Skriptum AI Academy 2026"
workshop: 2026-11-23-vetmed-ai-academy
created: 2026-11-28
updated: 2026-11-28
language: de
authors: [Christopher Pollin]
generated-with: Claude Code (Claude Fable 5.2, Schreibagenten Claude Opus 5.5)
status: superseded
superseded-by: lecture-notes.md
---

# Skriptum AI Academy 2026

Begleittext zum Wochendeck der AI Academy vom 23. bis 27. November 2026. Die fünf Tageskapitel folgen dem Kurs. Im Anhang findest du das Glossar und das Promptverzeichnis. Arbeitsfassung zur fachlichen Durchsicht, 28. November 2026.

## 0 Einstieg

Dieses Skriptum begleitet die Folien der AI Academy. Jede Überschrift heißt wie die Folie, zu der sie gehört. Auf der Folie stehen Begriff und Bild, hier liest du nach, wie die Schritte zusammenhängen und was du bei jedem tust. Du kannst es neben den Folien lesen oder einen einzelnen Schritt nachschlagen, wenn du an deinem Werkzeug weiterarbeitest.

In der Woche hast du einen Anwendungsfall aus deiner eigenen Arbeit mit Claude Code umgesetzt. Gearbeitet hast du nach Promptotyping, einer Arbeitspraxis, bei der du zuerst aufschreibst, was du über deine Aufgabe und deine Daten weißt, und ein AI Agent daraus einen Prototyp baut, den du prüfst. Dabei galt durchgehend die Regel, dass im Arbeitsordner nur Beispieldaten oder erfundene Daten liegen.

### Lernziele

Nach der Woche kannst du

*AI Literacy*

- die Zugriffsrechte eines AI Harness (Claude Code) festlegen
- die Eignung von LLMs (Large Language Models) für eine Aufgabe begründet einschätzen
- Aufgaben und Hintergrundwissen für LLMs strukturiert beschreiben
- vertrauliche Daten in der Arbeit mit LLMs schützen

*Agentic Engineering*

- einen eigenen Anwendungsfall schrittweise mit Claude Code umsetzen
- die Ergebnisse von Claude Code nachvollziehen und gezielt verbessern lassen
- Prüffälle für den eigenen Fall formulieren und anwenden
- die eigene Arbeit nachnutzbar dokumentieren

### Kriterien für die Use Cases

Fünf Fragen haben dich durch die Woche begleitet, und du kannst sie dir bei jedem neuen Vorhaben wieder stellen. Die ersten drei klärst du, bevor ein Agent etwas baut, die beiden letzten beantwortest du am Prototyp.

1. Lassen sich deine Daten mit Code verarbeiten, oder braucht das Werkzeug selbst ein LLM?
2. Sind Aufgabe und Fachwissen so beschrieben, dass ein Agent damit arbeiten kann?
3. Sind Zugriffe und vertrauliche Daten abgesichert?
4. Läuft ein erster Prototyp, und kannst du prüfen, ob er richtig ist?
5. Kannst du oder jemand anderes nach der Woche weitermachen?

### Materialien

- Website mit allen Materialien: https://dhcraft.org/knowledge-context-agentic-engineering
- Glossar: https://dhcraft.org/knowledge-context-agentic-engineering/glossary.de.html
- Vorlagen, Schutzdateien und das Beispielprojekt zur Dienstplanung: https://github.com/DigitalHumanitiesCraft/ai-academy
- Promptotyping: https://dhcraft.org/Promptotyping
- Promptotyping-Skill: https://github.com/DigitalHumanitiesCraft/promptotyping-skill
- Video-Playlist: https://www.youtube.com/playlist?list=PLaHADNRco7n3GKVUD8mAc36pXQ5pnJQVL
- Claude Desktop: https://claude.com/de/download

## 1 Tag 1: Einrichten, absichern und LLMs verstehen

Am ersten Tag hast du Claude Code eingerichtet, deinen Arbeitsordner `ai-academy` abgesichert und Claude deinen Use Case in eigenen Worten erklären lassen. Dazwischen ging es um AI Governance und Permission Modes und darum, wie Large Language Models (LLMs) funktionieren, was ihre Nutzung kostet und wo ihre Grenzen liegen. Zum Abschluss hast du eine erste Webrecherche zu deinem Use Case gestartet.

### Claude Code in VS Code

Claude Code ist der AI Harness, mit dem du die ganze Woche arbeitest, und es gibt ihn in mehreren Oberflächen (Anthropic 2026, Claude Code overview). Die ursprüngliche Form ist die Claude Code CLI, ein Programm für das Terminal, also das Fenster, in dem du dem Computer Befehle als Text eintippst. Für den Anfang genügen dort drei Befehle:

- **claude** startet Claude Code im aktuellen Ordner.
- **claude --version** zeigt die installierte Version.
- **claude update** aktualisiert Claude Code.

In der Academy hast du Claude Code meist in Visual Studio Code (VS Code) genutzt, einem kostenlosen Code-Editor von Microsoft, den die Claude Code Extension um ein Claude-Fenster in der Seitenleiste ergänzt (Anthropic 2026, Use Claude Code in VS Code). So siehst du Ordner, Dateien und das Gespräch in einem Fenster und kannst jede Datei, die Claude anlegt oder ändert, gleich daneben öffnen.

### Claude Code Desktop App und in der Cloud

In der Claude Desktop App, dem Programm von Anthropic für Chat und Code, läuft Claude Code im Bereich Code lokal und hat direkten Zugriff auf den Ordner, den du ihm gibst (Anthropic 2026, Use Claude Code Desktop). Eine Cloud-Session läuft auf Servern von Anthropic und arbeitet weiter, wenn du den Laptop zuklappst (Anthropic 2026, Use Claude Code in the cloud). Sie arbeitet in einer eigenen, abgeschotteten Umgebung mit einem GitHub-Repository und kommt an deinen Computer nicht heran. Lokal reicht der Zugriff eines AI Agent deshalb so weit, wie du ihn begrenzt, in der Cloud nur so weit wie das Repository, das du der Session gibst.

### AI Governance nach Zugriff und Autonomie

AI Governance legt fest, wer über den Einsatz von AI entscheidet, welche Regeln gelten und wie ihre Einhaltung überprüft wird (IEEE SA 2026). Für die Arbeit mit einem AI Agent ergeben sich daraus Fragen, die du für deinen eigenen Use Case beantwortest (IBM Technology 2026, um Fragen zu AI Agents ergänzt):

- **Sichtbarkeit**: Wohin fließen Daten, welche Werkzeuge nutzt ein AI Agent?
- **Einstufung**: Wie sensibel sind die Daten?
- **Rechtsraum**: Wo werden Daten verarbeitet, wo läuft das LLM?
- **Zugriff**: Wer sieht welche Daten, was darf der Agent ohne Freigabe?
- **Nachweis**: Sind Datenflüsse und Tool-Aufrufe protokolliert?

Für den Kurs betrachten wir zwei Fragen gemeinsam. Auf welche Ressourcen darf ein Agent zugreifen? Welche Schritte darf er ohne Rückfrage ausführen? Der NIST-Workshop zu Agentenwerkzeugen behandelt Zugriff und Autonomie als eigenständige Gesichtspunkte (NIST 2025). Das konkrete Risiko hängt auch von Aufgabe, Daten und Schutzmaßnahmen ab.

| Zugriff ↓ Autonomie → | beraten | assistiert handeln | autonom handeln |
|---|---|---|---|
| kein Zugriff | Geringeres Aktionsrisiko | Ausführung beim Menschen | Auf Inhalte begrenzt |
| Projektordner | Leserechte prüfen | Konkrete Änderungen freigeben | Nur kontrolliert |
| weitreichend | Schon Lesen ist sensibel | Zugriff reduzieren | Keine pauschale Freigabe |

Ohne Zugriff erhält der Agent nur die Inhalte, die du ihm übergibst. Ein beratender Chat hat deshalb ein geringeres Aktionsrisiko, aber die Vertraulichkeit dessen, was du hineinkopierst, bleibt eine Frage. Mit Zugriff auf einen Projektordner, wie in der Academy, müssen schon die Leserechte passen, und Änderungen gibst du einzeln frei oder lässt sie nur unter Kontrolle automatisch laufen. Bei weitreichendem Zugriff auf Dateien, E-Mail oder Dienste kann bereits das Lesen sensible Informationen offenlegen, weshalb der Zugriff zuerst auf das reduziert wird, was der Auftrag braucht.

Eine Regel, die in einem Dokument steht, reicht für den Zugriff nicht aus. Das LLM befolgt sie meistens, aber seine Ausgabe bleibt probabilistisch, und ein gelesener Text kann Anweisungen enthalten, die der Regel widersprechen. Was immer gelten muss, setzt deshalb der Harness über Einstellungen und Hooks technisch durch, die vor jeder Aktion greifen, gleichgültig, was das LLM vorschlägt. Hands-on 0 zeigt das an deinem Arbeitsordner.

### Claude Code in der Claude Desktop App

Ein AI Harness ist das Programm zwischen einem LLM und seiner Umgebung. Er führt die Agentenschleife aus, stellt Kontext und Werkzeuge bereit und setzt Zugriffs- und Handlungsrechte durch (Zhong und Zhu 2026). Ein AI Agent ist ein System, in dem ein LLM für ein vorgegebenes Ziel schrittweise die nächsten Aktionen auswählt, sie über Werkzeuge ausführen lässt und die Ergebnisse bei der nächsten Entscheidung berücksichtigt. Die Oberfläche von Claude Code in der Desktop App macht diese Teile sichtbar, im annotierten Screenshot waren folgende Stellen markiert (Stand November 2026):

- **Tool Use** erscheint im Verlauf als Liste der Werkzeugaufrufe. Ein Tool Call ist ein Werkzeugaufruf, also eine vom LLM formulierte Anforderung, ein benanntes Werkzeug mit bestimmten Angaben auszuführen. Bei einem lokalen Werkzeug führt die Anwendung den Aufruf aus, bei einem anbieterseitigen Werkzeug geschieht das beim Anbieter. Das Ergebnis steht dem LLM im nächsten Schritt zur Verfügung.
- **Slash Commands** sind Befehle an den Harness selbst, etwa `/context`.
- **MCP, Connectors, Plugins** binden externe Dienste und Erweiterungen an.
- **Modellwahl** bestimmt, welches LLM arbeitet, in der Academy Opus 5.5.
- **Effort/Reasoning** steuert, wie viel Verarbeitungsaufwand das LLM vor der Antwort betreibt, in der Academy low oder medium. Mehr Effort kostet mehr Tokens und garantiert kein richtiges Ergebnis.
- **Permission Mode** legt fest, was ohne deine Freigabe geschieht, im Screenshot Auto.
- **Usage & Context Window** zeigen, wie viel von deinem Nutzungskontingent und vom Context Window verbraucht ist.
- **Subscription** zeigt das Abo, über das du Claude nutzt.

### AI Harnesses und Personal AI Agents

Weil der Harness entscheidet, was das LLM vorgelegt bekommt und was der Agent tun darf, kann dasselbe LLM in zwei Harnesses zu unterschiedlichen Ergebnissen kommen. Beispiele für AI Harnesses (Stand November 2026):

- Claude Code: claude.ai/code
- Codex: chatgpt.com/codex
- Antigravity: antigravity.google.com
- Cursor: cursor.com
- Devin Desktop (vormals Windsurf): devin.ai/desktop
- Pi (Open Source): pi.dev
- OpenCode (Open Source): opencode.ai
- Manus: manus.im

Ein Personal AI Agent behält über einzelne Gespräche hinweg Kontext, betreut längerfristig Aufgaben einer Person und wird innerhalb vereinbarter Befugnisse selbstständig tätig. Diese Arbeitsdefinition lehnt sich an Wu et al. (2026) an. Seine technische Arbeitsumgebung ist ein AI Harness, die beiden Begriffe beschreiben also verschiedene Ebenen, der Harness die technische Ausführung und Kontrolle, der Personal AI Agent die dauerhafte Betreuung einer Person. Beispiele für Personal AI Agents (Stand November 2026):

- OpenAI dots: learn.chatgpt.com/docs/dots
- Grok Bot: x.ai/bot
- Claude Duet: claude.com/product/claude-duet
- Hermes Agent (Open Source): hermes-agent.nousresearch.com
- OpenClaw (Open Source): openclaw.ai

### Hands-on 0: Arbeitsordner anlegen und absichern

Für die Academy richtest du unter Windows einen eigenen Übungsordner mit erfundenen Daten ein. Der bereitgestellte Hook begrenzt viele Datei- und Terminalzugriffe. Er ersetzt keine Isolation durch das Betriebssystem. Die Konfiguration setzt `powershell.exe` voraus. Unter macOS brauchst du einen separat geprüften Hook. Unter Windows lädt Claude Code die Dateien aus dem Academy-Repository in den Übungsordner (Digital Humanities Craft 2026).

1. Öffne im Explorer Dieser PC > Lokaler Datenträger (C:) > Benutzer > dein User. Am Mac öffnest du im Finder deinen Benutzerordner.
2. Lege dort einen leeren Ordner `ai-academy` an.
3. Zieh den Ordner in das Fenster von VS Code oder wähle Datei > Ordner öffnen. Fragt VS Code, ob du den Autoren vertraust, wähle Ja.
4. Klick links in der Seitenleiste auf das Claude-Symbol und melde dich mit deinem Claude-Konto an.
5. Stelle Opus 5.5 Medium ein.
6. Gib den folgenden Prompt ein und lies jede Erklärung, bevor du bestätigst.

```
Richte diesen Ordner als abgesicherten Arbeitsordner für die AI Academy ein. Lade dazu aus https://github.com/DigitalHumanitiesCraft/ai-academy zuerst den Hook .claude/hooks/guard.ps1, danach .claude/settings.json und CLAUDE.md unverändert in diesen Ordner. Prüfe mit je einem erlaubten und einem verbotenen Beispiel, dass die Sperre wirkt, und sag mir in einfachen Worten, was sie sperrt und was nicht.
```

Der Hook kommt im Prompt zuerst, weil `settings.json` ihn einschaltet und der Ordner `.claude` danach für Änderungen gesperrt ist. Nach dem Einrichten liegen zwei Arten von Dateien in deinem Ordner. `.claude/settings.json` ist eine Einstellung, die der Harness vor jeder Aktion anwendet:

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

- **blockReadsOutsideWorkingDirectories** und **blockWritesOutsideWorkingDirectories** verhindern, dass die Dateiwerkzeuge von Claude Code außerhalb des Arbeitsordners lesen oder schreiben.
- **deny** sperrt alle Konnektor-Werkzeuge (`mcp__*`) und jede Änderung im Ordner `.claude`, sodass Claude seine eigene Absicherung nicht umschreiben kann.
- **enableAllProjectMcpServers** verhindert mit `false`, dass Konnektoren automatisch eingeschaltet werden.
- **hooks** lässt vor jedem Werkzeugaufruf das Skript `guard.ps1` in PowerShell laufen. Es weist Dateipfade und Terminalbefehle ab, die aus dem Ordner hinausführen, auch über Umwege wie `..`, `~` oder Netzwerkpfade.
- **onFailure** blockiert eine Aktion, wenn der Hook selbst scheitert, und **timeout** begrenzt seine Laufzeit auf 30 Sekunden.

Die `CLAUDE.md` ist dagegen Text, den Claude zu Beginn jeder Sitzung liest. Sie legt die Rolle von Claude, den Ort des Projektwissens, den Umgang mit Daten und die Grenzen des Ordners fest:

```markdown
# Arbeitsordner für die AI Academy
Du arbeitest in einem Workshop der AI Academy. Dieser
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

Der Satz zu den Daten gilt unabhängig von jeder Sperre, denn alles, was Claude liest, geht an den Anbieter des LLM. Die Sperren beschreibt die CLAUDE.md nur und bittet Claude, keinen Umweg zu suchen. Durchgesetzt werden sie von `settings.json` und Hook, auch wenn das LLM einmal etwas anderes vorschlägt.

Beim Ausführen achtest du auf Folgendes:

- Lies, was Claude vor jeder Bestätigung erklärt, und prüf am Ende, ob das verbotene Beispiel tatsächlich abgewiesen wurde.
- Der Hook liest Terminalbefehle als Text. Ein Skript, das einen Pfad erst beim Ausführen zusammensetzt, sieht er nicht, und Inhalte aus dem Ordner können weiterhin ins Web gelangen. Die Absicherung dient dem Unterricht. Eine Isolation des Rechners leistet sie nicht, denn unter nativem Windows hat Claude Code keine Sandbox des Betriebssystems. Für den Mac braucht es einen eigenen Hook.

### Permission Modes und Autonomie in Claude Code

Ein AI Agent führt viele Schritte hintereinander aus, und nicht jeden davon willst du einzeln freigeben. Der Permission Mode legt fest, welche Aktionen Claude Code ohne deine Zustimmung ausführen darf (Anthropic 2026, Permission Modes). Je weiter unten ein Modus in der folgenden Liste steht, desto seltener wirst du gefragt und desto wichtiger werden die Grenzen, die unabhängig vom Modus gelten (Stand November 2026).

- **Plan** erkundet das Projekt und plant die Umsetzung, bevor etwas geändert wird.
- **Manual** fragt vor jeder Aktion, die noch nicht freigegeben ist.
- **Accept edits** erlaubt Dateiänderungen und bestimmte Dateisystembefehle ohne Rückfrage.
- **Auto** genehmigt viele Aktionen selbst. Ein Klassifikator prüft weitere Aktionen und kann sie blockieren.
- **Bypass** überspringt die meisten Freigabeprüfungen und gehört nur in eine isolierte Umgebung.

In jedem Modus blockieren Deny-Regeln und Hooks bestimmte Aktionen, gleichgültig, was der Modus erlauben würde. Eine Sandbox begrenzt zusätzlich, auf welche Dateien und Netzwerkadressen Shell-Befehle zugreifen können. Unter nativem Windows ist die eingebaute Sandbox von Claude Code nicht verfügbar, dort läuft sie nur über WSL2, das Windows-Subsystem für Linux, weshalb in der Academy Ordnergrenze und Hook diese Aufgabe übernommen haben.

### So arbeiten wir diese Woche

Die Hands-ons bauen Schritt für Schritt deinen eigenen Use Case auf und folgen Promptotyping, einer Arbeitspraxis, die du im Lauf der Woche kennenlernst. Für die ganze Woche galten Vereinbarungen, die vor allem deine Daten und deinen Überblick schützen:

- Arbeite immer in deinem Ordner `ai-academy`.
- Arbeite mit Beispieldaten oder erfundenen Daten, nicht mit echten oder sensiblen.
- Lies mit, was Claude tut, bevor du etwas bestätigst.
- Melde dich bei Fragen und Anmerkungen jederzeit.
- Wir haben genug Zeit. Lieber eine Frage zu viel als eine zu wenig.

### Hands-on 1: Claude erklärt dir deinen Use Case

Bevor Claude etwas baut, gibst du ihm deinen One-Pager und Beispieldaten und lässt dir den Use Case in eigenen Worten zurückerklären. Was Claude missversteht oder vermisst, zeigt dir, was in deiner Beschreibung noch fehlt. Das geklärte Ergebnis hältst du in der CLAUDE.md fest, damit jede spätere Sitzung davon ausgeht.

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

Ein One-Pager beschreibt auf einer Seite Zielgruppe, Daten, ein erstes brauchbares Ergebnis und offene Punkte, wie das Beispiel zur Pferdeklinik zeigt:

```
Lehrvideos zum sicheren Umgang mit Pferden
Ich unterrichte an der Pferdeklinik unserer Universität. Viele Lehrinhalte liegen bei uns nur als lange Texte vor, die Studierende womöglich gar nicht lesen. Beim Umgang mit Pferden kommt es aber auf Positionen an, und gefährliche Positionen lassen sich für ein Foto nicht gefahrlos nachstellen. Ich möchte deshalb jeweils eine Regel als programmierte Szene im Browser zeigen, etwa wo man beim Führen steht und wo hinter dem Pferd der Schlagbereich liegt. Die Szenen sollen als statische Website in Moodle laufen und sich an Studierende richten. Ein LLM hilft beim Entwickeln, aus einem Lehrtext Regeln abzuleiten, die jeweils auf ihre Textstelle verweisen. Grundlage sind vorerst drei öffentliche Sicherheitsmerkblätter, deren Regeln auf Deutsch zusammengefasst sind. Lehrtexte der Klinik kommen erst dazu, wenn Herkunft, Rechte und Einstufung geklärt sind. Ein erstes brauchbares Ergebnis ist eine Lektion zum sicheren Umgang am Boden, in der jeder Schritt Regel, Grund und Quelle nennt und Bodenzonen zeigen, ob die Person an der Schulter, vor oder hinter dem Pferd steht. Offen sind das Lernziel, die verbindliche Reihenfolge und die Größe der Zonen, weil die Quellen keine Abstände nennen. Für die Veröffentlichung braucht es zudem eine Freigabe der Universität. Bis die verantwortliche Lehrperson die Lektion geprüft hat, gilt sie als nicht fachlich geprüft.
```

Worauf du beim Ausführen achtest:

- Baut Claude trotz „Setz noch nichts um.“ schon etwas, sag ihm, dass es aufhören soll.
- Wo die Erklärung von Claude von deiner Absicht abweicht, liegt oft eine Lücke im One-Pager.
- Prüf nach Prompt 2, dass der Rest der CLAUDE.md, insbesondere der Abschnitt zu den Grenzen, unverändert ist.

### Wissen sichern

Was in einer Sitzung geklärt wurde, steht zunächst nur im Gesprächsverlauf. Eine neue Sitzung kennt diesen Verlauf nicht, und beim Zusammenfassen können Details verloren gehen. Deshalb lässt du Claude das Gelernte in Wissensdokumente im Ordner `knowledge/` überführen, die du und jede neue Sitzung lesen können. Die Fragen dazu kannst du als Prompts verwenden:

```
Was haben wir alles gelernt? Liste und begründe. Wie können wir das gesamte Wissen in Wissensdokumente destillieren? Welche Wissensdokumente verwenden wir?
```

```
Arbeite nach der Promptotyping Methode. https://dhcraft.org/Promptotyping
```

```
Wie können wir das Wissen kuratieren?
```

Destillieren heißt, das Gelernte so in Dokumente zu schreiben, dass jede Unterscheidung, Bedingung und Unsicherheit erhalten bleibt, von der die spätere Umsetzung abhängt. Kuratieren heißt, diese Dokumente zu korrigieren und zu ergänzen, sobald Prüfung oder Arbeit etwas Neues zeigen. In Promptotyping kommt eine Erkenntnis zuerst in das zuständige Wissensdokument, danach folgt der Code. Die CLAUDE.md deines Ordners sieht dafür `project.md` für Fall und Ziel vor, `data.md` für die Daten, `specification.md` für Anforderungen und Prüffälle und `journal.md` für den Stand der Arbeit.

### Large Language Models (LLMs) und Chatbots

Ein LLM sagt zu einer Folge von Tokens das nächste Token vorher. Ein Chatbot ist die Anwendung, über die du mit einem oder mehreren LLMs sprichst. Die großen Anbieter haben jeweils mehrere LLMs im Angebot, die sich in Leistung, Geschwindigkeit und Preis unterscheiden (Stand November 2026):

| Chatbot | LLMs |
|---|---|
| claude.ai | Claude Fable 5.2, Claude Opus 5.5, Claude Sonnet 5.5 |
| gemini.google.com | Gemini 4 Carbon, Gemini 4 Argon, Gemini 4 Hydrogen |
| chatgpt.com | GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra |
| chat.qwen.ai | Qwen4-Max, Qwen3.8-Max |
| www.kimi.com | Kimi K3.1 Pro |
| chat.deepseek.com | DeepSeek V4 Pro, DeepSeek V4.1 Flash |
| chat.z.ai | GLM-5.3, GLM-5.3-Flash |
| (nur über die API) | Mistral Large 4 |

Die Zeile „ChatGPT ≠ AI ≠ GPT ≠ Machine Learning ≠ LLM ≠ Open Source ≠ Open Weights“ erinnert daran, dass diese Wörter im Alltag oft gleichgesetzt werden. ChatGPT ist ein Produkt, GPT eine Familie von LLMs, LLMs sind ein Teil von Machine Learning und dieses ein Teilgebiet von AI. Auch bei der Offenheit ist zu unterscheiden, denn veröffentlichte Gewichte (Open Weights) sind weniger als ein vollständig offenes Projekt. Artificial Analysis vergleicht LLMs nach „Intelligenz“, Geschwindigkeit und Kosten pro Aufgabe und führt für LLMs mit offenen Gewichten eine eigene Rangliste. Deren Spitzenreiter wie GLM-5.3 und Kimi K3 lagen im Oktober 2026 hinter den führenden proprietären LLMs, kosteten pro Aufgabe aber deutlich weniger (Artificial Analysis 2026).

### Wie LLMs funktionieren

LLMs betreiben Next Token Prediction. Ein Token ist die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder Wortteil. Auf Basis seiner Trainingsdaten sagt das LLM das nächste Token einer Tokenfolge voraus, und diese Folge ist sein Kontext. Jedes vorhergesagte Token wird Teil des Kontexts für die nächste Vorhersage, weshalb man den Vorgang autoregressiv nennt. Aus diesem Mechanismus entstehen durch massive Skalierung die beobachteten „schwach emergenten“ Eigenschaften, etwa dass ein LLM Texte umformt, Code schreibt oder einen Tool Call formuliert. Von einem Aufruf zum nächsten behält das LLM nichts. Was es „weiß“, steht in seinen Gewichten oder im Kontext, den der Harness ihm gibt. Die Videos von Karpathy und 3Blue1Brown und der Essay von Mollick führen das weiter aus.

### Tokenkosten und Subscriptions

Die Nutzung von LLMs wird auf zwei Arten bezahlt (Stand 10. November 2026). Subscriptions bieten Zugang zu Anwendungen wie Claude Code, Codex oder Antigravity und ein Nutzungskontingent. Höhere Tarife unterscheiden sich durch Nutzungslimits, verfügbare LLMs und Zusatzfunktionen, und regionale Endpreise und Steuern können abweichen. Die API-Nutzung wird nach Verbrauch abgerechnet, getrennt nach Input-Tokens für übergebene Inhalte und Output-Tokens für erzeugte Ausgaben. Im Rechenbeispiel der Woche kostete ein Output-Token ein Mehrfaches eines Input-Tokens, und ein einzelner Aufruf mit 20.000 Input- und 5.000 Output-Tokens kostete rechnerisch nur einen Bruchteil eines Dollars.

Bei Agenten summiert sich das, weil sie viele LLM-Aufrufe brauchen. Lange Kontexte, Subagents und erneute Versuche erhöhen den Verbrauch, wiederverwendete Eingaben können durch Caching günstiger werden. Auch ein Abo bedeutet keine unbegrenzte Nutzung, deshalb behältst du Usage und Context Window in der Oberfläche im Blick.

### Pre-Training und Post-Training

„Large Language Models sind verlustbehaftete, probabilistische Kompressionen (‚.zip‘) möglichst vieler hochwertiger Textdaten.“ Das Bild beschreibt, was im Pre-Training entsteht. Aus sehr großen Datenmengen, verarbeitet in Rechenzentren, deren Fläche inzwischen mit Manhattan verglichen wird (CTOL Digital), lernt das LLM Muster von Sprache und Fachwissen. Weil dieses Wissen verlustbehaftet gespeichert ist, kann das LLM seltene oder sehr spezielle Angaben falsch rekonstruieren. Im Post-Training erhält es Fähigkeiten und Verhalten:

- **Lernen aus Beispielen und Feedback** richtet das LLM darauf aus, Anweisungen zu folgen und als Assistent zu antworten.
- **Reinforcement Learning from Human Feedback (RLHF)** nutzt Bewertungen von Menschen, um bevorzugte Antworten zu verstärken.
- **„Charakter“ eines LLMs** beschreibt, dass Anbieter das Auftreten ihres LLM bewusst formen (Anthropic, Claude’s Character).
- **Constitutional AI** richtet das Verhalten an schriftlich festgelegten Grundsätzen aus (Anthropic, Constitution).
- **Training für Reasoning und Tool Use** bringt dem LLM bei, vor der Antwort Zwischenschritte zu erzeugen und Tool Calls zu formulieren.

### Das Context Window managen

Das Context Window ist der begrenzte Arbeitsbereich des LLM, in dem Eingabe und bisher erzeugte Tokens denselben Raum teilen. Im Transformer verknüpft Self-Attention Positionen einer Tokenfolge. Beim Erzeugen einer Antwort hängt das nächste Token von den bereits verfügbaren Tokens ab (Vaswani et al. 2017, Abschn. 3–3.2). Für ein fiktives Budget von 8000 Tokens ergibt sich folgende Rechnung:

- **6000 + 1500 < 8000**: 6000 Input-Tokens und 1500 Output-Tokens passen gemeinsam hinein.
- **10000 + 1500 > 8000**: 10000 Input-Tokens und 1500 Output-Tokens überschreiten das Budget.

Wie ein überschrittenes Tokenbudget behandelt wird, hängt von LLM und Harness ab. Reale Context Windows sind viel größer, aber in einer langen Sitzung sammeln sich Verlauf, gelesene Dateien und Werkzeugausgaben schnell an. In Claude Code helfen dir zwei Slash Commands:

- **/context** zeigt, wie voll das Context Window ist und womit.
- **/compact** fasst den Verlauf zusammen. Projektanweisungen bleiben erhalten, und benötigte Dateien liest der Agent bei Bedarf erneut.

Was nur im Gespräch stand und in keiner Datei, kann beim Zusammenfassen verloren gehen, weshalb du Wissen vorher sicherst. Ein volles Context Window ist auch dann ein Problem, wenn es technisch noch reicht. Bei mehreren untersuchten Aufgaben fanden die getesteten LLMs gesuchte Informationen in längeren Eingaben weniger zuverlässig. Wie stark dieser als Context Rot bezeichnete Effekt ausfiel, hing von Aufgabe, LLM und Gestaltung des Kontexts ab (Hong, Troynikov und Huber 2025). Beschränke das Context Window deshalb auf das, was die aktuelle Aufgabe braucht.

### LLMs bzw. AI Agents als „Jagged Alien ‘Intelligences’“

Die Fähigkeiten von LLMs sind ungleichmäßig verteilt. Ein LLM löst manche schwierige Aufgabe souverän und scheitert an einer scheinbar leichten, weshalb eine gute Leistung bei einer Aufgabe nichts Sicheres über eine andere sagt. Ein Feldexperiment mit Wissensarbeitenden hat diese „gezackte Grenze“ empirisch beschrieben (Dell’Acqua et al. 2026), Gans (2026) modelliert sie formal. „Alien“ meint, dass dieses Fähigkeitenprofil sich von dem eines Menschen unterscheidet. Die erste Gruppe von Eigenschaften betrifft das LLM selbst:

- **Jaggedness** ist das gezackte Fähigkeitenprofil.
- **Probabilistisch, Konfabulation, Bias, Blackbox** bedeutet, dass dieselbe Frage verschiedene Antworten ergeben kann, dass ein LLM plausibel klingende erfundene Inhalte erzeugen kann, dass es Verzerrungen aus seinen Trainingsdaten übernimmt und dass seine internen Berechnungen kaum einsehbar sind.
- **Kann ein LLM rechnen?** ist ein gutes Prüfbeispiel. Rechenaufgaben übergibt man besser an ausführbaren Code und prüft das Ergebnis.
- **Sycophancy** ist die Neigung, sich den Annahmen und Erwartungen der fragenden Person anzupassen.
- **Eine andere Art von „Weltmodell“** heißt, dass das, was ein LLM über die Welt gelernt hat, sich nur teilweise mit menschlichem Weltwissen deckt (Summerfield 2025).

Die zweite betrifft die Interaktion mit dem LLM:

- **Tool Use** wie Websuche oder Programmieren erweitert, was ein Agent kann.
- **Context Window als „Aufmerksamkeitsspanne“** begrenzt, was das LLM gleichzeitig berücksichtigt.
- **Knowledge Cut-Off und kein kontinuierliches Lernen** bedeutet, dass das Trainingswissen an einem Zeitpunkt endet und das LLM im Gebrauch nichts dauerhaft dazulernt. Aktuelles kommt über Websuche oder Dateien in den Kontext.
- **„Reasoning“ als „Thinking“ Tokens** heißt, dass das LLM vor der Antwort zusätzliche Tokens erzeugt.

### Hands-on 2: Webrecherche zu deinem Use Case

Die Lücken, die Hands-on 1 gezeigt hat, lässt du von Claude im Web recherchieren, verteilt auf zwei Subagents, und die Quellen landen als Dateien in deinem Ordner, wo du sie prüfen kannst. Der Prompt hält Claude an mehreren Stellen an, damit du Fragen und Rechercheplan vor dem Start mitbestimmst.

1. Arbeite in derselben Session weiter, in der du deinen Ordner abgesichert und deinen Use Case geklärt hast.
2. Kopiere den Prompt und schick ihn ab. Wähle Fragen aus, prüfe den Rechercheplan und gib die Recherche frei.
3. Prüf an den Tool-Aufrufen, ob die Recherche begonnen hat, und lass sie weiterlaufen.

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

Follow-up-Prompts, nachdem Claude seinen Plan vorgelegt hat:

```
Können wir noch etwas optimieren? Liste und begründe! Definiere unser Ziel in einem Satz. Hast du noch konzeptuelle Fragen?
```

```
Übernimm die Verbesserungen und leg los!
```

Worauf du beim Ausführen achtest:

- Passen die vorgeschlagenen Qualitätskriterien nicht zu deinem Fachgebiet, korrigiere sie, bevor du dein OK gibst.
- Das Datum an der Quelle zu prüfen kostet Zeit und verhindert, dass falsche Datumsangaben aus den Berichten der Subagents übernommen werden.
- Behalte während der Recherche die Tool-Aufrufe und die Anzeige von Usage und Context Window im Blick.
- Öffne danach einige Dateien in `sources/` und vergleiche sie mit der Liste der Links und Abrufdaten.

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
- Askell, Amanda: Claude’s Character. https://youtu.be/ugvHCXCOmm4, ein Video zur Frage, wie der „Charakter“ eines LLM entsteht.
- Hong, Kelly, Anton Troynikov und Jeff Huber (2025): Context Rot: How Increasing Input Tokens Impacts LLM Performance. Chroma Technical Report. https://research.trychroma.com/context-rot
- CTOL Digital: Meta Builds Manhattan-Sized AI Data Centers in Multi-Billion Dollar Tech Race. https://www.ctol.digital/news/meta-builds-manhattan-sized-ai-data-centers-tech-race/
- Dell’Acqua, Fabrizio et al. (2026): Navigating the Jagged Technological Frontier. Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality. Organization Science 37, no. 2, 403–23. https://doi.org/10.1287/orsc.2025.21838
- Digital Humanities Craft (2026): AI Academy. https://github.com/DigitalHumanitiesCraft/ai-academy
- Digital Humanities Craft: Promptotyping. https://dhcraft.org/Promptotyping
- Digital Humanities Craft: Knowledge, Context and Agentic Engineering, Website mit allen Materialien. https://dhcraft.org/knowledge-context-agentic-engineering
- Digital Humanities Craft: Glossar. https://dhcraft.org/knowledge-context-agentic-engineering/glossary.de.html
- Digital Humanities Craft: Video-Playlist. https://www.youtube.com/playlist?list=PLaHADNRco7n3GKVUD8mAc36pXQ5pnJQVL, zum Nachsehen der Themen der Lehrlinie.
- Gans, Joshua (2026): A Model of Artificial Jagged Intelligence. arXiv:2601.07573. https://doi.org/10.48550/arXiv.2601.07573
- IBM Technology (2025): What is a Context Window? Unlocking LLM Secrets. https://youtu.be/-QVoIxEpFkM, eine kurze Einführung in das Context Window.
- IBM Technology (2026): Video zu AI Governance. https://www.youtube.com/watch?v=jnP9AgtX0qo, Grundlage der fünf Governance-Fragen, für die Academy um Fragen zu AI Agents ergänzt.
- IEEE SA (2026): AI Ethics vs. AI Governance: What’s the Difference? https://standards.ieee.org/beyond-standards/ai-ethics-vs-ai-governance-whats-the-difference/
- Karpathy, Andrej: Deep Dive into LLMs like ChatGPT. https://youtu.be/7xTGNNLPyMI, ausführlich zu Pre-Training, Post-Training und Tokens.
- Karpathy, Andrej: How I use LLMs. https://youtu.be/EWvNQjAaOHw, zur praktischen Nutzung von Chatbots und LLMs.
- Karpathy, Andrej: [1hr Talk] Intro to Large Language Models. https://www.youtube.com/watch?v=zjkBMFhNj_g, ein einstündiger Überblick.
- National Institute of Standards and Technology (2025): Lessons Learned from the Consortium: Tool Use in Agent Systems. https://www.nist.gov/news-events/news/2025/08/lessons-learned-consortium-tool-use-agent-systems
- Jia An Liu (2026): Engineering and Governing the Agent Harness. https://unu.edu/publication/engineering-and-governing-agent-harness-technology-and-policy-framework-runtime-layer
- National Institute of Standards and Technology (2026): Design Tenets for Agent Identity Management Systems. https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems
- Mollick, Ethan: Thinking Like an AI. A little intuition can help. https://www.oneusefulthing.org/p/thinking-like-an-ai
- OpenAI: GPT-6.1 Sol. https://developers.openai.com/api/docs/models/gpt-6.1-sol
- Context Engineering for AI Agents: 4 Failure Modes to Avoid (Video). https://www.youtube.com/watch?v=BwXremQ-i6I, zu typischen Fehlern beim Zusammenstellen des Kontexts.
- Summerfield, Christopher (2025): These Strange New Minds. How AI Learned to Talk and What It Means. Viking.
- 3Blue1Brown: But what is a GPT? Visual intro to transformers. Chapter 5, Deep Learning. https://youtu.be/wjZofJX0v4M, eine anschauliche Erklärung der Transformer-Architektur.
- Vaswani et al. (2017): Attention Is All You Need. https://arxiv.org/abs/1706.03762
- Wu et al. (2026): Avatar Intelligence. Amplifying Human Agency Through Persistent Personal Agents. https://arxiv.org/abs/2611.03092
- Zhong, Hailin, und Shengxin Zhu (2026): AI Harness Engineering. A Runtime Substrate for Foundation-Model Software Agents. https://doi.org/10.48550/arXiv.2605.13357

## 2 Tag 2: Prompting, Promptotyping und Agenten

Der zweite Tag begann beim Prompt und führte zu den Bausteinen, aus denen sich die Arbeit mit AI Agents zusammensetzt. In einer Live Demo entstand nach Promptotyping ein Prototyp für einen Dienstplan, an dem sich User Stories, Projektordner und Subagents zeigen ließen. Am Nachmittag ging es um den Mechanismus darunter, um Tool Use, um Markdown und Tokens und um die Dateien AGENTS.md und CLAUDE.md.

### „Prompt Engineering ist so 2025!“

Die zugespitzte Überschrift richtet sich gegen die unveränderte Übernahme älterer Promptrezepte. Prompts werden an die Fähigkeiten aktueller Frontier-LLMs angepasst, also der jeweils leistungsfähigsten Large Language Models (LLMs). Diese brauchen eine klare, widerspruchsfreie Aufgabe, Erfolgskriterien, an denen du die Wirkung des Prompts am Ergebnis prüfst, und den Kontext, der für die Aufgabe relevant ist. Dazu gehört auch, die Ergebnisse überprüfen zu lassen und kritische Perspektiven einzuholen. Der folgende Prompt zum Aufbau einer Wissensbasis zeigt, wie das aussieht:

```
Ich möchte eine Wissensbasis zu „Agentic Engineering und Governance“ aufbauen, zugeschnitten auf meine Arbeit und meine Organisation. Antworte kompakt, sachlich und ohne technische Vorkenntnisse verständlich.
Stell mir drei Fragen zu meiner Rolle, meiner Organisation und dazu, wofür ich AI Agents einsetzen will.
Warte auf meine Antworten. Beantworte dann die folgenden Fragen und warte auf mein OK:
Wie teilst du die Recherche auf 2 Subagents (max. 8 Quellen pro Agent) auf?
Mit welchen drei Kriterien prüfst du die Qualität einer Quelle, und welche Kategorien schlägst du vor?
Wie destillierst du das Wissen, und welche Dokumente entstehen in knowledge/?
Nach meinem OK recherchierst du im Web. Dabei gilt:
Nur Quellen, die 2026 veröffentlicht wurden, Datum an der Quelle geprüft.
Je Quelle das Original in sources/ (PDF oder Webseite als Text), benannt nach Herausgeber, Datum und Kurztitel.
Das destillierte Wissen liegt als Markdown-Dokumente in knowledge/. Jede Aussage verweist auf ihre Datei in sources/ mit Fundstelle. Eine Quellenliste in knowledge/ nennt Titel, Herausgeber, Datum, Link und Kategorie.
```

Jede Funktion des Prompts findest du in einem eigenen Satz oder Satzblock wieder:

1. **Ziel definieren** übernimmt der erste Satz mit der Wissensbasis zu einem Thema, zugeschnitten auf deine Arbeit und deine Organisation.
2. **Zielgruppe und Stil festlegen** geschieht mit „kompakt, sachlich und ohne technische Vorkenntnisse verständlich“.
3. **Kontext durch Rückfragen aufbauen** leisten die drei Fragen, die das Wissen einholen, das nur du hast.
4. **Prozess und Freigaben steuern** die Haltepunkte „Warte auf meine Antworten“ und „warte auf mein OK“, sodass die Recherche erst beginnt, wenn du den Plan für Subagents, Qualitätskriterien und Wissensdokumente freigegeben hast.
5. **Vorgaben und Nachweise festlegen** die letzten Zeilen, die mit Quellenjahr, Ablage der Originale in `sources/`, Benennung der Dateien und Fundstellen das Ergebnis überprüfbar machen.

Die Länge des Prompts ergibt sich aus diesen Funktionen. Für eine kleinere Aufgabe genügt oft ein kurzer Prompt, wenn die Regeln bereits in Wissensdokumenten und Instruktionsdateien stehen.

### Veröffentlichte System Prompts von Claude

Ein System Prompt steht am Anfang jeder Unterhaltung in claude.ai, in den Desktop-Apps und in den mobilen Apps, noch vor deiner ersten Nachricht. Er gibt Claude aktuelle Informationen, etwa zu den LLMs und Produkten von Anthropic, und fördert bestimmtes Verhalten, etwa sachliche und objektive Antworten (Anthropic 2026, System prompts). Anthropic aktualisiert ihn von Zeit zu Zeit, und weil diese Updates nicht für die Claude API gelten, bekommt ihn nicht automatisch dazu, wer Claude über die API anspricht. Veröffentlicht ist je LLM eine Fassung, die in einem Teil der Chats ohne Websuche gilt. Andere Fassungen, etwa für Chats mit Websuche, sind nicht veröffentlicht. Der Prompt von Claude Fable 5.2 vom 9. November 2026 zeigt, wie viel Text ein Anbieter vor jede Unterhaltung setzt, und enthält unter anderem diese Abschnitte (Stand November 2026):

- **product_information** zu den Produkten von Anthropic
- **refusal_handling** zum Umgang mit Anfragen, die Claude ablehnt
- **tone_and_formatting** zu Ton und Formatierung der Antworten
- **user_wellbeing** zum Wohlergehen der Nutzenden
- **evenhandedness** zur Ausgewogenheit
- **knowledge_cutoff** zum Wissensstand des LLM

Was im Einzelnen darin steht, liest du in der veröffentlichten Fassung nach.

### Agentic Engineering

Agentic Engineering organisiert die Arbeit von AI Agents. Ein AI Agent ist ein System, in dem ein LLM für ein vorgegebenes Ziel schrittweise die nächsten Aktionen auswählt, sie über Werkzeuge ausführen lässt und die Ergebnisse bei der nächsten Entscheidung berücksichtigt. Die Tabelle ordnet die Bausteine dieser Arbeit drei Teilbereichen zu. Context Engineering bestimmt, was der Agent weiß, Harness Engineering gestaltet die Umgebung, in der er arbeitet, und Loop Engineering die Abläufe, die ohne dich laufen. Die letzte Spalte sagt, was von einem Baustein tatsächlich im Context Window landet, also in dem begrenzten Text, den das LLM bei einem Aufruf sieht. Vieles wird erst bei Bedarf geladen, und manches erscheint dort nur als Ergebnis.

| Disziplin | Baustein | Frage | Beispiel | Im Context Window |
|---|---|---|---|---|
| Context Engineering | Projektdateien (.md) | Was weiß der Agent? | CLAUDE.md, knowledge/ | CLAUDE.md ab Start, Rest bei Bedarf |
| | Memory (.md) | Was hat er sich gemerkt? | MEMORY.md, Notizen | Index ab Start, Notizen bei Bedarf |
| | Skills (.md, Skripte) | Wie erledigt er Arbeit? | PDF-Skill, Protokoll | Beschreibung ab Start, Inhalt bei Bedarf |
| Harness Engineering | Harness | Wo arbeitet der Agent? | Claude Code, Codex | System Prompt |
| | Werkzeuge | Was kann er tun? | Terminal, lesen, schreiben | Tool-Definitionen und Ergebnisse |
| | Konnektoren (MCP) | Was erreicht er anderswo? | Drive, Mail, Kalender | Tool-Definitionen, teils bei Bedarf |
| | Subagents (.md) | Wem gibt er Arbeit? | Recherche, Review | nur ihr Ergebnis |
| | Hooks (Skripte) | Was läuft bei Ereignissen? | sperren, erinnern, loggen | nur ihre Rückmeldung, sie laufen außerhalb |
| Loop Engineering | Loops, Workflows | Was läuft autonom? | Wochenaudit, Workflow | jeder Lauf mit eigenem Kontext |

Der AI Harness ist das Programm zwischen dem LLM und seiner Umgebung. Er führt die Agentenschleife aus, stellt Kontext und Werkzeuge bereit und setzt Zugriffs- und Handlungsrechte durch. Claude Code und Codex sind solche Harnesses (Stand November 2026). Ein Hook sperrt verlässlicher als eine Regel in der CLAUDE.md, weil er außerhalb des LLM läuft und im Context Window nur seine Rückmeldung erscheint, während die Regel das LLM bloß beeinflusst.

### „Few-shotted for Breakfast“

Der Titel steht für den Stand der Softwareentwicklung mit LLMs im November 2026. Mit Zugang zu Frontier-LLMs und der nötigen Kompetenz können wir Software für unsere eigenen Arbeitsprozesse entwickeln und anpassen. Die Zeitleiste zeigt die Schritte dorthin:

- **2021** GitHub Copilot
- **2022** ChatGPT
- **2024** Coding agents (early)
- **2025** Claude Code (mature)
- **2026** Software factory

Als Belege für den aktuellen Stand dienten zwei Beiträge von Andrej Karpathy auf X, hackertube.org und ArtCraft, eine Sammlung quelloffener kreativer Werkzeuge, deren Entwickler im Video „How I cloned Adobe with AI“ über seine Arbeit spricht (Thomas o. J.).

### fancy (research) tools & workflows

Gemeinsam mit Forschenden entstehen iterativ spezialisierte Forschungswerkzeuge und Workflows. AI Agents im AI Harness ermöglichen eine schnelle Umsetzung, meist als statische Anwendungen im Browser. Beispiele aus der Praxis von Digital Humanities Craft sind:

- **Regesta Assertive Edition**, online mit ihren Regesten
- **teiCrafter**
- **CorrespExplorer**
- **SZD OCR/HTR Pipeline**
- **Stefan-Zweig-Bibliographie**
- **Agentic Knowledge Engineering** mit Promptotyping, Grounded Vault und Agentic Edition Pipeline

Eine Übersicht mit Beschreibungen findest du auf dhcraft.org unter fancy-research-tools.

### Promptotyping Grundidee

Die Grundidee von Promptotyping steht in seinem Untertitel „Translating Research Data into Research Artefacts through Knowledge, Context, and Agentic Engineering“. Promptotyping ist eine Arbeitspraxis, in der Forschungsdaten und ihre Kontexte mit AI Agents auf Basis von Frontier-LLMs in Forschungsartefakte übersetzt werden, sodass die Artefakte zu den Zwecken der Forschenden und zu ihrer Arbeitsweise passen (Pollin 2026, Practice). Ein Artefakt kann ein Werkzeug, eine Visualisierung, eine Edition oder ein Daten-Workflow sein. Knowledge Engineering erhebt, modelliert und kuratiert das Wissen der Forschenden über ihr Fachgebiet, ihre Daten und ihre Ziele. Context Engineering wählt daraus aus, was ein Agent für eine Aufgabe braucht, und Agentic Engineering organisiert die Arbeit der Agents, die darauf aufbauen.

Die Agents bauen Prototypen aus modellierten Daten und aus einer kuratierten Wissensbasis des Projekts, und was Prüfung und Nutzung eines Prototyps zutage fördern, fließt in diese Wissensbasis zurück. Die Arbeit kennt vier Formen, die immer wiederkehren:

- **Preparation** sammelt Daten, Kontext, Zweck und die ersten User Stories, die die Forschenden in eigenen Worten schreiben.
- **Exploration** stellt fest, was die Daten hergeben und was nicht.
- **Distillation** schreibt das Gelernte in die Wissensdokumente in `knowledge/`.
- **Implementation** baut das Artefakt aus diesen Dokumenten, eine abgegrenzte Aufgabe nach der anderen, und zeigt jedes Ergebnis.

Jede Iteration hinterlässt einen Promptotype, bestehend aus dem Prototyp, den Forschungsdaten, aus denen er gebaut wurde, und der Wissensbasis. Zeigt ein Ergebnis fehlendes oder falsches Wissen, wird der Befund zuerst im zuständigen Wissensdokument festgehalten und erst danach der Code geändert, weil sonst die nächste Session die Lücke erbt. Ob ein Artefakt passt, entscheiden die Forschenden. Ein Agent kann prüfen, Belege sammeln und Zweifel anmelden, eine Abnahme kann er nicht erteilen.

### Live Demo: Dienstplan

In der Live Demo entstand ein Frontend-Prototyp für einen Dienstplan, ein MVP (Minimum Viable Product, die kleinste Fassung, an der sich der Nutzen prüfen lässt). Bevor eine Zeile Code entsteht, liegen das Projektwissen in `knowledge/` und die Testdaten in `data/` bereit, und der Agent liest sie zuerst. Gebaut wird erst, wenn daraus prüfbare User Stories und ein Plan geworden sind und du beides freigegeben hast.

1. Öffne den Projektordner in Claude Code und lass den Agent zur Orientierung das Projekt beschreiben.
2. Stelle auf Plan-Modus um. In diesem Modus erkundet Claude Code das Projekt und plant, ohne Dateien zu ändern (Stand November 2026).
3. Gib den Hauptprompt ein.
4. Lies die im Chat vorgeschlagenen User Stories, Akzeptanzkriterien und Meilensteine. Korrigiere sie und gib den Plan frei.
5. Wechsle in den Bearbeitungsmodus. Lass den freigegebenen Plan in `knowledge/plan.md` sichern und die Meilensteine umsetzen. Prüfe nach jedem Meilenstein das Ergebnis im Browser.

Zwei kurze Prompts helfen, sich in einem Projekt zu orientieren und Ordnung zu halten:

```
Analysiere das Projekt. Schreibe einen kompakten Absatz um was es geht.
```

```
Gibt es etwas aufzuräumen? Liste alles auf! Wie kann ich die Ordnerstruktur verbessern?
```

Für den Ablauf mit getrenntem Plan- und Bearbeitungsmodus ist der Hauptprompt der Kursfolie hier angepasst:

```
Wir bauen einen Frontend-Prototyp (MVP) nach Promptotyping (https://github.com/DigitalHumanitiesCraft/Promptotyping) und nutzen dafür den Promptotyping-Skill (https://github.com/DigitalHumanitiesCraft/promptotyping-skill). Das Projektwissen steht in knowledge/, die Testdaten in data/. Ziel ist eine statische Web-App aus HTML, CSS und JavaScript, ohne Backend und ohne Build, lokal im Browser über Python Webserver.
Arbeite im Plan-Modus und baue noch nichts:
1. Lies knowledge/ und data/.
2. Formuliere User Stories („Als … möchte ich …, damit …“) mit Akzeptanzkriterien, die sich im Browser prüfen lassen. Zeige sie im Chat.
3. Schlage im Chat Meilensteine mit je einer abschließenden Prüfung vor. Markiere, welche unabhängig voneinander sind.
Warte auf meine Freigabe. Erst wenn ich in den Bearbeitungsmodus gewechselt habe, schreibe den freigegebenen Plan mit den User Stories nach knowledge/plan.md. Setze ihn mit Subagents um. Prüfe jedes Ergebnis selbst im Browser.
```

Der Prompt verbietet im Plan-Modus ausdrücklich das Bauen, damit zuerst das Wissen gelesen und in User Stories übersetzt wird. Die Markierung paralleler Meilensteine erlaubt dem Agent, voneinander unabhängige Teile an mehrere Subagents zu geben.

Beim Ausführen achtest du auf Folgendes:

- Lies die User Stories, bevor du freigibst, und prüfe, ob jedes Akzeptanzkriterium so konkret ist, dass du im Browser sehen kannst, ob es erfüllt ist.
- Achte darauf, dass `plan.md` zu jedem Meilenstein die abschließende Prüfung nennt.
- Sieh dir nach jedem Meilenstein selbst an, was geprüft wurde, bevor der Agent weitermacht.

### Live Demo: Follow-up-Prompts

Nach dem ersten Durchlauf steht ein Prototyp, den du öffnen und ausprobieren kannst. Wähle einen Follow-up-Prompt passend zu deiner Beobachtung. Wenn du beispielsweise am Dienstplan eine belegte Person siehst, halte den konkreten Tag und den erwarteten Zustand fest. Prüfe nach der Änderung dieselbe Stelle im Browser. Die folgenden Prompts stehen in der Reihenfolge der Kursfolie. Sie folgen den Rückkopplungen aus Promptotyping, deinem eigenen Urteil, der Prüfung durch einen zweiten Agent, Tests und der Pflege der Wissensbasis.

1. **Feedback geben (Text und Screenshot)** bringt dein eigenes Urteil ein, in Worten und am Bild.

   ```
   Hier ist ein Screenshot. Mein Feedback: … Setz das um und halte es in design.md fest.
   ```

2. **Feedback durch eine UI-Design-Persona** gibt dem LLM eine Rolle und damit einen Blickwinkel auf die Oberfläche.

   ```
   Prüf als erfahrene UI-Designerin die Oberfläche gegen design.md und nenn Verbesserungen und begründe sie.
   ```

3. **Self-Verification & Self-Refine** lässt den Agent sein Ergebnis mit dem Wissen abgleichen, aus dem es gebaut wurde.

   ```
   Ist alles umgesetzt, was in knowledge/ steht? Liste Abweichungen auf und begründe sie.
   ```

4. **Subagent als LLM-as-a-Judge** heißt, dass ein zweiter Agent mit eigenem Context Window die Anwendung anhand vorgegebener Kriterien beurteilt.

   ```
   Lass einen Subagenten die Anwendung kritisch gegen knowledge/ prüfen. Ändere nichts, wir besprechen seine Befunde.
   ```

5. **Testen und Refactoring** macht aus den Prüffällen ausführbare Tests, danach schlägt der Agent vor, was am Code aufzuräumen ist.

   ```
   Schreib Tests aus den Prüffällen in specification.md. Was sollten wir danach refactoren? Liste und begründe.
   ```

6. **Wissen kuratieren** bringt die Wissensbasis auf den Stand, den eine nächste Person oder Session braucht.

   ```
   Was muss jemand wissen, um das Projekt weiterzuführen? Bring knowledge/ auf den aktuellen Stand, ohne Belege und offene Fragen zu verlieren. Sag mir vorher, was du ändern willst. Committe danach den Stand.
   ```

7. **README.md / CLAUDE.md** schließt die Runde mit dem Einstieg für Menschen ab.

   ```
   Wie können wir ein sinnvolles kompaktes README.md erzeugen? Lege es an
   ```

Kuratieren ist nötig, weil LLMs immer Rauschen erzeugen und man immer wieder aufräumen muss. Es heißt auswählen, prüfen, ordnen und erschließen, kontextualisieren, korrigieren, ergänzen, aussortieren und erhalten. Mehrere Prompts halten den Agent an, vor einer Änderung zu berichten, damit das Wissen die Grundlage bleibt, aus der gebaut wird.

Beim Ausführen achtest du auf Folgendes:

- Prüfe die Befunde eines Subagent an der Anwendung und an `knowledge/`, bevor du sie umsetzen lässt.
- Benenne beim Screenshot-Feedback die Stelle und das erwartete Verhalten.
- Lies die angekündigten Änderungen an `knowledge/`, bevor du zustimmst, und achte darauf, dass Belege und offene Fragen erhalten bleiben.

### Epics und User Stories

User Stories verbinden das, was du von einer Anwendung erwartest, mit dem, was der Agent prüfen kann. Eine User Story beschreibt eine Funktion aus der Sicht der Person, die sie nutzt, nach dem Muster „Als <Rolle> möchte ich <Funktion>, damit <Nutzen>“. Ein Epic ist ein größeres Ziel, das in mehrere User Stories zerfällt. Ein Akzeptanzkriterium sagt, woran man prüft, dass eine Story umgesetzt ist, und daraus werden die Prüffälle. Eine Story bleibt eine Annahme, bis die Person, für die sie geschrieben ist, sie bestätigt hat. Das Beispiel stammt aus der Dienstplanung Anästhesie:

- **Epic** „Als Planungsverantwortliche möchte ich den Dienstplan aus einer geprüften Personalliste erstellen, damit niemand eingeteilt wird, der fehlt oder nicht qualifiziert ist.“
- **Story** „Als Planungsverantwortliche möchte ich sehen, welche Personen unvollständig erfasst sind, damit ich sie vor der Planung kläre.“ Prüfbar ist sie daran, dass jede fehlende Angabe mit Zeile und Spalte dasteht.
- **Story** „Als Planungsverantwortliche möchte ich Abwesenheiten und Lehrtermine je Person sehen, damit ich keine Dienste auf belegte Tage lege.“ Prüfbar ist sie an den Testdaten, Birke 09.–13.11. abwesend, Linde 10.–12.11. Lehre.

Weil die Akzeptanzkriterien konkrete Werte aus den Testdaten nennen, können der Agent und du im Browser nachsehen, ob die Anwendung für Birke und Linde genau diese Tage als belegt zeigt.

### So baust du einen Projektordner auf

Ein Projektordner mit fester Struktur sorgt dafür, dass Menschen und Agents alles ohne Suchen finden. Der Ordner aus der Academy sieht so aus:

```
ai-academy/
  README.md          Einstieg für Menschen
  CLAUDE.md          Einstieg für Claude
  .claude/           Regeln für den Harness
  knowledge/         Was soll entstehen?
    specification.md Aufgabe, Prüffälle
    data.md          Daten, Schema
    architecture.md  Technik, Module
    design.md        Oberfläche
    plan.md          Meilensteine
    journal.md       Entscheidungen
  data/              Womit wird gearbeitet?
    personal.csv     Eingabe
    reference/       Sollergebnis
  sources/           Quellen im Original
  scripts/           Erzeugen Daten
  tests/             Prüfen das Ergebnis
  index.html, js/    Die App, gebaut
```

- **CLAUDE.md** lädt Claude zu Beginn jeder Session.
- **.claude/** enthält die Regeln für den Harness, etwa Berechtigungen und Hooks.
- **knowledge/** hält für jede Aufgabe ein eigenes Dokument, von der Spezifikation mit Prüffällen bis zum Journal mit den Entscheidungen.
- **scripts/** erzeugt Daten, und was ein Skript erzeugt, entsteht jederzeit neu.
- **tests/** prüft den Code gegen das Sollergebnis in `data/reference/`.

Claude liest zuerst `knowledge/` und baut daraus die App, die sich aus dem Wissen neu erzeugen lässt, wenn sie fehlt. Daten und Quellen werden nie überschrieben. Nicht jeder Teil muss vom ersten Tag an da sein. CLAUDE.md und `.claude/` gehören von Anfang an in den Ordner, `tests/` ab dem ersten Code, andere Teile lohnen sich erst, sobald sie gebraucht werden.

### Subagents

Ein Subagent ist ein AI Agent, dem ein anderer Agent eine abgegrenzte Aufgabe überträgt. Er arbeitet in einem eigenen Context Window und gibt sein Ergebnis an den beauftragenden Agent zurück, und nur dieses Ergebnis erscheint im Context Window des Hauptagents (Anthropic 2026, Create custom subagents). Sinnvoll sind Subagents in diesen Fällen:

- Kontext gezielt mitgeben, etwa Auftrag, Quellen und Prüfkriterien.
- Recherche, Analyse oder Review auslagern und den Hauptverlauf entlasten.
- Abgrenzbare Teilaufgaben parallel bearbeiten lassen.
- Anweisungen, Werkzeuge und LLM auf die Aufgabe abstimmen.
- Ergebnisse zusammenführen und prüfen.

Ein Review durch einen Subagent garantiert keine Richtigkeit, auch wenn er mit frischem Kontext arbeitet. Wo mehrere Claude-Code-Sessions als Team zusammenarbeiten sollen, beschreibt Anthropic eine eigene Form der Orchestrierung (Anthropic 2026, Orchestrate teams of Claude Code sessions).

### Subagents in Claude Code

In Claude Code bekommt jeder Subagent vom Main Agent einen eigenen Prompt mit Auftrag und Kontext, und die Agent Map zeigt, wie der Main Agent die Arbeit aufteilt. Im Beispiel der Demo lädt ein Agent zwei Merkblätter herunter, wandelt sie in Text um und sucht nach Datum und Rechtehinweisen. Vor Befehlen, die nicht freigegeben sind, fragt Claude Code nach. Eigentlich müsstest du jeden Befehl lesen und verstehen, bevor du zustimmst. In der Praxis klickt man meist auf „Yes“, und deshalb sichern Ordnergrenze und Hook ab, was dabei durchrutscht.

### AI Agent & Tool Use

Ein LLM sagt zu einer Folge von Tokens das nächste Token vorher, und von einem Aufruf zum nächsten behält es nichts. Dass daraus ein AI Agent wird, der selbstständig in deinem Projektordner arbeitet, liegt am Zusammenspiel mit dem AI Harness. Bei Tool Use formuliert das LLM einen Tool Call, einen Werkzeugaufruf, also die Anforderung, ein benanntes Werkzeug mit bestimmten Angaben auszuführen, etwa eine Websuche oder das Lesen einer Datei. Das LLM führt diesen Aufruf nicht selbst aus. Je nach Werkzeug läuft der Aufruf in deiner Anwendung oder beim Anbieter. Das Ergebnis fließt in den nächsten Modellaufruf ein (Sapkota, Roumeliotis und Karkee 2026; Xu et al. 2025).

Das Beispiel beginnt mit einem einfachen Prompt:

```
Fass mir zusammen, worum es in diesem Projekt geht.
```

Der Agent wählt die Schritte selbst:

```
ls
cd .\knowledge
ls
cat .\project.md
```

In jedem Durchgang legt der Harness dem LLM einen Text vor, das LLM antwortet mit einem Tool Call oder mit einer Antwort, und bei einem Tool Call führt der Harness den Befehl aus.

| Durchgang | Der Harness legt dem LLM vor | Ausgabe des LLM | Der Harness tut |
|---|---|---|---|
| 1 | System Prompt, Tool-Definitionen, CLAUDE.md, deinen Prompt | Tool Call `ls` | führt `ls` aus, die Liste zeigt einen Ordner `knowledge` |
| 2 | alles aus Durchgang 1, dazu den Tool Call `ls` und sein Ergebnis | Tool Call `cd .\knowledge` | wechselt in den Ordner |
| 3 | alles Bisherige, dazu den Wechsel in den Ordner | Tool Call `ls` | listet den Inhalt, darin liegt `project.md` |
| 4 | alles Bisherige, dazu die neue Liste | Tool Call `cat .\project.md` | liest die Datei und gibt ihren Inhalt zurück |
| 5 | alles Bisherige, dazu den Inhalt von `project.md` | Antwort mit der Zusammenfassung | zeigt dir die Antwort, die Schleife endet |

Im ersten Durchgang weiß das LLM nur, was im vorgelegten Text steht, also auch, dass es ein Werkzeug für Terminalbefehle gibt. Das wahrscheinlichste sinnvolle nächste Stück Text ist ein Tool Call, der nachsieht, was im Ordner liegt. Der Harness erkennt den Tool Call, prüft, ob der Befehl freigegeben ist oder ob er dich fragen muss, führt `ls` aus und ruft das LLM erneut auf. Weil das LLM vom ersten Aufruf nichts behalten hat, legt der Harness ihm den gesamten bisherigen Verlauf wieder vor, deinen Prompt, den Tool Call und die Ausgabe von `ls`. Erst daraus ergibt sich für das LLM, dass es einen Ordner `knowledge` gibt und dass `cd .\knowledge` der nächste Schritt ist. So geht es weiter, bis das LLM nach `cat .\project.md` den Inhalt der Datei im Verlauf findet und statt eines weiteren Tool Calls die Zusammenfassung schreibt.

Aus diesem Mechanismus folgen einige Dinge, die du in der Woche beobachten konntest:

- Der Verlauf wächst mit jedem Durchgang, weil jeder Tool Call und jedes Ergebnis wieder vorgelegt werden. Deshalb füllt sich das Context Window bei langen Sessions.
- Das LLM entscheidet, welcher Schritt als Nächstes kommt. Das Ergebnis eines Werkzeugs beeinflusst diese Entscheidung, legt sie aber nicht zwingend fest.
- Jede Handlung in deinem Ordner geschieht durch den Harness. Deshalb kann er sie erlauben, nachfragen oder sperren, und deshalb setzen Berechtigungen und Hooks dort an.
- Die Befehle des Beispiels stammen aus einer PowerShell-Session. Ein anderer Harness kann dieselbe Aufgabe mit einem eigenen Werkzeug zum Lesen von Dateien erledigen.

### Markdown und Tokens

Ein Token ist die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder ein Wortteil. Kosten und Context Window werden in Tokens gemessen. Ein Tokenizer zerlegt Text in Tokens und ordnet ihnen Zahlen zu, und welcher Tokenizer verwendet wird, hängt vom LLM ab. Markdown ist eine leichtgewichtige Auszeichnungssprache, die Dokumentstruktur in Klartext ausdrückt. Hierarchie und Elemente werden mit wenigen Zeichen explizit, was für LLMs deutlich weniger Tokens kostet als etwa Word-XML. Dieselbe Struktur sieht in Markdown so aus:

```
# Die Antwort
## Kapitel 1
Die Antwort ist **42**.
* Punkt 1
  * Punkt 1.1
  * Punkt 1.2
## Kapitel 2
```

- `#` und `##` markieren Überschriften der ersten und zweiten Ebene, `**42**` setzt die Zahl fett.
- `*` beginnt einen Listenpunkt, und die Einrückung um zwei Leerzeichen macht `Punkt 1.1` und `Punkt 1.2` zu Unterpunkten.

Im XML einer Word-Datei beginnt dasselbe Dokument so:

```
<w:p>
  <w:pPr><w:pStyle 	w:val="Heading1"/>  </w:pPr>
  <w:r><w:t>Die Antwort</w:t></w:r>
</w:p>
<w:p>
  <w:pPr><w:pStyle 	w:val="Heading2"/></w:pPr>
  <w:r>…
```

- `<w:p>` öffnet einen Absatz, und `<w:pPr>` enthält seine Eigenschaften, hier die Formatvorlage `Heading1`.
- `<w:r>` und `<w:t>` umschließen den eigentlichen Text „Die Antwort“.

Für die Überschrift „Die Antwort“ braucht Markdown ein Zeichen und ein Leerzeichen, Word-XML vier Zeilen. Wie viele Tokens ein Text kostet, kannst du mit einem Tokenizer im Browser ausprobieren (OpenAI o. J., Tokenizer).

### AGENTS.md / CLAUDE.md

AGENTS.md und CLAUDE.md sind Markdown-Dateien mit dauerhaften Anweisungen für einen AI Agent, mit Projektzweck, Arbeitsregeln und Verweisen auf Wissen. Welche Datei wann geladen wird, hängt vom Harness ab. Claude Code lädt deine CLAUDE.md zu Beginn jeder Session und liest die Wissensdokumente in `knowledge/` bei Bedarf (Anthropic 2026, How Claude remembers your project). Für ein neues Projekt erzeugt `/init` einen ersten Entwurf, den du prüfst. Anweisungen können global für alle Projekte oder für ein einzelnes Projekt gelten. Die globale Datei liegt unter `~/.claude/CLAUDE.md`, und ihre Regeln gelten in jeder Session, gleich in welchem Ordner du arbeitest:

```
# Arbeitsweise
- Antworte kompakt und sachlich
- Frag nach, bevor du Dateien löschst
- Keine personenbezogenen Daten an externe Dienste
- Zitiere nur, was du gelesen hast
```

Die Projektdatei liegt unter `ai-academy/CLAUDE.md`:

```
# Arbeitsordner für die AI Academy
Du arbeitest in einem Workshop …
## Wissen im Ordner
knowledge/: project.md, data.md,
specification.md, journal.md
## Was in diesem Ordner gilt
Dateien außerhalb, MCP und .claude
sind gesperrt. …
## Mein Use Case
Lehrvideos zum sicheren Umgang mit
Pferden für Studierende, …
```

- **Arbeitsordner für die AI Academy** sagt dem Agent, in welcher Situation er arbeitet.
- **Wissen im Ordner** verweist auf die Wissensdokumente, die er bei Bedarf liest.
- **Was in diesem Ordner gilt** nennt die Grenzen.
- **Mein Use Case** beschreibt den eigenen Anwendungsfall.

Eine Regel in der CLAUDE.md beeinflusst das Verhalten des LLM. Durchgesetzt wird die Sperre in der Academy technisch durch `.claude/settings.json` und einen Hook, weil nur der Harness eine Handlung tatsächlich verhindern kann.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- AGENTS.md (o. J.): AGENTS.md. https://agents.md
- Anthropic (2026): System prompts. https://platform.claude.com/docs/en/release-notes/system-prompts/overview
- Anthropic (2026): Create custom subagents. https://code.claude.com/docs/en/sub-agents
- Anthropic (2026): Orchestrate teams of Claude Code sessions. https://code.claude.com/docs/en/agent-teams
- Anthropic (2026): How Claude remembers your project. https://code.claude.com/docs/en/memory
- ArtCraft (o. J.): Crafting Apps: open-source creative tools. https://getartcraft.com/apps
- Anthropic: Tool use overview. https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- Digital Humanities Craft (o. J.): fancy research tools. https://dhcraft.org/fancy-research-tools
- Digital Humanities Craft (o. J.): Promptotyping. https://dhcraft.org/Promptotyping
- Digital Humanities Craft (o. J.): Promptotyping. https://github.com/DigitalHumanitiesCraft/Promptotyping
- Digital Humanities Craft (o. J.): promptotyping-skill. https://github.com/DigitalHumanitiesCraft/promptotyping-skill
- hackertube (o. J.): hackertube. https://hackertube.org
- Karpathy (o. J.): Beitrag auf X. https://x.com/karpathy/status/2116957135661945283
- Karpathy (o. J.): Beitrag auf X. https://x.com/karpathy/status/2004607146781278521
- Markdown Guide (o. J.): Markdown Guide. https://www.markdownguide.org
- Martin, Anthropic (o. J.): Your Old Prompts Are Making Claude Worse. https://youtu.be/ys6YQ2yfBpM, ein Video zur Anpassung älterer Prompts an aktuelle LLMs.
- OpenAI (o. J.): Tokenizer. https://platform.openai.com/tokenizer, zum Ausprobieren, in wie viele Tokens ein Text zerfällt.
- Pollin (2026): Promptotyping, Practice. Wissensdokument `knowledge/practice.md` im Repository https://github.com/DigitalHumanitiesCraft/Promptotyping
- Regesta Assertive Edition (o. J.): Regesten. https://chpollin.github.io/regesta-assertive-edition/regesten/
- Sapkota, Roumeliotis und Karkee (2026): AI Agents vs. Agentic AI: A Conceptual Taxonomy, Applications and Challenges. Information Fusion 126, 103599. https://doi.org/10.1016/j.inffus.2025.103599
- Schulhoff et al. (2024): The Prompt Report: A Systematic Survey of Prompting Techniques. https://arxiv.org/abs/2406.06608v1
- Schulhoff (o. J.): AI prompt engineering in 2025: What works and what doesn’t. https://youtu.be/eKuFqQKYRrA, ein Video zum Stand des Prompt Engineering im Jahr 2025.
- Thomas, ArtCraft (o. J.): How I cloned Adobe with AI. https://youtu.be/UCL4K36SHp0, ein Video zur Entwicklung von ArtCraft mit AI.
- Prompt Engineering (Video). https://youtu.be/Sj3F4oPWB8A
- Xu, Huang, Gao und Shang (2025): LLM-Based Agents for Tool Learning: A Survey. Data Science and Engineering 10, 533–563. https://link.springer.com/article/10.1007/s41019-025-00296-9

## 3 Tag 3: Grenzen, Skills und Prüfen

Am dritten Tag ging es zuerst darum, wo die Fähigkeiten eines AI Agent enden und welche Grenzen technisch gesichert sind. Danach hast du am Promptotyping-Skill gesehen, wie ein Arbeitsablauf als Skill festgehalten wird, und dein Projekt prüfen, testen und mit einer README dokumentieren lassen. Dazwischen standen HTML, CSS, JavaScript, JSON und Python, damit du lesen kannst, woraus dein Prototyp besteht.

### Computer Use: Claude bedient Bildschirm, Maus und Tastatur

Beim Computer Use arbeitet Claude in einer Schleife. Es macht einen Screenshot, entscheidet anhand des Bildes den nächsten Klick oder die nächste Eingabe und sieht danach nach, ob der Schritt gewirkt hat. Die Anwendung führt Klicks und Tastatureingaben in der freigegebenen Desktop-Umgebung aus. Bei der Claude API verarbeitet Anthropic die übermittelten Bildschirmbilder und Aktionsanforderungen. Welche Anwendungen und Konten erreichbar sind, hängt von den Berechtigungen dieser Umgebung ab (Anthropic 2026, Computer use tool).

Was es kann:

- **Programme ohne Schnittstelle** bedienen, mit denen kein anderes Programm direkt Daten austauschen kann.
- **Formulare** ausfüllen und Daten aus mehreren Programmen zusammentragen.
- **Die eigene Anwendung** durchklicken und testen, wie im Abnahmetest weiter unten.
- **Seine Grenzen** liegen darin, dass es langsamer ist als ein Mensch und Schritte manchmal für erledigt hält, ohne nachzusehen.

Was dabei passieren kann:

- **Angemeldete Konten**, gespeicherte Passwörter und offene Mails stehen Claude offen, denn es handelt mit allem, was im Browser geöffnet und angemeldet ist.
- **Prompt Injection** bedeutet, dass Text auf einer Webseite oder in einem Bild deine Anweisung überschreiben kann, weil das Large Language Model (LLM) diesen Text genauso liest wie deinen Auftrag.
- **Folgenreiche Schritte** wie Kaufen, Bedingungen akzeptieren oder Senden geschehen in einem Zug, ohne dass jemand dazwischen nachfragt.

Anthropic rät deshalb, Computer Use in einer eigenen virtuellen Maschine oder einem eigenen Profil laufen zu lassen, keine Zugangsdaten bereitzustellen, nur freigegebene Websites zuzulassen und folgenreiche Schritte von einem Menschen bestätigen zu lassen (Anthropic 2026, Computer use tool).

### Was technisch gilt und was nur geschrieben steht

Eine Regel in CLAUDE.md befolgt Claude meistens. Was immer gelten muss, setzt eine Einstellung technisch durch (Anthropic 2026, How Claude remembers your project). Eine Anweisung in CLAUDE.md wird zu Beginn der Session in den Kontext geladen, und das LLM berücksichtigt sie bei der Wahl der nächsten Aktion, kann sie aber im Einzelfall übergehen. Eine Einstellung wirkt im AI Harness, dem Programm zwischen LLM und Umgebung. Was der Harness nicht zulässt, wird nicht ausgeführt, gleichgültig, was das LLM anfordert. Die beiden folgenden Beispiele hast du in dieser Woche nicht eingerichtet, sie zeigen, wie eine technische Grenze im Alltag aussieht.

- **Mail-Konnektor ohne Senden** heißt, dass ein Konnektor (MCP) Claude Code ein Mailprogramm bedienen lässt, ohne dass es Mails verschicken kann. In der Thunderbird-Erweiterung sind unter „Tool Access“ Lesen und Entwürfe angehakt, Senden, Antworten, Weiterleiten und Löschen sind abgeschaltet. Abgeschaltete Werkzeuge sieht der Agent nicht, er kann also keinen Tool Call auf sie formulieren. Noch vorsichtiger ist ein Aufbau, in dem ein lokales LLM die Mails liest und nur seine Zusammenfassung weitergibt.
- **Browser-Agent im eigenen Profil** heißt, dass die Browser-Erweiterung nur im Chrome-Profil „Claude“ läuft, ohne Anmeldung und ohne gespeicherte Passwörter. Meldest du dich für eine Aufgabe an, meldest du dich danach wieder ab, damit kein Konto offen bleibt.

Beide Beispiele setzen die Ratschläge zu Computer Use um, denn der Agent bekommt nur die Werkzeuge und Zugänge, die die Aufgabe braucht, und folgenreiche Schritte wie das Senden einer Mail bleiben bei dir.

### Promptotyping

Promptotyping ist die Arbeitspraxis, mit der du in dieser Woche gearbeitet hast. Forschungs- und Arbeitsdaten werden zusammen mit ihrem Kontext in Werkzeuge übersetzt, und die Grundlage dafür ist eine gepflegte Wissensbasis im Projekt (Digital Humanities Craft o. J., Promptotyping). Der Promptotyping-Skill hält diese Arbeitspraxis so fest, dass Claude sie jedes Mal gleich ausführt, und hat fünf Befehle:

- **/promptotyping orient** öffnet eine Session und verschafft Claude einen Überblick über Projekt und Stand.
- **/promptotyping explore** erkundet die Daten und hält fest, was sie hergeben und was nicht.
- **/promptotyping distill** schreibt, was die Erkundung gezeigt hat, in die Wissensdokumente.
- **/promptotyping curate** pflegt bestehende Wissensdokumente und korrigiert einzelne Aussagen oder Anforderungen.
- **/promptotyping handoff** schließt eine Session ab, damit die nächste dort weitermachen kann.

Außerhalb des Kursordners installierst du den Skill mit diesem Prompt:

```
Install the Promptotyping skill from https://github.com/DigitalHumanitiesCraft/promptotyping-skill as its README describes for the agent you are, and check that it loads. If you cannot install it here, tell me what I have to do myself.

Then run its orient step. Tell me in plain words and in no more than ten sentences what you found, whether Promptotyping fits my aim and what comes next. I am new to this, so ask me one question at a time.
```

Der zweite Absatz begrenzt die Antwort auf zehn Sätze und verlangt eine Frage nach der anderen, damit du nicht mit einer langen Liste von Rückfragen allein bleibst. Im Kursordner geht die Installation anders.

### Den Promptotyping-Skill installieren

Im Kursordner sperrt `.claude/settings.json` den Ordner `.claude`, damit Claude seine eigenen Sicherheitsregeln nicht ändern kann. Skills liegen aber in `.claude/skills/`, also im gesperrten Ordner, und deshalb hebst du den Schutz für die Installation kurz auf.

1. Starte eine neue Session, nicht im Auto-Modus, damit du jede Aktion selbst freigibst.
2. Benenne `.claude/settings.json` im Explorer in `settings-pause.json` um.
3. Schick nur diesen Prompt ab und lies jede Rückfrage, bevor du sie bestätigst.
4. Benenne `settings-pause.json` wieder in `settings.json` um und starte Claude neu.

```
Ich habe .claude/settings.json in settings-pause.json umbenannt. Installiere den Skill von https://github.com/DigitalHumanitiesCraft/promptotyping-skill nach .claude/skills/ und prüfe, dass er lädt. Arbeite nur in diesem Ordner und mach sonst nichts.
```

Worauf du achtest:

- Bis zum Neustart gilt der Schutz des Kursordners nicht. Claude kann dann auch andere Ordner lesen und ins Netz gehen, deshalb schickst du in dieser Session keinen weiteren Auftrag ab.
- Ein Skill enthält Anweisungen und oft Skripte, die Claude auf deinem Rechner ausführt. Anthropic rät, nur selbst erstellte oder von Anthropic stammende Skills zu verwenden und bei fremden Skills vorher alle Dateien zu lesen (Anthropic 2026, Agent Skills). Den Promptotyping-Skill hat der Kursleiter selbst erstellt.
- In der VetMed sollte die Installation ein geplanter Prozess sein, in dem die IT Skills prüft, freigibt und über zentral verwaltete Einstellungen verteilt, sodass niemand den Schutz selbst abschalten muss.

### Skills

Ein Skill hält einen Arbeitsablauf fest, den Claude jedes Mal gleich ausführt. Er ist ein Ordner `.claude/skills/<name>/` mit einer Datei `SKILL.md`, die oben Name und Beschreibung und darunter die Anleitung enthält (Anthropic 2026, Extend Claude with skills). Claude kennt zu Beginn nur Name und Beschreibung aller Skills und lädt die Anleitung erst bei Bedarf, sodass viele Skills den Kontext kaum belasten. Du rufst einen Skill mit seinem Namen auf, etwa `/projekt-pruefen` oder `/promptotyping orient`, oder Claude wählt ihn selbst, wenn die Beschreibung zur Aufgabe passt. Ein Skill lohnt sich für Abläufe, die du wiederholst, für eine einmalige Aufgabe reicht ein Prompt. Das Beispiel hält den Ablauf von Hands-on 3 fest:

```
.claude/skills/projekt-pruefen/SKILL.md
---
name: projekt-pruefen
description: Macht ein Projekt verständlicher und sicherer, sichert es mit Tests ab und dokumentiert das Ergebnis. Passt vor oder nach einem größeren Umbau.
---
# Projekt prüfen
Ziel: verständlicher, sicherer, mit Tests. Das Verhalten bleibt gleich.
1. Höchstens fünf Agents mit Opus 5.5 erkunden das Projekt und prüfen Code, Sicherheit und Testlücken.
2. Tests in tests/ schreiben und laufen lassen, bevor etwas geändert wird.
3. Bestätigte Befunde in kleinen Schritten umsetzen.
4. Ein weiterer Agent prüft, ob Code, Tests und Projektwissen zusammenpassen.
5. testing.md, security-report.md und das Journal schreiben.
## Grenzen
- Keine neuen Abhängigkeiten.
- Nur Code, Tests und Projektwissen ändern.
- Eine Erwartung wird nie geändert, damit ein Test besteht.
```

Der Block zwischen den beiden Strichzeilen ist der Kopf, den Claude immer sieht. Von der Beschreibung, was der Skill tut und wann er passt, hängt ab, ob Claude ihn von sich aus wählt. Opus 5.5 ist das LLM, mit dem die Agents arbeiten sollen (Stand November 2026).

### Vibe Coding und Agentic Engineering

Die beiden Begriffe beschreiben zwei Arten, mit einem AI Agent Software zu bauen. Beim Vibe Coding gibst du einen Prompt ein, lässt Code generieren und iterierst am ausprobierten Ergebnis, was schnell geht und sich für Versuche eignet. Beim Agentic Engineering stehen Verstehen und Planen vor dem Ausführen und Testen und Validieren danach, und ein Ergebnis wird gegen das vorher festgelegte Ziel geprüft. Zum Begriff Vibe Coding siehe Karpathy (o. J.), zur Gegenüberstellung der beiden Arbeitsweisen IBM Technology (o. J.) und zur Kritik am Vibe Coding Pollin (o. J.).

| Vibe Coding | Agentic Engineering |
| --- | --- |
| Prompt | Verstehen |
| Generieren | Planen |
| Iterieren | Ausführen |
| | Testen |
| | Validieren |

Hands-on 3 gehört zur rechten Spalte, denn dein schnell entstandener Prototyp wird nun verstanden, geprüft und mit Tests abgesichert.

### Hands-on 3: Projekt prüfen, testen und dokumentieren

Ein schnell entstandener Prototyp enthält oft Code, den niemand ganz überblickt, und keine Tests, die zeigen, ob er nach einer Änderung noch tut, was er soll. Dieser Schritt macht ihn verständlicher und sicherer, ohne sein Verhalten zu ändern, und hinterlässt zwei Dokumente, die auch ohne Programmiererfahrung lesbar sind.

1. Öffne eine Session in deinem Projektordner.
2. Schick den Prompt ab und lass Claude arbeiten. Das kann bis zu einer Stunde dauern.
3. Lies danach die Zusammenfassung, `testing.md`, `security-report.md` und den Eintrag im Journal.

```
Mach den Prototyp in diesem Ordner verständlicher und sicherer und sorg dafür, dass er Tests hat. Sein Verhalten bleibt gleich, und es kommen keine neuen Abhängigkeiten dazu. Arbeite ohne Rückfragen bis zum Ende.
Orchestriere dafür höchstens fünf AI Agents mit eigenem Context Window, jeden ausdrücklich mit dem Modell Opus 5.5. Lass das Projekt zuerst erkunden und dann unabhängig prüfen: den Code, die Sicherheit und welche erwarteten Funktionen kein Test abdeckt. Gib den prüfenden Agents nur Auftrag und Kriterien mit, nicht deine Einschätzung. Am Ende prüft ein weiterer Agent, ob Code, Tests und Projektwissen zusammenpassen.
Dabei gilt:
- Du änderst nur Code, Tests und Projektwissen und löschst keine Dateien.
- Aus Datendateien liest du nur den Aufbau.
- Was das Werkzeug können soll, steht im Projektwissen. Wo es fehlt, leitest du es ab und kennzeichnest es als Annahme.
- Tests kommen nach tests/. Sie entstehen und laufen, bevor du etwas änderst, mit dem, was auf diesem Rechner schon installiert ist.
- Du setzt nur Befunde um, die du am Code bestätigt hast, in kleinen Schritten mit Testlauf.
- Du änderst nie eine Erwartung, damit ein Test besteht.
- Was das Verhalten ändern würde, bleibt ein offener Befund.
Leg zum Schluss zwei Dateien an, kurz und so geschrieben, dass sie jemand ohne Programmiererfahrung versteht. Sie kommen dorthin, wo das Projekt sein Wissen führt, sonst nach knowledge/.
- testing.md: mit welchem Befehl die Tests starten, was jede Testdatei prüft, woher jede Erwartung stammt und was von Hand geprüft werden muss.
- security-report.md: was die Seite nach außen tut, wo Daten in die Seite kommen und wie sie geschützt sind, ob Schlüssel oder personenbezogene Daten im Projekt liegen, behobene und offene Befunde nach Schwere und was nicht geprüft wurde.
Halte im Journal des Projekts fest, was du geändert, verworfen und nicht geprüft hast, und fass es mir in einfachen Worten zusammen.
```

Die Regeln im Prompt haben je einen Grund:

- **Eigenes Context Window** heißt, dass jeder Agent mit leerem Kontext beginnt und nur sieht, was ihm der orchestrierende Agent mitgibt. Gibt dieser den prüfenden Agents nur Auftrag und Kriterien mit, prüfen sie unabhängig. Bekämen sie seine Einschätzung dazu, würden sie eher bestätigen, was er schon vermutet.
- **Nur Code, Tests und Projektwissen** dürfen sich ändern, damit deine Daten unberührt bleiben.
- **Nur den Aufbau** der Datendateien zu lesen hält deren Inhalt, etwa personenbezogene Angaben, aus dem Kontext heraus.
- **Das Projektwissen** legt fest, was das Werkzeug können soll, und eine abgeleitete Erwartung steht als Annahme da, damit du sie prüfen kannst.
- **Tests zuerst** halten das bisherige Verhalten fest, sodass ein roter Test nach einer Änderung zeigt, dass sie etwas verschoben hat.
- **Nie eine Erwartung ändern** ist die wichtigste Regel. Ein Test vergleicht ein Ergebnis mit einer Erwartung. Passt ein Agent die Erwartung an, bis der Test grün ist, prüft der Test nichts mehr. Ein roter Test zeigt entweder einen Fehler im Code oder eine falsche Erwartung, und welches von beiden zutrifft, entscheidest du.
- **Offene Befunde** bleiben alles, was das Verhalten ändern würde, weil diese fachliche Entscheidung bei dir liegt.

Worauf du beim Ausführen achtest:

- Prüfe in `testing.md`, woher jede Erwartung stammt und ob die als Annahme markierten Erwartungen deiner Absicht entsprechen.
- Lies in `security-report.md` die offenen Befunde und den Teil zu dem, was nicht geprüft wurde.

### Programm, Daten und Bedienung prüfen

Ein Werkzeug kann im Programm, in den Daten und in der Bedienung versagen, und für jede Stelle gibt es eine eigene Prüfung (Anthropic 2026, Best practices for Claude Code). Hands-on 3 hat vor allem Tests angelegt.

- **Test** prüft, ob das Programm macht, was es soll, indem er ein Ergebnis mit einer Erwartung vergleicht, und ist grün oder rot.
- **Datenprüfung** prüft die Daten, bevor sie angezeigt werden, und meldet als Warnung, was fehlt oder nicht stimmt.
- **Abnahmetest** bedeutet, dass ein Agent nur Spezifikation und Seite kennt, Aufgaben im Browser erledigt und berichtet, wo es hakt.

Den Abnahmetest gab es als Demo, weil der Browser in den Kursordnern gesperrt ist. Der Agent sieht keinen Code und erlebt die Seite so wie eine Person, die sie zum ersten Mal benutzt. Der Prompt der Demo lautet:

```
Teste diese Anwendung wie eine Person, die sie zum ersten Mal benutzt. Lies in knowledge/specification.md Verhalten und Abnahmekriterien und mach daraus vier bis sechs Aufgaben. Lies keinen Code. Erledige jede Aufgabe im Browser nur mit Klicks und Tastatur und mach am Ende einen Screenshot. Schreib einen Bericht: Aufgabe, Ergebnis, wo du gezögert hast und was dich überrascht hat.
```

Der Screenshot am Ende ist ein Beleg, den du selbst ansehen kannst, und er ist nötig, weil ein Agent beim Computer Use Schritte manchmal für erledigt hält, ohne nachzusehen.

### Frontend und Backend

Eine Webanwendung besteht üblicherweise aus zwei Teilen. Das Frontend läuft im Browser, man sieht und bedient es, und es besteht aus HTML, CSS und JavaScript. Das Backend läuft auf einem Server, speichert Daten in einer Datenbank, prüft Anmeldungen und gibt dem Frontend die Daten, die es anzeigt. Die Prototypen der AI Academy bestehen nur aus einem Frontend, und eine Excel- oder CSV-Datei übernimmt die Rolle der Datenbank. Die Seite liest diese Datei nur, und was du in der Seite eingibst, geht beim Neuladen verloren, sofern das Projekt keinen Export hat.

Die folgenden Abschnitte zeigen die Teile an einer kleinen Seite, die in einer Personaldatei fehlende Qualifikationen als Befunde anzeigt. Die Bilder dazu stammen vom Hausbau.

### HTML

HTML (HyperText Markup Language) beschreibt Inhalt und Aufbau einer Webseite, also Überschriften, Absätze, Listen und Knöpfe. Es ist der Rohbau des Hauses und legt fest, welche Räume es gibt. Der Browser öffnet `index.html`, und diese Datei lädt `style.css` und `app.js`.

```
<link rel="stylesheet" href="style.css">
<script src="app.js" defer></script>
<h1>Personaldatei prüfen</h1>

<button id="knopf">
  Befunde anzeigen
</button>

<ul id="liste" hidden>
  <li>Kiefer: Qualifikation fehlt</li>
</ul>
```

- `<h1> … </h1>` umschließt die Hauptüberschrift. Die meisten Elemente stehen so zwischen einem öffnenden und einem schließenden Tag.
- `id="knopf"` gibt dem Knopf einen Namen, über den JavaScript ihn findet.
- `<ul id="liste" hidden>` ist eine Liste namens `liste`, die `hidden` versteckt, bis jemand sie sichtbar macht. `<li>` ist ein Eintrag darin.

### CSS

CSS (Cascading Style Sheets) bestimmt Farben, Schriften, Abstände und Anordnung. Es ist Farbe und Einrichtung des Hauses, und derselbe Rohbau kann damit ganz unterschiedlich aussehen. Vor den geschweiften Klammern steht, was gestaltet wird, darin steht, wie.

```
h1 {
  font-size: 28px;
}

button {
  background: teal;
  color: white;
  border-radius: 6px;
}

li {
  color: grey;
}
```

- `h1` setzt die Schriftgröße jeder Hauptüberschrift auf 28 Pixel.
- `button` gibt jedem Knopf einen blaugrünen Hintergrund (`teal`), weiße Schrift und um 6 Pixel abgerundete Ecken (`border-radius`).

### JavaScript

JavaScript ist eine Programmiersprache, die im Browser läuft, auf Klicks reagiert, Daten lädt und die Seite verändert. Im Haus ist sie die Elektrik, denn erst sie sorgt dafür, dass beim Druck auf den Schalter das Licht angeht. In deinem Projekt lädt JavaScript meist auch die Daten aus einer JSON-Datei.

```
const knopf = document.getElementById("knopf");
const liste = document.getElementById("liste");
// Wenn jemand auf den Knopf klickt …
knopf.onclick = () => {
  // … zeige die Liste der Befunde
  liste.hidden = false;
};
```

- Zeilen mit `//` sind Kommentare für Menschen, die der Browser überspringt.
- `knopf.onclick` legt fest, was bei einem Klick auf den Knopf mit `id="knopf"` geschieht, und das steht zwischen den geschweiften Klammern.
- `liste.hidden = false;` nimmt der Liste mit `id="liste"` das Versteckt-Sein, sodass die Befunde sichtbar werden. Beim Klick erscheint der Beispielbefund aus dem HTML. Das Skript liest keine JSON-Datei ein.

### JSON

JSON (JavaScript Object Notation) ist ein Textformat für Daten, das Menschen lesen und Programme verarbeiten können. Es gleicht einem ausgefüllten Formular, in dem jedes Feld einen Namen und einen Wert hat. Meist erzeugt ein Skript in `scripts/` die JSON-Datei aus deinen Daten in `data/`. Wer die Seite bekommt, bekommt auch diese Daten, deshalb gehört nichts hinein, was nicht weitergegeben werden darf.

```
[
  {
    "name": "Kiefer",
    "stufe": "AA",
    "qualifikationen": null
  },
  {
    "name": "Linde",
    "stufe": "AA",
    "qualifikationen": ["KT", "PF"]
  }
]
```

- Die eckigen Klammern außen umschließen eine Liste von Personen, jedes Paar geschweifter Klammern ist das Formular einer Person.
- Bei Kiefer steht als Qualifikation `null`, also nicht erfasst. Im HTML-Beispiel ist der zugehörige Befund als Text eingetragen.
- Bei Linde ist der Wert selbst eine Liste mit zwei Einträgen.

### Python

Python ist eine Programmiersprache, die auf deinem Rechner außerhalb des Browsers läuft. Sie liest Dateien wie Excel oder CSV, rechnet, prüft und schreibt das Ergebnis in eine neue Datei. Wenn HTML, CSS und JavaScript Rohbau, Einrichtung und Elektrik des Hauses sind, ist Python die Werkstatt daneben, in der die Teile entstehen, bevor sie ins Haus kommen. Es eignet sich, um Daten umzuwandeln, Auswertungen zu rechnen und viele Dateien auf einmal zu prüfen. Das Beispiel liest die Personalliste aus `data/` und schreibt daraus `personen.json` für die Seite. Du startest es im Terminal mit `python scripts/personen.py`.

```
import csv, json

# Personalliste lesen
with open("data/personal.csv",
          encoding="utf-8") as f:
    personen = list(csv.DictReader(f))

# Qualifikationen als Liste, leere als null
for p in personen:
    q = p["qualifikationen"]
    p["qualifikationen"] = q.split() or None

# als JSON für die Seite speichern
with open("app/personen.json", "w",
          encoding="utf-8") as f:
    json.dump(personen, f, indent=2,
              ensure_ascii=False)
```

- `import csv, json` lädt die Werkzeuge von Python für CSV- und JSON-Dateien. Zeilen mit `#` sind Kommentare.
- Der erste `with open`-Block öffnet `data/personal.csv` mit der Zeichenkodierung UTF-8, damit Umlaute richtig gelesen werden. `csv.DictReader` macht aus jeder Zeile ein Formular mit den Feldnamen aus der Kopfzeile.
- `q.split()` zerlegt den Text im Feld `qualifikationen` an den Leerzeichen in eine Liste. Ist das Feld leer, setzt `or None` den Wert „nicht erfasst“, der in JSON als `null` erscheint.
- Der zweite `with open`-Block öffnet `app/personen.json` zum Schreiben (`"w"`). `json.dump` schreibt die Liste hinein, `indent=2` rückt sie lesbar ein, und `ensure_ascii=False` lässt Umlaute als Umlaute stehen. Nutze in dieser Übung ausschließlich erfundene Daten. Der Webserver liefert `app/personen.json` aus. Eine Git-Ausnahme für `data/` schützt diese erzeugte Kopie in `app/` nicht. Trage zur Gegenprobe bei Kiefer in der Beispiel-CSV `KT` ein und führe das Python-Skript erneut aus. In `app/personen.json` steht jetzt `["KT"]`. Der Knopf „Befunde anzeigen“ zeigt weiterhin den festen HTML-Eintrag über die fehlende Qualifikation. Für eine dynamische Anzeige muss JavaScript die erzeugte JSON-Datei einlesen und die Befunde aus den Werten ableiten.

### README.md

Die README.md ist die erste Datei, die jemand in deinem Ordner öffnet. Sie sagt, was das Werkzeug ist, wie man es startet und was es braucht. Alle Projekte der AI Academy bekommen eine README nach derselben Vorlage, damit man sie nebeneinander lesen kann (Digital Humanities Craft 2026, AI Academy). Sie richtet sich an drei Leserkreise:

- **Du selbst** findest in drei Monaten über die README wieder in dein Projekt.
- **Kolleginnen und Kollegen** sehen, ob das Werkzeug zu ihrer Aufgabe passt und wie sie es starten.
- **Die IT** liest in „Technik auf einen Blick“, welche Sprachen, Abhängigkeiten und Verbindungen nach außen ein Betrieb mit sich bringt.

Die Vorlage in Kurzform:

```
# Name des Werkzeugs
Ein Satz: was es tut und für wen.
## Stand
Prototyp, Datum, fachlich geprüft, Freigabe
## Starten
Schritte für eine andere Person
## Technik auf einen Blick
Art der Anwendung, Sprachen, Abhängigkeiten,
Verbindungen nach außen, LLM zur Laufzeit,
Datenhaltung, Anmeldung, Bedarf im Betrieb
## Daten
Herkunft, echt oder erfunden, Personenbezug
## Ordner und Skripte
Je Skript Zweck, Eingabe, Ausgabe, Aufruf
## Geprüft
knowledge/testing.md, knowledge/security-report.md
## Grenzen und offene Fragen
## Zuständig und Entstehung
```

„Stand“ sagt, ob das Werkzeug fachlich geprüft und freigegeben ist, damit niemand einen Prototyp für ein freigegebenes Werkzeug hält. „Geprüft“ verweist auf die beiden Dateien aus Hands-on 3. Die vollständige Vorlage im Repository erläutert jeden Abschnitt und schreibt vor, dass Unbekanntes als „offen“ dasteht und nicht geschätzt wird.

### Hands-on 4: README nach der Vorlage schreiben

Dieser Schritt ersetzt die bisherige README durch eine nach der gemeinsamen Vorlage, sodass alle, die dein Werkzeug nachnutzen oder online stellen, Technik, Daten und Grenzen an derselben Stelle finden wie bei allen anderen Projekten.

1. Schick den Prompt ab und lass Claude arbeiten.
2. Lies die neue README.md.
3. Prüf in „Technik auf einen Blick“ vor allem die Zeilen zu Verbindungen nach außen und LLM zur Laufzeit.
4. Ergänze, was als „offen“ markiert ist und nur du weißt, etwa die Zuständigkeit und den Stand der fachlichen Prüfung.

```
Schreib die README.md dieses Projekts neu. Ändere sonst keine Datei.
1. Lade die Vorlage von https://raw.githubusercontent.com/DigitalHumanitiesCraft/ai-academy/main/README-VORLAGE.md und halte dich an ihre Abschnitte und ihre Reihenfolge.
2. Lies knowledge/ und den Code. Übernimm aus der alten README, was stimmt.
3. Belege jede Zeile der Tabelle „Technik auf einen Blick“ mit einer Datei. Nenne zu jeder Abhängigkeit Version und Lizenz.
4. Was du nicht belegen kannst, steht als „offen“ da. Schätze nichts.
5. Erklär mir zum Schluss in einfachen Worten, was jede Zeile der Tabelle bedeutet, welche Angaben offen geblieben sind und wer sie klären kann.
```

Worauf du achtest:

- Die Verbindungen nach außen und ein LLM zur Laufzeit entscheiden darüber, ob Daten deinen Rechner verlassen, und diese Zeilen liest die IT zuerst.
- Steht in der Tabelle eine Angabe ohne Beleg durch eine Datei im Projekt, frag nach, woher sie stammt.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Anthropic (2026): Computer use tool. https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
- Anthropic (2026): How Claude remembers your project. https://code.claude.com/docs/en/memory
- Anthropic (2026): Agent Skills. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Anthropic (2026): Extend Claude with skills. https://code.claude.com/docs/en/skills
- Anthropic (2026): Best practices for Claude Code. https://code.claude.com/docs/en/best-practices
- Digital Humanities Craft (o. J.): Promptotyping. https://dhcraft.org/Promptotyping/
- Digital Humanities Craft (o. J.): promptotyping-skill. https://github.com/DigitalHumanitiesCraft/promptotyping-skill
- Digital Humanities Craft (2026): AI Academy. https://github.com/DigitalHumanitiesCraft/ai-academy
- IBM Technology (o. J.): Vibe Coding vs. Agentic Coding: Which Should You Use? https://youtu.be/h4tHDFCPmQE, ein Video, das die beiden Arbeitsweisen gegenüberstellt.
- Karpathy, Andrej (o. J.): Vibe Coding. https://x.com/karpathy/status/1886192184808149383, zum Begriff Vibe Coding.
- Pollin, Christopher (o. J.): „Haters gonna hate“: Warum die Kritik an Vibe Coding berechtigt ist – und welche Proto-AGI-Potenziale sie übersieht. https://dhcraft.org/excellence/blog/Vibe-Coding

## 4 Tag 4: Versionieren und weitergeben

Am vierten Tag ging es darum, die Arbeit der ersten Tage festzuhalten und weiterzugeben. Du hast gesehen, was Git mit den Ständen deines Ordners macht, dein Projekt mit Claude Code in ein privates Repository auf GitHub gebracht und gelernt, in GitHub Desktop Änderungen festzuhalten, hochzuladen und abzugleichen. Dazu kamen eine Aufräumrunde im gewachsenen Projekt und Issues als Aufgaben im Repository.

### Datei und Version

Eine Datei ist ein benannter Inhalt auf deinem Rechner, etwa Text (.txt), ein Bild (.jpg), Musik (.mp3), TEI XML (.xml) oder JavaScript (.js). Eine Version ist der Inhalt einer Datei zu einem bestimmten Zeitpunkt, und jede Änderung erzeugt eine neue Version. Das folgende Beispiel zeigt dieselbe XML-Datei in zwei Versionen.

Version 1:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<memo>
  <body>
     <p>Yoda says,
       “For your support thank I must!”
     </p>
  </body>
</memo>
```

Version 2:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<memo>
  <body>
     <p>Yoda says,
        <q>For your support thank I must!</q>
     </p>
  </body>
</memo>
```

Die erste Zeile erklärt die Datei zu XML in der Zeichenkodierung UTF-8. Das Element `memo` umschließt den Text, `body` seinen Hauptteil und `p` einen Absatz. In Version 1 steht das Zitat in typografischen Anführungszeichen, in Version 2 ist es mit dem Element `q` ausgezeichnet, sodass ein Programm das Zitat als solches erkennen kann. Alles andere ist gleich geblieben. Genau diesen Unterschied zwischen zwei Versionen zeigt dir Git später Zeile für Zeile an.

### Git und GitHub

Ohne Versionsverwaltung kennt dein Ordner nur den jeweils letzten Stand, und eine missglückte Änderung lässt sich schwer zurücknehmen. Git hält jeden Stand deines Ordners auf deinem Rechner fest. Für die Arbeit mit einem AI Agent heißt das, dass jeder Schritt nachvollziehbar wird und sich zurücknehmen lässt. GitHub ist eine Plattform, auf der solche Ordner als Repositories online liegen, GitLab ist eine vergleichbare Plattform. Zwischen deinem Rechner, GitHub und einem anderen Rechner wandern Stände in beide Richtungen.

- **Commit** ist ein festgehaltener Stand mit einer kurzen Nachricht, die sagt, was sich geändert hat. Zu jedem Commit kommst du zurück.
- **Push** lädt deine Commits auf GitHub oder GitLab.
- **Pull** holt neue Stände von dort in deinen Ordner, etwa solche, die du auf einem anderen Rechner gemacht hast.

Was du auf GitHub hochlädst, liegt auf den Servern eines externen Anbieters. Lade deshalb nur hoch, was keine Daten der Universität enthält. Wer Git gründlicher lernen will, findet unter Quellen ein Buch, einen Onlinekurs, einen Überblicksartikel und zwei Tutorials (Chacon und Straub 2014).

### Aufräumrunde

Nach einigen Tagen Arbeit enthält ein Projekt doppelte Wissensdokumente, Code, den nichts mehr aufruft, und Dateien, die niemand braucht. Die Aufräumrunde räumt das kontrolliert auf. Claude verteilt die Analyse auf Subagents und liest zuerst nur. Erst wenn du die begründete Liste gesehen und freigegeben hast, ändert es etwas. So entscheidest du über jede Löschung und jede Zusammenführung selbst, und Wissen, das nur in einem der Dokumente steht, geht nicht verloren.

```
Wir machen eine kontrollierte Aufräumrunde in diesem gewachsenen Projekt. Orchestriere dafür Subagents und analysiere zuerst nur lesend:
* Wo gibt es Redundanzen in den Wissensdokumenten und welche Dokumente können wir zusammenführen? Liste und begründe das!
* Wo gibt es Code (CSS, HTML, JS etc.), den wir löschen können?
* Welche Dateien können wir grundsätzlich löschen?
Lege mir die Ergebnisse als begründete Liste vor und warte auf meine Freigabe, bevor du etwas änderst. Stelle sicher, dass beim Löschen und Zusammenführen keine wichtigen Informationen verloren gehen.
```

Die Runde löst Redundanzen auf und löscht Dateien. Derselbe Ablauf aus Analyse, begründeter Liste und Freigabe eignet sich für das Refactoring, also das Umbauen von Code, ohne dass sich sein Verhalten ändert. Ein Beispiel-Prompt dafür lautet:

```
Refactore das HTML, CSS und JavaScript. Liste und begründe
```

Vor einer solchen Runde lohnt sich ein Commit, weil du dann jeden Schritt der Aufräumarbeit mit dem Stand davor vergleichen und notfalls zurücknehmen kannst.

### Hands-on 5: GitHub einrichten

In diesem Schritt bekommt dein Projekt eine Versionsgeschichte und eine Kopie in einem privaten Repository auf GitHub. Claude Code führt dich durch die Befehle, die Entscheidungen und die Anmeldung bleiben bei dir.

1. Git ist installiert, das hat die IT erledigt.
2. Leg auf github.com/signup ein Konto mit deiner Vetmeduni-Adresse an.
3. Schick den Prompt ab. Claude führt dich durch drei Schritte, ein neues Repository anlegen, dein Projekt damit verbinden und den ersten Commit machen. Verwende für das Übungsrepository nur erfundene Daten. Prüfe vor dem Staging und vor jedem Export auch die erzeugten Dateien unter `app/` auf Inhalte, die du nicht weitergeben darfst.
4. Vereinbar mit Claude eine Regel, wann und wie künftig committet wird.

```
Ich möchte dieses Projekt mit Git versionieren und in ein privates Repository auf GitHub hochladen. Ich habe Git noch nie benutzt, führ mich Schritt für Schritt durch und stell mir Fragen einzeln. Passwörter gebe ich nur im Browser ein, nie im Chat.

Prüf zuerst, ob Git installiert ist und du hier Git-Befehle ausführen darfst. Schlag mir dann drei kurze Namen für das Repository vor. Zeig mir vor dem ersten Commit, welche Dateien hineinkommen, und lass Schlüssel und vertrauliche Daten draußen. Das Repository auf github.com lege ich selbst an, sag mir, wie.
```

Worauf du beim Ausführen achtest:

- Passwörter und Anmeldedaten gibst du nur im Browser ein und nie im Chat, weil alles im Chat an den Anbieter des Large Language Model (LLM) geht.
- Sieh dir die Liste der Dateien vor dem ersten Commit genau an. Schlüssel, vertrauliche Daten und Daten der Universität gehören nicht hinein.
- Wähle beim Anlegen auf github.com ein privates Repository.
- Der Hook aus Tag 1 sperrt Befehle, die aus deinem Arbeitsordner hinausführen. Er hat funktioniert und war für Git fast zu streng. Im Kurs haben wir die Sperre angepasst. Meldet Claude eine Sperre, lass dir erklären, was gesperrt wurde, bevor du etwas änderst.
- Die Commit-Regel aus Schritt 4 hält Claude am besten in `CLAUDE.md` fest, damit sie auch in der nächsten Session gilt.

### GitHub Desktop

GitHub Desktop ist ein Programm, das Git-Vorgänge als Fenster und Schaltflächen zeigt. Dort siehst du, was Claude Code oder du selbst geändert habt, und hältst es fest, ohne einen Befehl einzutippen. Die Namen der Bereiche und Schaltflächen geben den Stand November 2026 wieder.

- **Commit** entsteht im Bereich Changes. Dort stehen die geänderten Dateien, rechts daneben die geänderten Zeilen. Du setzt bei den Dateien, die in den Commit sollen, ein Häkchen, schreibst eine kurze Nachricht und klickst Commit to main. `main` ist der Name des Hauptzweigs deines Repositories.
- **Push** läuft über die Schaltfläche Push origin oben rechts, die deine Commits auf GitHub lädt. `origin` ist der Name, unter dem dein Ordner das Repository auf GitHub kennt.
- **History** listet alle Commits mit ihren Nachrichten. Ein Klick auf einen Commit zeigt die Änderungen, die er enthält.

### Abgleichen

Sobald ein Repository auf GitHub liegt, kann sich dort etwas ändern, ohne dass dein Ordner es weiß, etwa durch eine Bearbeitung direkt auf github.com, durch einen anderen Rechner oder durch eine andere Person. In der Demo im Kurs wurde README.md auf github.com geändert und die Änderung dann in den Ordner geholt.

- **Fetch und Pull** sind zwei Schaltflächen. Fetch origin fragt GitHub, ob es neue Commits gibt, und ändert an deinen Dateien noch nichts. Gibt es welche, holt Pull origin sie in deinen Ordner.
- **Konflikt** entsteht, wenn zwei Änderungen nicht von selbst zusammenpassen. Änderungen an verschiedenen Zeilen führt Git selbst zusammen. Ändern zwei Personen dieselbe Zeile, entscheidest du, welche Fassung bleibt, oder lässt Claude zusammenführen. Das passiert vor allem, wenn mehrere an einem Repository arbeiten.

Wer allein an einem Rechner arbeitet, begegnet einem Konflikt selten. Ein Fetch vor dem Weiterarbeiten zeigt dir trotzdem früh, ob auf GitHub etwas Neues liegt.

### Issues

Ein Issue ist eine Aufgabe im Repository, mit Beschreibung, Checkliste und Kommentaren. Es liegt auf GitHub neben dem Code, den es betrifft, sodass du und andere sehen können, was offen ist und was besprochen wurde.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Chacon, Scott und Ben Straub (2014): Pro Git. https://git-scm.com/book
- openHPI (o. J.): Let’s Git – Versionsverwaltung und OpenSource. https://open.hpi.de/courses/git2020. Ein niederschwelliger Onlinekurs für den Einstieg.
- Blischak, John D., Emily R. Davenport und Greg Wilson (2016): A quick introduction to version control with Git and GitHub. PLoS Computational Biology 12(1), e1004668. https://pmc.ncbi.nlm.nih.gov/articles/PMC4718703/
- W3Schools (o. J.): Git and GitHub Introduction. https://www.w3schools.com/git/git_intro.asp?remote=github. Ein Tutorial zum Nachklicken.
- Amigoscode (2021): Git and GitHub Tutorial For Beginners | Full Course. https://www.youtube.com/watch?v=3fUbBnN_H2c. Eine Einführung auf YouTube, die sich an Programmiererinnen und Programmierer richtet.

## 5 Tag 5: Betrieb mit echten Daten und Wissenspflege

Am letzten Tag ging es um die Frage, wie ein Prototyp mit echten Daten arbeitet, ohne dass Claude Code diese Daten zu sehen bekommt. Dafür hast du Entwicklungs- und Produktivordner getrennt, eine Regel für echte Daten in die CLAUDE.md aufgenommen und eine Testrunde durchgespielt. Danach folgten ein Überblick über Subagents, MCP, RAG und Memory und die Einrichtung eines Obsidian-Vaults für dein Projektwissen.

### Entwicklung und Produktivsystem

Bis zum vierten Tag hat Claude Code nur mit erfundenen Beispieldaten gearbeitet. Sobald ein Prototyp echte Daten verarbeiten soll, reicht die Absicherung des Arbeitsordners vom ersten Tag nicht mehr aus, weil ein Hook oder eine Regel nicht zu hundert Prozent schützt. Claude Code, das Programm zwischen dem Large Language Model (LLM) und deinem Rechner, kann auf Umwegen an echte Daten kommen. Es kann ein Python-Skript schreiben und ausführen, das Dateien außerhalb des Arbeitsordners liest, während die Sperre nur den Aufruf des Skripts prüft. Es kann auch localhost aufrufen, also die Adresse deines eigenen Rechners, während dort der Prototyp mit den echten Daten läuft, und bekommt die Daten so über den Webserver geliefert. Die Gegenmaßnahmen lassen sich in drei Stufen ordnen, die mit der Sensibilität der Daten steigen.

- **Minimum** ist eine Regel in der CLAUDE.md, dazu Zugriffssperren in den Einstellungen und abgeschaltete Automatik-Modi, am besten über verwaltete Einstellungen, die das Projekt nicht überschreiben kann.
- **Besser** ist es, die echten Daten nur während des Tests einzubinden, etwa als verschlüsseltes Laufwerk, und danach das Laufwerk auszuhängen und den Webserver zu beenden, sodass ein Umweg außerhalb des Tests nichts findet.
- **Sauber** ist es, Claude Code komplett einzuschließen, in einem Dev Container (Docker), also einer abgeschlossenen Umgebung auf dem eigenen Rechner, oder in der Cloud. Der Produktivordner existiert für Claude Code dann gar nicht.

Auch diese Stufen haben Grenzen. Unter Windows gibt es die eingebaute Sandbox von Claude Code nur über WSL2, das Windows-Subsystem für Linux (Stand November 2026). Was Claude Code einmal gelesen hat, ist an das LLM und damit an dessen Anbieter übertragen, und keine spätere Sperre holt es zurück. Ruft der Prototyp selbst die API eines LLM auf, gehen die echten Daten an diesen Dienst, gleichgültig, wie gut der Ordner gegen Claude Code gesperrt ist. Lokal gibt es also keine hundertprozentige Sperre, und je sensibler die Daten sind, desto höher sollte die Stufe sein. Mit Claude Code in der Cloud liegen die echten Daten gar nicht erst in seiner Reichweite.

In der Academy arbeitete Claude Code deshalb nur im Entwicklungsordner mit Beispieldaten und öffnete den Produktivordner nie. Die echten Daten hast du selbst im Produktivordner geöffnet, ohne Claude Code.

### Fehler, die erst mit echten Daten auffielen

Beispieldaten sind nach der Beschreibung der echten Daten erfunden, und diese Beschreibung weicht an manchen Stellen von der Wirklichkeit ab. Im Kurs fielen dabei zwei Arten von Fehlern auf. Claude Code hatte Inhalte ab und zu fest in die Seite geschrieben, statt sie aus den Daten zu lesen, was erst mit echten Daten sichtbar wurde. Außerdem waren erfundene und echte Daten ab und zu unterschiedlich aufgebaut.

In beiden Fällen folgte eine weitere Feedback-Runde im Entwicklungsordner. Dein Feedback beschreibt den Fehler in Worten, also welche Anzeige fehlt oder welcher Aufbau abweicht, ohne Namen, Zahlen oder Screenshots aus den echten Daten. So kann Claude Code den Fehler an den Beispieldaten nachstellen und beheben.

### Lokaler Webserver und start.bat

Die Prototypen der Academy sind Webseiten, die eine Datendatei lesen. Damit der Browser sie öffnen darf, braucht es einen Webserver, ein Programm, das die Dateien eines Ordners an den Browser gibt. Er läuft auf deinem Rechner unter einer Adresse wie http://127.0.0.1:8100, wobei 127.0.0.1 für den eigenen Rechner steht und die Zahl nach dem Doppelpunkt der Port ist, über den der Rechner mehrere Programme unterscheidet. Die Datei start.bat, eine Textdatei mit Befehlen, die Windows nach einem Doppelklick ausführt, startet den Webserver ohne Kommandozeile und öffnet die Seite im Browser. Wer ihr Fenster schließt, beendet den Server.

```
@echo off
rem in den Ordner dieser Datei wechseln
cd /d "%~dp0"
rem die Seite im Browser öffnen
start "" http://127.0.0.1:8100
rem den Webserver starten, nur für diesen Rechner
python -m http.server 8100 --bind 127.0.0.1 --directory app
```

- `@echo off` unterdrückt, dass Windows jeden Befehl im Fenster wiederholt, und Zeilen mit `rem` sind Kommentare.
- `cd /d "%~dp0"` wechselt in den Ordner, in dem start.bat liegt, auch auf ein anderes Laufwerk, sodass es keine Rolle spielt, von wo aus du die Datei startest.
- `start "" http://127.0.0.1:8100` öffnet die Adresse im Standardbrowser, und die leeren Anführungszeichen sind der Fenstertitel, den der Befehl erwartet. Weil der Browser vor dem Server startet, erscheint die Seite manchmal erst nach einem Neuladen.
- `python -m http.server 8100 --bind 127.0.0.1 --directory app` startet den in Python eingebauten Webserver auf Port 8100 für die Dateien im Ordner app (Python Software Foundation 2026).

Die Angabe `--bind 127.0.0.1` sorgt dafür, dass der Server nur dem eigenen Rechner antwortet. Ohne sie ist er an alle Netzwerkadressen des Rechners gebunden, und andere Geräte im selben Netz könnten die Seite mit den echten Daten abrufen. Verwende pro Projekt einen eigenen Port. Ist er belegt, prüfe, welcher Projektserver dort läuft, bevor du Daten öffnest. Für die Übung legst du eine `index.html` mit dem Text „Academy-Test“ in `app/` und eine erfundene `test.csv` in den benachbarten Ordner `data/`. Öffne die Startadresse. Du solltest „Academy-Test“ sehen. Hänge dann `/data/test.csv` an die Adresse an. Bei diesem Ordneraufbau meldet der Server 404. Die CSV liegt außerhalb des ausgelieferten Ordners. Lege dafür in app/ keine symbolischen Verknüpfungen auf andere Ordner an, da der Server ihnen folgt.

### Entwicklung und Produktiv trennen

Die Trennung beruht auf zwei Kopien derselben Anwendung. Im Entwicklungsordner arbeitet Claude Code mit Beispieldaten, der Produktivordner ist die Kopie für die echten Daten, und Claude Code öffnet ihn nie. In beiden Ordnern liegt die Anwendung in app/ und liegen die Daten in data/, und die Seite zeigt an, in welchem Ordner sie läuft. data/ steht in .gitignore, bevor der Produktivordner entsteht, damit Git den Ordner auslässt und die Daten nicht ins Repository kommen.

Den Produktivordner legst du als zweiten Klon des Repositorys mit GitHub Desktop an und den Ordner data/ darin selbst. „Pull origin“ bringt eine neue Fassung der Anwendung in den Produktivordner und lässt die Daten unberührt. Commit und Push finden nur im Entwicklungsordner statt. Im Kurs wurde der Produktivordner von Hand kopiert. Den Umbau des Entwicklungsordners übernimmt Claude Code mit dem folgenden Prompt.

```
Bereite dieses Projekt auf einen getrennten Produktivordner vor. Leg die ganze Anwendung in app/. Trag data/ in .gitignore ein und nimm die Beispieldaten aus der Versionierung, ohne sie zu löschen. Leg eine start.bat mit festem Port an, die an 127.0.0.1 gebunden ist. Zeig auf der Seite an, in welchem Ordner sie läuft. Sag mir vorher, was du änderst.
```

- Aus der Versionierung genommen heißt nur, dass Git die Beispieldaten nicht mehr erfasst. Sie bleiben im Entwicklungsordner liegen.
- Lies den Änderungsplan, bevor du zustimmst, vor allem, welche Dateien nach app/ wandern.

### Regel für echte Daten in der CLAUDE.md

Zur getrennten Ordnerstruktur kommt eine Regel in der CLAUDE.md des Entwicklungsordners. Sie sagt Claude Code, dass echte Daten außerhalb des Arbeitsordners liegen und es dort nicht zugreift, auch nicht über Skripte oder einen laufenden Webserver. Der Platzhalter `<PFAD>` steht für den Ort des Produktivordners. Weil eine Regel in der CLAUDE.md als Kontext wirkt, befolgt Claude Code sie meistens, aber nicht in jedem Fall. Was immer gelten muss, setzt eine Einstellung technisch durch, etwa eine Deny-Regel oder ein Hook.

```
Bitte nimm die Regel unten in die CLAUDE.md dieses Projekts auf und passe sie an. Lies dafür nur die CLAUDE.md und die Projektdoku, keine Datendateien. Wo echte Daten liegen und an welche Adressen der Code Daten schicken darf, entnimm der Doku. Steht es dort nicht, frag mich, statt zu raten. Ergänze, welche echten Werte hier besonders heikel sind, und führe die Regel mit Bestehendem zusammen, ohne etwas zu doppeln. Zeig mir die Fassung, bevor du die Datei änderst. Probier nicht aus, ob die Regel oder eine technische Sperre hält, und sag mir, falls im Projekt keine technische Sperre (Hook, Einstellungen) eingerichtet ist.

## Echte Daten

Echte oder vertrauliche Daten liegen nie in diesem Arbeitsordner, sondern außerhalb (in diesem Projekt: `<PFAD>`). Greif auf nichts außerhalb des Arbeitsordners zu, weder direkt noch über Skripte, Verknüpfungen, Umgebungsvariablen, Netzwerkpfade oder einen laufenden Webserver. Skripte, die du schreibst oder startest, öffnen nur Dateien im Arbeitsordner. Code, den du schreibst, schickt Daten nur an die Adressen, die in der Projektdokumentation genannt sind. Zeigt die Person dir echte Werte (Screenshot, Fehlermeldung, Zahlen, Namen), verarbeite sie nicht weiter und bitte um eine Beschreibung in Worten ohne echte Werte. Sperrt eine technische Regel einen Zugriff, erkläre kurz, was und warum, statt einen Umweg zu suchen.
```

- Dass Claude Code nicht ausprobieren soll, ob die Sperre hält, ist Absicht, weil ein solcher Test genau den Zugriff versuchen würde, den die Regel verhindern soll.
- Die Adressen, an die Code Daten schicken darf, betreffen vor allem Prototypen, die selbst die API eines LLM aufrufen.
- Meldet Claude Code, dass keine technische Sperre eingerichtet ist, holst du das mit Deny-Regeln oder einem Hook nach.

### Eine Testrunde mit echten Daten

Eine Testrunde findet vollständig im Produktivordner statt, und Claude Code bleibt dabei außen vor. Erst das Ergebnis geht, in Worten beschrieben, zurück in den Entwicklungsordner, und die Runde wiederholt sich, bis die Anwendung mit den echten Daten so arbeitet, wie sie soll.

1. Im Produktivordner holt „Pull origin“ in GitHub Desktop die aktuelle Fassung der Anwendung.
2. Ein Doppelklick auf start.bat öffnet die Anwendung im Browser.
3. Du lädst die echten Daten und gehst die Anwendung einmal ganz durch.
4. Auffälligkeiten notierst du in Worten, ohne echte Werte.
5. Du schließt das Fenster von start.bat und beendest damit den Webserver.
6. Das Feedback geht im Entwicklungsordner an Claude Code. Die nächste Runde beginnt wieder mit dem Pull.

Der fünfte Schritt ist wichtig, weil ein laufender Server mit echten Daten genau der Umweg über localhost ist. Wer mit einem verschlüsselten Laufwerk arbeitet, hängt es an dieser Stelle auch aus.

### Subagents, Agent Teams und Dynamic Workflows

Ein AI Agent kann eine größere Aufgabe auf mehrere Instanzen verteilen. Die drei Formen in Claude Code unterscheiden sich darin, wer unterwegs entscheidet, wie es weitergeht (Stand November 2026).

- **Subagents** sind Helfer, an die ein Hauptagent Teilaufgaben abgibt, und nach jedem Ergebnis entscheidet der Hauptagent, was als Nächstes passiert. Sie arbeiten mit eigenem Context Window und kennen nur ihren Auftrag, sodass ihr Lesen das Context Window des Hauptagenten nicht füllt (Anthropic 2026, Subagents).
- **Agent Teams** bestehen aus einem Team Lead und eigenständigen Sessions, die sich über eine gemeinsame Aufgabenliste und direkte Nachrichten selbst abstimmen. Das eignet sich für ein Review aus mehreren Blickwinkeln und für konkurrierende Hypothesen. Die Funktion ist experimentell (Anthropic 2026, Orchestrate teams of Claude Code sessions).
- **Dynamic Workflows** beruhen auf einem Skript, das Claude Code schreibt, das den Ablauf vorab festlegt und viele Subagents steuert, sodass unterwegs kein Agent mehr entscheidet. Mit dem Schalter Ultracode plant Claude Code für jede größere Aufgabe selbst einen Workflow (Anthropic 2026, Workflows).

### Model Context Protocol (MCP), Retrieval-Augmented Generation (RAG) und Memory

Ein LLM kennt nur, was in seinem Context Window steht, und behält von einem Aufruf zum nächsten nichts. MCP, RAG und Memory geben ihm darüber hinaus Fähigkeiten und Wissen, und das Video „Skills vs MCP vs RAG vs Memory“ unter den Quellen stellt sie zusammen mit Skills nebeneinander.

- **Model Context Protocol (MCP)** ist ein offener Standard, über den ein LLM an andere Programme und Datenquellen angeschlossen wird, etwa Datenbanken, Dateien oder einen Kalender. Ein MCP-Server bietet drei Arten von Fähigkeiten an. Tools ruft das LLM über einen Tool Call auf, etwa für eine Berechnung. Resources liefern Inhalte für Nutzende oder LLM, etwa eine Dokumentation, und Prompts sind Vorlagen, die Nutzende aufrufen, etwa Stilregeln für Code (Hugging Face o. J.).
- **Retrieval-Augmented Generation (RAG)** gibt einem LLM Zugriff auf eigene Dokumente, etwa Word-, PowerPoint- oder Excel-Dateien, die einmal aufbereitet und in einem Suchspeicher abgelegt werden. Bei einer Frage findet das System passende Textabschnitte (Retrieval), ergänzt damit den Prompt (Augmentation), und das LLM erzeugt daraus die Antwort samt Quellen (Generation). Wie gut die Dokumente aufbereitet sind, bestimmt, wie gut die Antworten werden (Woodlock o. J.).
- **Memory** gibt einem LLM ein „Gedächtnis“ über einzelne Gespräche hinaus, indem das System selbst Notizen zu Vorlieben, Korrekturen und Vorhaben speichert, laufend oder nach Gesprächsende. Zu Beginn lädt es ein Inhaltsverzeichnis, einzelne Notizen holt es bei Bedarf, und auf Wunsch durchsucht es frühere Gespräche. Die Notizen lassen sich einsehen, ändern und löschen (Anthropic 2026, How Claude remembers your project; OpenAI o. J.).

Memory wirkt wie die CLAUDE.md als Kontext, den das LLM liest. Sicher verhindern lässt sich etwas nur mit einem Hook, bei einer Notiz im Memory ebenso wie bei der Regel zu echten Daten in der CLAUDE.md.

### Obsidian und agentisches Wissensmanagement

Seit dem ersten Tag sammelt dein Projekt sein Wissen in knowledge/, und je größer dieser Ordner wird, desto mehr lohnt es sich, ihn so zu ordnen, dass du und Claude Code darin finden, was ihr sucht. Obsidian, ein digitaler Zettelkasten, ist eine Notiz- und Wissensmanagement-Anwendung, die Notizen als Markdown-Dateien in einem lokalen Ordner speichert, dem Vault. Weil die Daten als einfache Textdateien auf dem eigenen Computer liegen, kann Claude Code sie direkt lesen und bearbeiten. Drei etablierte Felder beschreiben, was ein solcher Vault leistet.

| Feld | Gegenstand | Ablauf |
| --- | --- | --- |
| Wissensmodellierung | Konstruktion einer Wissensbasis, in der die Konzepte einer Domäne identifiziert, formal repräsentiert und abfragbar gemacht werden (Russell und Norvig 2020) | Aufgabe bestimmen, Fachwissen sammeln, Vokabular festlegen, allgemeines Domänenwissen kodieren, den Einzelfall beschreiben, Abfragen stellen, die Wissensbasis prüfen und korrigieren |
| Persönliches Informationssystem | Umgang mit eigener Information über Formate und Orte hinweg, im Dienst von Zielen und Rollen. Fragmentierung ist ein zentrales Problem. Ein wichtiges Konzept ist die Personal Information Collection (Jones et al. 2017) | Erwerben und erstellen, speichern und organisieren, pflegen und wiederfinden, nutzen und verteilen |
| Projektmanagement | Planung, Steuerung und Kontrolle eines Vorhabens innerhalb seiner Rahmenbedingungen. | Die Kursübung gliedert sich in Initiierung, Planung, Durchführung, Überwachung und Steuerung sowie Abschluss. |

Mit Claude Code bedient ein Obsidian-Vault alle drei Felder. Links, Tags und Ordnerhierarchien bilden Relationen, die sich an das Fachgebiet anpassen lassen und die Claude Code beim Arbeiten nutzt. Der Vault organisiert eigene Notizen und Forschung und dient strategisch der Organisation von Projekten und operativ der Planung laufender Arbeit. Eine Einführung gibt das Video „Wissens- und Projektmanagement mit Obsidian und Claude Code“ vom 17.04.2026 unter den Quellen.

### How Steph Ango uses Obsidian

Wie man einen Vault organisiert, ist eine Stilfrage. Steph Ango, CEO von Obsidian, empfiehlt in seinen veröffentlichten Prinzipien einen einzigen Vault, den Verzicht auf Ordner zur Organisation, nur Standard-Markdown, Kategorien und Tags im Plural, reichlich interne Links, Datumsangaben überall im Format YYYY-MM-DD, Bewertungen auf einer Skala mit sieben Stufen und eine einzige Aufgabenliste pro Woche (Ango o. J.). Das ist ein minimalistischer, linkbasierter Stil unter mehreren, und die Prinzipien sind Ausgangspunkte für eigene Entscheidungen. In der Academy nutzt der Vault trotzdem drei kleine Ordner, weil Projektwissen, Quellen und eigene Notizen verschiedene Zwecke haben.

### Hands-on 6: Obsidian einrichten

In diesem Hands-on macht Claude Code aus deinem knowledge/-Ordner einen Obsidian-Vault, in dem du dein Projektwissen liest, den Stand der Arbeit siehst und eigene Notizen ablegst. Die Struktur legst du gemeinsam mit Claude Code fest, und der Text der Dokumente bleibt unverändert.

1. Kopiere den Ordner knowledge im Explorer und nenn die Kopie knowledge-sicherung.
2. Schick den Prompt ab.
3. Lies den Vorschlag, beantworte die Fragen und gib dein OK.
4. Starte Obsidian und klick bei „Ordner als Vault öffnen“ auf „Öffnen“. Wähl den Ordner knowledge. Der Projektordner ai-academy ist der falsche, weil Obsidian sonst das ganze Projekt als Vault behandelt.
5. Öffne die Startseite, die Claude Code dir nennt.
6. Leg in deinem Notizen-Ordner eine neue Notiz an und schreib zwei, drei Sätze hinein. Frag Claude Code, was in der Notiz steht und zu welchen Dokumenten sie passt.

```
Mach aus knowledge/ einen einfachen Obsidian-Vault, in dem ich mein Projektwissen lese, sehe, wo die Arbeit steht, und Notizen ablege. Wie er organisiert ist, entscheide ich, du führst mich durch. Der Text der Dokumente bleibt, du ergänzt nur Kopf und Links und löschst nichts.

1. Lies knowledge/ und sieh nach, was es im Projekt sonst gibt. Orientier dich an https://github.com/chpollin/second-brain-vault und überleg, was davon zu meinem Projekt passt und was ich ohne technische Ausbildung weiterpflegen kann.
2. Schlag mir eine Struktur vor, als Ordnerbaum mit einer Zeile je Eintrag und so einfach wie möglich. Sie braucht eine Startseite, die jedes Dokument verlinkt und in einem Satz sagt, wofür man es liest, einen Ort für den Stand der Arbeit und einen für meine Notizen.
3. Stell mir höchstens drei Fragen zu dem, was nur ich entscheiden kann, einzeln und jeweils mit deiner Empfehlung. Alles andere entscheidest du.
4. Bau den Vault nach meinem OK. Links sind Markdown-Links mit relativem Pfad, auch in den Einstellungen von Obsidian. Halte in CLAUDE.md fest, wie du den Vault künftig mitpflegst. Prüf zum Schluss, dass jeder Link funktioniert, und sag mir, was ich in Obsidian öffnen soll.
```

- Die Sicherungskopie aus Schritt 1 entsteht vor dem Prompt, damit du den alten Stand hast, falls beim Umbau etwas schiefgeht.
- Ist dir die vorgeschlagene Struktur zu verzweigt, um sie ohne Hilfe weiterzupflegen, sag es, bevor du dein OK gibst.
- Findet Claude Code im letzten Schritt deine neue Notiz, arbeiten Obsidian und Claude Code auf denselben Dateien, und der Vault ist richtig eingebunden.

### Second Brain Vault

Der Second Brain Vault ist eine Vorlage für einen Obsidian-Vault, den du gemeinsam mit AI Agents wie Claude Code pflegst, und das Hands-on hat sich an ihr orientiert (Second Brain Vault o. J.). Ein Second Brain ist eine persönliche, digitale Wissenssammlung, in der du Notizen, Ideen und Quellen so ablegst und verknüpfst, dass du sie später wiederfindest und weiterverwendest. In der Vorlage legen schriftliche Regeln fest, wo Wissen hingehört und wie es sich ändern darf. Die Agents schlagen vor, und du entscheidest, was gilt. Die Vorlage passt für eine Person oder ein Team mit einem oder mehreren Projekten und lässt sich verkleinern, wobei jedes Projekt sein Wissen im eigenen knowledge/-Ordner behält.

#### Wissensdokument im Vault

Ein Dokument im Vault besteht aus einem Kopf mit Metadaten und dem Text darunter.

```
---
type: knowledge
updated: 2026-11-26
status: draft
tags: [agents, concepts, papers]
---
# Agent Governance
## Summary
Permission Modes regeln …
## Kernpunkte
## Synthese
## Sources
## Related
- [Permission Modes](permission-modes.md)
- [Hooks](hooks.md)
```

- **Header** heißt der Block ganz oben zwischen den beiden Zeilen aus drei Strichen, der in YAML festhält, was für ein Dokument das ist, etwa Typ, Status und Datum.
- **Tags** ordnen das Dokument Themen zu. Wenige feste Tags helfen beim Wiederfinden mehr als viele freie, weil sonst Synonyme und Schreibvarianten entstehen. Über Header und Tags lässt sich der Vault filtern und durchsuchen, von dir in Obsidian und von Claude Code.
- **Titel** ist die erste Überschrift und sagt, worum es geht, und jede Datei behandelt ein Thema.
- **Fließtext** bleibt, wie er war, weil Claude Code im Hands-on nur Kopf und Links ergänzt hat.
- **Relationen** entstehen durch Links, überall dort, wo das Dokument ein anderes nennt. Obsidian zeigt dir auch, welche Dokumente auf dieses verweisen.

#### Aufbau des Vaults

Der Vault deines Projekts ist der Ordner knowledge/ selbst. Im Hands-on kann etwa der folgende Aufbau entstehen.

```
knowledge/
├── index.md
│   
├── active-work.md
│   
├── plan.md
│   
├── journal.md
│   
├── specification.md, data.md, …
│   
├── quellen/
│   
├── notizen/, vorlagen/
│   
└── .obsidian/
```

Eine Map of Content (MOC) ist eine Notiz, die Links auf verwandte Notizen ordnet und beim Navigieren hilft. In deinem Projekt ist die Startseite index.md die MOC, mit einer Zeile Erläuterung je Link. Weil das Context Window einen größeren Vault nicht vollständig fasst, startet ein Agent an diesem Einstiegspunkt und folgt den Links zu den Dokumenten, die er für die Aufgabe braucht. In active-work.md steht der Stand der Arbeit, in plan.md der Plan und in journal.md der Verlauf. Die Dokumente zu Anforderungen und Daten stehen auf der obersten Ebene, Quellen, eigene Notizen und Vorlagen in eigenen Ordnern.

Was du in Obsidian schreibst, kann Claude Code lesen, und umgekehrt. Den Ordner .obsidian/ mit den Einstellungen legt der Agent einmal an, danach gehört er Obsidian. Die Links sind Markdown-Links mit relativem Pfad, weil diese in Obsidian, auf GitHub und für Claude Code gleichermaßen funktionieren.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Anthropic (2026): How Claude remembers your project. https://code.claude.com/docs/en/memory
- Anthropic (2026): Subagents. https://code.claude.com/docs/en/agents
- Anthropic (2026): Orchestrate teams of Claude Code sessions. https://code.claude.com/docs/en/agent-teams
- Anthropic (2026): Workflows. https://code.claude.com/docs/en/workflows
- Anthropic (2026): Claude Code, Überblick. https://code.claude.com/docs/de/overview
- Ango, Steph (o. J.): How Steph Ango uses Obsidian. https://stephango.com/vault
- Hugging Face (o. J.): Introduction to Model Context Protocol (MCP). https://huggingface.co/learn/mcp-course/unit1/introduction, ein Kurs zum Einstieg in MCP.
- Jones et al. (2017): Personal Information Management. Encyclopedia of Library and Information Science, 4. Auflage, S. 3584–3605. https://doi.org/10.1081/E-ELIS4-120053695 Autorenfassung: https://arxiv.org/abs/2107.03291
- Kuster et al. (2022): Handbuch Projektmanagement. Agil, Klassisch, Hybrid. https://doi.org/10.1007/978-3-662-65473-6
- Microsoft (2025): Using SO_REUSEADDR and SO_EXCLUSIVEADDRUSE. https://learn.microsoft.com/en-us/windows/win32/winsock/using-so-reuseaddr-and-so-exclusiveaddruse
- Obsidian (o. J.): Obsidian. https://obsidian.md
- OpenAI (o. J.): Memories. https://learn.chatgpt.com/docs/customization/memories
- Python Software Foundation (2026): http.server. https://docs.python.org/3/library/http.server.html
- Russell und Norvig (2020): Artificial Intelligence. A Modern Approach. 4. Aufl. Kap. 8, Abschn. 8.4, S. 261–262. https://aima.cs.berkeley.edu/4th-ed/pdfs/newchap08.pdf
- Second Brain Vault (o. J.): Website und Repository. https://chpollin.github.io/second-brain-vault und https://github.com/chpollin/second-brain-vault
- Woodlock, Don (o. J.): What is RAG? (Retrieval Augmented Generation). https://youtu.be/u47GtXwePms, ein Video, das das Prinzip von RAG erklärt.
- Woodlock, Don (o. J.): How to set up RAG – Retrieval Augmented Generation (demo). https://youtu.be/P8tOjiYEFqU, ein Video, das den Aufbau eines RAG-Systems vorführt.
- Skills vs MCP vs RAG vs Memory. What AI Agents Need to Know (Video). https://youtu.be/X4FVEEegCbk, ein Video, das die vier Wege nebeneinanderstellt, einem Agenten Wissen und Fähigkeiten zu geben.
- Wissens- und Projektmanagement mit Obsidian und Claude Code. Einführung (Video, 17.04.2026). https://youtu.be/31Y6uRLnkQA, gedacht als Einführung in die gemeinsame Arbeit mit Obsidian und Claude Code.

## 6 Anhang

Der Anhang sammelt, was zur Woche gehört, aber in keinem Hands-on durchgearbeitet wurde, nämlich weiterführendes Material, drei lokale Workflows für vertrauliche Daten, einen Ausblick auf die Entwicklung der Frontier-LLMs und den Leitfaden für Oberflächen. Dazu kommen ein Glossar und ein Verzeichnis aller Prompts der Woche.

### Weiterführendes Material

Die folgenden Links führen über die Woche hinaus, zu einem ausgebauten Harness, einem gepflegten Vault, der Koordination mehrerer Agents, offenen LLMs und typischen Arbeitsmustern. Die Links geben den Stand vom November 2026 wieder.

- **Ein Beispiel für AI Harness Engineering** zeigt, was sich über die Einstellungen der Woche hinaus konfigurieren lässt. https://steiners-harness-setup.surge.sh
- **Grounded Vault** ist ein Vorhaben aus dem Bereich Agentic Knowledge Engineering von Digital Humanities Craft. https://dhcraft.org/grounded-vault (Repository: https://github.com/DigitalHumanitiesCraft/grounded-vault)
- **Research Mission Control** ist ein Repository von Digital Humanities Craft. https://github.com/DigitalHumanitiesCraft/research-mission-control
- **How Open Models Win Against OpenAI and Anthropic** ist ein Video zu LLMs mit offenen Gewichten und ihrem Verhältnis zu den proprietären Anbietern. https://youtu.be/zsO5RktNB7k
- **van Strien (2026): AI Design Patterns for Information Professionals** sammelt Muster für den Einsatz von AI in Bibliotheken, Archiven und Museen. https://danielvanstrien.xyz/ai-patterns-for-glam/

### Lokale Workflows

Manche Daten sollen den Rechner gar nicht verlassen, etwa Mails mit Personenbezug, interne Dokumente oder Besprechungen. Alles, was Claude Code liest, geht an den Anbieter des LLM. Die drei Workflows verarbeiten solche Daten deshalb mit Code und einem lokalen LLM auf dem eigenen Rechner, und erst das geprüfte Ergebnis geht an einen Cloud-Agenten weiter. Jeder Workflow liegt als Skill im Repository `knowledge-context-agentic-engineering` und läuft zuerst mit fiktiven Testdaten. Bevor der Agent etwas installiert, erklärt er, was die Pipeline tut, was installiert werden müsste und wie groß das ist, und wartet auf deine Freigabe. Bei eigenen Daten führst du die Befehle selbst im Terminal aus, und der Agent nennt dir nur Befehlszeilen und Pfade und liest die Ergebnisse erst, wenn du sie ihm übergibst. Die genannten lokalen LLMs und Werkzeuge entsprechen dem Stand November 2026.

#### Mails anonymisieren

Dieser Workflow bereinigt eine Mail mit Excel-Anhang, bevor ein Cloud-Agent sie sieht. Geprüft wird zweimal, automatisch durch den Code und danach durch einen Menschen, der die Freigabevorlage liest.

1. `redact_mail.py` ersetzt Adressen, Telefonnummern und Namen in den Kopfzeilen und behält aus der Tabelle nur freigegebene Spalten.
2. Das lokale LLM `qwen3.5:9b`, das über Ollama läuft, nennt Namen und Sätze über Personen als JSON, und der Code ersetzt genau diese Stellen.
3. Derselbe Code sucht erneut nach Mustern, nach Namen aus der Mitarbeiterliste und nach den entfernten Werten.
4. Ein Mensch liest die Freigabevorlage `freigabe.md` mit allen entfernten Stellen. Sie enthält die Originalstellen und bleibt deshalb lokal.
5. Der Cloud-Agent erhält nur die bereinigte Mail und Tabelle.

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/mail-anonymisieren/SKILL.md. Installiere nichts ohne meine Freigabe.
```

- Für eine eigene Mail legst du nach dem Muster von `pruefliste.json` eine Prüfliste mit den Namen und Angaben an, die du in der Mail kennst. Ohne sie laufen nur die allgemeinen Prüfungen.
- Der Schalter `--out` muss auf einen Ordner außerhalb des Repositorys zeigen, sonst überschreibt der Lauf die versionierten Testergebnisse, und schon ein `git diff` brächte dem Agenten die Originalstellen.

#### PDF zu Markdown

Dieser Workflow wandelt PDF, DOCX und Scans offline in Markdown um, das ein Agent gut lesen kann. Geprüft wird am fiktiven Testdokument „Northwind Traders“, dessen Inhalt bekannt ist, sodass sich messen lässt, was vollständig ankam und was verloren ging.

1. `convert.py` übergibt die Dokumente an Docling, das Layout, Lesereihenfolge, Tabellen und OCR verarbeitet und Markdown schreibt.
2. `check_output.py` vergleicht das Ergebnis mit dem Original und schreibt einen Prüfbericht.
3. Ein eigenes Dokument liest du nach der Umwandlung selbst, weil es dafür keine Referenz gibt.

Aus dem Testdokument entsteht etwa dieses Markdown:

```
## 2 Grundsätze

1. Kundendaten werden nur in freigegebene Werkzeuge eingegeben.
2. Jedes KI-Ergebnis wird vor der Weitergabe von einem Menschen geprüft.

## 3 Datenklassen und erlaubte Werkzeuge

| Datenklasse | Beispiele | …
|---|---|…
| Öffentlich | Produktkatalog, … | …
```

Im Test kamen Überschriften, Liste und Tabelle vollständig an, und Kopf- und Fußzeilen wie „Seite 1 von 2“ waren entfernt. Im Spaltensatz rutschte eine Überschrift zwischen die Spalten, und vom Scan erkannte die Standard-OCR 69 % der Wörter. Deutsche Scans liest die Standard-OCR schlecht.

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/pdf-zu-markdown/SKILL.md. Installiere nichts ohne meine Freigabe.
```

Docling beschreiben Auer et al. (2024): Docling Technical Report. https://arxiv.org/abs/2408.09869

#### Sprache zu Text

Dieser Workflow transkribiert eine Besprechung lokal und lässt ein lokales LLM daraus Stichpunkte und offene Aufgaben schreiben. Die Testaufnahme ist ein synthetisches Gespräch von einer Minute.

1. `transkribiere.py` transkribiert die Aufnahme lokal mit Whisper large-v3-turbo.
2. Das Transkript enthält Zeitmarken. `pruefe.py` misst im Test 5,4 % Wortfehler.
3. Eine Namensliste mit Eigennamen der Besprechung, im Test „Chai, Côte de Blaye, Northwind Traders“, hilft, diese richtig zu schreiben.
4. `zusammenfassen.py` lässt `qwen3.5:9b` über Ollama Stichpunkte und offene Aufgaben schreiben.
5. Ein Mensch prüft die Zusammenfassung am Transkript.

```
Klone DigitalHumanitiesCraft/knowledge-context-agentic-engineering und folge dem Skill local-workflows/sprache-zu-text/SKILL.md. Installiere nichts ohne meine Freigabe.
```

Der menschliche Prüfschritt ist notwendig, weil die Zusammenfassung Fehler enthalten kann, die kein Messwert des Transkripts erfasst. Im Test ergänzte das LLM eine Frist „bis Montag“, die im Gespräch nicht vorkommt und nur auffällt, wenn jemand die Zusammenfassung Satz für Satz gegen das Transkript liest. Whisper trennt außerdem keine Sprecher, und synthetische Stimmen sind sauberer als echte Aufnahmen.

### Frontier-LLMs amplifizieren computergestützte Wissensarbeit

Die Fähigkeiten der Frontier-LLMs entwickeln sich schnell, und die Woche stellte die These auf, dass Recursive Self-Improvement sehr wahrscheinlich ist. Gemeint ist, dass AI hilft, leistungsfähigere AI zu entwickeln, die wiederum die weitere Entwicklung vorantreibt. Fortschritt wird unter anderem mit Benchmarks gemessen, standardisierten Tests, die zeigen, wie gut ein LLM bestimmte Aufgaben löst und wo es Fehler macht. Automatisch prüfbare Ergebnisse helfen dabei beim Training wie bei der Bewertung. Genannt wurden diese Benchmarks:

- METR Time Horizons
- SimpleBench
- ARC-AGI-3
- Terminal-Bench und SWE-bench

Forschungsresultate und Sicherheitsvorfälle zeigen Fähigkeiten und Kontrollprobleme unter konkreten Bedingungen, als Beispiele standen OpenAI und Mathematik, OpenAI und Navier–Stokes sowie der OpenAI–HuggingFace-Vorfall mit Agent Swarms. Ihre Übertragbarkeit auf andere Aufgaben und Umgebungen bleibt zu prüfen. Zur Einordnung der These nennt die Woche Naam (2026): Where’s the “intelligence explosion”?, das Szenario AI 2027 und die Übersicht von 80,000 Hours zu AGI timelines. Als Anwendungsbeispiele sind https://github.com/storytold/photocraft und https://rea.tools verlinkt.

Zu AI-Fortschritt und Risiken wurden außerdem Interviews, Videos und Literatur genannt:

- Bill Gates im Gespräch mit Ezra Klein: Bill Gates’s Blunt Warning on A.I.
- Barack Obama: KI-Fortschritt und Kontrollrisiken
- Geoffrey Hinton im Gespräch mit NDTV: “We’re Making Alien Beings”
- Rutger Bregman: Why Smart People Keep Getting AI Wrong
- Prof. Dr. Bauckhage, übernimmt die KI die Weltherrschaft? (Universität Bonn)
- Center for AI Safety et al. (2026): A benchmark of expert-level academic questions to assess AI capabilities
- DorFuchs (2026): OpenAIs KI hat 10 offene Matheprobleme gelöst
- AI Explained (2026): What AI Researchers Saw, Before Their Demand to ‘Pace’ AI, Opus 5.5: How Close Are We to Automated AI Research? und AI is getting a little out of control
- Patel (2026): The Rise and Fall of Agent Civilizations. https://www.dwarkesh.com/p/openai-huggingface

Weitere Videos stehen in der Playlist der Lehrlinie (https://www.youtube.com/playlist?list=PLaHADNRco7n3GKVUD8mAc36pXQ5pnJQVL).

### Gute Oberflächen für Arbeitswerkzeuge

Claude baut gern Oberflächen wie Werbeseiten, mit Karten, Eyebrows (kleinen Zeilen über dem Titel), Unterzeilen und viel Text. Ein Arbeitswerkzeug dient dagegen einer Aufgabe, und jede Ansicht soll die nächste Handlung schnell erkennbar machen. Der UI-Leitfaden der AI Academy fasst das in Grundsätzen zusammen, an denen Claude die Oberfläche eines Projekts prüft und verbessert, wobei Funktionen und Daten gleich bleiben (Digital Humanities Craft 2026, UI-Leitfaden der AI Academy). Im Kurs standen diese im Vordergrund:

- **Eine Frage je Ansicht** heißt, jede Ansicht beantwortet eine Frage, die sich in einem Satz sagen lässt, und was diese Frage oder den nächsten Schritt nicht unterstützt, entfällt.
- **Höchstens drei Ebenen** begrenzt die Tiefe eines Eintrags, ohne Eyebrow über dem Titel, ohne Unterzeile darunter und mit höchstens zwei Überschriftenebenen.
- **Wenig Text, alles einmal** bedeutet eine Überschrift, höchstens zwei Sätze und dann das Hauptelement, wobei jede Angabe nur einmal je Bildschirm steht.
- **Abstand statt Rahmen** trennt Bereiche durch Abstand, höchstens durch eine Haarlinie, ohne verschachtelte Karten und dekorative Linien.
- **Prüfen am Bild** verlangt Screenshots bei 1280 und 360 px Breite, jeweils vor und nach der Änderung.

Für das Erscheinungsbild der Vetmeduni gibt der Leitfaden wenige feste Rollen vor, deren Werte aus dem Stylesheet der öffentlichen Website der Universität stammen. Logos und Marken werden nicht übernommen. Der Grund ist weiß, der Text fast schwarz, eine abgesenkte Fläche hellgrau, und Links, Auswahl und Hauptknopf sind schwarz. Vier Bereichsfarben für Universität, Studium, Forschung und Tierspital zeigen nur an, zu welchem Bereich ein Werkzeug gehört, etwa als dünne Linie am Kopf. Sie markieren keinen Zustand und färben keine Daten. Die Schrift ist FreeSans, ersatzweise Helvetica, die Ecken sind fast eckig.

### Glossar

Das Glossar enthält die Begriffe der Woche in alphabetischer Ordnung.

**Abnahmetest**
Ein Agent, der nur Spezifikation und Seite kennt, erledigt damit Aufgaben im Browser und berichtet, wo die Bedienung hakt.

**AGENTS.md und CLAUDE.md**
Markdown-Dateien mit dauerhaften Anweisungen für einen AI Agent. Wann welche Datei geladen wird, hängt vom Harness ab, Claude Code lädt die CLAUDE.md zu Beginn jeder Session.

**Agent Teams**
Ein Team Lead verteilt die Arbeit an eigenständige Sessions, die sich über eine gemeinsame Aufgabenliste und direkte Nachrichten abstimmen. Die Funktion ist experimentell (Stand November 2026).

**AI Agent**
Ein System, in dem ein LLM für ein vorgegebenes Ziel schrittweise die nächsten Aktionen auswählt, sie über Werkzeuge ausführen lässt und die Ergebnisse bei der nächsten Entscheidung berücksichtigt.

**AI Governance**
Legt fest, wer über den Einsatz von AI entscheidet, welche Regeln gelten und wie ihre Einhaltung überprüft wird.

**AI Harness**
Das Programm zwischen einem LLM und seiner Umgebung. Er führt die Agentenschleife aus, stellt Kontext und Werkzeuge bereit und setzt Zugriffs- und Handlungsrechte durch.

**Akzeptanzkriterium**
Sagt, woran man prüft, dass eine User Story umgesetzt ist, und liefert damit die Prüffälle.

**Backend**
Der Teil einer Anwendung, der auf einem Server läuft, Daten speichert, Anmeldungen prüft und dem Frontend die Daten gibt.

**Benchmark**
Ein standardisierter Test für LLMs, der zeigt, wie gut ein LLM bestimmte Aufgaben löst und wo es Fehler macht.

**Commit**
Ein mit Git festgehaltener Stand mit kurzer Nachricht, zu dem du jederzeit zurückkehren kannst.

**Computer Use**
Claude bedient Bildschirm, Maus und Tastatur, indem es einen Screenshot macht, den nächsten Klick entscheidet und wieder nachsieht.

**Context Rot**
Beschreibt, wie die Fähigkeit des LLM, relevante Informationen abzurufen und zu nutzen, mit wachsender Tokenzahl im Context Window abnehmen kann.

**Context Window**
Der begrenzte Arbeitsbereich des LLM mit der Eingabe und den bisher erzeugten Tokens, aus denen es das nächste Token vorhersagt.

**CSS**
Bestimmt Farben, Schriften, Abstände und Anordnung einer Webseite (Cascading Style Sheets).

**Datenprüfung**
Prüft die Daten, bevor sie angezeigt werden, und meldet als Warnung, was fehlt oder nicht stimmt.

**Dynamic Workflows**
Claude schreibt ein Skript, das den Ablauf vorab festlegt und viele Subagents steuert, sodass unterwegs kein Agent mehr entscheidet.

**Epic**
Ein größeres Ziel, das in mehrere User Stories zerfällt.

**Frontend**
Der Teil einer Anwendung aus HTML, CSS und JavaScript, der im Browser läuft und den man sieht und bedient.

**Git**
Ein Programm, das jeden Stand deines Ordners auf deinem Rechner festhält.

**Hook**
Ein Skript, das der Harness bei bestimmten Ereignissen ausführt, etwa vor jedem Werkzeugaufruf, um Aktionen zu sperren, an etwas zu erinnern oder zu protokollieren. Es läuft außerhalb des LLM und kann Aktionen unabhängig vom Permission Mode blockieren.

**HTML**
Beschreibt Inhalt und Aufbau einer Webseite, also Überschriften, Absätze, Listen und Knöpfe (HyperText Markup Language).

**Issue**
Eine Aufgabe im Repository, mit Beschreibung, Checkliste und Kommentaren.

**JavaScript**
Eine Programmiersprache im Browser, die auf Klicks reagiert, Daten lädt und die Seite verändert.

**JSON**
Ein Textformat für Daten aus Feldern mit Namen und Wert, das Menschen lesen und Programme verarbeiten können (JavaScript Object Notation).

**LLM**
Large Language Model. Ein LLM sagt zu einer Folge von Tokens das nächste Token vorher. Seine Ausgabe kann eine Antwort oder ein Tool Call sein, und von einem Aufruf zum nächsten behält es nichts.

**Map of Content**
Eine Notiz (MOC), die Links auf verwandte Notizen ordnet und Agents als Wegweiser dient, an dem sie starten und den Links folgen.

**Markdown**
Eine Auszeichnungssprache, die Dokumentstruktur mit wenigen Zeichen in Klartext ausdrückt und LLMs deshalb deutlich weniger Tokens kostet als etwa Word-XML.

**MCP**
Das Model Context Protocol ist ein offener Standard, über den ein LLM an andere Programme und Datenquellen angeschlossen wird, wobei ein MCP-Server Tools, Resources und Prompts anbietet.

**Memory**
Speichert Notizen zu Vorlieben, Korrekturen und Vorhaben über einzelne Gespräche hinaus und lädt sie bei Bedarf. Memory wirkt als Kontext, sicher verhindern lässt sich etwas nur mit einem Hook.

**Next Token Prediction**
LLMs sagen auf Basis ihrer Trainingsdaten das nächste Token einer Tokenfolge voraus, und jedes vorhergesagte Token wird Teil des Kontexts für die nächste Vorhersage.

**Obsidian**
Eine Notiz- und Wissensmanagement-Anwendung, die Notizen als Markdown-Dateien in einem lokalen Ordner speichert, dem Vault.

**Permission Mode**
Legt fest, welche Aktionen ein AI Agent ohne deine Freigabe ausführen darf. Claude Code kennt Plan, Manual, Accept edits, Auto und Bypass (Stand November 2026).

**Personal AI Agent**
Behält über einzelne Gespräche hinweg Kontext und betreut innerhalb vereinbarter Befugnisse selbstständig längerfristige Aufgaben einer Person, mit einem AI Harness als technischer Arbeitsumgebung.

**Port**
Die Zahl nach dem Doppelpunkt in einer Adresse wie http://127.0.0.1:8100, über die der Rechner mehrere Programme unterscheidet.

**Prompt Injection**
Text auf einer Webseite oder in einem Bild kann die Anweisung überschreiben, die du dem Agenten gegeben hast.

**Promptotyping**
Eine Arbeitspraxis, die Forschungsdaten und ihre Kontexte auf Grundlage einer kuratierten Wissensbasis im Ordner `knowledge/` durch Knowledge, Context und Agentic Engineering in Forschungsartefakte wie Werkzeuge, Visualisierungen und Workflows übersetzt.

**Pull**
Holt neue Stände von GitHub oder GitLab in deinen Ordner.

**Push**
Lädt deine Commits auf GitHub oder GitLab.

**Python**
Eine Programmiersprache außerhalb des Browsers, die Dateien wie Excel oder CSV liest, rechnet, prüft und das Ergebnis in eine neue Datei schreibt.

**RAG**
Retrieval-Augmented Generation ergänzt den Prompt um passende Textabschnitte aus eigenen, in einem Suchspeicher abgelegten Dokumenten, und das LLM erzeugt daraus die Antwort samt Quellen.

**README**
Die erste Datei, die jemand in deinem Ordner öffnet (`README.md`), mit dem, was das Werkzeug ist, wie man es startet und was es braucht.

**Recursive Self-Improvement**
AI hilft, leistungsfähigere AI zu entwickeln, die wiederum die weitere Entwicklung vorantreibt.

**Sandbox**
Begrenzt zusätzlich die Datei- und Netzwerkzugriffe von Shell-Befehlen. Die eingebaute Sandbox von Claude Code ist unter nativem Windows nicht verfügbar (Stand November 2026).

**Second Brain**
Eine persönliche, digitale Wissenssammlung, in der du Notizen, Ideen und Quellen verknüpft ablegst, um sie später wiederzufinden und weiterzuverwenden.

**Skill**
Ein Ordner `.claude/skills/<name>/` mit einer `SKILL.md`, die einen Arbeitsablauf festhält und die Claude erst lädt, wenn sie gebraucht wird.

**start.bat**
Eine Textdatei mit Befehlen, die Windows nach einem Doppelklick ausführt und die in den Prototypen den Webserver startet und die Seite im Browser öffnet.

**Subagent**
Ein AI Agent, dem ein anderer Agent eine abgegrenzte Aufgabe überträgt und der in einem eigenen Context Window arbeitet und nur sein Ergebnis zurückgibt.

**System Prompt**
Steht am Anfang jeder Unterhaltung in claude.ai und den Apps, gibt Claude aktuelle Informationen und fördert bestimmtes Verhalten.

**Terminal**
Ein Fenster, in dem du dem Computer Befehle als Text eintippst.

**Test**
Vergleicht ein Ergebnis des Programms mit einer Erwartung und ist grün oder rot.

**Token**
Die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder Wortteil. Kosten und Context Window werden in Tokens gemessen.

**Tokenizer**
Zerlegt Text in Tokens und ordnet ihnen Zahlen zu, wobei der Tokenizer vom LLM abhängt.

**Tool Call**
Deutsch Werkzeugaufruf. Eine vom LLM formulierte Anforderung, ein benanntes Werkzeug mit bestimmten Angaben auszuführen. Das LLM führt ihn nicht selbst aus.

**User Story**
Beschreibt eine Funktion aus der Sicht der Person, die sie nutzt, nach dem Muster „Als <Rolle> möchte ich <Funktion>, damit <Nutzen>“. Sie bleibt eine Annahme, bis diese Person sie bestätigt hat.

**Vault**
Der lokale Ordner, in dem Obsidian Notizen als Markdown-Dateien speichert, die Claude Code direkt lesen und bearbeiten kann.

**Version**
Der Inhalt einer Datei zu einem bestimmten Zeitpunkt, wobei jede Änderung eine neue Version erzeugt.

**Visual Studio Code**
Ein kostenloser Code-Editor von Microsoft (VS Code), den die Claude Code Extension um Claude Code ergänzt.

**Webserver**
Ein Programm, das die Dateien eines Ordners an den Browser gibt, für die Prototypen auf dem eigenen Rechner unter einer Adresse wie http://127.0.0.1:8100.

### Alle Prompts der Woche

Das Verzeichnis führt die Prompts in der Reihenfolge der Kurswoche auf. Es nennt ihren Zweck und die Stelle im Skriptum, an der du sie findest. Der Dienstplan-Prompt an Tag 2 ist für die Trennung von Plan- und Bearbeitungsmodus angepasst. Platzhalter wie „…“ oder `<PFAD>` ersetzt du durch deine eigenen Angaben.

| Nr. | Prompt | Zweck | Fundstelle |
|---|---|---|---|
| 1 | Hands-on 0, Arbeitsordner anlegen und absichern | Lädt Hook, Einstellungen und CLAUDE.md und prüft die Sperre. | Tag 1, Hands-on 0: Arbeitsordner anlegen und absichern |
| 2 | Hands-on 1, Prompt 1 | Legt die Ordner an, speichert den One-Pager und lässt Claude den Use Case erklären. | Tag 1, Hands-on 1: Claude erklärt dir deinen Use Case |
| 3 | Hands-on 1, Prompt 2 | Hält den geklärten Use Case in der CLAUDE.md fest. | Tag 1, Hands-on 1: Claude erklärt dir deinen Use Case |
| 4 | Wissen sichern | Destilliert das Gelernte in Wissensdokumente und fragt nach ihrer Kuratierung. | Tag 1, Wissen sichern |
| 5 | Hands-on 2, Webrecherche zu deinem Use Case | Plant eine Recherche mit zwei Subagents und legt die Quellen in `sources/` ab, danach folgen die Follow-up-Prompts. | Tag 1, Hands-on 2: Webrecherche zu deinem Use Case |
| 6 | „Prompt Engineering ist so 2025!“ | Beispiel eines Prompts mit Ziel, Zielgruppe, Rückfragen, Freigaben und Vorgaben für eine Wissensbasis. | Tag 2, „Prompt Engineering ist so 2025!“ |
| 7 | Live Demo Dienstplan | Lässt im Plan-Modus User Stories und Meilensteine für einen Frontend-Prototyp schreiben, danach folgen zwei Prompts zur Analyse und zum Aufräumen. | Tag 2, Live Demo: Dienstplan |
| 8 | Live Demo, Follow-up-Prompts | Feedback am Screenshot, UI-Review, Self-Verification, unabhängiges Review, Tests und Refactoring, Wissen kuratieren und README anlegen. | Tag 2, Live Demo: Follow-up-Prompts |
| 9 | AI Agent und Tool Use | Beispielprompt, an dem sichtbar wird, wie der Agent seine Befehle selbst wählt. | Tag 2, AI Agent & Tool Use |
| 10 | Promptotyping | Installiert den Promptotyping-Skill in einer Umgebung ohne Kursordner und führt den Schritt orient aus. | Tag 3, Promptotyping |
| 11 | Den Promptotyping-Skill installieren | Installiert den Skill im Kursordner, während `settings.json` umbenannt ist. | Tag 3, Den Promptotyping-Skill installieren |
| 12 | Hands-on 3, Projekt prüfen, testen und dokumentieren | Lässt bis zu fünf Agents den Prototyp prüfen, Tests schreiben und `testing.md` sowie `security-report.md` anlegen. | Tag 3, Hands-on 3: Projekt prüfen, testen und dokumentieren |
| 13 | Programm, Daten und Bedienung prüfen | Prompt für die Demo des Abnahmetests im Browser. | Tag 3, Programm, Daten und Bedienung prüfen |
| 14 | Hands-on 4, README nach der Vorlage schreiben | Schreibt die README nach der gemeinsamen Vorlage und belegt die Technik mit Dateien. | Tag 3, Hands-on 4: README nach der Vorlage schreiben |
| 15 | Aufräumrunde | Analysiert ein gewachsenes Projekt lesend auf Redundanzen und Löschkandidaten, danach folgt ein Beispielprompt zum Refactoring. | Tag 4, Aufräumrunde |
| 16 | Hands-on 5, GitHub einrichten | Führt Schritt für Schritt durch Repository, Verbindung und ersten Commit. | Tag 4, Hands-on 5: GitHub einrichten |
| 17 | Entwicklung und Produktiv trennen | Bereitet das Projekt auf einen getrennten Produktivordner mit `app/`, `.gitignore` und `start.bat` vor. | Tag 5, Entwicklung und Produktiv trennen |
| 18 | Regel für echte Daten in der CLAUDE.md | Nimmt die darunter stehende Regel angepasst in die CLAUDE.md des Entwicklungsordners auf. | Tag 5, Regel für echte Daten in der CLAUDE.md |
| 19 | Hands-on 6, Obsidian einrichten | Macht aus `knowledge/` einen einfachen Obsidian-Vault mit Startseite. | Tag 5, Hands-on 6: Obsidian einrichten |
| 20 | Mails anonymisieren | Richtet den lokalen Workflow zur Bereinigung von Mails ein. | Anhang, Lokale Workflows: Mails anonymisieren |
| 21 | PDF zu Markdown | Richtet die lokale Umwandlung mit Docling ein. | Anhang, Lokale Workflows: PDF zu Markdown |
| 22 | Sprache zu Text | Richtet lokale Transkription und Zusammenfassung ein. | Anhang, Lokale Workflows: Sprache zu Text |

