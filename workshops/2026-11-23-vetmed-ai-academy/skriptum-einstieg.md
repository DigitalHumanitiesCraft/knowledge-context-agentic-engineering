---
title: "Agentic Engineering für Hochschulen. Skriptum, Einstieg"
created: 2026-12-02
language: de
status: draft
---

# AI Academy 2026. Skriptum

## Einstieg

Dieses Skriptum zeigt dir, wie du an deiner Hochschule eine Aufgabe aus deiner eigenen Arbeit mit einem AI Agent umsetzt. Es ist für Leserinnen und Leser ohne Programmiererfahrung geschrieben, die die AI Academy 2026 besucht haben oder die Schritte selbst nachgehen wollen.

Das Werkzeug dafür ist Claude Code, ein AI Harness von Anthropic. Ein AI Harness ist die Software zwischen einem **Large Language Model (LLM)** und seiner Umgebung. Ein LLM ist ein KI-Modell, das an sehr vielen Texten trainiert wurde und Text erzeugt, indem es fortsetzt, wie ein Text wahrscheinlich weitergeht. Es ist die Technik hinter Chatbots wie ChatGPT oder Claude. Der Harness gibt dem LLM Kontext und Werkzeuge, führt die Aktionen aus, die es anfordert, und legt ihm die Ergebnisse wieder vor, bis die Aufgabe erledigt ist. Ein Werkzeug liest zum Beispiel eine Datei oder schreibt sie. In Claude Code arbeitet das LLM als AI Agent. Ein **AI Agent** ist ein System, in dem ein LLM für ein vorgegebenes Ziel Schritt für Schritt die nächste Aktion auswählt und dafür Werkzeuge nutzt. Am Ende deiner Arbeit steht eine Anwendung, die mit deinen echten Daten funktioniert und deine Anforderungen erfüllt.

### Wie du das Skriptum liest

Jeder Abschnitt gehört zu einer Folie, der Link „Folie ↗“ neben der Überschrift führt zu ihr. Die zentralen Sätze der Folie stehen wörtlich im Text, die Prompts der Hands-ons stehen in Kästen zum Kopieren, und die Begriffe des Glossars sind dort fett, wo sie erklärt werden. Als Beispiel dient durchgehend eine Mitarbeiterin der Verwaltung, die den Dienstplan ihrer Abteilung in einer Excel-Liste führt und daraus eine Übersicht im Browser haben möchte.

Die Arbeit gelingt am besten mit diesen Gewohnheiten:

- Schreib auf, was du über deine Aufgabe und deine Daten weißt, bevor der Agent baut. Ein **Wissensdokument** ist die Textdatei, in der das steht. Fehlt dir noch etwas, etwa wie die Dienstvereinbarung Ruhezeiten regelt, klärst du es zuerst.
- Arbeite in kleinen Schritten und sichere jeden Stand, der funktioniert, etwa als Kopie des Ordners mit dem Datum im Namen. So kannst du zu einem guten Stand zurückkehren.
- Prüf an deinen eigenen Daten, ob das Ergebnis stimmt. Eine Übersicht, die ordentlich aussieht, zeigt noch nicht, dass jeder Dienst aus der Liste richtig darin steht.

### Beispieldaten und echte Daten

Solange du entwickelst, liegen in deinem Arbeitsordner nur Beispieldaten oder erfundene Daten. Alles, was Claude Code liest, geht an den Anbieter des LLM, und auch die Sperren des Arbeitsordners schützen nicht lückenlos. Für die Entwicklung reicht eine Liste mit erfundenen Namen und Diensten. Echte Daten kommen erst hinzu, wenn du das Werkzeug mit ihnen erprobst. Auch dann bleiben sie in einem eigenen Produktivordner außerhalb jedes Ordners, in dem Claude Code arbeitet.

[[INHALT]]
