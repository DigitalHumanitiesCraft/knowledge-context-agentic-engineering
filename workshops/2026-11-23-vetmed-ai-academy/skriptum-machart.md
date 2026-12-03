---
title: "Machart des Skriptums Agentic Engineering für Hochschulen"
created: 2026-12-02
language: de
status: draft
---

# Machart des Skriptums

Dieses Blatt legt fest, wie das Skriptum geschrieben ist. Es gilt für jede Fassung, auch für spätere Kursfassungen an anderen Hochschulen. Es ersetzt die Regeln 1 bis 4 des Begriffsblatts.

## Leserin und Ton

Die Leserin arbeitet an einer Hochschule, etwa in der Verwaltung, und hat keine Programmiererfahrung. Sie wird geduzt. Der Text ist ein einführendes Tutorial. Jeder Satz hat einen Gedanken. Ein Fachwort wird beim ersten Auftreten in einem eigenen kurzen Satz erklärt. Lieber ein erklärender Satz mehr als ein dichter Satz.

Das durchgehende Beispiel ist eine Mitarbeiterin der Verwaltung, die den Dienstplan ihrer Abteilung in einer Excel-Liste führt und daraus eine Übersicht im Browser haben möchte. Wo die Folie ein eigenes Beispiel hat, gilt das der Folie.

## Aufbau

Das Skriptum ist nach Themen gegliedert und nennt im Fließtext keine Kurstage, keine Woche und keine einzelne Hochschule. Der Text verweist nicht auf andere Abschnitte. Sätze wie „das kennst du aus dem Abschnitt …“ oder „mehr dazu im Abschnitt …“ entfallen, ebenso „Tag 1“ oder „gestern“. Die Orientierung gibt ein kompaktes Inhaltsverzeichnis am Anfang des Skriptums. Eine Ausnahme gilt nur, wo ein Schritt ohne einen früheren nicht ausführbar ist. Dann nennt der Satz die Voraussetzung selbst („Dafür brauchst du ein Repository bei GitHub“). Was nur im Kurs galt, entfällt. Dass es eine Schulung gab, sagt der Text nur dort, wo es eine Empfehlung begründet, etwa im Abschnitt „Claude Code starten“. Die Fassung für die AI Academy 2026 heißt im Titel und im ersten Absatz des Einstiegs „AI Academy 2026“ (Entscheidung des Autors vom 2. Dezember 2026). Eine Fassung für eine andere Veranstaltung ändert nur diese beiden Stellen.

Jedes Kapitel beginnt mit `## <Kapiteltitel>` und einem kurzen Absatz dazu, was die Leserin danach kann.

Jede Folie bekommt genau einen Abschnitt `### <Titel>`. Der Titel steht in der Titelliste unten. Direkt darunter steht in der Markdown-Datei die Linkzeile in dieser Form. Der Bau des Dokuments legt ihren Link auf den Titel des Abschnitts, der dabei Farbe und Schrift einer Überschrift behält und nicht unterstrichen wird. Eine eigene Zeile oder eine Marke neben dem Titel bekommt der Link im Dokument nicht (entschieden am 3. Dezember 2026):

`[Zur Folie „<Folientitel>“](<Link aus der bestehenden Datei>)`

Zwischenüberschriften `####` sind nur in langen Abschnitten erlaubt.

## Ein Abschnitt

1. Ein bis zwei Sätze, was die Leserin hier lernt.
2. Jeder definierende oder zentrale Satz der Folie steht wörtlich im Fließtext, als gewöhnlicher Satz ohne Kasten und ohne Anführungszeichen. Die Erklärung und ein Beispiel schließen direkt an. Ein Satz, der nur umschreibt, was der Foliensatz schon sagt, entfällt. Listen der Folie stehen als gewöhnliche Liste. Blockzitate (`> …`) gibt es im Skriptum nicht mehr (Entscheidung des Autors vom 2. Dezember 2026, damit der Text kompakter und direkter wird).
3. Tabellen der Folie bleiben als Tabelle stehen und werden danach Zeile für Zeile erklärt. Wörter, die nur Spaltenüberschrift sind („Baustein“), tauchen im Fließtext nicht auf.
4. Hands-ons bleiben nummerierte Schritte, Prompts stehen im Wortlaut in Codeblöcken, danach kommt, was zu prüfen ist. Codeblöcke sind die einzigen Kästen des Textes.
5. Der Abschnitt endet mit seiner letzten sachlichen Aussage.

## Begriffe

Es gelten die Begriffe der Folien, im Wortlaut der Folien. Das Skriptum erklärt sie und ersetzt sie nicht durch eine eigene Vereinfachung. Eine Erklärung darf weglassen, aber nichts Falsches sagen.

Wo eine Folie einen Begriff nur nennt und nicht definiert, erklärt das Skriptum ihn in eigenen Worten. Eine Fußnote dazu gibt es nicht.

Vermenschlichende Wörter werden im erklärenden Text aufgelöst. Ein LLM oder Agent „weiß“, „versteht“, „denkt“, „will“, „merkt sich“, „vergisst“, „übersieht“ oder „entscheidet“ nicht. Der Text sagt stattdessen, was technisch geschieht. Statt „was der Agent weiß“ steht „was dem Agent im Context Window vorliegt“. Statt „er merkt sich“ steht „Claude Code legt eine Notiz an“. Statt „er vergisst“ steht „es steht nicht mehr im Context Window“. Statt „er übersieht“ steht „das LLM berücksichtigt es nicht“. Wörtliche Folienzitate und die Fragen der Tabelle „Agentic Engineering“ bleiben, wie sie sind. Wo ein solches Zitat ein vermenschlichendes Wort enthält, löst der nächste Satz es auf. Tätigkeiten, die ein Werkzeug wirklich ausführt, bleiben („Claude Code liest die Datei“, „schreibt“, „führt aus“).

Diese Begriffe stehen auf keiner Folie und werden im Skriptum nicht verwendet: Promptotype, Verification, Agentic Review, fachliches Urteil, Scholarly Validation, Critical Expert in the Loop, Agentic Coding, Informed Vibe Coding. Die Prüfungen heißen wie auf der Folie Test, Datenprüfung und Abnahmetest. Die Prüfung durch einen zweiten Agent heißt „Prüfung durch einen Subagent“.

Drei Wortlaute der Folien werden nicht übernommen, weil sie auf der Korrekturliste stehen. Promptotyping ist eine Arbeitspraxis und nie eine Methode. Das Context Window ist der begrenzte Arbeitsbereich des LLM und nie ein „Textumfang“. Ein prüfender Subagent wird nicht „LLM-as-a-Judge“ genannt, eine Fußnote nennt den Folientitel.

Englische Fachbegriffe bleiben englisch. Es heißt durchgehend LLM und nie „Modell“ für das Sprachmodell. Das LLM fordert Werkzeuge an, der Harness führt sie aus.

Agentic Engineering wird so eingeführt, wie die Folie „Agentic Engineering“ es zeigt, als Oberbegriff der Disziplinen Context Engineering, Harness Engineering und Loop Engineering. Kein eigener Definitionssatz, kein Zitat von Willison.

## Fußnoten

Der Haupttext bleibt ruhig, und Fußnoten sind sparsam. Eine Fußnote steht nur in zwei Fällen. Sie nennt die Quelle einer Sachaussage, die jemand im Volltext gelesen hat, kurz als Autor oder Herausgeber, Jahr und Titel. Oder sie nennt eine Einschränkung, die die Leserin braucht, um richtig zu handeln. Nicht in Fußnoten gehören die Herkunft einer Erläuterung („stammt vom Skriptum“), Abweichungen von der Folie, Hinweise aus dem Kurs, Querverweise und Vermerke über Ungelesenes oder Ungeprüftes. Abweichungen von der Folie stehen in `deck-korrekturliste.md`, Ungelesenes und Ungeprüftes in `skriptum-quellenstand.md`. Als Richtwert hat ein Abschnitt höchstens zwei Fußnoten. Fußnoten sind Markdown-Fußnoten mit einem Kürzel je Datei, etwa `[^k4-1]`, damit sie beim Zusammenführen eindeutig bleiben. Die Fußnotentexte stehen am Ende der Datei. Einen Abschnitt „Quellen und Weiterführendes“ gibt es je Kapitel weiterhin, er sammelt die Quellen der Folien.

Eine Quelle wird nur für das zitiert, was im gelesenen Text steht. Eine Aussage, deren Quelle niemand gelesen hat, steht ohne Zuschreibung im Text oder entfällt, wenn sie ohne die Quelle nicht haltbar ist. Formeln wie „Die Folie stützt das auf …“ entfallen. Die Literatur der Folien bleibt in „Quellen und Weiterführendes“ als Leseliste stehen.

## Stil

Es gelten die Regeln des Skills `writing-style`. Kein Gedankenstrich und kein Doppelpunkt als Satzverbinder, kein Semikolon im Fließtext, kein Mittelpunkt als Trenner, keine Zuspitzung durch Verneinung, kein „tragen“ im übertragenen Sinn. Fett und kursiv folgen dem Abschnitt „Auszeichnung“.

Der erste Satz eines Absatzes sagt die Hauptaussage des Absatzes über seinen Gegenstand und knüpft an das an, was die Leserin aus der Überschrift oder dem Absatz davor schon hat. Ein neuer Name wird im selben Satz erklärt. Ein Absatz beginnt weder mit einer bloßen Setzung, deren Inhalt erst der zweite Satz bringt („Du arbeitest mit Claude Code.“), noch mit einem Satz darüber, was die Folie tut („Die Folie nennt …“). Der Autor hat das am 3. Dezember 2026 beim Anhören des Einstiegs entschieden. Der Satz „Hier lernst du …“ am Abschnittsanfang und wörtliche Foliensätze bleiben davon unberührt.

## Auszeichnung

Der Autor hat am 2. Dezember 2026 festgelegt, was fett und was kursiv steht.

- Fett steht ein Kernbegriff genau einmal im ganzen Skriptum, in dem Satz, der ihn definiert (`Ein **Hook** ist ein kleines Programm …`). Kernbegriffe sind die Begriffe des Glossars. An allen anderen Stellen steht der Begriff ohne Auszeichnung.
- Fett darf außerdem eine einzelne kompakte Aussage stehen, die die Leserin behalten soll, höchstens eine je Abschnitt und nie ein ganzer Absatz. Die meisten Abschnitte haben keine. Die Empfehlung im Abschnitt „Claude Code starten“ bleibt fett.
- Kursiv steht ein englischer Fachbegriff, der kein Kernbegriff ist, beim ersten Auftreten in jedem Kapitel (`*Tool Call*`, `*Next Token Prediction*`, `*Knowledge Cut-Off*`). Danach steht er ohne Auszeichnung. Eingebürgerte Wörter wie Prompt, Chat, Browser, App, Link und Server bleiben ohne Auszeichnung, ebenso Produktnamen, Dateinamen und Befehle.
- In Überschriften, Tabellen, Codeblöcken, Linkzeilen, Fußnoten und Quellenlisten gibt es weder Fett noch Kursiv. Im Glossar steht der Begriff als Überschrift und bekommt keine weitere Auszeichnung.
- Es bleibt bei wenig Auszeichnung. Im Zweifel steht ein Wort ohne.

## Kursfassungen für Studierende

Die Machart oben gilt für die Schulungsfassung. Für die Lehrveranstaltungen in Graz und Klagenfurt hat der Autor am 2. Dezember 2026 die Form des klassischen Uni-Skriptums gewählt und an einem Musterkapitel Ton und Aufbau für gut befunden. Es ist nach dem Stoff gegliedert und durchnummeriert, schreibt in der Sie-Form, setzt Definition, Beispiel und Merksatz als gezählte Elemente ab und schließt jedes Kapitel mit Zusammenfassung, Kontrollfragen, Übung und Literatur. Eigene Bestimmungen stehen als Arbeitsdefinition.

Der Inhalt eines solchen Kapitels entsteht aus zwei Dingen, die vor dem Schreiben vorliegen müssen. Der Stoffkern nennt je Thema, was unabhängig vom Publikum gilt. Das Profil nennt je Publikum Vorwissen, Ziel, Schwerpunkt, Beispiel und Textsorte. Eine einzelne Folie reicht als Grundlage nicht. Für Agentic Engineering umfasst der Stoffkern den Gegenstand (AI Agent, AI Harness, Tool Use), den Ablauf (Verstehen, Planen, Ausführen, Testen, Validieren), die Rolle des Menschen, das Beschreiben der Aufgabe, die drei Disziplinen, das Prüfen, die Grenzen und die Abgrenzung zu Vibe Coding. Stoffkern und Profile sind noch zu schreiben und vom Autor zu entscheiden.

## Titelliste

Die Klammer nennt den Folientitel.

### 1. Einrichten und absichern

- Was du am Ende kannst (Lernziele)
- Wo du alles findest (Materialien)
- Claude Code starten (Claude Code in VS Code)
- Desktop App und Cloud im Vergleich (Claude Code Desktop App und in der Cloud)
- Wer entscheidet, was ein Agent darf (AI Governance)
- Die Oberfläche von Claude Code lesen (Claude Code in der Claude Desktop App)
- Was ein AI Harness ist (AI Harnesses)
- Hands-on 0: Arbeitsordner anlegen und absichern
- Die Anweisungsdatei CLAUDE.md (CLAUDE.md)
- Permission Modes (Permission Modes und Autonomie in Claude Code)

### 2. Der eigene Anwendungsfall

- Arbeitsregeln für die Hands-ons (So arbeiten wir diese Woche)
- Hands-on 1: Claude erklärt dir deinen Use Case
- Wissen sichern

### 3. LLMs verstehen

- Was es heißt, dass ein LLM „versteht“ (LLMs “verstehen”)
- Das Context Window im Überblick (Context Window managen)
- LLMs und Chatbots unterscheiden (Large Language Models (LLMs) und Chatbots)
- Wie ein LLM Text erzeugt (Wie LLMs funktionieren)
- Was die Nutzung kostet (Tokenkosten und Subscriptions)
- Woher ein LLM sein Wissen hat (Pre-Training Wissen aus großen Datenmengen)
- Das Context Window managen
- Wo LLMs stark sind und wo sie scheitern (LLMs bzw. AI Agents als “Jagged Alien ‘Intelligences’”)
- Hands-on 2: Webrecherche zu deinem Use Case

### 4. Mit dem Agent arbeiten

- Wie man heute promptet (“Prompt Engineering ist so 2025!”)
- System Prompts von Claude (Veröffentlichte System Prompts von Claude)
- Agentic Engineering
- Software für die eigenen Arbeitsprozesse (“Few-shotted for Breakfast”)
- Beispiele für Forschungswerkzeuge (fancy (research) tools & workflows)
- Promptotyping im Überblick (Translating Research Data into Research Artefacts through Knowledge, Context, and Agentic Engineering)
- Follow-up-Prompts (Live Demo: Follow-up-Prompts)
- Epics und User Stories
- Den Projektordner aufbauen (So baust du einen Projektordner auf)
- Subagents
- Subagents in Claude Code
- AI Agent und Tool Use (AI Agent & Tool Use)
- Markdown und Tokens
- AGENTS.md und CLAUDE.md (AGENTS.md / CLAUDE.md)

### 5. Grenzen setzen und Abläufe festhalten

- Computer Use (Computer Use: Claude bedient Bildschirm, Maus und Tastatur)
- Was technisch gilt und was nur geschrieben steht
- Promptotyping
- Den Promptotyping-Skill installieren
- Skills
- Vibe Coding und Agentic Engineering (Vibe Coding)

### 6. Prüfen und dokumentieren

- Hands-on 3: Projekt prüfen, testen und dokumentieren
- Programm, Daten und Bedienung prüfen
- Frontend und Backend
- HTML
- CSS
- JavaScript
- JSON
- Python
- Was in eine README gehört (README.md)
- Hands-on 4: README nach der Vorlage schreiben

### 7. Versionieren

- Datei und Version
- Git und GitHub
- Ein Projekt aufräumen (Aufräumrunde Prompt)
- Hands-on 5: GitHub einrichten
- GitHub Desktop
- Stände abgleichen und Konflikte lösen (Abgleichen)
- Aufgaben als Issues festhalten (Issues)

### 8. Mit echten Daten arbeiten

- Entwicklung und Produktivsystem
- Fehler, die erst mit echten Daten auffielen
- Lokaler Webserver und start.bat
- Entwicklung und Produktiv trennen
- Regel für echte Daten in der CLAUDE.md
- Eine Testrunde mit echten Daten

### 9. Wissen organisieren

- Agent Teams und Workflows (Subagents)
- Model Context Protocol (MCP)
- Obsidian
- Wissensmodellierung
- Agentisches Wissensmanagement
- Wie Steph Ango Obsidian nutzt (How Steph Ango uses Obsidian)
- Hands-on 6: Obsidian einrichten
- Die Vorlage Second Brain Vault (Second Brain Vault)
- Ein Wissensdokument im Vault
- Aufbau des Vaults

### Anhang

- Weiterführendes Material
- Mails anonymisieren
- PDF zu Markdown
- Sprache zu Text
- Ausblick auf die Wissensarbeit (Frontier-LLMs amplifizieren computergestützte Wissensarbeit)
- Glossar

## Muster

Dieser Abschnitt zeigt Länge, Ton und Aufbau. Seine erste Fassung hat der Autor gehört und für gut befunden. Hier steht er in der Form nach der Überarbeitung und der Kürzung vom 2. Dezember 2026, mit den Foliensätzen im Fließtext.

### Wie ein LLM Text erzeugt

[Zur Folie „Wie LLMs funktionieren“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_624)

Hier lernst du, was ein LLM tut, wenn es dir antwortet. Das hilft dir bei jeder Entscheidung, ob du einer Antwort trauen kannst.

LLMs betreiben *Next Token Prediction*. Ein LLM hat eine einzige Grundfähigkeit. Es bekommt einen Text und sagt vorher, wie er weitergeht. Dabei rechnet es mit Tokens. Ein **Token** ist die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder ein Wortteil. Das Wort „Dienstplan“ kann zum Beispiel aus zwei Tokens bestehen, „Dienst“ und „plan“.

Next Token Prediction heißt also, das nächste Token vorherzusagen. Schreibst du „Der Dienstplan für nächste“, dann ist „Woche“ ein sehr wahrscheinliches nächstes Token. „Banane“ ist sehr unwahrscheinlich. Das LLM wählt unter den wahrscheinlichen Fortsetzungen aus.

Auf Basis ihrer Trainingsdaten sagen sie das nächste Token einer Tokenfolge voraus (~ Kontext). Die Tokenfolge, an die das LLM anschließt, ist sein Kontext. Die Wahrscheinlichkeiten stammen aus dem Training. Dafür wurden dem LLM sehr große Mengen Text vorgelegt, etwa Bücher, Webseiten und Programmcode. An diesen Texten hat es gelernt, welche Tokens üblicherweise aufeinander folgen. Niemand hat ihm einzelne Antworten einprogrammiert.

Ein LLM schlägt deshalb beim Antworten nirgends nach.[^m-1] Fragst du, welche Ruhezeit zwischen zwei Diensten an deiner Hochschule gilt, bekommst du eine flüssige Antwort. Die Dienstvereinbarung deiner Hochschule liegt dem LLM dabei aber nicht vor. Es schreibt, was bei solchen Fragen üblicherweise steht. Die Antwort kann stimmen oder falsch sein, und sie klingt in beiden Fällen gleich sicher.

Jedes vorhergesagte Token wird Teil des Kontexts für die nächste Vorhersage (autoregressiv). Ein LLM schreibt seine Antwort also Token für Token. Es sagt ein Token vorher, hängt es an den Text an, verarbeitet den ganzen Text samt dem neuen Token und sagt das nächste vorher. Du siehst das, wenn die Antwort im Chat Wort für Wort erscheint.

Was das LLM einmal geschrieben hat, bestimmt deshalb mit, was danach kommt. Beginnt eine Antwort mit einer falschen Annahme, baut der Rest oft darauf auf.

Durch massive Skalierung entstehen aus diesem einfachen Mechanismus die beobachteten “schwach emergenten” Eigenschaften. Heutige LLMs sind mit enormen Textmengen und enormer Rechenleistung trainiert. Dabei zeigen sich Fähigkeiten, die niemand einzeln eingebaut hat. Ein LLM kann zusammenfassen, übersetzen, einen Plan gliedern und Programmcode schreiben. Solche Fähigkeiten nennt man emergent, sie entstehen aus dem Zusammenspiel und stehen in keinem einzelnen Teil. „Schwach“ heißt hier, dass sich diese Fähigkeiten grundsätzlich aus dem Mechanismus erklären lassen, auch wenn sie überraschen.

Ein LLM kann deshalb aus deiner Excel-Liste eine brauchbare Übersicht für den Browser bauen, obwohl es nur Text fortsetzt. Was es abliefert, prüfst du trotzdem, weil es sein Ergebnis nicht von sich aus an einer Quelle prüft.

[^m-1]: Das gilt für das LLM allein. Sobald ein LLM Werkzeuge bekommt, etwa eine Websuche oder Zugriff auf deine Dateien, kann es nachsehen.

## Festgelegte Inhalte einzelner Abschnitte

### Claude Code starten

Der Abschnitt nennt zuerst, was Claude Code ist und worin es sich von einem Chatbot unterscheidet. Dann sagt er, dass in der Schulung mit VS Code lokal gearbeitet wurde und dass das für das gemeinsame Lernen richtig war. Danach steht die Empfehlung des Autors, als einzige fett gesetzte Stelle des Skriptums:

**Meine Empfehlung für die Arbeit danach: Arbeite mit Claude Code in der Cloud. Du startest es in der Claude Desktop App oder direkt im Browser unter claude.ai/code. Der Agent arbeitet dann in einer abgeschotteten Umgebung und kommt an deinen Computer und deine Laufwerke gar nicht heran.**

Es folgen drei Gründe (nichts installieren, läuft weiter, die Grenze ist eingebaut), die Schritte zum Start einer Cloud-Session (Browser claude.ai/code, in der Desktop App im Bereich Code die erste Einstellung unter dem Eingabefeld und dort eine Umgebung unter „Cloud“, Repository statt Ordner wählen und beim ersten Mal das GitHub-Konto verbinden, Aufgabe abschicken, zwischendurch im Browser, in der App oder am Telefon nachsehen, am Ende die Änderungen ansehen und zustimmen) und zwei Einschränkungen (eine Cloud-Session braucht ein Repository bei GitHub, bis dahin lokal arbeiten, und ins Repository kommen nur Beispieldaten). Quellen sind die Seiten „Use Claude Code in the cloud“, „Use Claude Code Desktop“ und „Get started with Claude Code in the cloud“ der Dokumentation, Stand Dezember 2026. Die Schnellstart-Seite ist am 2. Dezember 2026 im Volltext gelesen, auf ihr beruhen die Schritte zum Verbinden von GitHub.

Dann kommt der lokale Teil mit dem Governance-Beispiel. Die Folie zur AI Governance unterscheidet beim Zugriff drei Stufen, kein Zugriff, Projektordner und weitreichend. Eine Cloud-Session liegt auf der Stufe Projektordner. Claude Code in VS Code erreicht ohne weitere Einstellungen auch Dateien außerhalb des geöffneten Ordners und liegt damit auf der Stufe „weitreichend“, für die die Folie sagt: Schon Lesen ist sensibel, Zugriff reduzieren, keine pauschale Freigabe. Beispiel: Claude öffnet auf der Suche nach Daten eine Datei im Nachbarordner mit Krankenständen, ändert nichts, und doch ist der Inhalt an den Anbieter des LLM gegangen. Deshalb zuerst den Arbeitsordner technisch begrenzen, dann die erste Aufgabe stellen. Danach folgen Terminal, die drei Befehle, VS Code und die Extension mit den Sätzen der Folie wörtlich im Fließtext.

Der Abschnitt „Desktop App und Cloud im Vergleich“ ist danach kurz und wiederholt die Empfehlung nicht.

### Agentic Engineering

Die Tabelle der Folie bleibt stehen. Danach folgen drei Zwischenüberschriften `####` für Context Engineering, Harness Engineering und Loop Engineering. Jede Zeile der Tabelle wird unter ihrer Zwischenüberschrift mit einem Beispiel erklärt, ohne die Zeile als Zitat zu wiederholen. Die Einleitungen lauten sinngemäß: „Context Engineering fragt, was der Agent vor sich hat. Dazu gehören die Anweisungsdatei und die Wissensdokumente, Memory und Skills.“ „Harness Engineering gestaltet die Umgebung, in der der Agent arbeitet. Dazu gehören der Harness selbst, seine Werkzeuge, Konnektoren, Subagents und Hooks.“ „Loop Engineering betrifft Arbeit, die ohne dich läuft, also Loops und Workflows.“ Der Abschnitt erklärt den Unterschied zwischen einer Regel in der CLAUDE.md, die im Context Window liegt, und einem Hook, der außerhalb des LLM läuft, und schließt mit drei Alltagsbeispielen, an welcher der Fragen ein Problem liegt.
