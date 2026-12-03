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

Jeder Abschnitt gehört zu einer Folie, ein Klick auf seine Überschrift führt zu ihr. Die zentralen Sätze der Folie stehen wörtlich im Text, die Prompts der Hands-ons stehen in Kästen zum Kopieren, und die Begriffe des Glossars sind dort fett, wo sie erklärt werden. Als Beispiel dient durchgehend eine Mitarbeiterin der Verwaltung, die den Dienstplan ihrer Abteilung in einer Excel-Liste führt und daraus eine Übersicht im Browser haben möchte.

Die Arbeit gelingt am besten mit diesen Gewohnheiten:

- Schreib auf, was du über deine Aufgabe und deine Daten weißt, bevor der Agent baut. Am Anfang genügt ein **One-Pager**, ein kurzer Text von höchstens einer Seite, der sagt, für wen das Werkzeug ist, mit welchen Daten es arbeitet und was ein erstes brauchbares Ergebnis wäre. Fehlt dir noch etwas, etwa wie die Dienstvereinbarung Ruhezeiten regelt, klärst du es zuerst.
- Arbeite in kleinen Schritten und sichere jeden Stand, der funktioniert, etwa als Kopie des Ordners mit dem Datum im Namen. So kannst du zu einem guten Stand zurückkehren.
- Prüf an deinen eigenen Daten, ob das Ergebnis stimmt. Eine Übersicht, die ordentlich aussieht, zeigt noch nicht, dass jeder Dienst aus der Liste richtig darin steht.

### Beispieldaten und echte Daten

Solange du entwickelst, liegen in deinem Arbeitsordner nur erfundene Daten oder Daten, die bereits sicher veröffentlicht sind, etwa die Kennzahlen der Wissensbilanz, die deine Hochschule auf ihrer Website zugänglich macht. Bei veröffentlichten Daten prüfst du vorher, ob Lizenz und Nutzungsrechte die Arbeit damit erlauben, und fragst im Zweifel bei der zuständigen Stelle nach.[^e-1] Alles, was Claude Code liest, geht an den Anbieter des LLM, und auch technische Sperren schützen nicht lückenlos. Für den Dienstplan reicht deshalb eine Liste mit erfundenen Namen und Diensten. Echte Daten, die nicht veröffentlicht sind, kommen erst hinzu, wenn du das fertige Werkzeug mit ihnen erprobst, und auch dann liegen sie in einem eigenen Ordner, in dem Claude Code nicht arbeitet.

[^e-1]: Ich bin kein Jurist. Rechtliche Fragen zu Daten, Lizenzen und Datenschutz klärst du mit der Rechtsabteilung oder der Datenschutzstelle deiner Hochschule.

[[INHALT]]
