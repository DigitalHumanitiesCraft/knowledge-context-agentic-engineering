---
title: "Agentic Engineering für Hochschulen. Skriptum, Tag 2"
created: 2026-12-02
language: de
status: superseded
superseded-by: lecture-notes.md
---

## Tag 2

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h318710e0a9968ff0_6_315)

Nach diesem Tag baust du einen Prompt so auf, dass Claude Ziel, Rückfragen und Freigaben kennt, bevor es arbeitet. Du kennst die Bausteine, mit denen du steuerst, was ein AI Agent weiß und was er tun darf, und du weißt, wie Promptotyping sie einsetzt. Du schreibst User Stories mit Prüffällen, ordnest einen Projektordner, verbesserst einen ersten Prototyp mit gezielten Follow-up-Prompts und gibst Teilaufgaben an Subagents ab. Außerdem verstehst du, wie ein Agent über Tool Use Schritt für Schritt vorgeht, warum Wissensdokumente in Markdown stehen und was in eine CLAUDE.md gehört.

### “Prompt Engineering ist so 2025!”

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_84)

Prompt Engineering heißt, eine Anweisung an ein LLM so zu formulieren, dass das Ergebnis deinem Zweck entspricht. Die Überschrift spitzt zu. Viele Promptrezepte aus früheren Jahren helfen bei den heutigen Frontier-LLMs, den jeweils leistungsfähigsten LLMs, kaum noch weiter. Hier lernst du, woraus ein brauchbarer Prompt heute besteht. Die Folie nennt vier Grundsätze:

- Prompts an die Fähigkeiten aktueller Frontier-LLMs anpassen.
- Klare, widerspruchsfreie Aufgaben formulieren.
- Erfolgskriterien festlegen und die Wirkung des Prompts an den Ergebnissen prüfen.
- Relevanten Kontext bereitstellen, Ergebnisse überprüfen lassen und kritische Perspektiven einholen.

Wie das aussieht, zeigt ein Prompt, mit dem Claude eine Wissensbasis zu einem Thema recherchiert und aufbaut:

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

Jeder Teil des Prompts erfüllt eine der fünf Funktionen, die die Folie nennt:

1. Der erste Satz definiert das Ziel, eine Wissensbasis zu einem Thema, zugeschnitten auf deine Arbeit und deine Organisation.
2. „Kompakt, sachlich und ohne technische Vorkenntnisse verständlich“ legt Zielgruppe und Stil fest.
3. Die drei Fragen an dich bauen Kontext durch Rückfragen auf. Sie holen das Wissen ein, das nur du hast.
4. „Warte auf meine Antworten“ und „warte auf mein OK“ steuern Prozess und Freigaben. Die Recherche beginnt erst, wenn du Aufteilung, Qualitätskriterien und geplante Dokumente gesehen hast.
5. Die letzten Zeilen legen Vorgaben und Nachweise fest, also Erscheinungsjahr, Ablage der Originale in `sources/`, Dateinamen und Fundstellen. Damit lässt sich jede Aussage bis zu ihrer Quelle zurückverfolgen.

Den Aufbau kennst du aus Hands-on 2. Die Länge eines Prompts ergibt sich aus diesen Funktionen. Für eine kleine Aufgabe in einem eingerichteten Projekt genügt oft ein Satz, weil Regeln und Wissen schon in der CLAUDE.md und in den Wissensdokumenten stehen. Wer den Dienstplan der Abteilung pflegt, schreibt dann etwa nur „Zeig in der Übersicht auch die Feiertage an.“ Einen Überblick über Prompting-Techniken gibt Schulhoff et al. (2024), die Videos der Folie findest du unter Quellen.

### Veröffentlichte System Prompts von Claude

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_0)

Ein System Prompt ist ein Text des Anbieters, den das LLM vor deiner ersten Nachricht erhält. Fragst du in claude.ai, bis wann Claude Bescheid weiß, stützt sich die Antwort auf einen Abschnitt dieses Textes. Mit dem Begriff erkennst du, dass ein Chatbot nie allein mit deinem Prompt arbeitet. Hier lernst du, was Anthropic davon veröffentlicht.

Ein System Prompt steht am Anfang jeder Unterhaltung in claude.ai, in den Desktop-Apps und in den mobilen Apps. Er gibt Claude aktuelle Informationen, etwa zu den LLMs und Produkten von Anthropic, und fördert bestimmtes Verhalten, etwa sachliche und objektive Antworten. Anthropic aktualisiert ihn von Zeit zu Zeit, und diese Updates gelten nicht für die Claude API (Anthropic 2026, System prompts). Wer Claude über die API aufruft, bekommt diesen Text also nicht dazu.

Veröffentlicht ist je LLM eine Fassung, die in einem Teil der Chats ohne Websuche gilt. Andere Fassungen, etwa für Chats mit Websuche, sind nicht veröffentlicht. Die Fassung für Claude Fable 5.2 vom 9. November 2026 enthält unter anderem diese Abschnitte:

- `product_information` zu den Produkten von Anthropic
- `refusal_handling` zum Umgang mit Anfragen, die Claude ablehnt
- `tone_and_formatting` zu Ton und Formatierung der Antworten
- `user_wellbeing` zum Wohlergehen der Nutzenden
- `evenhandedness` zur Ausgewogenheit bei umstrittenen Themen
- `knowledge_cutoff` zum Ende des Trainingswissens

Ein Blick in diese Fassung zeigt, wie viel Text vor jeder Unterhaltung steht und woher manche Eigenheit einer Antwort kommt. Der Abschnitt `tone_and_formatting` regelt etwa, wann Claude Listen und Fettdruck verwendet. Auch Claude Code legt dem LLM einen eigenen System Prompt vor (Abschnitt Agentic Engineering), und deine CLAUDE.md kommt dort zu diesem Text hinzu.

### Agentic Engineering

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h318710e0a9968ff0_6_319)

Agentic Engineering, das du aus den Lernzielen kennst, heißt genauer, einen AI Agent planvoll anzuleiten und zu prüfen, was er abliefert. Du bestimmst Anforderungen und Handlungsspielraum und verantwortest die Prüfung. Hier lernst du die Bausteine kennen, mit denen du das tust, und wie viel von jedem im Context Window landet.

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

Context Engineering heißt, dafür zu sorgen, dass der Agent zur richtigen Zeit das Richtige vor sich hat. Soll Claude die Dienstplanübersicht um Urlaubstage erweitern, braucht es die Beschreibung der Excel-Spalten, das Protokoll der letzten Teamsitzung braucht es dafür nicht. Mit diesem Begriff fragst du bei jeder Aufgabe, was hineingehört und was draußen bleibt. Dazu gehören die Projektdateien aus Tag 1 und Memory, also Notizen, die Claude Code selbst über Korrekturen und Vorlieben anlegt. Von der Indexdatei `MEMORY.md` lädt Claude Code zu Beginn jeder Session den Anfang, ausführlichere Notizen liest es bei Bedarf (Anthropic 2026, How Claude remembers your project).

Ein Skill ist ein aufgeschriebener Arbeitsablauf in einer Datei `SKILL.md`, den der Agent erst lädt, wenn er ihn braucht. Erstellst du jeden Monat aus dem Dienstplan dieselbe Übersicht für die Abteilungsleitung, kann ein Skill die Schritte dafür festhalten. So erklärst du den Ablauf nur einmal, und bis er gebraucht wird, belegt im Context Window nur seine Beschreibung Platz. Ein Skill ist ein Verfahren, das die Wissensbasis liest, und gehört selbst nicht zu ihr.

Harness Engineering gestaltet die Umgebung, in der der Agent arbeitet, vom Harness selbst über Werkzeuge und Konnektoren bis zu Subagents und Hooks. Loop Engineering betrifft Abläufe, die ohne dich laufen, etwa eine wöchentliche Prüfung, bei der jeder Lauf mit eigenem Kontext beginnt.

Die letzte Spalte erklärt einen Unterschied, den du aus Tag 1 kennst. Eine Regel in der CLAUDE.md liegt im Context Window und beeinflusst das LLM. Ein Hook läuft außerhalb des LLM, im Context Window erscheint nur seine Rückmeldung, und deshalb sperrt er verlässlicher. Die Dokumentation von Claude Code empfiehlt für Aktionen, die unabhängig von der Entscheidung des LLM blockiert werden sollen, ausdrücklich einen Hook (Anthropic 2026, How Claude remembers your project).

### “Few-shotted for Breakfast”

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h484fb1073ddde943_6_48)

Mit Zugang zu Frontier-LLMs und der nötigen Kompetenz können wir Software für unsere eigenen Arbeitsprozesse entwickeln und anpassen. Hier siehst du, wie schnell sich das in wenigen Jahren entwickelt hat. Die Folie nennt diese Stationen:

- 2021 GitHub Copilot
- 2022 ChatGPT
- 2024 Coding agents (early)
- 2025 Claude Code (mature)
- 2026 Software factory

Als Beispiele für den heutigen Stand verlinkt die Folie zwei Beiträge auf X, die Website hackertube.org und ArtCraft, eine Sammlung quelloffener kreativer Werkzeuge, über deren Entwicklung mit AI ein Video berichtet (Thomas, ArtCraft). Für deine Arbeit heißt das vermutlich, dass auch eine kleine Anwendung wie die Dienstplanübersicht im Browser in Reichweite liegt, ohne dass du programmieren gelernt hast. Die nötige Kompetenz besteht dann vor allem im Beschreiben, Anleiten und Prüfen.

### fancy (research) tools & workflows

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h484fb1073ddde943_6_60)

Gemeinsam mit Forschenden entstehen iterativ spezialisierte Forschungswerkzeuge und Workflows. AI Agents im AI Harness ermöglichen eine schnelle Umsetzung, meist als statische Anwendungen im Browser, also Seiten, die ohne eigenen Server und ohne Datenbank laufen. Hier siehst du Beispiele aus der Praxis von Digital Humanities Craft:

- Regesta Assertive Edition mit ihren Regesten
- teiCrafter
- CorrespExplorer
- SZD OCR/HTR Pipeline
- Stefan-Zweig-Bibliographie
- unter Agentic Knowledge Engineering Promptotyping, Grounded Vault und Agentic Edition Pipeline

Eine Übersicht mit Beschreibungen steht unter https://dhcraft.org/fancy-research-tools. Die Beispiele kommen aus der Forschung, das Muster lässt sich aber auf die Verwaltung übertragen. Eine Fachperson kennt ihre Daten und ihren Zweck, und ein Agent baut daraus Schritt für Schritt ein Werkzeug, das sie prüft.

### Translating Research Data into Research Artefacts through Knowledge, Context, and Agentic Engineering

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h484fb1073ddde943_6_37)

Der Titel der Folie fasst die Grundidee von Promptotyping zusammen, der Arbeitspraxis, die du in Tag 1 kennengelernt hast. Hier lernst du, welche Arten von Arbeit sie verbindet und was am Ende einer Runde vorliegt. Für eine Büroaufgabe heißt Promptotyping, dass du zuerst aufschreibst, was du über deine Aufgabe und deine Daten weißt, und ein Agent daraus etwas baut, das du prüfst.

Knowledge Engineering heißt, das Wissen eines Projekts ausdrücklich aufzuschreiben, zu ordnen und zu pflegen, sodass Menschen und AI Agents damit arbeiten können. Für den Dienstplan hältst du etwa fest, welche Kürzel in der Excel-Liste für Urlaub, Krankenstand und Homeoffice stehen und welche Dienste mindestens besetzt sein müssen. Ohne dieses Wissen rät der Agent, und mit ihm kann er bauen und prüfen. Destillieren und Kuratieren aus Tag 1 gehören dazu. Context Engineering wählt aus diesem Wissen aus, was der Agent für eine Aufgabe bekommt, und Agentic Engineering leitet seine Arbeit an.

Zu Agentic Engineering kommt in Promptotyping dreierlei hinzu. Eine Wissensbasis über Daten und Fach wächst mit der Arbeit und steuert den Agent. Die Daten sind Teil des Ergebnisses. Und ob das Ergebnis den Quellen und dem Zweck gerecht wird, entscheidet ein fachliches Urteil.

Die Arbeit kennt vier Formen, die in keiner festen Reihenfolge wiederkehren (Digital Humanities Craft, Promptotyping):

- Preparation sammelt die Quellen und den Kontext der Arbeit.
- Exploration untersucht dieses Material auf seine Struktur und seine Grenzen.
- Distillation hält das Verstandene in den Wissensdokumenten fest.
- Implementation baut daraus das Artefakt, eine abgegrenzte Aufgabe nach der anderen.

Ein Promptotype ist ein Zwischenstand deines Projekts, der vollständig ist. Dazu gehören die lauffähige Fassung, die Daten, aus denen sie gebaut wurde, das aufgeschriebene Wissen und die Prüfungen. Für den Dienstplan sind das die Übersicht im Browser, die Beispielliste in `data/`, die Dokumente in `knowledge/` und die Prüffälle. Mit diesem Begriff weißt du, was du sichern musst, damit eine spätere Session oder eine Kollegin weiterarbeiten kann, denn die lauffähige Fassung allein wäre nur ein Prototyp.

### Live Demo: Follow-up-Prompts

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h484fb1073ddde943_6_15)

Nach dem ersten Durchlauf steht ein Prototyp, den du im Browser öffnen und ausprobieren kannst, in der Demo die Dienstplanübersicht, die Claude aus `knowledge/` und `data/` gebaut hat. Hier lernst du, wie du ihn mit Follow-up-Prompts gezielt verbesserst. Jeder Prompt steht für eine Art der Rückmeldung, von deinem eigenen Urteil über die Prüfung durch einen zweiten Agent bis zu Tests und der Pflege der Wissensbasis. Wähle den Prompt, der zu deiner Beobachtung passt, und prüfe nach jeder Änderung dieselbe Stelle im Browser.

1. Gib Feedback in Text und Screenshot. Benenne die Stelle und das erwartete Verhalten, etwa „Am Dienstag, 10. November, steht Frau Linde im Frühdienst, obwohl sie laut Liste Urlaub hat.“ Hänge einen Screenshot der Stelle an.

   ```
   Hier ist ein Screenshot. Mein Feedback: … Setz das um und halte es in design.md fest.
   ```

2. Lass die Oberfläche aus einem bestimmten Blickwinkel prüfen. Die Rolle der UI-Designerin lenkt das LLM auf Lesbarkeit und Bedienung.

   ```
   Prüf als erfahrene UI-Designerin die Oberfläche gegen design.md und nenn Verbesserungen und begründe sie.
   ```

3. Lass Claude sein Ergebnis mit dem Wissen abgleichen, aus dem es gebaut wurde (Self-Verification & Self-Refine).

   ```
   Ist alles umgesetzt, was in knowledge/ steht? Liste Abweichungen auf und begründe sie.
   ```

4. Lass einen Subagent die Anwendung kritisch prüfen. Lies seine Befunde, bevor du etwas ändern lässt.

   ```
   Lass einen Subagenten die Anwendung kritisch gegen knowledge/ prüfen. Ändere nichts, wir besprechen seine Befunde.
   ```

5. Lass aus den Prüffällen Tests schreiben und danach Vorschläge zum Aufräumen des Codes machen.

   ```
   Schreib Tests aus den Prüffällen in specification.md. Was sollten wir danach refactoren? Liste und begründe.
   ```

6. Bring die Wissensbasis auf den Stand, den die nächste Session oder eine Kollegin braucht. Den letzten Satz lässt du weg, solange dein Ordner noch nicht mit Git arbeitet, das kommt ab Tag 4.

   ```
   Was muss jemand wissen, um das Projekt weiterzuführen? Bring knowledge/ auf den aktuellen Stand, ohne Belege und offene Fragen zu verlieren. Sag mir vorher, was du ändern willst. Committe danach den Stand.
   ```

7. Lass einen kompakten Einstieg für Menschen anlegen.

   ```
   Wie können wir ein sinnvolles kompaktes README.md erzeugen? Lege es an.
   ```

Schritt 4 ist ein Agentic Review, die Untersuchung eines Ergebnisses durch einen zweiten Agent mit frischem Kontext gegen benannte Kriterien. Der Subagent öffnet etwa die Übersicht, vergleicht sie mit den Prüffällen und meldet, dass Teilzeitkräfte am Freitag fehlen. So findest du Fehler, die dem bauenden Agent nicht auffallen, ein Beweis für Richtigkeit ist das aber nicht. Die Folie nennt den Schritt LLM-as-a-Judge. Ein Judge bewertet nur vorgelegte Ausgaben, der Subagent untersucht selbst, daher hier der genauere Name.

Schritt 5 ist eine Verification, eine Prüfung gegen eine Regel, die vorher feststeht. Steht in `specification.md`, dass jede Abwesenheit aus der Liste in der Übersicht erscheint, prüft ein Test genau das, bei jedem Lauf gleich. Das Ergebnis hängt an der Regel und an keinem Urteil, es zeigt aber nur, was die Regel erfasst. Ob die Übersicht für deine Abteilung stimmt und brauchbar ist, entscheidest du mit deinem fachlichen Urteil. Das kann dir kein Agent abnehmen.

Kuratieren ist nötig, weil LLMs immer Rauschen erzeugen und man immer wieder aufräumen muss. Die Folie zählt dazu Auswählen, Prüfen, Ordnen und Erschließen, Kontextualisieren, Korrigieren, Ergänzen, Aussortieren und Erhalten. Deshalb halten mehrere Prompts Claude an, vor einer Änderung zu berichten. Lies die angekündigten Änderungen an `knowledge/`, bevor du zustimmst, und achte darauf, dass Belege und offene Fragen erhalten bleiben.

### Epics und User Stories

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.us_slide)

User Stories verbinden das, was du von einer Anwendung erwartest, mit dem, was Claude und du prüfen könnt. Hier lernst du, sie zu schreiben. Eine User Story beschreibt eine Funktion aus der Sicht der Person, die sie nutzt, nach dem Muster

```
Als <Rolle> möchte ich <Funktion>, damit <Nutzen>.
```

Ein Epic ist ein größeres Ziel, das in mehrere User Stories zerfällt. Ein Akzeptanzkriterium sagt, woran man prüft, dass eine Story umgesetzt ist, und daraus werden die Prüffälle in `specification.md`. Für den Dienstplan könnte das so aussehen, mit erfundenen Namen und Daten:

- Das Epic lautet „Als Mitarbeiterin der Verwaltung möchte ich den Dienstplan meiner Abteilung im Browser überblicken, damit ich Lücken in der Besetzung früh erkenne.“
- Eine Story daraus lautet „Als Mitarbeiterin der Verwaltung möchte ich sehen, welche Einträge in der Excel-Liste unvollständig sind, damit ich sie vor der Planung kläre.“ Ihr Akzeptanzkriterium ist, dass jede fehlende Angabe mit Zeile und Spalte angezeigt wird.
- Eine zweite Story lautet „Als Mitarbeiterin der Verwaltung möchte ich Urlaub und Abwesenheiten je Person sehen, damit ich niemanden für einen belegten Tag einteile.“ Ihr Akzeptanzkriterium ist, dass bei den Beispieldaten Frau Birke vom 9. bis 13. November und Frau Linde vom 10. bis 12. November als abwesend erscheinen.

Weil die Akzeptanzkriterien konkrete Werte aus den Beispieldaten nennen, könnt ihr beide im Browser nachsehen, ob die Übersicht genau diese Tage als belegt zeigt. Ein Kriterium wie „Abwesenheiten werden gut dargestellt“ ließe sich so nicht prüfen.

Eine Story bleibt eine Annahme, bis die Person, für die sie geschrieben ist, sie bestätigt hat. Schreibt Claude die Stories aus deinem One-Pager, legst du sie deshalb den Kolleginnen vor, die den Dienstplan später nutzen sollen, bevor gebaut wird.

### So baust du einen Projektordner auf

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h413e613e533d8fb1_0_89)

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

Was entstehen soll, steht in `knowledge/`, womit gearbeitet wird, in `data/`. Claude liest zuerst `knowledge/` und baut daraus die App. Fehlt die App, lässt sie sich aus dem Wissen neu erzeugen. Für den Dienstplan ist `eingabe.csv` die aus Excel exportierte Liste, und in `reference/` liegt für eine Beispielwoche die Übersicht, wie sie richtig aussähe. `tests/` prüft den Code gegen dieses Sollergebnis.

Daten und Quellen werden nie überschrieben, weil sich ein verlorener Ausgangsstand nicht wiederherstellen lässt. Was ein Skript erzeugt, entsteht dagegen jederzeit neu und braucht keinen Schutz.

Nicht alles muss vom ersten Tag an da sein. Die CLAUDE.md und `.claude/` gehören von Anfang an in den Ordner, `tests/` ab dem ersten Code, die übrigen Teile lohnen sich, sobald sie gebraucht werden. Auf der Folie sind diese Teile farbig markiert. Dein `kursprojekt` aus Tag 1 hat schon CLAUDE.md, `.claude/`, `knowledge/` mit den ersten Wissensdokumenten, `data/` und `sources/`. Die weiteren Dokumente legt Claude an, wenn eine Aufgabe sie verlangt, etwa `design.md` beim ersten Feedback zur Oberfläche.

### Subagents

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_283)

Ein Subagent ist ein zweiter Agent, dem ein Agent eine abgegrenzte Aufgabe überträgt. In Hands-on 2 hat Claude die Webrecherche auf zwei Subagents verteilt, die je eigene Quellen gesucht und nur ihre Ergebnisse zurückgegeben haben. Mit Subagents hältst du das Context Window der Hauptsession frei für das, was dort gebraucht wird. Hier lernst du, wofür sie sich eignen und wo ihre Grenze liegt.

Ein Subagent arbeitet in einem eigenen Context Window und gibt sein Ergebnis an den beauftragenden Agent zurück. Was er unterwegs gelesen hat, bleibt in seinem eigenen Context Window. Diese Bestimmung ist eine Arbeitsdefinition, die sich auf die Herstellerdokumentation stützt (Anthropic 2026, Create custom subagents). Die Folie nennt fünf Einsatzzwecke:

- Kontext gezielt mitgeben, etwa Auftrag, Quellen und Prüfkriterien.
- Recherche, Analyse oder Review auslagern und den Hauptverlauf entlasten.
- Abgrenzbare Teilaufgaben parallel bearbeiten lassen.
- Anweisungen, Werkzeuge und LLM auf die Aufgabe abstimmen.
- Ergebnisse zusammenführen und prüfen.

Der erste Punkt ist wichtig, weil ein Subagent ohne den bisherigen Gesprächsverlauf beginnt. Was er wissen muss, steht in seinem Auftrag. In Claude Code lassen sich für wiederkehrende Aufgaben eigene Subagents mit eigenem Prompt, eigenen Werkzeugen und eigenem LLM anlegen (Anthropic 2026, Create custom subagents).

Ein Review durch einen Subagent garantiert keine Richtigkeit. Er arbeitet mit frischem Kontext und findet deshalb manches, was dem bauenden Agent entgeht, er arbeitet aber mit einem LLM und kann ebenso irren. Seine Befunde prüfst du deshalb an der Anwendung und an `knowledge/`, bevor du sie umsetzen lässt. Sollen mehrere Sessions von Claude Code als Team zusammenarbeiten und sich gegenseitig Nachrichten schicken, gibt es dafür Agent Teams, die derzeit experimentell und standardmäßig ausgeschaltet sind (Anthropic 2026, Orchestrate teams of Claude Code sessions).

### Subagents in Claude Code

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_16)
<!-- Folie 36 ohne Titel in der ersten Textzeile, Arbeitsüberschrift aus dem Folientext -->

Die Folie zeigt, wie das Aufteilen in Claude Code aussieht. Hier lernst du, worauf du achtest, während Subagents arbeiten. Jeder Subagent bekommt vom Main Agent, der Hauptsession, einen eigenen Prompt mit Auftrag und Kontext. Die Agent Map auf der Folie zeigt, wie der Main Agent die Arbeit aufteilt. Jeder Subagent arbeitet in einem eigenen Context Window und gibt nur sein Ergebnis zurück.

Fragt Claude Code während der Arbeit der Subagents nach einer Freigabe, prüfe den angeforderten Befehl, bevor du zustimmst, auch wenn viele Rückfragen hintereinander kommen. Die eingerichteten Ordnergrenzen und Hooks gelten auch für die Arbeit der Subagents, laut Dokumentation übernehmen sie die Berechtigungsregeln der Hauptsession (Anthropic 2026, Create custom subagents). Die Absicherung aus Hands-on 0 fängt also auch dann ab, was beim schnellen Bestätigen durchrutscht, mit den Grenzen, die im Abschnitt CLAUDE.md von Tag 1 beschrieben sind.

Willst du sehen, welchen Auftrag ein Subagent bekommt, bitte Claude, ihn vorher zu zeigen. Für den Dienstplan könnte das so lauten:

```
Lass zwei Subagents parallel arbeiten. Einer prüft die Liste in data/ auf fehlende oder widersprüchliche Angaben, der andere prüft die Übersicht gegen die Prüffälle in specification.md. Zeig mir vorher den Auftrag für jeden. Ändere nichts, wir besprechen die Befunde.
```

### AI Agent & Tool Use

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_25)

Ein LLM erzeugt nur Text und behält von einem Aufruf zum nächsten nichts. Hier lernst du, wie trotzdem ein AI Agent daraus wird, der selbstständig in deinem Ordner arbeitet. Der Agent wählt für ein vorgegebenes Ziel schrittweise die nächste Aktion aus. Bei Tool Use formuliert das LLM einen Werkzeugaufruf, etwa für eine Websuche oder das Lesen einer Datei. Der AI Harness führt den Aufruf aus und gibt das Ergebnis an das LLM zurück, das es bei der nächsten Entscheidung berücksichtigt. Die Folie stützt diese Bestimmung auf Sapkota, Roumeliotis und Karkee (2025) und Xu et al. (2025).

Das Beispiel beginnt mit einem einfachen Prompt:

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

In jedem Durchgang legt der Harness dem LLM einen Text vor, und das LLM antwortet mit einem Tool Call oder mit der fertigen Antwort.

| Durchgang | Der Harness legt dem LLM vor | Ausgabe des LLM | Der Harness tut |
|---|---|---|---|
| 1 | System Prompt, Tool-Definitionen, CLAUDE.md, deinen Prompt | Tool Call `ls` | führt `ls` aus, die Liste zeigt einen Ordner `knowledge` |
| 2 | alles Bisherige, dazu den Tool Call und sein Ergebnis | Tool Call `cd .\knowledge` | wechselt in den Ordner |
| 3 | alles Bisherige, dazu den Wechsel | Tool Call `ls` | listet den Inhalt, darin liegt `project.md` |
| 4 | alles Bisherige, dazu die neue Liste | Tool Call `cat .\project.md` | liest die Datei und gibt ihren Inhalt zurück |
| 5 | alles Bisherige, dazu den Inhalt von `project.md` | Antwort mit der Zusammenfassung | zeigt dir die Antwort, die Schleife endet |

Im ersten Durchgang weiß das LLM nur, was im vorgelegten Text steht, darunter, dass es ein Werkzeug für Terminalbefehle gibt. Die wahrscheinlichste sinnvolle Fortsetzung ist ein Tool Call, der nachsieht, was im Ordner liegt. Weil das LLM nichts behält, legt der Harness ihm beim nächsten Aufruf den ganzen Verlauf wieder vor. Erst daraus ergibt sich, dass es einen Ordner `knowledge` gibt und dass der nächste Schritt dorthin führt.

Aus diesem Mechanismus folgt, was du in Tag 1 beobachtet hast. Der Verlauf wächst mit jedem Durchgang, deshalb füllt sich das Context Window in langen Sessions. Die Ergebnisse der Werkzeuge beeinflussen die nächste Entscheidung, das LLM entscheidet aber selbst. Und jede Handlung in deinem Ordner geht durch den Harness, der sie erlauben, nachfragen oder sperren kann.

### Markdown und Tokens

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_33)
<!-- Folie 38 ohne Titel, Arbeitsüberschrift aus dem Folientext -->

Markdown ist eine Schreibweise, die die Gliederung eines Dokuments mit wenigen Zeichen im reinen Text ausdrückt. Deine Wissensdokumente, die CLAUDE.md und auch dieses Skriptum sind in Markdown geschrieben. Hier lernst du, warum diese Form für die Arbeit mit LLMs günstig ist. Hierarchie und Elemente werden mit wenigen Zeichen sichtbar, was für LLMs deutlich weniger Tokens kostet als etwa das XML, in dem Word eine Datei speichert.

Ein Tokenizer ist das Programm, das Text in Tokens zerlegt und ihnen Zahlen zuordnet. Welcher Tokenizer verwendet wird, hängt vom LLM ab, deshalb kostet derselbe Text bei verschiedenen LLMs verschieden viele Tokens. Ausprobieren kannst du das mit einem Tokenizer im Browser (OpenAI, Tokenizer).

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

Für die Überschrift „Die Antwort“ braucht Markdown ein Zeichen und ein Leerzeichen, Word-XML mehrere Zeilen. Gibst du Claude ein Dokument zum Lesen, ist eine Markdown-Fassung deshalb meist günstiger als die Word-Datei, und auch du kannst sie ohne eigenes Programm lesen und ändern. Eine Einführung in die Schreibweise bietet der Markdown Guide.

### AGENTS.md / CLAUDE.md

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_45)

Die Anweisungsdatei sagt dem Agent, wie er in einem Projekt arbeiten soll. In deinem `kursprojekt` ist das die CLAUDE.md, die Rolle, Wissensdokumente und Grenzen des Ordners festhält. Mit dem Begriff erkennst du dieselbe Sache auch bei anderen Harnesses, die die Datei AGENTS.md nennen. Hier lernst du, was hineingehört und wo solche Dateien liegen.

AGENTS.md und CLAUDE.md sind Markdown-Dateien mit dauerhaften Anweisungen für einen AI Agent, mit Projektzweck, Arbeitsregeln und Verweisen auf Wissen. Welche Datei wann geladen wird, hängt vom Harness ab. Claude Code lädt deine CLAUDE.md zu Beginn jeder Session, die Wissensdokumente in `knowledge/` liest es bei Bedarf. Eine AGENTS.md liest aktuelles Claude Code nach seiner Dokumentation dann, wenn weder im Arbeitsordner noch in einem Ordner darüber eine CLAUDE.md liegt (Anthropic 2026, How Claude remembers your project).

Anweisungen können für alle Projekte oder für ein einzelnes gelten. Die globale Datei liegt unter `~/.claude/CLAUDE.md` in deinem Benutzerordner, und ihre Regeln gelten in jeder Session, gleich in welchem Ordner du arbeitest. Dorthin gehört deshalb nur, was überall gelten soll:

```markdown
# Arbeitsweise
- Antworte kompakt und sachlich
- Frag nach, bevor du Dateien löschst
- Keine personenbezogenen Daten an externe Dienste
- Zitiere nur, was du gelesen hast
```

Die Projektdatei `kursprojekt/CLAUDE.md` beschreibt dagegen diesen einen Ordner:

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

Den Abschnitt „Mein Use Case“ hast du in Hands-on 1 mit Prompt 2 angelegt. Für ein neues Projekt erzeugt der Slash Command `/init` einen ersten Entwurf der CLAUDE.md, den du prüfst. Liegt schon eine CLAUDE.md im Ordner, schlägt `/init` Verbesserungen vor, statt sie zu überschreiben (Anthropic 2026, How Claude remembers your project).

Eine Anweisungsdatei wirkt als Kontext. Claude befolgt sie meist, verlässlich durchgesetzt wird aber nur, was in den Einstellungen und Hooks steht. Halte die Datei deshalb kurz und konkret. Sperren gehören zusätzlich in die Einstellungen, wie in deinem Startordner.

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
