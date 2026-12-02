---
title: "Agentic Engineering für Hochschulen. Skriptum, Kapitel 4"
created: 2026-12-02
language: de
status: draft
---

## 4. Mit dem Agent arbeiten

Nach diesem Kapitel baust du einen Prompt so auf, dass Claude Ziel, Rückfragen und Freigaben kennt, bevor es arbeitet. Du kennst die drei Disziplinen des Agentic Engineering und weißt, was davon im Context Window landet. Du schreibst User Stories mit Prüffällen, ordnest einen Projektordner und verbesserst einen ersten Prototyp mit gezielten Follow-up-Prompts. Du gibst Teilaufgaben an Subagents ab und verstehst, wie ein AI Agent über Tool Use Schritt für Schritt vorgeht. Außerdem weißt du, warum Wissensdokumente in Markdown stehen und was in eine CLAUDE.md gehört.

### Wie man heute promptet

[Zur Folie „Prompt Engineering ist so 2025!“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_84)

Hier lernst du, woraus ein brauchbarer Prompt heute besteht. Ein Prompt ist die Anweisung, die du dem LLM gibst. Prompt Engineering heißt, diese Anweisung so zu formulieren, dass das Ergebnis deinem Zweck entspricht.[^k4-1] Die Überschrift der Folie spitzt zu. Viele Promptrezepte aus früheren Jahren helfen bei den heutigen LLMs kaum noch weiter. Die Folie nennt stattdessen vier Grundsätze.

> Prompts an die Fähigkeiten aktueller Frontier-LLMs anpassen.

Frontier-LLMs sind die jeweils leistungsfähigsten LLMs. Was sie können, ändert sich von Jahr zu Jahr. Schreib deshalb für das LLM, mit dem du gerade arbeitest. Probiere zuerst aus, was es mit einer einfachen Anweisung schon leistet.

> Klare, widerspruchsfreie Aufgaben formulieren.

Ein Prompt sollte eine Aufgabe enthalten, die sich nur auf eine Weise verstehen lässt. Schreibst du „Zeig alle Abwesenheiten“ und zwei Zeilen später „Zeig nur Urlaub“, muss das LLM raten, was gilt.

> Erfolgskriterien festlegen und die Wirkung des Prompts an den Ergebnissen prüfen.

Ein Erfolgskriterium sagt, woran du erkennst, dass das Ergebnis stimmt. Für die Dienstplanübersicht kann das heißen, dass jede Abwesenheit aus der Excel-Liste in der Übersicht erscheint. Danach siehst du am Ergebnis nach, ob das zutrifft. Trifft es nicht zu, änderst du den Prompt und prüfst noch einmal.

> Relevanten Kontext bereitstellen, Ergebnisse überprüfen lassen und kritische Perspektiven einholen.

Kontext ist alles, was das LLM für die Aufgabe wissen muss, etwa die Bedeutung der Kürzel in deiner Liste. Überprüfen lassen kannst du ein Ergebnis zum Beispiel durch einen Subagent, davon handelt der Abschnitt „Subagents“. Eine kritische Perspektive holst du ein, indem du Claude fragst, was gegen seinen eigenen Vorschlag spricht.

Wie das zusammen aussieht, zeigt ein Prompt, mit dem Claude eine Wissensbasis zu einem Thema recherchiert und aufbaut:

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

Die Folie ordnet die Teile dieses Prompts fünf Funktionen zu. Jeder Teil erfüllt eine davon:

1. Der erste Satz definiert das Ziel, eine Wissensbasis zu einem Thema, zugeschnitten auf deine Arbeit und deine Organisation.
2. „Kompakt, sachlich und ohne technische Vorkenntnisse verständlich“ legt Zielgruppe und Stil fest.
3. Die drei Fragen an dich bauen Kontext durch Rückfragen auf. Sie holen das Wissen ein, das nur du hast.
4. „Warte auf meine Antworten“ und „warte auf mein OK“ steuern Prozess und Freigaben. Die Recherche beginnt erst, wenn du Aufteilung, Qualitätskriterien und geplante Dokumente gesehen hast.
5. Die letzten Zeilen legen Vorgaben und Nachweise fest, also Erscheinungsjahr, Ablage der Originale in `sources/`, Dateinamen und Fundstellen. Damit lässt sich jede Aussage bis zu ihrer Quelle zurückverfolgen.

Den Aufbau kennst du aus dem Abschnitt „Hands-on 2: Webrecherche zu deinem Use Case“. Die Länge eines Prompts ergibt sich aus diesen Funktionen. Für eine kleine Aufgabe in einem eingerichteten Projekt genügt oft ein Satz, weil Regeln und Wissen schon in der CLAUDE.md und in den Wissensdokumenten stehen. Wer den Dienstplan der Abteilung pflegt, schreibt dann etwa nur „Zeig in der Übersicht auch die Feiertage an.“[^k4-2]

### System Prompts von Claude

[Zur Folie „Veröffentlichte System Prompts von Claude“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_0)

Hier lernst du, was ein System Prompt ist und was Anthropic davon veröffentlicht. Damit erkennst du, dass ein Chatbot nie allein mit deinem Prompt arbeitet. Ein System Prompt ist ein Text des Anbieters, den das LLM vor deiner ersten Nachricht erhält.[^k4-3]

> Ein System Prompt steht am Anfang jeder Unterhaltung in claude.ai, in den Desktop-Apps und in den mobilen Apps.

Du siehst diesen Text nicht, er ist aber in jeder Unterhaltung da. Fragst du in claude.ai, bis wann Claude Bescheid weiß, stützt sich die Antwort auf einen Abschnitt dieses Textes.

> Er gibt Claude aktuelle Informationen, etwa zu den Modellen und Produkten von Anthropic, und fördert bestimmtes Verhalten, etwa sachliche und objektive Antworten.

Mit „Modellen“ sind hier die LLMs von Anthropic gemeint. Aus seinem Training kennt ein LLM nur, was in den Trainingsdaten stand. Welche LLMs und Produkte es heute gibt, erfährt es deshalb erst aus dem System Prompt. Der zweite Teil des Satzes betrifft das Verhalten. Der System Prompt beschreibt, wie Claude antworten soll.

> Anthropic aktualisiert ihn von Zeit zu Zeit. Für die Claude API gelten diese Updates nicht.

Die Claude API ist die Schnittstelle, über die Programme Claude direkt aufrufen. API steht für Application Programming Interface. Wer Claude über die API aufruft, bekommt den System Prompt von claude.ai also nicht dazu.

> Veröffentlicht ist je Modell eine Fassung, die in einem Teil der Chats ohne Websuche gilt. Andere Fassungen, etwa für Chats mit Websuche, sind nicht veröffentlicht.

Du kannst also nachlesen, was vor deinen Chats steht, aber nur für einen Teil der Fälle.

> Abschnitte im Prompt von Claude Fable 5.2 vom 9. November 2026 sind unter anderem product_information, refusal_handling, tone_and_formatting, user_wellbeing, evenhandedness und knowledge_cutoff.

Die Namen der Abschnitte sagen, worum es jeweils geht:

- `product_information` behandelt die Produkte von Anthropic.
- `refusal_handling` regelt den Umgang mit Anfragen, die Claude ablehnt.
- `tone_and_formatting` betrifft Ton und Formatierung der Antworten.
- `user_wellbeing` betrifft das Wohlergehen der Nutzenden.
- `evenhandedness` betrifft die Ausgewogenheit bei umstrittenen Themen.
- `knowledge_cutoff` nennt das Ende des Trainingswissens.

Ein Blick in diese Fassung zeigt, wie viel Text vor jeder Unterhaltung steht und woher manche Eigenheit einer Antwort kommt. Der Abschnitt `tone_and_formatting` regelt etwa, wann Claude Listen und Fettdruck verwendet. Auch Claude Code legt dem LLM einen eigenen System Prompt vor, wie der nächste Abschnitt zeigt. Deine CLAUDE.md kommt dort zu diesem Text hinzu.

### Agentic Engineering

[Zur Folie „Agentic Engineering“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h318710e0a9968ff0_6_319)

Hier lernst du, womit du steuerst, was ein AI Agent weiß, was er tun darf und was ohne dich läuft. Du siehst auch, wie viel davon im Context Window landet. Die Folie fasst Agentic Engineering als Oberbegriff dreier Disziplinen. Sie heißen Context Engineering, Harness Engineering und Loop Engineering. Jede Zeile der Tabelle beantwortet eine Frage.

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

Die Angaben in Klammern sagen, woraus etwas besteht. „.md“ steht für eine Markdown-Datei, „Skripte“ für kleine Programme. Die letzte Spalte sagt, wann etwas im Context Window landet. „Ab Start“ heißt, zu Beginn jeder Session. „Bei Bedarf“ heißt, erst dann, wenn der Agent es für eine Aufgabe braucht.

#### Context Engineering

Context Engineering fragt, was der Agent vor sich hat. Dazu gehören Projektdateien, Memory und Skills.

> Projektdateien (.md) | Was weiß der Agent? | CLAUDE.md, knowledge/ | CLAUDE.md ab Start, Rest bei Bedarf

Die Projektdateien kennst du aus dem Abschnitt „Die Anweisungsdatei CLAUDE.md“. Die CLAUDE.md liest Claude Code zu Beginn jeder Session. Die Wissensdokumente in `knowledge/` liest es erst, wenn eine Aufgabe sie verlangt. Soll Claude die Dienstplanübersicht um Urlaubstage erweitern, braucht es die Beschreibung der Excel-Spalten in `data.md`. Das Protokoll der letzten Teamsitzung braucht es dafür nicht. Bei jeder Aufgabe fragst du also, was hineingehört und was draußen bleibt.

> Memory (.md) | Was hat er sich gemerkt? | MEMORY.md, Notizen | Index ab Start, Notizen bei Bedarf

Memory sind Notizen, die Claude Code selbst anlegt, etwa über deine Korrekturen und Vorlieben. Hast du Claude einmal gesagt, dass Wochen im Dienstplan am Montag beginnen, kann es sich das in einer Notiz merken. Die Notizen sind über eine Indexdatei `MEMORY.md` erschlossen. Von ihr lädt Claude Code zu Beginn jeder Session den Anfang, ausführlichere Notizen liest es bei Bedarf.[^k4-4]

> Skills (.md, Skripte) | Wie erledigt er Arbeit? | PDF-Skill, Protokoll | Beschreibung ab Start, Inhalt bei Bedarf

Ein Skill ist ein aufgeschriebener Arbeitsablauf in einer Datei `SKILL.md`. Er kann Skripte enthalten. Die Folie nennt als Beispiele einen Skill für PDF-Dateien und einen für ein Protokoll. Erstellst du jeden Monat aus dem Dienstplan dieselbe Übersicht für die Abteilungsleitung, kann ein Skill die Schritte dafür festhalten. Du erklärst den Ablauf dann nur einmal. Bis er gebraucht wird, belegt im Context Window nur seine kurze Beschreibung Platz. Mehr dazu steht im Abschnitt „Skills“.

#### Harness Engineering

Harness Engineering gestaltet die Umgebung, in der der Agent arbeitet. Dazu gehören der Harness selbst, seine Werkzeuge, Konnektoren, Subagents und Hooks.

> Harness | Wo arbeitet der Agent? | Claude Code, Codex | System Prompt

Der Harness ist das Programm, in dem das LLM als Agent arbeitet. Was das genau heißt, erklärt der Abschnitt „Was ein AI Harness ist“. Claude Code ist ein Harness, Codex ein weiterer, den die Folie nennt. Jeder Harness legt dem LLM seinen eigenen System Prompt vor, so wie claude.ai im vorigen Abschnitt. Dieser Text steht in jeder Session im Context Window, ohne dass du etwas dafür tust.

> Werkzeuge | Was kann er tun? | Terminal, lesen, schreiben | Tool-Definitionen und Ergebnisse

Werkzeuge sind die Handlungen, die der Agent anfordern kann, etwa einen Befehl im Terminal ausführen, eine Datei lesen oder eine Datei schreiben. Das LLM fordert ein Werkzeug an, der Harness führt es aus. Damit das LLM weiß, welche Werkzeuge es gibt, legt der Harness ihm eine Beschreibung jedes Werkzeugs vor. Diese Beschreibungen heißen Tool-Definitionen. Auch die Ergebnisse landen im Context Window. Liest Claude deine ganze Excel-Liste ein, steht danach ihr ganzer Inhalt dort. Wie das Schritt für Schritt abläuft, zeigt der Abschnitt „AI Agent und Tool Use“.

> Konnektoren (MCP) | Was erreicht er anderswo? | Drive, Mail, Kalender | Tool-Definitionen, teils bei Bedarf

Ein Konnektor verbindet den Harness mit einem anderen Dienst, etwa mit einem Ablageort wie Google Drive, mit dem Mailpostfach oder mit dem Kalender. MCP steht für Model Context Protocol, eine gemeinsame Schnittstelle für solche Verbindungen. Davon handelt der Abschnitt „Model Context Protocol (MCP)“. Ein Konnektor bringt eigene Werkzeuge mit. Ihre Tool-Definitionen landen laut Folie zum Teil erst bei Bedarf im Context Window. Mit einem Kalender-Konnektor könnte Claude etwa Abwesenheiten aus dem Abteilungskalender lesen. Ob es das darf, ist eine Frage der Governance aus dem Abschnitt „Wer entscheidet, was ein Agent darf“.

> Subagents (.md) | Wem gibt er Arbeit? | Recherche, Review | nur ihr Ergebnis

Ein Subagent ist ein AI Agent, dem ein anderer Agent eine abgegrenzte Aufgabe überträgt. Ins Context Window der Hauptsession kommt nur sein Ergebnis. Was er unterwegs gelesen hat, bleibt bei ihm. Die Abschnitte „Subagents“ und „Subagents in Claude Code“ erklären das genauer.

> Hooks (Skripte) | Was läuft bei Ereignissen? | sperren, erinnern, loggen | nur ihre Rückmeldung, sie laufen außerhalb

Ein Hook ist ein Skript, das der Harness bei einem bestimmten Ereignis ausführt, etwa bevor ein Werkzeug läuft. Ein Hook kann eine Handlung sperren. Er kann das LLM an etwas erinnern, indem er eine Rückmeldung in das Context Window gibt. Und er kann loggen, also festhalten, was geschehen ist. Ein Hook für den Dienstplan könnte jeden Zugriff auf den Ordner mit den Krankenstandsmeldungen sperren. Ein anderer könnte jeden ausgeführten Befehl in eine Protokolldatei schreiben.

Hier liegt ein wichtiger Unterschied. Eine Regel in der CLAUDE.md liegt im Context Window und beeinflusst das LLM. Steht dort „Öffne keine Dateien außerhalb von `kursprojekt`“, befolgt Claude das meistens. Ein Hook läuft dagegen außerhalb des LLM. Im Context Window erscheint nur seine Rückmeldung. Deshalb sperrt ein Hook verlässlicher als eine Regel. Die Dokumentation von Claude Code empfiehlt für Aktionen, die unabhängig von der Entscheidung des LLM blockiert werden sollen, ausdrücklich einen Hook.[^k4-5]

#### Loop Engineering

Loop Engineering betrifft Arbeit, die ohne dich läuft, also Loops und Workflows.

> Loops, Workflows | Was läuft autonom? | Wochenaudit, Workflow | jeder Lauf mit eigenem Kontext

Ein Loop ist ein Ablauf, der sich wiederholt. Ein Workflow ist eine feste Folge von Schritten. Ein Wochenaudit ist eine Prüfung, die jede Woche läuft. Für den Dienstplan könnte ein solcher Lauf jeden Montag die Liste der kommenden Woche auf fehlende Einträge prüfen und das Ergebnis in eine Datei schreiben. Jeder Lauf beginnt mit eigenem Kontext. Er weiß also nichts vom Lauf der Vorwoche, außer was in den Dateien steht.[^k4-6]

#### An welcher Frage ein Problem liegt

Die Fragen der Tabelle helfen dir, ein Problem einzuordnen. Drei Beispiele aus dem Dienstplan zeigen das.

1. Die Übersicht zeigt das Kürzel „HO“ als unbekannten Dienst, obwohl es Homeoffice bedeutet. Das Problem liegt bei der Frage „Was weiß der Agent?“. Ein Satz in `data.md` löst es.
2. Claude soll Abwesenheiten aus dem Abteilungskalender übernehmen, erreicht den Kalender aber nicht. Das Problem liegt bei der Frage „Was erreicht er anderswo?“. Dafür bräuchte es einen Konnektor, und zuerst die Entscheidung, ob Claude den Kalender lesen darf.
3. Du startest die Prüfung der Liste jeden Montag von Hand und vergisst sie in Urlaubswochen. Das Problem liegt bei der Frage „Was läuft autonom?“ und gehört zum Loop Engineering.

### Software für die eigenen Arbeitsprozesse

[Zur Folie „Few-shotted for Breakfast“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h484fb1073ddde943_6_48)

Hier siehst du, wie schnell sich das Programmieren mit AI in wenigen Jahren entwickelt hat. Du erfährst auch, was das für deine eigene Arbeit bedeuten kann.

> Mit Zugang zu Frontier-LLMs und der nötigen Kompetenz können wir Software für unsere eigenen Arbeitsprozesse entwickeln und anpassen.

Software für die eigenen Arbeitsprozesse ist zum Beispiel die Dienstplanübersicht im Browser. Mit einem Frontier-LLM in einem Harness liegt sie vermutlich in deiner eigenen Reichweite, ohne dass du programmieren gelernt hast. Die nötige Kompetenz besteht dann vor allem darin, die Aufgabe zu beschreiben, den Agent anzuleiten und das Ergebnis zu prüfen.

Die Folie zeigt die Entwicklung in fünf Stationen:

- 2021 GitHub Copilot
- 2022 ChatGPT
- 2024 Coding agents (early)
- 2025 Claude Code (mature)
- 2026 Software factory

Die Folie nennt nur Jahr und Namen. ChatGPT ist ein Chatbot, wie ihn der Abschnitt „LLMs und Chatbots unterscheiden“ beschreibt. Ein Coding Agent ist ein AI Agent, der Programmcode schreibt und ausführt. Der Zusatz „early“ heißt früh, „mature“ heißt ausgereift. Mit „Software factory“ ist vermutlich gemeint, dass Agents Software in großem Umfang und weitgehend selbstständig herstellen.[^k4-7]

Als Beispiele für den heutigen Stand verlinkt die Folie zwei Beiträge von Andrej Karpathy auf X, die Website hackertube.org und ArtCraft. ArtCraft ist eine Sammlung quelloffener kreativer Werkzeuge, über deren Entwicklung mit AI ein Video berichtet.[^k4-8]

### Beispiele für Forschungswerkzeuge

[Zur Folie „fancy (research) tools & workflows“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h484fb1073ddde943_6_60)

Hier siehst du Werkzeuge, die mit AI Agents für die Forschung entstanden sind. Sie zeigen, wie die Arbeit mit einem Agent im Alltag aussieht.

> Gemeinsam mit Forschenden entwickeln wir iterativ spezialisierte Forschungswerkzeuge und Workflows. AI Agents im AI Harness ermöglichen eine schnelle Umsetzung, meist als statische Anwendungen im Browser.

„Wir“ meint hier Digital Humanities Craft. Iterativ heißt, in mehreren Runden. Nach jeder Runde sehen sich die Forschenden das Werkzeug an, und ihre Rückmeldung fließt in die nächste Runde ein. Eine statische Anwendung ist eine Seite, die ohne eigenen Server und ohne Datenbank im Browser läuft. Die Folie nennt diese Beispiele:

- Regesta Assertive Edition mit ihren Regesten
- teiCrafter
- CorrespExplorer
- SZD OCR/HTR Pipeline
- Stefan-Zweig-Bibliographie
- unter der Überschrift Agentic Knowledge Engineering Promptotyping, Grounded Vault und Agentic Edition Pipeline

Eine Übersicht mit Beschreibungen steht auf der Website von Digital Humanities Craft.[^k4-9] Die Beispiele kommen aus der Forschung, das Muster lässt sich aber auf die Verwaltung übertragen. Eine Fachperson kennt ihre Daten und ihren Zweck. Ein Agent baut daraus Schritt für Schritt ein Werkzeug, und die Fachperson prüft es.

### Promptotyping im Überblick

[Zur Folie „Translating Research Data into Research Artefacts through Knowledge, Context, and Agentic Engineering“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h484fb1073ddde943_6_37)

Hier lernst du die Grundidee von Promptotyping kennen. Promptotyping ist eine Arbeitspraxis. Du erfährst, welche Arten von Arbeit sie verbindet und was am Ende einer Runde vorliegt. Der Titel der Folie fasst die Grundidee in einem Satz zusammen.[^k4-10]

> Translating Research Data into Research Artefacts through Knowledge, Context, and Agentic Engineering

Auf Deutsch heißt das etwa, Forschungsdaten über Knowledge, Context und Agentic Engineering in Forschungsartefakte zu übersetzen. Research Data sind die Daten, mit denen gearbeitet wird. Ein Research Artefact ist, was daraus entsteht, etwa ein Werkzeug, eine Visualisierung oder eine Edition. Im Beispiel der Verwaltung ist die Excel-Liste das Ausgangsmaterial und die Übersicht im Browser das Ergebnis.

Die drei Wörter am Ende des Titels nennen, womit übersetzt wird. Knowledge ist das Wissen über Daten und Aufgabe, das du aufschreibst. Für den Dienstplan hältst du etwa fest, welche Kürzel in der Excel-Liste für Urlaub, Krankenstand und Homeoffice stehen und welche Dienste mindestens besetzt sein müssen. Ohne dieses Wissen rät der Agent. Mit ihm kann er bauen und prüfen. Context ist, was der Agent von diesem Wissen für eine Aufgabe vor sich hat. Agentic Engineering umfasst die Arbeit mit dem Agent insgesamt. Beides beschreibt der Abschnitt „Agentic Engineering“.

Drei Merkmale kommen in Promptotyping hinzu. Eine Wissensbasis über Daten und Fach wächst mit der Arbeit und steuert den Agent. Die Daten sind Teil des Ergebnisses. Und ob das Ergebnis den Daten und dem Zweck gerecht wird, entscheidest du selbst.

Die Arbeit kennt vier Formen, die in keiner festen Reihenfolge wiederkehren:[^k4-11]

- Preparation sammelt die Quellen und den Kontext der Arbeit.
- Exploration untersucht dieses Material auf seine Struktur und seine Grenzen.
- Distillation hält das Verstandene in den Wissensdokumenten fest.
- Implementation baut daraus das Artefakt, eine abgegrenzte Aufgabe nach der anderen.

Am Ende einer Runde liegt mehr vor als die lauffähige Fassung. Dazu gehören die Daten, aus denen sie gebaut wurde, das aufgeschriebene Wissen und die Prüfungen. Für den Dienstplan sind das die Übersicht im Browser, die Beispielliste in `data/`, die Dokumente in `knowledge/` und die Prüffälle. Damit eine spätere Session oder eine Kollegin weiterarbeiten kann, sicherst du alle vier Teile zusammen.

### Follow-up-Prompts

[Zur Folie „Live Demo: Follow-up-Prompts“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h484fb1073ddde943_6_15)

Nach dem ersten Durchlauf steht ein Prototyp, den du im Browser öffnen und ausprobieren kannst. Im Beispiel ist das die Dienstplanübersicht, die Claude aus `knowledge/` und `data/` gebaut hat. Hier lernst du, wie du ihn mit Follow-up-Prompts gezielt verbesserst. Ein Follow-up-Prompt ist ein Prompt, der auf ein vorhandenes Ergebnis antwortet.[^k4-12]

Jeder der folgenden Prompts steht für eine Art der Rückmeldung. Sie reichen von deiner eigenen Beobachtung über die Prüfung durch einen Subagent bis zu Tests und der Pflege der Wissensbasis. Wähle den Prompt, der zu deiner Beobachtung passt. Prüfe nach jeder Änderung dieselbe Stelle im Browser.

1. Gib Feedback in Text und Screenshot. Die Folie nennt das „Feedback geben (Text und Screenshot)“. Benenne die Stelle und das erwartete Verhalten, etwa „Am Dienstag, 10. November, steht Frau Linde im Frühdienst, obwohl sie laut Liste Urlaub hat.“ Hänge einen Screenshot der Stelle an.

   ```
   Hier ist ein Screenshot. Mein Feedback: … Setz das um und halte es in design.md fest.
   ```

2. Lass die Oberfläche aus einem bestimmten Blickwinkel prüfen. Die Folie nennt das „Feedback durch eine UI-Design-Persona“. Eine Persona ist eine Rolle, die du dem LLM gibst. Die Rolle der UI-Designerin lenkt das LLM auf Lesbarkeit und Bedienung.

   ```
   Prüf als erfahrene UI-Designerin die Oberfläche gegen design.md und nenn Verbesserungen und begründe sie.
   ```

3. Lass Claude sein Ergebnis mit dem Wissen abgleichen, aus dem es gebaut wurde.

   ```
   Ist alles umgesetzt, was in knowledge/ steht? Liste Abweichungen auf und begründe sie.
   ```

4. Lass einen Subagent die Anwendung kritisch prüfen. Lies seine Befunde, bevor du etwas ändern lässt.

   ```
   Lass einen Subagenten die Anwendung kritisch gegen knowledge/ prüfen. Ändere nichts, wir besprechen seine Befunde.
   ```

5. Lass aus den Prüffällen Tests schreiben und danach Vorschläge zum Aufräumen des Codes machen. Die Folie nennt das „Testen und Refactoring“.

   ```
   Schreib Tests aus den Prüffällen in specification.md. Was sollten wir danach refactoren? Liste und begründe.
   ```

6. Bring die Wissensbasis auf den Stand, den die nächste Session oder eine Kollegin braucht. Die Folie nennt das „Wissen kuratieren“. Den letzten Satz lässt du weg, solange dein Ordner noch nicht mit Git arbeitet. Davon handelt der Abschnitt „Git und GitHub“.

   ```
   Was muss jemand wissen, um das Projekt weiterzuführen? Bring knowledge/ auf den aktuellen Stand, ohne Belege und offene Fragen zu verlieren. Sag mir vorher, was du ändern willst. Committe danach den Stand.
   ```

7. Lass einen kompakten Einstieg für Menschen anlegen. Auf der Folie steht dieser Schritt unter „README.md / CLAUDE.md“.

   ```
   Wie können wir ein sinnvolles kompaktes README.md erzeugen? Lege es an.
   ```

#### Das eigene Ergebnis prüfen

Schritt 3 steht auf der Folie unter dieser Überschrift:

> Self-Verification & Self-Refine

Self-Verification heißt, dass das LLM sein eigenes Ergebnis überprüft. Self-Refine heißt, dass es das Ergebnis danach selbst verbessert. Im Prompt prüft Claude, ob die Übersicht alles umsetzt, was in `knowledge/` steht. Es meldet zum Beispiel, dass die Mindestbesetzung aus `specification.md` nirgends angezeigt wird. Dann kann es diese Lücke selbst schließen. Weil derselbe Agent prüft, der gebaut hat, übersieht er vermutlich eher Fehler, die schon in seiner eigenen Lesart der Aufgabe stecken.

#### Prüfung durch einen Subagent

Schritt 4 ist eine Prüfung durch einen Subagent.[^k4-13] Ein zweiter Agent beginnt mit frischem Context Window und prüft die Anwendung gegen `knowledge/`. Der Subagent öffnet etwa die Übersicht, vergleicht sie mit den Prüffällen und meldet, dass Teilzeitkräfte am Freitag fehlen. So findest du Fehler, die dem bauenden Agent nicht auffallen. Ein Beweis für Richtigkeit ist das aber nicht, denn auch der Subagent arbeitet mit einem LLM.

#### Tests

Schritt 5 lässt Tests schreiben. Ein Test prüft gegen eine Regel, die vorher feststeht. Steht in `specification.md`, dass jede Abwesenheit aus der Liste in der Übersicht erscheint, prüft ein Test genau das, bei jedem Lauf gleich. Das Ergebnis hängt an der Regel. Es zeigt aber nur, was die Regel erfasst. Refactoring heißt, den Code aufzuräumen, ohne dass sich sein Verhalten ändert. Die Tests zeigen danach, ob noch alles so funktioniert wie vorher. Ob die Übersicht für deine Abteilung stimmt und brauchbar ist, entscheidest du selbst. Das kann dir kein Agent abnehmen.

#### Wissen kuratieren

Schritt 6 pflegt die Wissensbasis. Die Folie begründet, warum das nötig ist.

> LLMs erzeugen immer Rauschen und man muss immer wieder aufräumen.

Rauschen sind Inhalte, die nicht in die Wissensbasis gehören. Dazu zählen Wiederholungen, überholte Stände, unbelegte Behauptungen und Formulierungen, die nur ungefähr stimmen. Ein LLM erzeugt sie bei seiner Arbeit immer wieder mit. Ohne Aufräumen wächst `knowledge/` mit der Zeit an, und seine Dokumente können sich widersprechen. Die Folie sagt auch, was Kuratieren umfasst.

> Kuratieren = Auswählen, Prüfen, Ordnen und erschließen, Kontextualisieren, korrigieren, ergänzen, aussortieren und erhalten

Jede dieser Tätigkeiten lässt sich am Dienstplan zeigen:

- Auswählen heißt entscheiden, was in `knowledge/` gehört. Ein Zwischenergebnis aus dem Chat gehört meist nicht dazu.
- Prüfen heißt nachsehen, ob eine Aussage stimmt, etwa ob das Kürzel „U“ in der Liste wirklich Urlaub bedeutet.
- Ordnen und erschließen heißt, eine Aussage in das passende Dokument zu stellen, sodass man sie wiederfindet.
- Kontextualisieren heißt dazuschreiben, wofür eine Regel gilt, etwa dass die Mindestbesetzung nur an Werktagen gilt.
- Korrigieren heißt, eine falsche Aussage zu berichtigen.
- Ergänzen heißt, Fehlendes nachzutragen, etwa ein neues Kürzel.
- Aussortieren heißt, Doppeltes und Überholtes zu entfernen.
- Erhalten heißt, Belege und offene Fragen zu bewahren, auch wenn sie unfertig wirken.

Deshalb halten mehrere Prompts Claude an, vor einer Änderung zu berichten. Lies die angekündigten Änderungen an `knowledge/`, bevor du zustimmst. Achte darauf, dass Belege und offene Fragen erhalten bleiben.

### Epics und User Stories

[Zur Folie „Epics und User Stories“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.us_slide)

User Stories verbinden das, was du von einer Anwendung erwartest, mit dem, was Claude und du prüfen könnt. Hier lernst du, sie zu schreiben.

> Eine User Story beschreibt eine Funktion aus der Sicht der Person, die sie nutzt.

Eine User Story folgt einem festen Muster:

```
Als <Rolle> möchte ich <Funktion>, damit <Nutzen>.
```

Die Rolle sagt, wer die Funktion nutzt. Die Funktion sagt, was die Anwendung tun soll. Der Nutzen sagt, wozu. Der Nutzen kann dem Agent helfen, zwischen zwei möglichen Umsetzungen die passende zu wählen.

> Ein Epic ist ein größeres Ziel, das in mehrere User Stories zerfällt.

> Ein Akzeptanzkriterium sagt, woran man prüft, dass eine Story umgesetzt ist. Daraus werden die Prüffälle.

Die Prüffälle stehen in `specification.md`. Für den Dienstplan könnte das so aussehen, mit erfundenen Namen und Daten:

- Das Epic lautet „Als Mitarbeiterin der Verwaltung möchte ich den Dienstplan meiner Abteilung im Browser überblicken, damit ich Lücken in der Besetzung früh erkenne.“
- Eine Story daraus lautet „Als Mitarbeiterin der Verwaltung möchte ich sehen, welche Einträge in der Excel-Liste unvollständig sind, damit ich sie vor der Planung kläre.“ Ihr Akzeptanzkriterium ist, dass jede fehlende Angabe mit Zeile und Spalte angezeigt wird.
- Eine zweite Story lautet „Als Mitarbeiterin der Verwaltung möchte ich Urlaub und Abwesenheiten je Person sehen, damit ich niemanden für einen belegten Tag einteile.“ Ihr Akzeptanzkriterium ist, dass bei den Beispieldaten Frau Birke vom 9. bis 13. November und Frau Linde vom 10. bis 12. November als abwesend erscheinen.

Weil die Akzeptanzkriterien konkrete Werte aus den Beispieldaten nennen, könnt ihr beide im Browser nachsehen, ob die Übersicht genau diese Tage als belegt zeigt. Ein Kriterium wie „Abwesenheiten werden gut dargestellt“ ließe sich so nicht prüfen.

> Eine Story bleibt eine Annahme, bis die Person, für die sie geschrieben ist, sie bestätigt hat.

Schreibt Claude die Stories aus deinem One-Pager, legst du sie deshalb den Kolleginnen vor, die den Dienstplan später nutzen sollen, bevor gebaut wird.

### Den Projektordner aufbauen

[Zur Folie „So baust du einen Projektordner auf“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h413e613e533d8fb1_0_89)

Ein Projektordner mit fester Struktur sorgt dafür, dass Menschen und Agents alles ohne Suchen finden. Hier lernst du, welcher Teil wofür da ist. So sieht der Ordner aus, wenn das Projekt ausgebaut ist:

```
kursprojekt/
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
    eingabe.csv      Eingabe
    reference/       Sollergebnis
  sources/           Quellen im Original
  scripts/           Erzeugen Daten
  tests/             Prüfen das Ergebnis
  index.html, js/    Die App, gebaut
```

> Was soll entstehen, steht in knowledge/, womit gearbeitet wird, in data/. Menschen und Agents finden alles ohne Suchen.

Für den Dienstplan ist `eingabe.csv` die aus Excel exportierte Liste. In `knowledge/` steht, wie die Übersicht aussehen und was sie leisten soll.

> Claude liest zuerst knowledge/ und baut daraus die App. Fehlt die App, lässt sie sich neu erzeugen.

Die App ist die Übersicht im Browser, also `index.html` und der Ordner `js/`. Sie folgt aus dem Wissen. Geht sie verloren, baut Claude sie aus `knowledge/` und `data/` wieder auf.

> Daten und Quellen werden nie überschrieben. Was ein Skript erzeugt, entsteht jederzeit neu.

Daten und Quellen sind der Ausgangsstand. Ein verlorener Ausgangsstand lässt sich nicht wiederherstellen. Was ein Skript erzeugt, braucht dagegen keinen Schutz, weil das Skript es erneut erzeugen kann.

> reference/ hält das Sollergebnis fest, tests/ prüft den Code dagegen.

In `reference/` liegt für eine Beispielwoche die Übersicht, wie sie richtig aussähe. Die Tests vergleichen das Ergebnis des Codes mit diesem Sollergebnis.

> Petrol: lohnt sich, sobald es gebraucht wird. CLAUDE.md und .claude/ von Anfang an, tests/ ab dem ersten Code.

Auf der Folie sind die Teile in Petrol gesetzt, die erst dazukommen, wenn eine Aufgabe sie verlangt. Nach den bisherigen Hands-ons hat dein `kursprojekt` schon CLAUDE.md, `.claude/`, `knowledge/` mit den ersten Wissensdokumenten, `data/` und `sources/`. Die weiteren Dokumente legt Claude an, wenn eine Aufgabe sie verlangt, etwa `design.md` beim ersten Feedback zur Oberfläche.

### Subagents

[Zur Folie „Subagents“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_283)

Hier lernst du, wofür sich Subagents eignen und wo ihre Grenze liegt. Mit Subagents hältst du das Context Window der Hauptsession frei für das, was dort gebraucht wird.

> Ein Subagent ist ein AI Agent, dem ein anderer Agent eine abgegrenzte Aufgabe überträgt. Er arbeitet in einem eigenen Context Window und gibt sein Ergebnis an den beauftragenden Agent zurück.

Was der Subagent unterwegs gelesen hat, bleibt in seinem eigenen Context Window.[^k4-14] Im Abschnitt „Hands-on 2: Webrecherche zu deinem Use Case“ hat Claude die Webrecherche auf zwei Subagents verteilt. Jeder hat eigene Quellen gesucht und nur seine Ergebnisse zurückgegeben. Die Folie nennt fünf Einsatzzwecke:

- Kontext gezielt mitgeben, etwa Auftrag, Quellen und Prüfkriterien.
- Recherche, Analyse oder Review auslagern und den Hauptverlauf entlasten.
- Abgrenzbare Teilaufgaben parallel bearbeiten lassen.
- Anweisungen, Werkzeuge und LLM auf die Aufgabe abstimmen.
- Ergebnisse zusammenführen und prüfen.

Der erste Punkt ist wichtig, weil ein Subagent ohne den bisherigen Gesprächsverlauf beginnt. Was er wissen muss, steht in seinem Auftrag. Parallel heißt, dass mehrere Subagents gleichzeitig arbeiten. In Claude Code lassen sich für wiederkehrende Aufgaben eigene Subagents mit eigenem Prompt, eigenen Werkzeugen und eigenem LLM anlegen.[^k4-15]

> Ein Review durch einen Subagent garantiert keine Richtigkeit.

Ein Subagent arbeitet mit frischem Kontext und findet deshalb manches, was dem bauenden Agent entgeht. Er arbeitet aber mit einem LLM und kann ebenso irren. Seine Befunde prüfst du deshalb an der Anwendung und an `knowledge/`, bevor du sie umsetzen lässt.

Sollen mehrere Sessions von Claude Code als Team zusammenarbeiten und sich gegenseitig Nachrichten schicken, gibt es dafür Agent Teams. Sie sind derzeit experimentell und standardmäßig ausgeschaltet.[^k4-16]

### Subagents in Claude Code

[Zur Folie „Subagents in Claude Code“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_16)

Die Folie zeigt, wie das Aufteilen in Claude Code aussieht. Hier lernst du, worauf du achtest, während Subagents arbeiten.

> Jeder Subagent bekommt vom Main Agent einen eigenen Prompt mit Auftrag und Kontext.

Der Main Agent ist die Hauptsession, mit der du sprichst. Er schreibt für jeden Subagent einen eigenen Auftrag.

> Die Agent Map zeigt, wie der Main Agent die Arbeit aufteilt. Jeder Subagent arbeitet in einem eigenen Context Window und gibt nur sein Ergebnis zurück.

Die Agent Map ist die Darstellung auf der Folie. Sie zeigt den Main Agent und die Subagents, an die er Arbeit abgegeben hat.

> Prüfe angeforderte Befehle vor der Freigabe. Die eingerichteten Ordnergrenzen und Hooks gelten auch für die Arbeit der Subagents.

Fragt Claude Code während der Arbeit der Subagents nach einer Freigabe, prüfe den angeforderten Befehl, bevor du zustimmst. Das gilt auch, wenn viele Rückfragen hintereinander kommen. Laut Dokumentation übernehmen Subagents die Berechtigungsregeln der Hauptsession.[^k4-17] Die Absicherung aus dem Abschnitt „Hands-on 0: Arbeitsordner anlegen und absichern“ fängt also auch dann ab, was beim schnellen Bestätigen durchrutscht. Ihre Grenzen beschreibt der Abschnitt „Die Anweisungsdatei CLAUDE.md“.

Willst du sehen, welchen Auftrag ein Subagent bekommt, bitte Claude, ihn vorher zu zeigen. Für den Dienstplan könnte das so lauten:

```
Lass zwei Subagents parallel arbeiten. Einer prüft die Liste in data/ auf fehlende oder widersprüchliche Angaben, der andere prüft die Übersicht gegen die Prüffälle in specification.md. Zeig mir vorher den Auftrag für jeden. Ändere nichts, wir besprechen die Befunde.
```

Prüfe danach, ob jeder Auftrag die Dateien nennt, die der Subagent braucht, und ob er ausdrücklich nichts ändern soll.

### AI Agent und Tool Use

[Zur Folie „AI Agent & Tool Use“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_25)

Ein LLM erzeugt nur Text und behält von einem Aufruf zum nächsten nichts. Hier lernst du, wie trotzdem ein AI Agent daraus wird, der selbstständig in deinem Ordner arbeitet.

> Ein LLM-basierter AI Agent ist ein System, das für ein vorgegebenes Ziel schrittweise die nächsten Aktionen auswählt. Bei Tool Use formuliert das LLM einen Werkzeugaufruf, etwa für eine Websuche oder das Lesen einer Datei. Der AI Harness führt den Aufruf aus und gibt das Ergebnis an das LLM zurück. Dieses berücksichtigt es bei der nächsten Entscheidung.

Das LLM schreibt also nur auf, welches Werkzeug es mit welchen Angaben aufrufen möchte. Ein solcher Werkzeugaufruf heißt Tool Call. Ausgeführt wird er vom Harness. Das Ergebnis geht an das LLM zurück, und das LLM entscheidet den nächsten Schritt.[^k4-18]

Das Beispiel der Folie beginnt mit einem einfachen Prompt:

```
Fass mir zusammen, worum es in diesem Projekt geht.
```

Der Agent wählt die Schritte selbst. Die Befehle stammen aus einer PowerShell-Session unter Windows:

```
ls
cd .\knowledge
ls
cat .\project.md
```

`ls` zeigt, was in einem Ordner liegt. `cd` wechselt in einen Ordner. `cat` gibt den Inhalt einer Datei aus. In jedem Durchgang legt der Harness dem LLM einen Text vor, und das LLM antwortet mit einem Tool Call oder mit der fertigen Antwort.

| Durchgang | Der Harness legt dem LLM vor | Ausgabe des LLM | Der Harness tut |
|---|---|---|---|
| 1 | System Prompt, Tool-Definitionen, CLAUDE.md, deinen Prompt | Tool Call `ls` | führt `ls` aus, die Liste zeigt einen Ordner `knowledge` |
| 2 | alles Bisherige, dazu den Tool Call und sein Ergebnis | Tool Call `cd .\knowledge` | wechselt in den Ordner |
| 3 | alles Bisherige, dazu den Wechsel | Tool Call `ls` | listet den Inhalt, darin liegt `project.md` |
| 4 | alles Bisherige, dazu die neue Liste | Tool Call `cat .\project.md` | liest die Datei und gibt ihren Inhalt zurück |
| 5 | alles Bisherige, dazu den Inhalt von `project.md` | Antwort mit der Zusammenfassung | zeigt dir die Antwort, die Schleife endet |

Im ersten Durchgang weiß das LLM nur, was im vorgelegten Text steht. Dazu gehört, dass es ein Werkzeug für Terminalbefehle gibt. Die wahrscheinlichste sinnvolle Fortsetzung ist ein Tool Call, der nachsieht, was im Ordner liegt. Im zweiten Durchgang hat das LLM das Ergebnis vor sich. Weil es nichts behält, legt der Harness ihm dazu den ganzen bisherigen Verlauf noch einmal vor. Erst daraus ergibt sich, dass es einen Ordner `knowledge` gibt und dass der nächste Schritt dorthin führt. Die Durchgänge drei bis fünf folgen demselben Muster.

> Bei Tool Use ruft der Agent externe Werkzeuge auf. Hier wählt er die Befehle selbst und berücksichtigt ihre Ergebnisse bei der nächsten Entscheidung.

Aus diesem Mechanismus folgt einiges, was du in den bisherigen Hands-ons beobachten konntest. Der Verlauf wächst mit jedem Durchgang, deshalb füllt sich das Context Window in langen Sessions. Die Ergebnisse der Werkzeuge beeinflussen die nächste Entscheidung, das LLM entscheidet aber selbst. Und jede Handlung in deinem Ordner geht durch den Harness, der sie erlauben, nachfragen oder sperren kann.

### Markdown und Tokens

[Zur Folie „Markdown und Tokens“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_33)

Deine Wissensdokumente, die CLAUDE.md und auch dieses Skriptum sind in Markdown geschrieben. Hier lernst du, warum diese Form für die Arbeit mit LLMs günstig ist.[^k4-19]

> Markdown ist eine leichtgewichtige Auszeichnungssprache, die Dokumentstruktur in Klartext ausdrückt. Hierarchie und Elemente werden mit wenigen Zeichen explizit, was für LLMs deutlich weniger Tokens kostet als etwa Word-XML.

Eine Auszeichnungssprache ist eine Schreibweise, die einem Text seine Gliederung mitgibt, etwa was Überschrift und was Liste ist. Leichtgewichtig heißt, dass dafür wenige Zeichen genügen. Klartext ist Text ohne verborgene Formatierung, den jedes Programm öffnen kann. Word-XML ist die Form, in der Word eine Datei intern speichert.

> Ein Token ist die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder Wortteil. Kosten und Context Window werden in Tokens gemessen.

Je weniger Tokens ein Dokument braucht, desto billiger ist es und desto weniger Platz belegt es im Context Window.

> Ein Tokenizer zerlegt Text in Tokens und ordnet ihnen Zahlen zu. Welcher Tokenizer verwendet wird, hängt vom LLM ab.

Ein Tokenizer ist ein Programm. Weil verschiedene LLMs verschiedene Tokenizer verwenden, kostet derselbe Text bei verschiedenen LLMs verschieden viele Tokens. Ausprobieren kannst du das mit einem Tokenizer im Browser.[^k4-20]

In Markdown sieht ein kurzes Dokument so aus:

```markdown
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

```xml
<w:p>
  <w:pPr><w:pStyle
    w:val="Heading1"/>
  </w:pPr>
  <w:r><w:t>Die Antwort</w:t></w:r>
</w:p>
<w:p>
  <w:pPr><w:pStyle
    w:val="Heading2"/></w:pPr>
  <w:r>
…
```

Für die Überschrift „Die Antwort“ braucht Markdown ein Zeichen und ein Leerzeichen, Word-XML mehrere Zeilen. Gibst du Claude ein Dokument zum Lesen, ist eine Markdown-Fassung deshalb meist günstiger als die Word-Datei. Auch du kannst sie ohne eigenes Programm lesen und ändern. Eine Einführung in die Schreibweise bietet der Markdown Guide.

### AGENTS.md und CLAUDE.md

[Zur Folie „AGENTS.md / CLAUDE.md“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_45)

Die Anweisungsdatei sagt dem Agent, wie er in einem Projekt arbeiten soll. In deinem `kursprojekt` ist das die CLAUDE.md, die Rolle, Wissensdokumente und Grenzen des Ordners festhält. Andere Harnesses nennen dieselbe Datei AGENTS.md. Hier lernst du, was hineingehört und wo solche Dateien liegen.

> Markdown-Dateien mit dauerhaften Anweisungen für einen AI Agent: Projektzweck, Arbeitsregeln, Verweise auf Wissen. Welche Datei wann geladen wird, hängt vom Harness ab.

Dauerhaft heißt, dass die Anweisungen in jeder Session gelten und du sie nicht jedes Mal neu schreiben musst. Der Projektzweck sagt, wozu der Ordner da ist. Die Arbeitsregeln sagen, wie Claude dort arbeiten soll. Die Verweise auf Wissen sagen, in welchen Dokumenten es nachlesen kann.

> Claude Code lädt deine CLAUDE.md zu Beginn jeder Session, die Wissensdokumente in knowledge/ liest es bei Bedarf. Für ein neues Projekt erzeugt /init einen ersten Entwurf, den du prüfst.

`/init` ist ein Slash Command, also ein Befehl, den du mit einem Schrägstrich ins Eingabefeld von Claude Code tippst. Liegt schon eine CLAUDE.md im Ordner, schlägt `/init` Verbesserungen vor, statt sie zu überschreiben. Eine AGENTS.md liest aktuelles Claude Code dann, wenn weder im Arbeitsordner noch in einem Ordner darüber eine CLAUDE.md liegt.[^k4-21]

Anweisungen können für alle Projekte oder für ein einzelnes gelten. Die globale Datei liegt unter `~/.claude/CLAUDE.md` in deinem Benutzerordner. Ihre Regeln gelten in jeder Session, gleich in welchem Ordner du arbeitest. Dorthin gehört deshalb nur, was überall gelten soll:

```markdown
# Arbeitsweise
- Antworte kompakt und sachlich
- Frag nach, bevor du Dateien löschst
- Keine personenbezogenen Daten an externe Dienste
- Zitiere nur, was du gelesen hast
```

Die Projektdatei `kursprojekt/CLAUDE.md` beschreibt dagegen diesen einen Ordner:[^k4-22]

```markdown
# Arbeitsordner für die Schulung
Du arbeitest in einem Workshop …
## Wissen im Ordner
knowledge/: project.md, data.md,
specification.md, journal.md
## Was in diesem Ordner gilt
Dateien außerhalb, MCP und .claude
sind gesperrt. …
## Mein Use Case
[Ziel, erlaubte Daten und erwartetes Ergebnis]
```

Den Abschnitt „Mein Use Case“ hast du im Abschnitt „Hands-on 1: Claude erklärt dir deinen Use Case“ mit Prompt 2 angelegt.

Eine Anweisungsdatei wirkt als Kontext. Claude befolgt sie meist, verlässlich durchgesetzt wird aber nur, was in den Einstellungen und Hooks steht. Das ist derselbe Unterschied wie im Abschnitt „Agentic Engineering“. Halte die Datei deshalb kurz und konkret. Sperren gehören zusätzlich in die Einstellungen, wie in deinem Startordner.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- AGENTS.md. https://agents.md
- Anthropic (2026): Create custom subagents. https://code.claude.com/docs/en/sub-agents
- Anthropic (2026): How Claude remembers your project. https://code.claude.com/docs/en/memory
- Anthropic (2026): Orchestrate teams of Claude Code sessions. https://code.claude.com/docs/en/agent-teams
- Anthropic (2026): System prompts. https://platform.claude.com/docs/en/release-notes/system-prompts/overview
- ArtCraft: Crafting Apps. Open-source creative tools.
- Digital Humanities Craft: fancy research tools. https://dhcraft.org/fancy-research-tools
- Digital Humanities Craft: Promptotyping. https://dhcraft.org/Promptotyping
- hackertube. https://hackertube.org
- Karpathy, Andrej: Beitrag auf X. https://x.com/karpathy/status/2116957135661945283
- Karpathy, Andrej: Beitrag auf X. https://x.com/karpathy/status/2004607146781278521
- Markdown Guide. https://www.markdownguide.org
- Martin, Lance (Anthropic): Your Old Prompts Are Making Claude Worse. https://youtu.be/ys6YQ2yfBpM
- OpenAI: Tokenizer. https://platform.openai.com/tokenizer
- Prompt Engineering (Video). https://youtu.be/Sj3F4oPWB8A
- Regesta Assertive Edition: Regesten. https://chpollin.github.io/regesta-assertive-edition/regesten/
- Sapkota, R., K. I. Roumeliotis und M. Karkee (2025): AI Agents vs. Agentic AI. A Conceptual Taxonomy, Applications and Challenges. Information Fusion 126, 103599. https://doi.org/10.1016/j.inffus.2025.103599
- Schulhoff, Sander et al. (2024): The Prompt Report. A Systematic Survey of Prompting Techniques. https://doi.org/10.48550/arXiv.2406.06608
- Schulhoff, Sander: AI prompt engineering in 2025. What works and what doesn’t. https://youtu.be/eKuFqQKYRrA
- Thomas, Brandon (ArtCraft): How I cloned Adobe with AI. https://youtu.be/UCL4K36SHp0
- Xu, W., C. Huang, S. Gao und S. Shang (2025): LLM-Based Agents for Tool Learning. A Survey. Data Science and Engineering 10, 533–563. https://link.springer.com/article/10.1007/s41019-025-00296-9

[^k4-1]: Die Folie definiert Prompt Engineering nicht. Die Erläuterung stammt vom Skriptum.

[^k4-2]: Einen Überblick über Prompting-Techniken gibt Schulhoff et al. (2024). Die drei Videos, die die Folie verlinkt, stehen unter „Quellen und Weiterführendes“. Für das Skriptum wurden sie nicht ausgewertet.

[^k4-3]: Die Folie definiert den Begriff nicht, die Erläuterung stammt vom Skriptum. Die zitierten Sätze der Folie stützen sich auf die Seite „System prompts“ der Dokumentation von Anthropic (Anthropic 2026, System prompts). Die Folie schreibt „Modell“, wo das Skriptum sonst LLM sagt. Die Zitate bleiben im Wortlaut.

[^k4-4]: Anthropic (2026), How Claude remembers your project.

[^k4-5]: Anthropic (2026), How Claude remembers your project.

[^k4-6]: Wie man einen solchen wiederkehrenden Lauf in Claude Code einrichtet, beschreibt dieses Kapitel nicht.

[^k4-7]: Die Erläuterung von Coding Agent und die Deutung von „Software factory“ stammen vom Skriptum. Die Folie definiert beides nicht.

[^k4-8]: Die beiden Beiträge auf X und die Website hackertube.org wurden für das Skriptum nicht gelesen, ihr Inhalt ist deshalb nicht beschrieben. Zu ArtCraft stützt sich das Skriptum nur auf den Titel des Videos (Thomas, How I cloned Adobe with AI).

[^k4-9]: Digital Humanities Craft, fancy research tools, https://dhcraft.org/fancy-research-tools.

[^k4-10]: Neben Titel und Link zeigt die Folie eine Grafik mit der Beschriftung „Promptotyping Grundidee“. Ihr Inhalt ist im Textexport des Foliensatzes nicht enthalten. Die Erläuterung des Titels stammt vom Skriptum.

[^k4-11]: Digital Humanities Craft, Promptotyping, https://dhcraft.org/Promptotyping.

[^k4-12]: Im Kurs wurden die Prompts in einer Live Demo vorgeführt. Die Erläuterungen von Follow-up-Prompt, Persona, Self-Verification, Self-Refine und Refactoring stammen vom Skriptum, die Folie nennt die Begriffe nur.

[^k4-13]: Die Folie nennt diesen Schritt „Subagent als LLM-as-a-Judge“. Das Skriptum übernimmt den Ausdruck nicht. Ein Judge bewertet nur Ausgaben, die man ihm vorlegt. Der Subagent untersucht die Anwendung dagegen selbst.

[^k4-14]: Die Bestimmung der Folie stützt sich auf die Dokumentation von Claude Code (Anthropic 2026, Create custom subagents).

[^k4-15]: Anthropic (2026), Create custom subagents.

[^k4-16]: Anthropic (2026), Orchestrate teams of Claude Code sessions.

[^k4-17]: Anthropic (2026), Create custom subagents.

[^k4-18]: Die Folie stützt diese Bestimmung auf Sapkota, Roumeliotis und Karkee (2025) und Xu et al. (2025).

[^k4-19]: Die Folie hat keinen eigenen Titel. „Markdown und Tokens“ ist ein Arbeitstitel des Skriptums.

[^k4-20]: OpenAI, Tokenizer, https://platform.openai.com/tokenizer.

[^k4-21]: Anthropic (2026), How Claude remembers your project.

[^k4-22]: Die Beispieldatei stammt aus dem Kurs. Für dein eigenes Projekt ersetzt du die erste Zeile durch den Zweck deines Ordners.
