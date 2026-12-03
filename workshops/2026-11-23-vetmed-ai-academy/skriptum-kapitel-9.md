---
title: "Agentic Engineering für Hochschulen. Skriptum, Kapitel 9"
created: 2026-12-02
language: de
status: draft
---

## 9. Wissen organisieren

Nach diesem Kapitel weißt du, wie ein AI Agent Arbeit auf weitere Agents verteilt und wie er über MCP, RAG und Memory an Fähigkeiten und Wissen außerhalb seines Context Window kommt. Außerdem machst du aus deinem Ordner `knowledge/` einen Vault in Obsidian. Darin liest du dein Projektwissen und führst es selbst weiter.

### Agent Teams und Workflows

[Zur Folie „Subagents“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_184)

Claude Code verteilt Arbeit auf drei Arten auf mehrere Agents, als Subagents, Agent Teams und *Dynamic Workflows*. Sie unterscheiden sich darin, wo festgelegt wird, was nach jedem Schritt als Nächstes läuft.

#### Subagents

Bei Subagents gibt ein Hauptagent Teilaufgaben ab, jeder Subagent arbeitet mit eigenem Context Window und gibt nur sein Ergebnis zurück, und nach jedem Ergebnis erzeugt das LLM des Hauptagent den nächsten Schritt.

#### Agent Teams

Ein *Team Lead* verteilt die Arbeit an eigenständige Sessions, die sich über eine gemeinsame Aufgabenliste und direkte Nachrichten selbst abstimmen. Ein **Agent Team** besteht aus einer Session als Team Lead und weiteren eigenständigen Sessions. Bei Subagents läuft dagegen jede Abstimmung über den Hauptagent.

Ein Agent Team prüft zum Beispiel die fertige Dienstplan-Übersicht mit drei Teammitgliedern, eines aus Sicht der Abteilungsleitung, eines aus Sicht der Beschäftigten und eines aus Sicht des Datenschutzes. Danach prüfen sie ihre Befunde gegenseitig.

Das eignet sich für Review aus mehreren Blickwinkeln und konkurrierende Hypothesen. Konkurrierende Hypothesen gibt es etwa bei einer Fehlersuche. Jedes Teammitglied prüft dann eine andere Vermutung über die Ursache. Die Funktion ist experimentell und standardmäßig ausgeschaltet. Jedes Teammitglied verbraucht Tokens wie eine eigene Session.[^k9-1]

#### Dynamic Workflows

Claude schreibt ein Skript, das den Ablauf vorab festlegt und viele Subagents steuert. Unterwegs entscheidet kein Agent mehr. Was nach einem Schritt läuft, legt also das Skript fest. Ein Beispiel sind alle Dienstanweisungen der Abteilung. Jede soll einzeln nach Regeln für den Dienstplan durchsucht werden, und danach werden die Funde gegeneinander abgeglichen. Workflows brauchst du für Aufgaben, die mehr Agents verlangen, als eine Unterhaltung Schritt für Schritt koordinieren kann.

Ultracode ist eine Stufe der Einstellung Effort. Mit ihr plant Claude für jede größere Aufgabe selbst einen solchen Workflow. Du schaltest sie ein, indem du im Eingabefeld von Claude Code `/effort ultracode` eingibst. Das verbraucht mehr Tokens und damit mehr von deinem Nutzungskontingent.[^k9-2]

### Model Context Protocol (MCP)

[Zur Folie „Model Context Protocol (MCP)“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_199)

Einem LLM liegt nur vor, was in seinem Context Window steht, und von einem Aufruf zum nächsten bleibt davon nichts erhalten. Über MCP, RAG und Memory kommt ein Agent an Fähigkeiten und Wissen von außerhalb.

#### MCP

**MCP (Model Context Protocol)** ist ein offener Standard, über den ein LLM an andere Programme und Datenquellen angeschlossen wird, etwa Datenbanken, Dateien oder einen Kalender. Ein offener Standard ist eine öffentlich beschriebene Regel, nach der verschiedene Programme zusammenarbeiten können. Weil die Regel für alle gleich ist, kann jeder Harness, der MCP beherrscht, jeden Dienst nutzen, der MCP anbietet.

Die Seite des Dienstes heißt MCP-Server. Das ist ein kleines Programm, das einen Dienst wie den Kalender nach dieser Regel zugänglich macht. In Claude Code heißt eine solche fertig eingerichtete Anbindung auch Connector oder Konnektor. Läge der Dienstplan in einem gemeinsamen Kalender, könnte ein MCP-Server für diesen Kalender Claude die Einträge lesen lassen. Du müsstest dann keine Liste exportieren.

Ein MCP-Server bietet drei Arten von Fähigkeiten an.

- *Tools* sind Funktionen, etwa eine Berechnung. Das LLM fordert ein Tool an, und der Harness führt es über den MCP-Server aus.
- *Resources* liefern Inhalte für Nutzende oder LLM, etwa eine Dokumentation.
- Prompts sind Vorlagen, die Nutzende aufrufen, etwa Stilregeln für Code.

Am Kalender-Beispiel wäre ein Tool etwa „Termine eines Tages auflisten“, das Claude Code beim Bau der Übersicht selbst aufruft. Eine Resource wäre die Liste aller Kalender der Abteilung, die der Server zum Lesen bereitstellt. Ein Prompt wäre eine fertige Anfrage wie „Fasse die Abwesenheiten dieser Woche zusammen“, die du selbst auswählst. Für deine Arbeit sind die Tools am wichtigsten, weil Claude über sie etwas tut.

Im abgesicherten Arbeitsordner sperrt eine Deny-Regel alle MCP-Werkzeuge. Eine Deny-Regel ist ein Eintrag unter `deny` in der `settings.json`, der eine Aktion grundsätzlich verbietet, hier mit dem Eintrag `mcp__*`. Über einen Konnektor erreicht der Agent Kalender, Mail oder Datenbanken, und was er dort liest, geht an den Anbieter des LLM. Einen Konnektor freizugeben ist deshalb eine Entscheidung über Zugriff im Sinne der AI Governance. Für den Kalender heißt das, vorher zu klären, ob Claude die Abwesenheiten deiner Kolleginnen lesen darf.

#### Retrieval-Augmented Generation (RAG)

**RAG (Retrieval-Augmented Generation)** gibt einem LLM Zugriff auf eigene Dokumente, etwa Word-, PowerPoint- oder Excel-Dateien, die einmal aufbereitet und in einem Suchspeicher abgelegt werden. Bei einer Frage findet das System passende Textabschnitte (Retrieval), ergänzt damit den Prompt (Augmentation), und das LLM erzeugt daraus die Antwort samt Quellen (Generation). Fragst du etwa, wie viele Nachtdienste in Folge eine Dienstvereinbarung erlaubt, findet das System den passenden Absatz, und das LLM antwortet mit Verweis darauf.

Wie gut die Dokumente aufbereitet sind, bestimmt, wie gut die Antworten werden. Findet die Suche den richtigen Absatz der Dienstvereinbarung nicht, kann auch das LLM nicht richtig antworten.

#### Memory

**Memory** gibt einem LLM ein „Gedächtnis“ über einzelne Gespräche hinaus. Das System speichert selbst Notizen zu Vorlieben, Korrekturen und Vorhaben, laufend oder nach Gesprächsende. Das „Gedächtnis“ besteht also aus Notizen, die das System anlegt und in späteren Sessions wieder einliest. Sagst du Claude, dass die Übersicht die Dienstarten ausschreiben soll statt sie abzukürzen, kann Claude Code das als Notiz speichern. In einer späteren Session musst du es dann nicht noch einmal sagen.

Zu Beginn lädt Claude Code ein Inhaltsverzeichnis, einzelne Notizen holt es bei Bedarf, und auf Wunsch durchsucht es frühere Gespräche. Die Notizen legt es als Markdown-Dateien in einem Ordner je Projekt ab und lädt beim Start den Anfang der Datei `MEMORY.md`. Du kannst sie einsehen, ändern und löschen. Der Befehl `/memory` zeigt die Liste dieser Dateien und bietet an, den Ordner zu öffnen.[^k9-3]

Memory wirkt als Kontext, sicher verhindern lässt sich etwas nur mit einem Hook. Eine Notiz liegt wie eine Anweisung in der CLAUDE.md im Context Window, und das LLM kann sie im Einzelfall unberücksichtigt lassen. Die Notizen liegen außerdem außerhalb deines Projektordners, sodass sie weder im Repository noch in deinem Vault auftauchen. Was über das Projekt gelten soll, etwa dass Dienstarten ausgeschrieben werden, schreibst du deshalb in ein Wissensdokument im Ordner `knowledge/`. Dort liest und prüfst du es selbst, und es wandert mit jedem Commit mit.

### Obsidian

[Zur Folie „Obsidian“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_0)

Obsidian ist ein digitaler Zettelkasten, um Wissen zu organisieren. Ein Zettelkasten ist eine Sammlung kurzer Notizen, die aufeinander verweisen. Obsidian speichert jede Notiz als Markdown-Datei in einem gewöhnlichen Ordner auf deinem Rechner. Ein **Vault** ist der Ordner, den Obsidian als Sammlung deiner Notizen öffnet, samt seinen Unterordnern. Weil die Notizen einfache Textdateien sind, kann Claude Code sie direkt lesen und bearbeiten.

Dein Projekt sammelt sein Wissen im Ordner `knowledge/`, und genau dieser Ordner wird dein Vault, mit `data.md`, `journal.md` und deinen Notizen. Je größer der Ordner wird, desto wichtiger ist, dass sich darin das Passende finden lässt, für dich und für Claude Code. Deine Notiz zum Gespräch mit der Abteilungsleitung über Wochenenddienste liegt als Markdown-Datei neben `data.md`, und Claude Code kann sie lesen. In Obsidian liest, verlinkst und ergänzt du dieselben Dateien selbst.

### Wissensmodellierung

[Zur Folie „Wissensmodellierung“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_4)

Ein Ordner mit Projektwissen dient drei Aufgaben, als Wissensbasis, als persönliches Informationssystem und im Projektmanagement. Mit jeder befasst sich ein eigenes Fachgebiet. Für deinen Vault genügt es, die drei Aufgaben zu unterscheiden, weil jede eine andere Art Dokument braucht.

#### Eine Wissensbasis konstruieren

Die Konstruktion einer Wissensbasis heißt, Konzepte einer Domäne zu identifizieren, formal zu repräsentieren und abfragbar zu machen. Eine Wissensbasis ist eine geordnete Sammlung dessen, was über ein Gebiet bekannt ist. Eine Domäne ist das Gebiet selbst, hier die Dienstplanung deiner Abteilung. Die Wissensmodellierung gliedert diese Arbeit in sieben Schritte.

1. Fragen identifizieren
2. Wissen erwerben
3. Vokabular festlegen
4. Wissen kodieren
5. Instanzen beschreiben
6. Abfragen und Inferenz
7. Evaluieren

Für den Dienstplan lauten die Fragen etwa, wer an einem Tag Dienst hat und ob jeder Dienst besetzt ist. Das Wissen dafür erwirbst du aus der Dienstvereinbarung und aus Gesprächen mit der Abteilungsleitung. Das Vokabular legt fest, was Dienst, Dienstart und Vertretung heißen. Das kodierte Wissen enthält Regeln wie Ruhezeiten. Die Instanzen sind die einzelnen Einträge der Liste. Eine Inferenz ist eine Schlussfolgerung aus den Regeln, etwa dass eine Person nach einem Nachtdienst am nächsten Morgen nicht eingeteilt werden darf. Am Ende prüfst du an einigen Wochen, die du kennst, ob die Antworten stimmen. In deinem Vault entspricht das Vokabular einem Wissensdokument mit den Begriffen und die Regeln einem Dokument mit den Vorgaben der Dienstvereinbarung.

#### Persönliches Informationssystem

Ein persönliches Informationssystem meint den Umgang mit eigener Information über Formate und Orte hinweg, im Dienst von Zielen und Rollen. Dazu gehören vier Tätigkeiten.

- Erwerben und erstellen
- Speichern und organisieren
- Pflegen und wiederfinden
- Nutzen und verteilen

Das Kernproblem ist Fragmentierung, also dass deine Information an vielen Orten verstreut liegt. Der Dienstplan steht in Excel, Urlaubsanträge stehen in Mails und Absprachen im Kalender.

Das Kernkonzept ist die *Personal Information Collection*, eine Sammlung eigener Information, die für einen Zweck zusammengestellt ist. Dein Ordner `knowledge/` ist eine solche Sammlung für dein Projekt.

#### Projektmanagement

Projektmanagement ist die systematische Planung, Steuerung und Kontrolle von Vorhaben innerhalb definierter Rahmenbedingungen. Ein Vorhaben durchläuft dabei fünf Phasen.

1. Initiierung
2. Planung
3. Durchführung
4. Überwachung und Steuerung
5. Abschluss

Dein *Use Case* ist ein solches Vorhaben. Bei der Dienstplan-Übersicht ist die Initiierung dein One-Pager, die Planung sind die User Stories und der Plan, die Durchführung ist der Bau durch Claude Code. Überwachung heißt, dass du nach jeder Runde festhältst, was fertig ist und was nicht, und Abschluss, dass die Kolleginnen die Übersicht abnehmen. Den Stand dieser Phasen hältst du in einem festen Dokument fest, damit du und Claude Code ihn nach einer Pause wiederfinden.

### Agentisches Wissensmanagement

[Zur Folie „Agentisches Wissensmanagement“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_22)

Hier lernst du, wie Obsidian und Claude Code zusammen Wissensmodellierung, persönliches Informationssystem und Projektmanagement bedienen.

Für die Wissensmodellierung bilden Links, Tags und Ordnerhierarchien Relationen, die sich an das jeweilige Fachgebiet anpassen lassen und die Claude Code beim Arbeiten nutzen kann. Ein Link verbindet zwei Notizen. Ein Tag ist ein Schlagwort, das eine Notiz einem Thema zuordnet. Verlinkt dein Dokument zu den Ruhezeiten die Dienstvereinbarung, kann Claude Code diesem Link folgen und den Beleg lesen.

Als persönliches Informationssystem dient der Vault der Organisation der eigenen Notizen und Forschung. Er bündelt sie an einem Ort und wirkt so der Fragmentierung entgegen.

Im Projektmanagement hält der Vault zwei Dinge fest. Für das ganze Vorhaben steht darin, welches Ziel die Dienstplan-Übersicht hat und welche Phasen sie durchläuft. Für die laufende Arbeit steht darin, welche Aufgabe gerade dran ist und was als Nächstes kommt, etwa „Feiertage markieren“.

Agentisches Wissensmanagement heißt, dass du dein Arbeitswissen in einem Vault pflegst und ein AI Agent es mit dir liest und bearbeitet. Schreibst du in den Vault, dass Teilzeitkräfte freitags keinen Spätdienst haben, und verlinkst die Dienstvereinbarung als Beleg, kann jede spätere Session damit arbeiten. So bleibt der Überblick über ein Projekt auch über lange Sessions und Pausen hinweg erhalten.

Eine Einführung gibt das Video „Wissens- und Projektmanagement mit Obsidian und Claude Code“ unter https://youtu.be/31Y6uRLnkQA. Obsidian lädst du unter https://obsidian.md herunter.

### Wie Steph Ango Obsidian nutzt

[Zur Folie „How Steph Ango uses Obsidian“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_30)

Der Geschäftsführer von Obsidian hat die Regeln veröffentlicht, nach denen er seinen eigenen Vault organisiert.

- Avoid splitting content into multiple vaults.
- Avoid folders for organization.
- Avoid non-standard Markdown.
- Always pluralize categories and tags.
- Use internal links profusely.
- Use YYYY-MM-DD dates everywhere.
- Use the 7-point scale for ratings.
- Keep a single to-do list per week.

Auf Deutsch heißt das, alles in einem Vault halten, keine Ordner zum Ordnen nutzen, nur Standard-Markdown schreiben, Kategorien und Tags im Plural benennen, reichlich interne Links setzen, Daten überall als JJJJ-MM-TT schreiben, Bewertungen auf einer Skala von 1 bis 7 vergeben und je Woche eine einzige Aufgabenliste führen.

Seine Regeln halten den Vault einfach. Zusammenhänge entstehen über Links zwischen Notizen statt über eine Ordnerstruktur, und die Dateien bleiben gewöhnliches Markdown, das auch andere Programme lesen. Du kannst die Regeln als Ausgangspunkt für eigene Entscheidungen nehmen. Das Datumsformat lohnt sich etwa auch für den Dienstplan, weil 2026-12-02 eindeutig ist und sich richtig sortiert.

Dein Projekt-Vault nutzt trotzdem drei kleine Ordner, weil Projektwissen, Quellen und eigene Notizen verschiedene Zwecke haben.

### Hands-on 6: Obsidian einrichten

[Zur Folie „Hands-on 6: Obsidian einrichten“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_37)

Claude macht aus deinem `knowledge/`-Ordner einen Obsidian-Vault. Die Struktur legst du gemeinsam mit Claude fest. Der Text deiner Dokumente bleibt dabei erhalten, Claude ergänzt nur Kopf und Links. Du brauchst dafür Obsidian auf deinem Rechner.

1. Kopier den Ordner `knowledge` im Explorer und nenn die Kopie `knowledge-sicherung`.
2. Schick den Prompt ab.
3. Lies den Vorschlag, beantworte die Fragen und gib dein OK.
4. Start Obsidian und klick bei „Ordner als Vault öffnen“ auf „Öffnen“. Wähl den Ordner `knowledge` und nicht `kursprojekt`, sonst behandelt Obsidian das ganze Projekt als Vault.
5. Öffne die Startseite, die Claude dir nennt.
6. Leg in deinem Notizen-Ordner eine neue Notiz an und schreib zwei, drei Sätze hinein. Frag Claude Code, was in der Notiz steht und zu welchen Dokumenten sie passt.

Prompt:

```
Mach aus knowledge/ einen einfachen Obsidian-Vault, in dem ich mein Projektwissen lese, sehe, wo die Arbeit steht, und Notizen ablege. Wie er organisiert ist, entscheide ich, du führst mich durch. Der Text der Dokumente bleibt, du ergänzt nur Kopf und Links und löschst nichts.

1. Lies knowledge/ und sieh nach, was es im Projekt sonst gibt. Orientier dich an https://github.com/chpollin/second-brain-vault und überleg, was davon zu meinem Projekt passt und was ich ohne technische Ausbildung weiterpflegen kann.
2. Schlag mir eine Struktur vor, als Ordnerbaum mit einer Zeile je Eintrag und so einfach wie möglich. Sie braucht eine Startseite, die jedes Dokument verlinkt und in einem Satz sagt, wofür man es liest, einen Ort für den Stand der Arbeit und einen für meine Notizen.
3. Stell mir höchstens drei Fragen zu dem, was nur ich entscheiden kann, einzeln und jeweils mit deiner Empfehlung. Alles andere entscheidest du.
4. Bau den Vault nach meinem OK. Links sind Markdown-Links mit relativem Pfad, auch in den Einstellungen von Obsidian. Halte in CLAUDE.md fest, wie du den Vault künftig mitpflegst. Prüf zum Schluss, dass jeder Link funktioniert, und sag mir, was ich in Obsidian öffnen soll.
```

Danach prüfst du:

- Der Ordner `knowledge-sicherung` liegt neben `knowledge` und enthält den alten Stand.
- Ist dir die vorgeschlagene Struktur zu verzweigt, um sie ohne Hilfe weiterzupflegen, sag es, bevor du dein OK gibst.
- Vergleich zwei, drei Dokumente mit ihrer Kopie in `knowledge-sicherung`. Der Text darunter ist unverändert, neu sind nur Kopf und Links.
- Lösch `knowledge-sicherung`, sobald der Vergleich passt. Sonst kommt die Kopie mit dem nächsten Commit ins Repository.
- Findet Claude Code deine neue Notiz, arbeiten Obsidian und Claude Code auf denselben Dateien, und der Vault ist richtig eingebunden.

### Die Vorlage Second Brain Vault

[Zur Folie „Second Brain Vault“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_46)

Ein **Second Brain** ist eine persönliche, digitale Wissenssammlung, in der du Notizen, Ideen und Quellen so ablegst und verknüpfst, dass du sie später wiederfindest und weiterverwendest. Du legst dort neben dem Dienstplan-Projekt etwa deine Notizen zu Dienstvereinbarungen und Besprechungen ab. Im nächsten Jahr findest du sie wieder. Eine solche Sammlung wächst über ein einzelnes Projekt hinaus.

Der Second Brain Vault ist eine Vorlage dafür, ein Obsidian-Vault, den du gemeinsam mit AI Agents (z. B. Claude Code) pflegst. Eine Vorlage ist ein fertiger Aufbau, den du übernimmst und an dich anpasst.

Schriftliche Regeln legen fest, wo Wissen hingehört und wie es sich ändern darf. Die Agents schlagen vor, du entscheidest, was gilt. Eine Regel kann etwa sagen, dass Notizen zu Dienstvereinbarungen in einen bestimmten Ordner gehören.

Er passt für eine Person oder ein Team, mit einem oder mehreren Projekten, und lässt sich verkleinern. Jedes Projekt behält sein Wissen im eigenen `knowledge/`-Ordner. Dein Projekt-Vault ist also schon die kleinste Form eines solchen Systems. Wächst er über ein Projekt hinaus, zeigt die Vorlage, welche Regeln und Orte du ergänzen kannst.

### Ein Wissensdokument im Vault

[Zur Folie „Wissensdokument im Vault“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_54)

Ein Wissensdokument im Vault sieht etwa so aus:

```markdown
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

Das Dokument hat fünf Teile, den Kopf in YAML, die Tags, den sprechenden Titel, den Fließtext und die Relationen. Auf der Folie heißt der Kopf *Header*.

Der Header steht ganz oben zwischen zwei Zeilen aus drei Strichen. Er hält in YAML fest, was für ein Dokument das ist, etwa Typ, Status und Datum. YAML ist ein einfaches Textformat für Angaben der Form `name: wert`. Im Beispiel sagt der Kopf, dass das Dokument ein Wissensdokument ist, im Entwurf steht und am 26. November 2026 zuletzt geändert wurde. Obsidian nennt diese Angaben *Properties*.

Tags ordnen das Dokument Themen zu. Wenige feste Tags helfen beim Wiederfinden mehr als viele freie. Mit vielen freien Tags entstehen leicht Varianten wie `dienstplan` und `dienstplaene` nebeneinander. Dann findest du mit dem einen Tag nur die Hälfte der Dokumente.

Über Header und Tags lässt sich der Vault filtern und durchsuchen, von dir in Obsidian und von Claude Code. Du kannst dir zum Beispiel alle Dokumente mit dem Status `draft` anzeigen lassen.

Der Fließtext darunter bleibt, wie er war. Jede Datei behandelt ein Thema. Der sprechende Titel sagt, welches Thema das ist, im Beispiel „Agent Governance“.

Eine Relation ist eine Beziehung zwischen zwei Dokumenten. Relationen entstehen durch Links, überall dort, wo das Dokument ein anderes nennt. Ein Dokument zu den Ruhezeiten verlinkt etwa `data.md` und die Notiz zur Dienstvereinbarung. In der Ansicht „Backlinks“ zeigt Obsidian dir auch, welche Dokumente auf dieses verweisen.

### Aufbau des Vaults

[Zur Folie „Aufbau des Vaults“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_65)

Der Vault deines Projekts ist der Ordner `knowledge/` selbst. Ein solcher Aufbau sieht etwa so aus:

```
knowledge/
├── index.md
├── active-work.md
├── plan.md
├── journal.md
├── specification.md, data.md, …
├── quellen/
├── notizen/, vorlagen/
└── .obsidian/
```

Eine **Map of Content** (MOC) ist eine Notiz, die Links auf verwandte Notizen ordnet und beim Navigieren hilft. In deinem Projekt ist die Startseite die MOC, mit einer Zeile Erläuterung je Link. Die Startseite ist `index.md`. Eine Zeile darin lautet etwa „data.md, wie die Dienstplanliste aufgebaut ist“.

Für Agents ist die MOC ein Wegweiser. Das Context Window fasst einen größeren Vault nicht vollständig, der Agent startet an einem Einstiegspunkt und folgt den Links. Der Agent liest also zuerst `index.md` und von dort die verlinkten Dokumente, die zur Aufgabe gehören.

In `active-work.md` steht der Stand der Arbeit, in `plan.md` der Plan und in `journal.md` der Verlauf. Wer nach einer Pause oder in einer neuen Session weitermacht, findet dort den Überblick. Ohne diese Dateien stünde er in einer neuen Session nicht im Context Window. Die Dokumente zu Anforderungen und Daten stehen auf der obersten Ebene. Quellen, eigene Notizen und Vorlagen liegen in eigenen Ordnern.

Obsidian und Claude Code arbeiten auf denselben Dateien. Den Ordner `.obsidian/` legt der Agent einmal an, danach gehört er Obsidian. Darin stehen die Einstellungen des Vaults, etwa Tastenkürzel, Designs und Plugins.

Markdown-Links funktionieren in Obsidian, auf GitHub und für Claude Code. Die Links in deinem Vault sind deshalb Markdown-Links mit relativem Pfad. Ein relativer Pfad beschreibt den Weg zu einer Datei vom aktuellen Dokument aus, etwa `notizen/dienstvereinbarung.md`.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Anthropic (2026): Run agents in parallel. https://code.claude.com/docs/en/agents
- Anthropic (2026): Orchestrate teams of Claude Code sessions. https://code.claude.com/docs/en/agent-teams
- Anthropic (2026): Orchestrate subagents at scale with dynamic workflows. https://code.claude.com/docs/en/workflows
- Anthropic (2026): How Claude remembers your project. https://code.claude.com/docs/en/memory
- Anthropic (2026): Claude Code, Überblick. https://code.claude.com/docs/de/overview
- Ango, Steph (o. J.): How Steph Ango uses Obsidian. https://stephango.com/vault
- Hugging Face (o. J.): Introduction to Model Context Protocol (MCP). https://huggingface.co/learn/mcp-course/unit1/introduction
- Jones, William et al. (2017): Personal Information Management. https://doi.org/10.1081/E-ELIS4-120053695
- Kuster, Jürg et al. (2022): Handbuch Projektmanagement. Agil, Klassisch, Hybrid. https://doi.org/10.1007/978-3-662-65473-6
- Obsidian (o. J.): Obsidian. https://obsidian.md
- OpenAI (o. J.): Memories. https://learn.chatgpt.com/docs/customization/memories
- Russell, Stuart und Peter Norvig (2020): Artificial Intelligence. A Modern Approach. 4. Aufl. https://aima.cs.berkeley.edu
- Second Brain Vault (o. J.): Website und Repository. https://chpollin.github.io/second-brain-vault und https://github.com/chpollin/second-brain-vault
- o. A. (o. J.): Skills vs MCP vs RAG vs Memory. What AI Agents Need to Know (Video). https://youtu.be/X4FVEEegCbk
- Woodlock, Don (o. J.): What is RAG? (Retrieval Augmented Generation) (Video). https://youtu.be/u47GtXwePms
- Woodlock, Don (o. J.): How to set up RAG. Retrieval Augmented Generation (demo) (Video). https://youtu.be/P8tOjiYEFqU
- o. A. (2026): Wissens- und Projektmanagement mit Obsidian und Claude Code. Einführung (Video). https://youtu.be/31Y6uRLnkQA

[^k9-1]: Anthropic (2026): Orchestrate teams of Claude Code sessions.

[^k9-2]: Anthropic (2026): Orchestrate subagents at scale with dynamic workflows.

[^k9-3]: Anthropic (2026): How Claude remembers your project.
