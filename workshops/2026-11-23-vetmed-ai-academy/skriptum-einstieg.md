---
title: "Agentic Engineering für Hochschulen. Skriptum, Einstieg"
created: 2026-12-02
language: de
status: draft
---

# Agentic Engineering für Hochschulen. Skriptum

## Einstieg

Dieses Skriptum zeigt dir, wie du an deiner Hochschule eine Aufgabe aus deiner eigenen Arbeit mit einem AI Agent umsetzt. Es ist für alle geschrieben, die die Schulung „Agentic Engineering für Hochschulen“ besucht haben und nachlesen wollen. Es ist ebenso für Kolleginnen und Kollegen geschrieben, die nicht dabei waren und die Schritte selbst nachgehen wollen. Programmiererfahrung brauchst du nicht.

Der AI Agent, mit dem du arbeitest, ist Claude Code. Ein AI Agent ist ein System, in dem ein Large Language Model (LLM) die nächsten Schritte plant und Werkzeuge nutzt, um ein vorgegebenes Ziel zu verfolgen. Ein Werkzeug liest zum Beispiel eine Datei oder schreibt sie. Unterwegs lernst du, wie ein LLM Text erzeugt, wie du einem Agent Grenzen setzt, wie du prüfst, was er baut, und wie du festhältst, was du über deine Aufgabe weißt. Das Skriptum hat seinen Zweck erfüllt, wenn du deine echten Daten in etwas verwandelt hast, das deine Anforderungen tatsächlich erfüllt.

### Wie du das Skriptum liest

Jeder Abschnitt gehört zu genau einer Folie des Foliensatzes. Die Zeile „Zur Folie“ unter der Überschrift führt direkt zu ihr. Die zentralen Sätze der Folie stehen wörtlich als eingerücktes Zitat im Text. Darunter erklärt das Skriptum sie in kurzen Sätzen und mit einem Beispiel. Hands-ons sind nummerierte Schritte. Ihre Prompts stehen im Wortlaut in eigenen Kästen, damit du sie kopieren kannst. Danach folgt, was du prüfst.

In den Fußnoten stehen Quellen, Einschränkungen und Querverweise. Dort steht auch, was nur in der Schulung galt. Den Haupttext kannst du lesen, ohne den Fußnoten zu folgen. Fachbegriffe werden dort erklärt, wo du sie zum ersten Mal brauchst. Das Glossar im Anhang fasst sie zusammen.

Ein Beispiel zieht sich durch das ganze Skriptum. Eine Mitarbeiterin der Verwaltung führt den Dienstplan ihrer Abteilung in einer Excel-Liste und möchte daraus eine Übersicht im Browser haben. Sie beschreibt Liste und Zweck, Claude Code baut die Übersicht, und sie prüft an ihrer Liste, ob die Übersicht stimmt. Wo eine Folie ein eigenes Beispiel hat, folgt das Skriptum der Folie.

Die Arbeit gelingt am besten mit drei Gewohnheiten.[^k0-1]

- Schreib auf, was du über deine Aufgabe und deine Daten weißt, bevor der Agent baut. Fehlt dir dazu noch etwas, etwa wie die Dienstvereinbarung Ruhezeiten regelt, klärst du es zuerst und hältst es in einem Wissensdokument fest.
- Arbeite in kleinen Schritten und sichere jeden Stand, der funktioniert. So behältst du den Überblick und kannst jederzeit zu einem guten Stand zurückkehren.
- Prüf an deinen eigenen Daten, ob das Ergebnis stimmt. Eine Übersicht, die ordentlich aussieht, zeigt noch nicht, dass jeder Dienst aus der Liste richtig darin steht.

### Beispieldaten und echte Daten

Bis zum Kapitel „Mit echten Daten arbeiten“ liegen in deinem Arbeitsordner nur Beispieldaten oder erfundene Daten. Alles, was Claude Code liest, geht an den Anbieter des LLM. Auch die Sperren des Arbeitsordners haben Grenzen.[^k0-2] Für die Entwicklung reicht eine Liste mit erfundenen Namen und Diensten. Echte Daten kommen erst in diesem späteren Kapitel hinzu. Auch dann liegen sie in einem eigenen Produktivordner, den Claude Code nie öffnet.

### Die neun Kapitel

1. „Einrichten und absichern“ startet Claude Code, sichert deinen Arbeitsordner ab und erklärt AI Governance, AI Harness und Permission Modes.
2. „Der eigene Anwendungsfall“ lässt Claude deinen Use Case erklären und hält das Gelernte in Wissensdokumenten fest.
3. „LLMs verstehen“ erklärt, wie ein LLM Text erzeugt, was das Context Window ist, was die Nutzung kostet und wo LLMs scheitern.
4. „Mit dem Agent arbeiten“ behandelt Prompting, Agentic Engineering, Promptotyping, User Stories, den Projektordner, Subagents, Tool Use und die CLAUDE.md.
5. „Grenzen setzen und Abläufe festhalten“ zeigt Computer Use, technische Grenzen, Skills und den Unterschied zwischen Vibe Coding und Agentic Engineering.
6. „Prüfen und dokumentieren“ führt in Tests, Datenprüfung und Abnahmetest ein, erklärt die Bausteine einer Webanwendung und die README.
7. „Versionieren“ erklärt Git, GitHub und GitHub Desktop, eine Aufräumrunde im Projekt und Issues.
8. „Mit echten Daten arbeiten“ trennt Entwicklung und Produktivsystem und führt eine Testrunde mit echten Daten durch.
9. „Wissen organisieren“ zeigt Agent Teams, MCP, RAG und Memory und macht aus deinem Projektwissen einen Vault in Obsidian.

Der Anhang bietet weiterführendes Material, drei lokale Workflows für vertrauliche Daten, einen Ausblick auf die Entwicklung der LLMs und das Glossar.

### Kapitel und Schulungstage

Wer die fünftägige Schulungswoche besucht hat, findet die Tage so wieder. Die Kapitel 1 bis 3 entsprechen dem ersten Tag, Kapitel 4 dem zweiten, die Kapitel 5 und 6 dem dritten, Kapitel 7 dem vierten und die Kapitel 8 und 9 dem fünften Tag.

[^k0-1]: Die drei Gewohnheiten gehen auf die Beobachtung zurück, wo die Arbeit in der Schulung am meisten Zeit gekostet hat. Das war dort, wo der Überblick über die vielen kleinen Schritte verloren ging, und dort, wo Fachwissen zur eigenen Aufgabe erst aufgebaut werden musste. Nach der Schulung arbeiten die Teilnehmenden allein an ihrem Projekt weiter und sind dabei Teil einer Gemeinschaft von Kolleginnen und Kollegen, die dieselbe Arbeitsweise gelernt haben. Die Materialien im Abschnitt „Wo du alles findest“ werden laufend gepflegt und erweitert.

[^k0-2]: Welche Grenzen das sind, steht im Abschnitt „Entwicklung und Produktivsystem“.
