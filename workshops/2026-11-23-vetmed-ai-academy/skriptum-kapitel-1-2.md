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

Hier siehst du, was du nach dem Durcharbeiten des Skriptums kannst. Die Folie ordnet die Ziele zwei Bereichen zu.[^k1-1]

> AI Literacy
>
> - die Zugriffsrechte eines AI Harness (Claude Code) festlegen
> - die Eignung von LLMs (Large Language Models) für eine Aufgabe begründet einschätzen
> - Aufgaben und Hintergrundwissen für LLMs strukturiert beschreiben
> - vertrauliche Daten in der Arbeit mit LLMs schützen

AI Literacy ist das Wissen, mit dem du AI-Werkzeuge einschätzt und sicher einsetzt.[^k1-2] Ein LLM ist die Technik hinter Chatbots wie ChatGPT oder Claude. Es erzeugt Text. Wie es das tut, erklärt das Kapitel „LLMs verstehen“. Ein AI Harness ist das Programm, in dem ein LLM arbeitet. Claude Code ist ein solcher Harness. Was er genau tut, zeigt der Abschnitt „Was ein AI Harness ist“.

> Agentic Engineering
>
> - einen eigenen Anwendungsfall schrittweise mit Claude Code umsetzen
> - die Ergebnisse von Claude Code nachvollziehen und gezielt verbessern lassen
> - Prüffälle für den eigenen Fall formulieren und anwenden
> - die eigene Arbeit nachnutzbar dokumentieren

Was Agentic Engineering umfasst, zeigt der Abschnitt „Agentic Engineering“. Für den Anfang genügt, dass du dabei mit einem AI Agent arbeitest. Ein AI Agent plant mit Hilfe eines LLM selbst die nächsten Schritte und benutzt Werkzeuge. Die genaue Fassung der Folie steht im Abschnitt „Die Oberfläche von Claude Code lesen“.

Ein Beispiel zeigt den Unterschied zu einem Chat. Du sagst „Baue mir aus der Dienstplanliste eine Übersicht“. Der Agent öffnet die Datei, schreibt eine Seite, startet sie und sieht nach, ob sie läuft. Ein Chat antwortet, ein Agent handelt. Deshalb achtest du bei einem Agent auf anderes, vor allem darauf, was er lesen und ändern darf.

Auch das Bild auf der Folie ist so entstanden.

> Dieses Bild hat Claude Opus 5.5 in Claude Code als Programmcode gezeichnet, gerendert, selbst geprüft und in drei Fassungen nach Feedback überarbeitet.

Rendern heißt, aus dem Programmcode ein sichtbares Bild zu erzeugen. Der Agent hat also nicht nur geschrieben. Er hat sein Ergebnis angesehen und auf Rückmeldungen hin verbessert.

### Wo du alles findest

[Zur Folie „Materialien“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h36558527d5928333_0_13)

Hier findest du die Adressen, unter denen das Material zum Skriptum liegt. Die Folie nennt zuerst die Vorbereitung.

- Claude Desktop App: https://claude.com/de/download
- Technical Preparation for Context, Knowledge and Agentic Engineering

Die Claude Desktop App ist das Programm von Anthropic für Chat und Code. Das Dokument zur Vorbereitung beschreibt, was vor dem ersten Hands-on installiert sein muss.[^k1-3] Danach folgt das übrige Material.

> Knowledge, Context and Agentic Engineering (laufend gepflegt und erweitert)

- Website mit allen Materialien: https://dhcraft.org/knowledge-context-agentic-engineering
- Glossar: https://dhcraft.org/knowledge-context-agentic-engineering/glossary.de.html
- Video-Playlist: https://www.youtube.com/playlist?list=PLXY4kw40KBaY[^k1-4]
- YouTube-Kanal: https://www.youtube.com/@DigitalHumanitiesCraft
- Folien: https://chpollin.github.io/GM-DH
- Blog: https://dhcraft.org/excellence/blog
- Zotero-Bibliothek: https://www.zotero.org/groups/5319178/agki-dh
- Patreon: https://www.patreon.com/c/DigitalHumanitiesCraft

Die Website wird laufend gepflegt und erweitert. Was du dort liest, kann also neuer sein als dieses Skriptum. Das Glossar erklärt die Fachbegriffe. Zotero ist ein Programm zur Literaturverwaltung. In der Zotero-Bibliothek liegen die Texte, auf die sich das Material stützt.

### Claude Code starten

[Zur Folie „Claude Code in VS Code“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_309)

Hier lernst du, was Claude Code ist und wo du es startest. Du erfährst, warum für die Arbeit nach dem Kurs die Cloud empfohlen wird und was du beachten musst, wenn du lokal arbeitest.

Claude Code ist ein Programm von Anthropic. Es arbeitet in einem Ordner, liest dort Dateien, legt neue an, ändert sie und führt Befehle aus.[^k1-5] Ein Chatbot wie claude.ai beantwortet deine Fragen im Gespräch. Was er vorschlägt, setzt du selbst um. Claude Code setzt es selbst um. Sollen in deiner Dienstplanliste doppelte Einträge gefunden werden, schreibt Claude ein kleines Programm, führt es aus und zeigt dir das Ergebnis. Du prüfst es dann in der Datei nach.

Im Kurs wurde mit Claude Code in VS Code auf dem eigenen Computer gearbeitet. Für das gemeinsame Lernen war das richtig. In VS Code siehst du Ordner, Dateien und Gespräch nebeneinander und kannst jeden Schritt des Agents mitverfolgen.

**Meine Empfehlung für die Arbeit danach: Arbeite mit Claude Code in der Cloud. Du startest es in der Claude Desktop App oder direkt im Browser unter claude.ai/code. Der Agent arbeitet dann in einer abgeschotteten Umgebung und kommt an deinen Computer und deine Laufwerke gar nicht heran.**

#### Mit Claude Code in der Cloud arbeiten

Eine Cloud-Session ist eine Sitzung von Claude Code, die auf Servern von Anthropic läuft. Eine Session ist ein zusammenhängendes Arbeitsgespräch mit Claude Code samt Verlauf. Für die Cloud sprechen drei Gründe.

1. Du installierst nichts. Im Browser genügt die Adresse claude.ai/code.
2. Die Session läuft weiter, wenn du den Laptop zuklappst. Du kannst später von einem anderen Gerät aus nachsehen.[^k1-6]
3. Die Grenze ist eingebaut. Befehle und Dateiänderungen laufen in einer abgeschotteten Umgebung, die Anthropic verwaltet.[^k1-7] Du musst sie nicht erst selbst absichern wie den Arbeitsordner im Abschnitt „Hands-on 0“.

So startest du eine Cloud-Session:

1. Öffne im Browser claude.ai/code. Alternativ öffnest du in der Claude Desktop App den Bereich Code. Dort ist die erste Einstellung unter dem Eingabefeld die Umgebung. Wähle eine Umgebung unter „Cloud“.[^k1-8]
2. Wähle ein Repository statt eines Ordners. Ein Repository ist ein Projektordner, dessen Fassungen das Programm Git festhält. GitHub stellt solche Ordner im Netz bereit. Beim ersten Mal verbindest du dein GitHub-Konto mit Claude.[^k1-9]
3. Beschreibe deine Aufgabe und schick sie ab.
4. Sieh zwischendurch nach, wie weit Claude ist. Das geht im Browser, in der Desktop App oder in der Claude-App auf dem Telefon.
5. Sieh dir am Ende die Änderungen an. Claude zeigt dir, welche Zeilen dazugekommen und welche weggefallen sind. Stimme ihnen zu, wenn sie passen.[^k1-10]

Zwei Einschränkungen gelten.

- Eine Cloud-Session braucht ein Repository bei GitHub.[^k1-11] Wie du eines anlegst, zeigt der Abschnitt „Hands-on 5: GitHub einrichten“. Bis dahin arbeitest du lokal.
- Ins Repository kommen nur Beispieldaten. Alles im Repository liegt bei GitHub, und alles, was Claude daraus liest, geht an Anthropic als Anbieter des LLM.

#### Lokal arbeiten und den Zugriff begrenzen

Lokal arbeitet Claude Code auf deinem Computer. Dann musst du selbst festlegen, wie weit es reicht. Die Folie zur AI Governance unterscheidet beim Zugriff eines Agents drei Stufen, kein Zugriff, Projektordner und weitreichend. Eine Cloud-Session liegt auf der Stufe Projektordner, denn sie erreicht nur die Repositories, die du ihr gibst.

Claude Code in VS Code arbeitet vom geöffneten Ordner aus. Ohne weitere Einstellungen erreicht es aber auch Dateien außerhalb dieses Ordners.[^k1-12] Damit liegt es auf der Stufe „weitreichend“. Für diese Stufe sagt die Folie:

> Schon Lesen ist sensibel

> Zugriff reduzieren

> Keine pauschale Freigabe

Ein Beispiel zeigt, warum schon das Lesen zählt. Du bittest Claude, die Daten für deinen Dienstplan zusammenzusuchen. Auf der Suche öffnet Claude eine Datei im Nachbarordner, in der die Krankenstände der Abteilung stehen. Es ändert nichts an dieser Datei. Trotzdem ist ihr Inhalt an den Anbieter des LLM gegangen, denn alles, was Claude liest, wird dem LLM vorgelegt. Deshalb begrenzt du zuerst den Arbeitsordner technisch. Das geschieht im Abschnitt „Hands-on 0“. Erst danach stellst du Claude die erste Aufgabe.

#### Terminal, VS Code und die Extension

Claude Code lässt sich auf mehreren Wegen bedienen. Der einfachste ist das Terminal.

> Das Terminal ist ein Fenster, in dem du dem Computer Befehle als Text eintippst.

> Claude Code CLI startest du im Terminal

CLI steht für Command Line Interface. Gemeint ist ein Programm, das du über getippte Befehle bedienst. Für den Anfang genügen diese drei Befehle:

- `claude` startet Claude Code im aktuellen Ordner.
- `claude --version` zeigt die installierte Version.
- `claude update` aktualisiert Claude Code.

Bequemer ist ein Editor, der dir Ordner und Dateien anzeigt.

> Visual Studio Code (VS Code) ist ein kostenloser Code-Editor von Microsoft.

Ein Editor ist ein Programm zum Bearbeiten von Textdateien. In VS Code siehst du links die Dateien deines Ordners und kannst jede öffnen.

> Die Claude Code Extension ist ein Zusatzpaket, das VS Code um neue Funktionen ergänzt.

Mit dieser Extension siehst du Ordner, Dateien und das Gespräch mit Claude in einem Fenster.[^k1-13] Du kannst also lesen, was Claude in eine Datei schreibt, während es schreibt.

### Desktop App und Cloud im Vergleich

[Zur Folie „Claude Code Desktop App und in der Cloud“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_339)

Hier siehst du die zwei Orte, an denen Claude Code außerhalb von VS Code läuft, nebeneinander. Die Empfehlung und die Schritte zum Start stehen im Abschnitt „Claude Code starten“.

> Die Claude Desktop App ist das Programm von Anthropic für Chat und Code auf deinem Computer.

> Im Bereich Code läuft Claude Code lokal, mit direktem Zugriff auf deinen Ordner.

Im Bereich Code der Desktop App arbeitet derselbe Agent wie in VS Code.[^k1-14] Er reicht so weit, wie du ihn begrenzt. Für ihn gilt also dasselbe wie für die lokale Arbeit in VS Code.

> Eine Cloud-Session läuft auf Servern von Anthropic statt auf deinem Computer und arbeitet weiter, wenn du den Laptop zuklappst.

> Sie arbeitet in einer eigenen, abgeschotteten Umgebung mit einem GitHub-Repository und kommt an deinen Computer nicht heran.

In der Cloud reicht der Agent so weit wie das Repository der Session. Willst du etwa die Projektwebsite deiner Abteilung überarbeiten lassen, eignet sich eine Cloud-Session. Das Laufwerk mit den Personalunterlagen bleibt dann außer Reichweite. In beiden Fällen läuft das LLM beim Anbieter, und alles, was Claude liest, geht an ihn.

### Wer entscheidet, was ein Agent darf

[Zur Folie „AI Governance“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.gv_gov2)

Hier lernst du die Fragen, die du stellst, bevor ein Agent mit Daten arbeitet. Du lernst außerdem eine Tabelle kennen, mit der du einschätzt, wie viel Zugriff und wie viel Selbstständigkeit du einem Agent gibst.[^k1-15]

> AI Governance legt fest, wer über den Einsatz von AI entscheidet, welche Regeln gelten und wie ihre Einhaltung überprüft wird.

Governance bedeutet Steuerung und Aufsicht. Ob du den Dienstplan mit den Namen deiner Kolleginnen in einen Chatbot kopieren darfst, ist eine Frage der AI Governance. Die Antwort gibt meist keine einzelne Person. Sie folgt aus den Regeln deiner Hochschule, etwa zum Datenschutz.

Die Folie stellt fünf Fragen.[^k1-16]

> - Sichtbarkeit: Wohin fließen Daten, welche Werkzeuge nutzt ein AI Agent?
> - Einstufung: Wie sensibel sind die Daten?
> - Rechtsraum: Wo werden Daten verarbeitet, wo läuft das LLM?
> - Zugriff: Wer sieht welche Daten, was darf der Agent ohne Freigabe?
> - Nachweis: Sind Datenflüsse und Tool-Aufrufe protokolliert?

Ein Tool-Aufruf, englisch Tool Call, ist ein einzelner Einsatz eines Werkzeugs durch den Agent, etwa eine Websuche oder das Öffnen einer Datei. Protokolliert heißt, dass festgehalten wird, welcher Aufruf wann geschah. Für den Dienstplan heißt das etwa, dass du weißt, ob Claude im Web gesucht hat und welche Dateien es geöffnet hat.

Die Tabelle verbindet zwei der Fragen. Sie fragt, worauf der Agent zugreifen kann und wie selbstständig er handelt.[^k1-17]

| Zugriff ↓ Autonomie → | beraten | assistiert handeln | autonom handeln |
|---|---|---|---|
| kein Zugriff | Geringeres Aktionsrisiko | Ausführung beim Menschen | Auf Inhalte begrenzt |
| Projektordner | Leserechte prüfen | Konkrete Änderungen freigeben | Nur kontrolliert |
| weitreichend | Schon Lesen ist sensibel | Zugriff reduzieren | Keine pauschale Freigabe |

Autonomie heißt, wie viel der Agent ohne deine Freigabe tut. Beim Beraten schlägt er nur vor. Beim assistierten Handeln handelt er, und du gibst seine Schritte frei. Beim autonomen Handeln handelt er selbst.

Die erste Zeile betrifft einen Agent ohne Zugriff auf deine Dateien, etwa einen Chatbot, in den du Text kopierst. Er kann nichts an deinen Dateien anrichten, deshalb ist das Aktionsrisiko geringer. Was geschehen soll, führst du selbst aus. Handelt er autonom, bleibt sein Handeln auf die Inhalte begrenzt, die er erzeugt. Offen bleibt hier vor allem, wie vertraulich das ist, was du hineinkopierst.

Die zweite Zeile betrifft einen Agent, der in einem Projektordner arbeitet, etwa Claude Code in deinem abgesicherten Arbeitsordner oder in einer Cloud-Session. Schon beim Beraten prüfst du, was er in diesem Ordner lesen darf. Handelt er assistiert, gibst du konkrete Änderungen frei. Handelt er autonom, dann nur kontrolliert, also mit technischen Grenzen und mit einer Prüfung seiner Ergebnisse.

Die dritte Zeile betrifft einen Agent mit weitreichendem Zugriff auf Dateien, E-Mail oder Dienste. Hier ist schon das Lesen sensibel. Das Beispiel mit der Datei der Krankenstände im Abschnitt „Claude Code starten“ zeigt, warum. Du reduzierst den Zugriff, und eine pauschale Freigabe gibt es nicht.

> Das konkrete Risiko hängt von Aufgabe, Daten und Schutzmaßnahmen ab.

Die Tabelle ersetzt also keine Prüfung im Einzelfall. Ein Dienstplan mit erfundenen Namen ist auf derselben Stufe harmloser als einer mit echten.

### Die Oberfläche von Claude Code lesen

[Zur Folie „Claude Code in der Claude Desktop App“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_422)

Hier lernst du die Bedienelemente von Claude Code in der Desktop App kennen. An ihnen siehst du, woraus ein AI Agent besteht. Die Folie gibt zuerst zwei Definitionen.

> AI Harness: die Software um ein LLM, die die Agentenschleife ausführt, Kontext und Werkzeuge bereitstellt und Grenzen durchsetzt.

> AI Agent: ein System, in dem ein LLM die nächsten Schritte plant und Werkzeuge nutzt, um ein vorgegebenes Ziel mit einem gewissen Maß an Autonomie zu verfolgen

Ein Agent arbeitet in einer Schleife, der Agentenschleife. Das LLM schlägt einen Schritt vor. Der Harness führt ihn aus und legt dem LLM das Ergebnis vor. Dann schlägt das LLM den nächsten Schritt vor. Soll Claude einen Ordner zusammenfassen, holt es zuerst die Liste der Dateien, liest dann einzelne Dateien und antwortet erst danach. Mehr zum Harness steht im Abschnitt „Was ein AI Harness ist“.

Die Folie benennt die Bedienelemente.

- Tool Use erscheint im Verlauf als Liste der Tool Calls. In jedem Tool Call fordert das LLM an, ein benanntes Werkzeug mit bestimmten Angaben auszuführen. Ausführen kann das nur die Anwendung oder der Anbieter.
- Slash Commands (`/context`) sind Befehle an Claude Code selbst. Sie beginnen mit einem Schrägstrich. `/context` zeigt zum Beispiel, wie voll das Context Window ist.
- MCP, Connectors und Plugins binden externe Dienste an, etwa einen Kalender. MCP steht für Model Context Protocol. Das ist ein Standard für solche Anbindungen.
- Die Modellwahl (Opus 5.5) bestimmt, welches LLM arbeitet. Auf der Folie ist Claude Opus 5.5 eingestellt.[^k1-18]
- Effort/Reasoning (low, medium) steuert, wie viel das LLM vor der Antwort verarbeitet. Mehr Effort verbraucht mehr Kontingent und garantiert kein richtiges Ergebnis.
- Permission Mode (hier: Auto) legt fest, was Claude ohne Rückfrage tun darf. Der Abschnitt „Permission Modes“ erklärt die Modi.
- Usage & Context Window zeigen zwei Dinge. Usage ist der verbrauchte Teil deines Nutzungskontingents. Das Context Window ist der begrenzte Arbeitsbereich des LLM. Die Anzeige sagt, wie voll er ist. Mehr dazu steht im Abschnitt „Das Context Window im Überblick“.
- Subscription zeigt dein Abo.

Jede Handlung des Agents geht durch Claude Code. Deshalb kann Claude Code sie erlauben, nachfragen oder sperren. Dort setzen die Sperren aus dem Abschnitt „Hands-on 0“ an.

### Was ein AI Harness ist

[Zur Folie „AI Harnesses“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_131)

Hier lernst du, warum zwischen dem LLM und dem Programm, in dem es arbeitet, unterschieden wird. Die Unterscheidung hilft dir, wenn du ein solches Werkzeug auswählst oder einschätzt.

> Ein AI Harness ist die Softwareumgebung eines AI Agents. Er führt die Agentenschleife aus, stellt Kontext und Werkzeuge bereit und kontrolliert Zugriffs- und Handlungsrechte.

Harness ist das englische Wort für das Geschirr eines Zugpferds. Claude Code ist kein LLM. Es ist das Programm, das zwischen dem LLM und deinem Computer sitzt. Das LLM kann nur Text erzeugen. Erst der Harness gibt ihm Werkzeuge. Er legt dem LLM deine Dateien vor, führt die Befehle aus, die das LLM anfordert, und fragt dich vorher, wenn eine Freigabe nötig ist.[^k1-19]

Daraus folgt, dass dasselbe LLM in zwei verschiedenen Harnesses zu verschiedenen Ergebnissen kommen kann. Wählt deine Hochschule ein solches Werkzeug aus, sind deshalb zwei Fragen zu stellen. Welches LLM arbeitet darin? Und was erlaubt der Harness ihm?

Die Folie nennt Harnesses mehrerer Anbieter.[^k1-20]

- Claude Code: claude.ai/code
- Codex: chatgpt.com/codex
- Antigravity: antigravity.google.com
- Cursor: cursor.com
- Devin Desktop (vormals Windsurf): devin.ai/desktop
- Pi (Open Source): pi.dev
- OpenCode (Open Source): opencode.ai
- Manus: manus.im

Open Source heißt, dass der Programmcode offenliegt und von allen eingesehen werden kann.

> Ein Personal AI Agent behält über einzelne Gespräche hinweg Kontext und betreut längerfristig Aufgaben einer Person. Innerhalb vereinbarter Befugnisse wird er selbstständig tätig. Seine technische Arbeitsumgebung ist ein AI Harness.

Ein Personal AI Agent ist also ein Agent, der für eine bestimmte Person arbeitet und sich über einzelne Gespräche hinaus erinnert. Er könnte etwa jeden Montag den Dienstplan der Woche mit den Urlaubsmeldungen abgleichen und dich auf Lücken hinweisen, ohne dass du ihn jedes Mal neu beauftragst.[^k1-21] Die Folie nennt dazu diese Angebote:

- OpenAI dots: learn.chatgpt.com/docs/dots
- Grok Bot: x.ai/bot
- Claude Duet: claude.com/product/claude-duet
- Hermes Agent (Open Source): hermes-agent.nousresearch.com
- OpenClaw (Open Source): openclaw.ai

### Hands-on 0: Arbeitsordner anlegen und absichern

[Zur Folie „Hands-on 0: Arbeitsordner anlegen und absichern“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.gv_start)

In diesem Hands-on richtest du einen Arbeitsordner ein, in dem Claude Code frei arbeiten darf. Seine Grenzen werden technisch durchgesetzt.

Du brauchst dafür einige Voraussetzungen. Der Startordner ist für Windows gebaut. Er braucht Windows PowerShell 5.1. Das ist die Kommandozeile von Windows, also ein Terminal. Außerdem brauchst du VS Code mit der Claude Code Extension und ein Claude-Konto mit Abo. Claude Code muss aktuell sein, weil ältere Versionen einen Teil der Schutzeinstellungen noch nicht kennen.[^k1-22]

Einen Teil der Grenzen setzt ein Hook durch. Ein Hook ist ein kleines Programm, das der Harness vor bestimmten Aktionen ausführt. Er kann die Aktion blockieren. Unter macOS bräuchtest du einen eigenen, gesondert geprüften Hook. Ein Prompt ist die Anweisung, die du Claude als Text eingibst.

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
- Die Erklärung der Zugriffe stimmt mit dem überein, was der Abschnitt „Die Anweisungsdatei CLAUDE.md“ zu `CLAUDE.md` und `settings.json` beschreibt.
- Der erlaubte Testzugriff hat funktioniert.
- Der gesperrte Testzugriff wurde tatsächlich abgewiesen, und Claude hat dir erklärt, was gesperrt wurde und warum.

### Die Anweisungsdatei CLAUDE.md

[Zur Folie „CLAUDE.md“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_586)

Hier lernst du die zwei Dateien kennen, die im Startordner zusammenwirken. Ihr Unterschied entscheidet darüber, welche Grenze sicher gilt und welche nur meistens.

`CLAUDE.md` ist ein Text, den Claude Code zu Beginn jeder Session liest. `.claude/settings.json` enthält Einstellungen, die der Harness vor jeder Aktion anwendet. Die CLAUDE.md des Startordners beginnt so:[^k1-23]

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

Die Datei legt vier Dinge fest. Sie bestimmt die Rolle von Claude, den Ort des Projektwissens, den Umgang mit Daten und die Grenzen des Ordners. Das Projektwissen liegt in vier Wissensdokumenten. `project.md` beschreibt Fall und Ziel. `data.md` beschreibt die Daten. `specification.md` hält Anforderungen und Prüffälle fest. `journal.md` hält den Stand der Arbeit fest.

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

Jeder Eintrag hat eine eigene Aufgabe.

- Die beiden `block…`-Einträge hindern die Dateiwerkzeuge von Claude Code daran, außerhalb des Arbeitsordners zu lesen oder zu schreiben.
- `deny` sperrt alle Konnektor-Werkzeuge (`mcp__*`) und jede Änderung im Ordner `.claude`. So kann Claude seine eigene Absicherung nicht umschreiben.
- `enableAllProjectMcpServers` auf `false` verhindert, dass Konnektoren sich automatisch einschalten.
- Unter `hooks` läuft vor jedem Tool Call das Skript `guard.ps1`. Es weist Dateipfade und Terminalbefehle ab, die aus dem Ordner hinausführen.
- Scheitert der Hook selbst, wird die Aktion blockiert (`onFailure`). `timeout` begrenzt seine Laufzeit auf 30 Sekunden.

Eine Regel in der CLAUDE.md wirkt als Kontext. Claude befolgt sie meistens, aber nicht immer. Ein LLM erzeugt seine Ausgabe nach Wahrscheinlichkeiten. Außerdem kann ein Text, den Claude liest, Anweisungen enthalten, die der Regel widersprechen. Was immer gelten muss, setzen deshalb Einstellungen und Hook vor jeder Aktion technisch durch, gleichgültig, was das LLM anfordert.

Auch diese Sperre hat Grenzen. Der Hook liest Terminalbefehle als Text. Ein Skript, das einen Pfad erst beim Ausführen zusammensetzt, entgeht ihm. Über die erlaubte Websuche können Inhalte ins Web gelangen. Alles Gelesene geht ohnehin an den Anbieter des LLM. Die Absicherung begrenzt also Versehen in einem Übungsordner. Den Computer als Ganzes schützt sie nicht. Deshalb liegen im Ordner nur Beispieldaten oder erfundene Daten.

### Permission Modes

[Zur Folie „Permission Modes und Autonomie in Claude Code“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_258)

Hier lernst du, wie du einstellst, was Claude ohne Rückfrage tun darf. Ein AI Agent erledigt viele kleine Schritte hintereinander, und du willst nicht jeden einzeln freigeben.

> Der Permission Mode legt fest, welche Aktionen ein AI Agent ohne deine Freigabe ausführen darf. So bestimmst du, welche Schritte du selbst kontrollierst und welche automatisch ausgeführt werden.

Stell dir eine neue Kollegin vor. Anfangs legt sie dir jeden Brief zur Unterschrift vor. Später erledigt sie die Routinepost selbst. Der Permission Mode ist die Einstellung, wie viel Routinepost Claude selbst erledigt. Die Folie ordnet die Modi von vielen zu wenigen manuellen Freigaben.[^k1-24]

> - Plan erkundet das Projekt und plant die Umsetzung, bevor Änderungen erfolgen.
> - Manual fragt vor Aktionen, die noch nicht freigegeben sind.
> - Accept edits erlaubt Dateiänderungen und bestimmte Dateisystembefehle ohne Rückfrage.
> - Auto genehmigt viele Aktionen automatisch. Ein Klassifikator prüft weitere Aktionen und kann sie blockieren.
> - Bypass überspringt die meisten Freigabeprüfungen. Nur in einer isolierten Umgebung verwenden.

Im Modus Plan erkundet Claude das Projekt und schreibt einen Plan. Geändert wird noch nichts. Im Modus Manual fragt Claude vor jeder Aktion, die du noch nicht erlaubt hast. Im Modus Accept edits ändert Claude Dateien ohne zu fragen und führt einfache Dateisystembefehle aus, etwa das Anlegen eines Ordners. Im Modus Auto entscheidet Claude vieles selbst. Ein Klassifikator hält dabei riskante Aktionen an. Ein Klassifikator ist ein eingebautes Prüfverfahren, das eine Aktion vor der Ausführung einordnet. Der Modus Bypass überspringt die meisten Prüfungen. Er gehört nur in eine isolierte Umgebung, also eine, die vom übrigen Computer abgetrennt ist.

Aktuelle Versionen von Claude Code beginnen eine neue Session im Modus Auto.[^k1-25] Den Modus wechselst du über die Auswahl unter dem Eingabefeld. Für den Dienstplan könntest du etwa im Modus Plan beginnen, den Plan lesen und erst dann in einen Modus wechseln, in dem Claude Dateien ändert.

> Deny-Regeln und geeignete Hooks können bestimmte Aktionen unabhängig vom gewählten Modus blockieren.

Je seltener du gefragt wirst, desto wichtiger werden die Grenzen, die in jedem Modus gelten. Das sind Deny-Regeln und Hooks wie in deinem Arbeitsordner. Eine Deny-Regel ist ein Eintrag unter `deny` in der `settings.json`, der eine Aktion grundsätzlich verbietet.

> Eine Sandbox begrenzt zusätzlich die Datei- und Netzwerkzugriffe von Shell-Befehlen. Die eingebaute Sandbox von Claude Code ist unter nativem Windows nicht verfügbar.

Shell-Befehle sind die Befehle, die der Agent im Terminal ausführt. Eine Sandbox ist ein abgegrenzter Bereich, aus dem solche Befehle nicht hinausreichen. Unter Windows übernehmen deshalb im Arbeitsordner Einstellungen und Hook diese Aufgabe, so weit sie reichen.

In der Tabelle aus dem Abschnitt „Wer entscheidet, was ein Agent darf“ entspricht der Permission Mode der Spalte. Er bestimmt, wie selbstständig Claude handelt. Der Zugriff, also die Zeile, wird durch Arbeitsordner, Einstellungen und Hook bestimmt.

## 2. Der eigene Anwendungsfall

Nach diesem Kapitel hast du deinen eigenen Use Case in den Arbeitsordner gebracht und ihn dir von Claude zurückerklären lassen. Ein Use Case ist die Aufgabe aus deiner Arbeit, für die du ein Werkzeug bauen lässt. Du weißt, wie du das Geklärte in Wissensdokumenten sicherst, damit eine spätere Session darauf aufbauen kann.

### Arbeitsregeln für die Hands-ons

[Zur Folie „So arbeiten wir diese Woche“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_500)

Hier lernst du die Arbeitsweise hinter den Hands-ons und die Regeln, die für alle gelten.

> Die Hands-ons bauen Schritt für Schritt deinen eigenen Use Case auf, mit Promptotyping

Promptotyping ist eine Arbeitspraxis.[^k1-26] Du schreibst zuerst auf, was du über deine Aufgabe und deine Daten weißt. Ein Agent baut daraus etwas, und du prüfst es. Der Begriff kommt aus der Forschung. Dort werden Forschungsdaten und ihre Kontexte in Forschungsartefakte übersetzt, die zu den Fragen und Arbeitsweisen der Forschenden passen. Für eine Aufgabe in der Verwaltung heißt das, dass du deine Daten und ihren Zweck so beschreibst, dass ein AI Agent daraus ein passendes Werkzeug baut. Du beschreibst etwa deine Excel-Liste mit dem Dienstplan, wer sie liest und welche Übersicht im Browser entstehen soll.

Für alle Hands-ons gilt:[^k1-27]

> - Arbeite immer in deinem Ordner kursprojekt.
> - Arbeite mit Beispieldaten oder erfundenen Daten, nicht mit echten oder sensiblen.
> - Lies mit, was Claude tut, bevor du etwas bestätigst.

Nur im Ordner `kursprojekt` gelten die Sperren aus dem Abschnitt „Hands-on 0“. Außerhalb davon reicht Claude weiter.

Beispieldaten brauchst du, weil die Sperren Grenzen haben und alles Gelesene an den Anbieter geht. Echte oder sensible Daten bleiben deshalb außerhalb des Ordners. Ein Dienstplan mit erfundenen Namen und Dienstzeiten reicht zum Entwickeln.

Das Mitlesen ist deine wichtigste Kontrolle. Einen unpassenden Schritt kannst du vor der Bestätigung noch abbrechen.

Frag nach, sobald dir etwas unklar ist. Das gilt auch gegenüber Claude selbst.

> Lieber eine Frage zu viel als eine zu wenig.

### Hands-on 1: Claude erklärt dir deinen Use Case

[Zur Folie „Hands-on 1: Claude erklärt dir deinen Use Case“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_595)

In diesem Hands-on gibst du Claude deinen One-Pager und Beispieldaten und lässt dir deinen Use Case zurückerklären, bevor Claude etwas baut.

Ein One-Pager beschreibt auf einer Seite, für wen das Werkzeug ist, mit welchen Daten es arbeitet, was ein erstes brauchbares Ergebnis wäre und was noch offen ist. Für den Dienstplan könnte darin stehen, dass die Übersicht zuerst nur eine einzelne Woche zeigt. Was Claude missversteht oder vermisst, zeigt dir Lücken in deiner Beschreibung. Das Geklärte hältst du in der CLAUDE.md fest, damit jede spätere Session davon ausgeht.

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
- Prüf nach Prompt 2, dass der Rest der CLAUDE.md unverändert ist, vor allem der Abschnitt zu den Grenzen. Claude darf die CLAUDE.md ändern, weil sie außerhalb des gesperrten Ordners `.claude` liegt.

### Wissen sichern

[Zur Folie „Wissen sichern“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h12e2fdceb49c1c3a_3_20)

Hier lernst du, wie Claude das Gelernte einer Session in die Wissensdokumente im Ordner `knowledge/` überführt. Das ähnelt einer Übergabenotiz für deine Urlaubsvertretung.

Was in einer Session geklärt wurde, steht zunächst nur im Verlauf. Eine neue Session kennt diesen Verlauf nicht. Wird er zusammengefasst, können Details verloren gehen. Deshalb gehört das Wichtige in Dateien.

Zwei Wörter beschreiben, was dabei geschieht.[^k1-28] Destillieren heißt, so zu schreiben, dass jede Unterscheidung, Bedingung und Unsicherheit erhalten bleibt, von der die spätere Umsetzung abhängt. Steht im Verlauf etwa, dass Teilzeitkräfte im Dienstplan nur vormittags eingetragen werden, muss diese Bedingung im Wissensdokument stehen. Kuratieren heißt, die Dokumente zu korrigieren und zu ergänzen, sobald Prüfung oder Arbeit etwas Neues zeigen. In Promptotyping kommt eine Erkenntnis zuerst in das zuständige Wissensdokument. Danach folgt der Code.

Am Ende eines Arbeitsschritts verwendest du diese Prompts nacheinander. Das gilt immer auch, bevor du den Verlauf zusammenfassen lässt.

```
Was haben wir alles gelernt? Liste und begründe. Wie können wir das gesamte Wissen in Wissensdokumente destillieren? Welche Wissensdokumente verwenden wir?
```

```
Arbeite nach Promptotyping. https://dhcraft.org/Promptotyping
```

```
Wie können wir das Wissen kuratieren?
```

Lies danach die Dokumente, die Claude angelegt oder ergänzt hat. Korrigiere, was dort falsch oder verkürzt steht, denn spätere Sessions bauen darauf auf.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder, die Seiten „Use Claude Code Desktop“ und „Use Claude Code in the cloud“ den Stand vom Dezember 2026.

- Anthropic (2026): Claude Code overview. https://code.claude.com/docs/en/overview
- Anthropic (2026): Use Claude Code in VS Code. https://code.claude.com/docs/en/vs-code
- Anthropic (2026): Use Claude Code Desktop. https://code.claude.com/docs/en/desktop
- Anthropic (2026): Use Claude Code in the cloud. https://code.claude.com/docs/en/claude-code-on-the-web
- Anthropic (2026): Choose a permission mode. https://code.claude.com/docs/en/permission-modes
- Digital Humanities Craft (2026): Beispielkonfiguration für einen Schulungsordner.
- Digital Humanities Craft: Promptotyping. https://dhcraft.org/Promptotyping
- IBM Technology (2026): Video zu AI Governance, um Fragen zu AI Agents ergänzt. https://www.youtube.com/watch?v=jnP9AgtX0qo
- IEEE SA (2026): AI Ethics vs. AI Governance: What’s the Difference? https://standards.ieee.org/beyond-standards/ai-ethics-vs-ai-governance-whats-the-difference/
- Liu, Jia An (2026): Engineering and Governing the Agent Harness. https://unu.edu/publication/engineering-and-governing-agent-harness-technology-and-policy-framework-runtime-layer
- National Institute of Standards and Technology (2026): Design Tenets for Agent Identity Management Systems. https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems
- Wu et al. (2026): Avatar Intelligence. Amplifying Human Agency Through Persistent Personal Agents. https://arxiv.org/abs/2611.03092
- Zhong, Hailin, und Shengxin Zhu (2026): AI Harness Engineering. A Runtime Substrate for Foundation-Model Software Agents. https://doi.org/10.48550/arXiv.2605.13357

[^k1-1]: Auf der Folie leitet die Zeile „Nach der Woche kannst du …“ die Ziele ein, weil sie für die Schulungswoche geschrieben ist.

[^k1-2]: Die Folie nennt AI Literacy nur als Bereich. Die Erläuterung stammt vom Skriptum.

[^k1-3]: Die Folie nennt das Dokument ohne Adresse. Die Beschreibung seines Inhalts stammt vom Skriptum und ist am Dokument nicht geprüft.

[^k1-4]: Der Link zur Playlist ist auf der Folie abgeschnitten und hier unverändert übernommen. Die vollständige Adresse ist noch nachzutragen.

[^k1-5]: Anthropic (2026), Claude Code overview.

[^k1-6]: Anthropic (2026), Use Claude Code in the cloud. Die Seite nennt als Wege den Browser unter claude.ai/code, den Bereich Code der Claude-App auf dem Telefon, die Desktop App und das Terminal. Cloud-Sessions stehen laut derselben Seite in den Tarifen Pro, Max, Ultra und Team zur Verfügung, in Enterprise mit bestimmten Sitzen.

[^k1-7]: Anthropic (2026), Use Claude Code in the cloud, Abschnitt „Security and isolation“. Die Seite sagt auch, dass der Netzzugang der Umgebung standardmäßig eingeschränkt ist und dass Claude Code selbst bei abgeschaltetem Netzzugang mit der Schnittstelle von Anthropic spricht. Daten können die Umgebung auf diesem Weg also verlassen. Dass die Session deinen Computer nicht erreicht, folgt daraus, dass sie auf einem eigenen Rechner bei Anthropic läuft.

[^k1-8]: Anthropic (2026), Use Claude Code Desktop. Neben „Local“ und „Cloud“ bietet die Auswahl dort weitere Umgebungen an, etwa „SSH“ für einen entfernten Rechner. Die Seite ist sehr lang und wurde nur im ersten Teil gelesen, der den Bereich Code, die Auswahl der Umgebung und die Ansicht der Änderungen beschreibt.

[^k1-9]: Die Schnellstart-Seite der Dokumentation („Get started with cloud sessions“) beschreibt das Verbinden von GitHub Schritt für Schritt. Sie ist für dieses Skriptum noch nicht gelesen, deshalb bleibt der Schritt hier allgemein.

[^k1-10]: Laut Anthropic (2026), Use Claude Code in the cloud, zeigt eine Karte „Changes“ neben dem Gespräch die hinzugefügten und entfernten Zeilen. Ein Klick darauf öffnet die Ansicht der Änderungen. Übernommen werden die Änderungen über einen Pull Request bei GitHub. Davon handelt das Kapitel „Versionieren“.

[^k1-11]: Aus dem Terminal lässt sich laut Anthropic (2026), Use Claude Code in the cloud, auch ein lokales Repository ohne GitHub in eine Cloud-Session hochladen. Für den Weg über Browser und Desktop App, den dieses Skriptum beschreibt, brauchst du GitHub.

[^k1-12]: Die Aussage stammt aus der bestehenden Fassung des Skriptums und wurde für diese Fassung nicht erneut an der Dokumentation geprüft.

[^k1-13]: Anthropic (2026), Use Claude Code in VS Code.

[^k1-14]: Anthropic (2026), Use Claude Code Desktop. In der Desktop App kannst du die Umgebung „Local“ oder „Cloud“ wählen. Die Folie meint mit dem Bereich Code die lokale Umgebung.

[^k1-15]: Die Folie hat keinen Titel. Das Skriptum führt sie unter dem Arbeitstitel „AI Governance“. Unter der Tabelle steht auf der Folie „AI Governance nach Zugriff und Autonomie“.

[^k1-16]: Die Definition stützt die Folie auf IEEE SA (2026), die fünf Fragen auf ein Video von IBM Technology (2026), das um Fragen zu AI Agents ergänzt ist. Beide Quellen sind für dieses Skriptum nicht erneut gelesen.

[^k1-17]: Die Folie bezeichnet die Tabelle als eigene didaktische Einordnung nach Liu (2026) und dem National Institute of Standards and Technology (NIST, 2026). Die Erklärung der Spalten und Zeilen stammt vom Skriptum.

[^k1-18]: Im Kurs wurde mit Claude Opus 5.5 gearbeitet.

[^k1-19]: Zhong und Zhu (2026), AI Harness Engineering. Die Folie stützt ihre Definition auf diese Arbeit. Die Erklärung des Wortes Harness stammt vom Skriptum.

[^k1-20]: Die Liste gibt den Stand der Folie wieder. Die Adressen und die Angaben zu Open Source sind für das Skriptum nicht geprüft.

[^k1-21]: Die Folie bezeichnet ihre Definition als eigene Arbeitsdefinition in Anlehnung an Wu et al. (2026), Abschnitte 2.1 und 2.2. Das Beispiel stammt vom Skriptum.

[^k1-22]: Die Vertrauensabfragen in VS Code und Claude Code sowie die Voraussetzung einer aktuellen Version stehen nicht auf der Folie. Sie stammen aus der Prüfung gegen die Dokumentation vom 2. Dezember 2026, die in der Korrekturliste zum Deck festgehalten ist.

[^k1-23]: Digital Humanities Craft (2026), Beispielkonfiguration für einen Schulungsordner. Die Auslassungszeichen stehen so in der Vorlage. Die Datei wurde für den Kurs geschrieben und spricht deshalb von einem Workshop der Schulung.

[^k1-24]: Anthropic (2026), Choose a permission mode. Die Dokumentation nennt außerdem einen sechsten Modus `dontAsk`. Die Oberfläche bezeichnet manche Modi anders als die Folie, in VS Code heißt Accept edits „Edit automatically“, und Bypass heißt überall „Bypass permissions“. Laut Anthropic (2026), Use Claude Code Desktop, stehen in Cloud-Sessions nur Accept edits, Plan und Auto zur Verfügung.

[^k1-25]: Die Folie geht davon aus, dass eine Session im Modus Manual beginnt. Die Aussage zum Modus Auto stammt aus der Prüfung gegen die Dokumentation vom 2. Dezember 2026, bei der die Seite zu den Permission Modes zum Teil nur über zusammenfassende Antworten gelesen wurde. Sie ist deshalb an der Seite selbst noch zu bestätigen.

[^k1-26]: Die Folie nennt Promptotyping eine Methode. Das Skriptum folgt dem Glossar der Lehrlinie, in dem Promptotyping seit 28. Oktober 2026 eine Arbeitspraxis ist. Den Satz der Folie zitiert das Skriptum deshalb nur bis „Promptotyping“.

[^k1-27]: Zwei weitere Zeilen der Folie galten nur im Kurs, nämlich „Melde dich bei Fragen und Anmerkungen jederzeit.“ und „Wir haben genug Zeit.“. Die Regel zum Nachfragen übernimmt das Skriptum in allgemeiner Form.

[^k1-28]: Die Folie zeigt nur die drei Prompts. Die Erläuterung von Destillieren und Kuratieren stammt vom Skriptum. Der zweite Prompt lautet auf der Folie „Arbeite nach der Promptotyping Methode. https://dhcraft.org/Promptotyping“. Das Skriptum lässt „Methode“ weg, weil es Promptotyping durchgehend als Arbeitspraxis führt.
