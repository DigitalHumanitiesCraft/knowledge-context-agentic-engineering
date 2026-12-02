---
title: "Agentic Engineering für Hochschulen. Skriptum, Einstieg"
created: 2026-12-02
language: de
status: draft
---

# Agentic Engineering für Hochschulen. Skriptum

## Einstieg

Dieses Skriptum zeigt dir, wie du an deiner Hochschule eine Aufgabe aus deiner eigenen Arbeit mit einem AI Agent umsetzt. Es ist für alle geschrieben, die die Schulung „Agentic Engineering für Hochschulen“ besucht haben und nachlesen wollen. Es ist ebenso für Kolleginnen und Kollegen geschrieben, die nicht dabei waren und die Schritte selbst nachgehen wollen. Programmiererfahrung brauchst du nicht.

Du arbeitest mit Claude Code. In diesem Programm arbeitet ein Large Language Model (LLM) als AI Agent. Ein AI Agent ist ein System, in dem ein LLM die nächsten Schritte plant und Werkzeuge nutzt, um ein vorgegebenes Ziel zu verfolgen. Ein Werkzeug liest zum Beispiel eine Datei oder schreibt sie. Unterwegs lernst du, wie ein LLM Text erzeugt, wie du einem Agent Grenzen setzt, wie du prüfst, was er baut, und wie du festhältst, was du über deine Aufgabe weißt. Das Skriptum hat seinen Zweck erfüllt, wenn aus deinen echten Daten ein Werkzeug entstanden ist, das deine Anforderungen erfüllt.

Videos des Autors zu diesen Themen findest du auf dem YouTube-Kanal „Digital Humanities Craft“ unter https://www.youtube.com/@DigitalHumanitiesCraft.

### Wie du das Skriptum liest

Jeder Abschnitt gehört zu genau einer Folie des Foliensatzes. Die Zeile „Zur Folie“ unter der Überschrift führt direkt zu ihr. Die zentralen Sätze der Folie stehen wörtlich als eingerücktes Zitat im Text. Darunter erklärt das Skriptum sie in kurzen Sätzen und mit einem Beispiel. Hands-ons sind nummerierte Schritte. Ein Prompt ist die Anweisung, die du Claude als Text eingibst. Die Prompts der Hands-ons stehen im Wortlaut in eigenen Kästen, damit du sie kopieren kannst. Danach folgt, was du prüfst.

In den Fußnoten stehen Quellen und Einschränkungen, die du zum richtigen Handeln brauchst. Den Haupttext kannst du lesen, ohne den Fußnoten zu folgen. Fachbegriffe werden dort erklärt, wo du sie zum ersten Mal brauchst.

Ein Beispiel zieht sich durch das ganze Skriptum. Eine Mitarbeiterin der Verwaltung führt den Dienstplan ihrer Abteilung in einer Excel-Liste und möchte daraus eine Übersicht im Browser haben. Sie beschreibt Liste und Zweck, Claude Code baut die Übersicht, und sie prüft an ihrer Liste, ob die Übersicht stimmt. Wo eine Folie ein eigenes Beispiel hat, folgt das Skriptum der Folie.

Die Arbeit gelingt am besten mit drei Gewohnheiten.

- Schreib auf, was du über deine Aufgabe und deine Daten weißt, bevor der Agent baut. Fehlt dir dazu noch etwas, etwa wie die Dienstvereinbarung Ruhezeiten regelt, klärst du es zuerst und hältst es in einem Wissensdokument fest, einer Datei mit dem Wissen zu deinem Projekt.
- Arbeite in kleinen Schritten und sichere jeden Stand, der funktioniert. So behältst du den Überblick und kannst jederzeit zu einem guten Stand zurückkehren.
- Prüf an deinen eigenen Daten, ob das Ergebnis stimmt. Eine Übersicht, die ordentlich aussieht, zeigt noch nicht, dass jeder Dienst aus der Liste richtig darin steht.

### Beispieldaten und echte Daten

Solange du entwickelst, liegen in deinem Arbeitsordner nur Beispieldaten oder erfundene Daten. Alles, was Claude Code liest, geht an den Anbieter des LLM, und auch die Sperren des Arbeitsordners schützen nicht lückenlos. Für die Entwicklung reicht eine Liste mit erfundenen Namen und Diensten. Echte Daten kommen erst hinzu, wenn du das Werkzeug mit ihnen erprobst. Auch dann liegen sie in einem eigenen Produktivordner, den Claude Code nie öffnet.

[[INHALT]]
