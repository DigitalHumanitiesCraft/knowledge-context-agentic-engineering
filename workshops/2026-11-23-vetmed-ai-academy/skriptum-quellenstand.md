---
title: "Quellenstand des Skriptums AI Academy 2026"
workshop: 2026-11-23-vetmed-ai-academy
created: 2026-12-02
language: de
authors: [Christopher Pollin]
generated-with: Claude Code (Claude Fable 5.2)
status: draft
---

# Quellenstand des Skriptums AI Academy 2026

Dieses Blatt hält fest, welche Quellen der Folien für das Skriptum nicht im Volltext gelesen wurden und welche Aussagen über Software nicht an der Dokumentation oder am laufenden Programm geprüft sind. Es stammt aus den Berichten der vier Schreibdurchgänge vom 2. Dezember 2026. Im Skriptum selbst steht davon nichts, dort stehen Fußnoten nur bei Quellen, die im Volltext gelesen wurden.

## Im Volltext gelesen

- Anthropic, „Get started with Claude Code in the cloud“ (Schnellstart-Seite der Dokumentation), gelesen am 2. Dezember 2026. Darauf beruhen die Schritte zum Start einer Cloud-Session im Abschnitt „Claude Code starten“.
- Die Dokumentationsseiten „Use Claude Code in the cloud“ und „Use Claude Code Desktop“, Stand Dezember 2026.

Weitere Seiten der Dokumentation von Anthropic wurden nur in Teilen gelesen. Welche Aussage auf welcher Seite beruht, zeigen die Fußnoten der Kapitel.

## Prüfung an der Dokumentation von Claude Code am 2. Dezember 2026

Ein Lesedurchgang hat die Aussagen des Skriptums über Claude Code an der Dokumentation geprüft. Die geprüften Aussagen stehen in `skriptum-auftrag-kuerzung.md`, der Kürzungsdurchgang hat die Kapitel daran angeglichen.

Im Volltext gelesen wurden die Seiten „Configure permissions“, „How Claude remembers your project“, „Settings files and precedence“, „Explore the context window“, „Checkpointing“, „Orchestrate teams of Claude Code sessions“, „Orchestrate subagents at scale with dynamic workflows“ und die Seite zu Computer Use in der Kommandozeile. Nur auf diese Seiten setzt das Skriptum Fußnoten.

In Teilen gelesen wurden die Seiten zu den Permission Modes, zu Hooks, die Übersicht der Einstellungen, die Seiten zu Sandboxing, zur Wahl des LLM, zu Subagents, zur Desktop App und die Seite der API zum Werkzeug Computer Use. Aussagen, die nur auf ihnen beruhen, stehen im Skriptum ohne Fußnote.

Offen geblieben ist, was beim Umbenennen der `settings.json` in der laufenden Session geschieht, und wo Claude Code Bildschirmbilder von Computer Use speichert. Zu beidem sagt die Dokumentation von Claude Code nichts Ausdrückliches.

## Quellen der Folien, die nicht gelesen wurden

Diese Titel stehen auf den Folien und im Skriptum nur als Leseliste unter „Quellen und Weiterführendes“. Keine Aussage des Skriptums wird mit ihnen belegt.

- IEEE SA
- IBM Technology
- Liu
- NIST
- Zhong und Zhu
- Wu et al.
- Dell’Acqua et al.
- Gans
- Summerfield
- Hong et al.
- Vaswani et al.
- Schulhoff et al.
- Sapkota et al.
- Xu
- Karpathy
- Russell und Norvig
- Jones
- Kuster
- Auer
- Chacon und Straub
- Microsoft, Dokumentation zu SO_REUSEADDR
- Python, Dokumentation zu `http.server`

## Aussagen über Software, die nicht geprüft sind

Die folgenden Aussagen stehen im Skriptum so, wie die Folien oder die Übungen der Woche sie nahelegen. Eine Prüfung an der Dokumentation oder in einer echten Session steht aus.

- Claude Code in VS Code liest ohne weitere Einstellungen auch Dateien außerhalb des geöffneten Ordners. Auf dieser Aussage beruht die Begründung für Hands-on 0.
- Eine Session beginnt im Permission Mode Auto, und die Namen der Modi lauten wie im Skriptum.
- Der Hook des Startordners greift unter macOS nicht. Ein geprüfter Hook für macOS liegt nicht vor.
- Die Reihenfolge, in der Einstellungen nach der Installation eines Skills neu geladen werden.
- Das Verhalten von `/compact`.
- Die Angaben zu Caching und zu Gebühren für Werkzeuge.
- Die Sperre von MCP-Konnektoren im Startordner.
- Der Weg zu den Daten im Browser (lokaler Webserver, Auswahl der Datei, Laden mit `fetch`) und der feste Port.
- Die Beschriftungen in GitHub Desktop.
- Das Verhalten der Skills im Anhang.

## Stellen, an denen die Folie nicht erkennbar war

- Auf der Folie zur Ordnerstruktur sind Teile farbig (Petrol) hervorgehoben. Welche Teile das sind, lässt der Folienexport nicht erkennen. Das Skriptum nennt die Farbe deshalb nicht.

## Offen

Die Übungen der Schulung sind in einer echten Session von Claude Code noch nicht vollständig nachgestellt. Der Abgleich mit dem Foliensatz der Schulung einschließlich seiner Bilder steht aus und folgt, sobald der Autor weitere Abschnitte abgenommen hat.
