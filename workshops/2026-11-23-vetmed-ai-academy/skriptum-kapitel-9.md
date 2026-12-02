---
title: "Agentic Engineering für Hochschulen. Skriptum, Kapitel 9"
created: 2026-12-02
language: de
status: draft
---

## 9. Wissen organisieren

Nach diesem Kapitel kennst du drei Wege, auf denen ein AI Agent über seine eigene Session hinausreicht. Er verteilt Arbeit auf weitere Agents, er wird an andere Programme angeschlossen, oder er merkt sich etwas für die nächste Session. Außerdem hast du aus deinem Ordner `knowledge/` einen Vault in Obsidian gemacht. Darin liest du dein Projektwissen und führst es selbst weiter.

### Agent Teams und Workflows

[Zur Folie „Subagents“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_184)

Hier lernst du drei Formen kennen, in denen Claude Code Arbeit auf mehrere Agents verteilt. Sie unterscheiden sich darin, wer unterwegs entscheidet, wie es weitergeht.[^k9-1]

#### Subagents

> Ein Hauptagent gibt Teilaufgaben an Helfer ab und entscheidet nach jedem Ergebnis, was als Nächstes passiert. Die Helfer arbeiten mit eigenem Context Window und kennen nur ihren Auftrag.

Die Helfer der Folie sind Subagents.[^k9-2] Subagents kennst du aus dem Abschnitt „Subagents“ und aus dem Abschnitt „Hands-on 2: Webrecherche zu deinem Use Case“. Dort hat Claude die Webrecherche auf zwei Subagents verteilt. Der Agent, der die Aufgaben vergibt, heißt Hauptagent. Er entscheidet nach jedem Ergebnis, was als Nächstes passiert.

Jeder Subagent kennt nur seinen Auftrag. Er gibt am Ende eine Zusammenfassung zurück. So füllt sein Lesen das Context Window des Hauptagenten nicht. Für die Dienstplan-Übersicht kann ein Subagent zum Beispiel die Beispieldaten mit `data.md` abgleichen. Der Hauptagent arbeitet in der Zeit an der Seite weiter.

#### Agent Teams

> Ein Team Lead verteilt die Arbeit an eigenständige Sessions, die sich über eine gemeinsame Aufgabenliste und direkte Nachrichten selbst abstimmen.

Eine Session ist eine einzelne Unterhaltung mit Claude Code. Sie hat ihr eigenes Context Window. Ein Agent Team besteht aus einer Session als Team Lead und weiteren eigenständigen Sessions. Die Teammitglieder stimmen sich untereinander ab. Bei Subagents läuft dagegen jede Abstimmung über den Hauptagenten.

Ein Beispiel ist die fertige Dienstplan-Übersicht. Drei Teammitglieder prüfen sie, eines aus Sicht der Abteilungsleitung, eines aus Sicht der Beschäftigten und eines aus Sicht des Datenschutzes. Danach stellen sie ihre Befunde gegenseitig infrage.

> Das eignet sich für Review aus mehreren Blickwinkeln und konkurrierende Hypothesen. Die Funktion ist experimentell.

Konkurrierende Hypothesen gibt es etwa bei einer Fehlersuche. Jedes Teammitglied verfolgt dann eine andere Vermutung über die Ursache. Die Funktion ist außerdem standardmäßig ausgeschaltet. Jedes Teammitglied verbraucht außerdem Tokens wie eine eigene Session.[^k9-3]

#### Dynamic Workflows

> Claude schreibt ein Skript, das den Ablauf vorab festlegt und viele Subagents steuert. Unterwegs entscheidet kein Agent mehr.

Ein Skript ist eine Datei mit Befehlen, die der Computer der Reihe nach ausführt. Bei einem Dynamic Workflow steht der ganze Ablauf in diesem Skript, bevor die Arbeit beginnt. Ein Beispiel sind alle Dienstanweisungen der Abteilung. Jede soll einzeln nach Regeln für den Dienstplan durchsucht werden, und danach werden die Funde gegeneinander abgeglichen. Das Skript legt diese Schritte fest. Workflows brauchst du für Aufgaben, die mehr Agents verlangen, als eine Unterhaltung Schritt für Schritt koordinieren kann.

> Mit dem Schalter Ultracode plant Claude für jede größere Aufgabe selbst einen Workflow.

Den Schalter Ultracode schaltest du mit `/effort ultracode` ein. Das verbraucht mehr Tokens und erschöpft dein Nutzungskontingent schneller.[^k9-4]

Für alle drei Formen gilt, was du über Daten weißt. Jeder Agent liest, was du ihm gibst, und es geht an den Anbieter des LLM.[^k9-5]

### Model Context Protocol (MCP)

[Zur Folie „Model Context Protocol (MCP)“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_199)

Ein LLM kennt nur, was in seinem Context Window liegt. Von einem Aufruf zum nächsten behält es nichts. Hier lernst du drei Wege kennen, auf denen ein Agent darüber hinaus an Fähigkeiten und Wissen kommt, nämlich MCP, RAG und Memory.[^k9-6]

#### MCP

> MCP ist ein offener Standard, über den ein LLM an andere Programme und Datenquellen angeschlossen wird, etwa Datenbanken, Dateien oder einen Kalender.

Ein offener Standard ist eine öffentlich beschriebene Regel, nach der verschiedene Programme zusammenarbeiten können. Über MCP wird ein AI Agent an ein anderes Programm angeschlossen. Läge der Dienstplan in einem gemeinsamen Kalender, könnte ein MCP-Server für diesen Kalender Claude die Einträge lesen lassen. Du müsstest dann keine Liste exportieren. Den Begriff brauchst du, um zu entscheiden, welche Dienste ein Agent erreichen darf.

> Ein MCP-Server bietet drei Arten von Fähigkeiten an.

- Tools sind Funktionen, die das LLM anfordert, etwa eine Berechnung oder ein neuer Kalendereintrag. Ausgeführt werden sie vom Harness über den MCP-Server.[^k9-7]
- Resources liefern Inhalte, die die Anwendung dem LLM als Kontext gibt, etwa eine Dokumentation.
- Prompts sind Vorlagen, die Nutzende ausdrücklich aufrufen, etwa Stilregeln für Code. Anwendungen bieten sie oft als Slash Command an.

In deinem Startordner aus dem Abschnitt „Hands-on 0: Arbeitsordner anlegen und absichern“ sind alle MCP-Werkzeuge gesperrt (`mcp__*` unter `deny`). Einen Konnektor freizugeben ist eine Entscheidung über Zugriff im Sinne der AI Governance. Der Agent erreicht darüber Kalender, Mail oder Datenbanken.

#### Retrieval-Augmented Generation (RAG)

> RAG gibt einem LLM Zugriff auf eigene Dokumente, etwa Word-, PowerPoint- oder Excel-Dateien, die einmal aufbereitet und in einem Suchspeicher abgelegt werden.

Mit RAG sucht ein System zu einer Frage passende Abschnitte aus deinen eigenen Dokumenten heraus. Fragst du etwa, wie viele Nachtdienste in Folge eine Dienstvereinbarung erlaubt, findet das System den passenden Absatz. Das LLM antwortet dann mit Verweis darauf.

> Bei einer Frage findet das System passende Textabschnitte (Retrieval), ergänzt damit den Prompt (Augmentation), und das LLM erzeugt daraus die Antwort samt Quellen (Generation).

Der Name beschreibt also drei Schritte. Das System sucht, es ergänzt den Prompt mit dem Gefundenen, und das LLM schreibt die Antwort.

> Wie gut die Dokumente aufbereitet sind, bestimmt, wie gut die Antworten werden.

Mit diesem Satz schätzt du ein, wovon die Qualität solcher Antworten abhängt. Findet die Suche den richtigen Absatz der Dienstvereinbarung nicht, kann auch das LLM nicht richtig antworten.

#### Memory

> Memory gibt einem LLM ein „Gedächtnis“ über einzelne Gespräche hinaus. Das System speichert selbst Notizen zu Vorlieben, Korrekturen und Vorhaben, laufend oder nach Gesprächsende.

Memory sind Notizen, die das System selbst anlegt und in die nächste Session mitnimmt. Korrigierst du Claude, dass die Dienstwoche am Montag beginnt, kann es das als Notiz speichern. In der nächsten Session berücksichtigt es die Notiz. Mit dem Begriff erkennst du, woher ein Agent etwas weiß, das du ihm in dieser Session nicht gesagt hast.

> Zu Beginn lädt es ein Inhaltsverzeichnis, einzelne Notizen holt es bei Bedarf, und auf Wunsch durchsucht es frühere Gespräche. Die Notizen lassen sich einsehen, ändern und löschen.

Claude Code legt die Notizen als Markdown-Dateien in einem Ordner je Projekt ab. Mit `/memory` kannst du sie einsehen, ändern und löschen.[^k9-8]

> Memory wirkt als Kontext, sicher verhindern lässt sich etwas nur mit einem Hook.

Memory wirkt also wie die CLAUDE.md. Das LLM liest die Notizen und richtet sich meistens danach. Sicher verhindern kann es nur ein Hook, weil er außerhalb des LLM läuft. Die Notizen liegen außerdem außerhalb deines Projektordners. Wissen, das bleiben soll, gehört deshalb vermutlich besser in ein Wissensdokument, wo du es liest und prüfst.

### Obsidian

[Zur Folie „Obsidian“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_0)

Seit dem Abschnitt „Hands-on 1: Claude erklärt dir deinen Use Case“ sammelt dein Projekt sein Wissen im Ordner `knowledge/`. Je größer der Ordner wird, desto wichtiger ist, dass du und Claude darin findet, was ihr sucht. Die folgenden Abschnitte zeigen, wie du ihn mit Obsidian ordnest und pflegst.

> Digitaler Zettelkasten, um Wissen zu organisieren

Obsidian ist eine Anwendung für Notizen. Sie speichert jede Notiz als Markdown-Datei in einem Ordner auf deinem Rechner. Ein Zettelkasten ist eine Sammlung kurzer Notizen, die aufeinander verweisen.[^k9-9] Deine Notiz zum Gespräch mit der Abteilungsleitung über Wochenenddienste liegt dann als Datei neben `data.md`, und Claude Code kann sie lesen. Mit Obsidian liest, verlinkst und ergänzt du dein Projektwissen selbst, ohne Claude dafür zu brauchen.

### Wissensmodellierung

[Zur Folie „Wissensmodellierung“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_4)

Ein Ordner mit Projektwissen dient drei Aufgaben. Jede davon beschreibt ein eigenes Fachgebiet. Hier lernst du sie kennen, weil jede eine andere Frage an deinen Ordner stellt.

#### Wissensmodellierung

> Konstruktion einer Wissensbasis: Konzepte einer Domäne identifizieren, formal repräsentieren, abfragbar machen.

Eine Wissensbasis ist eine geordnete Sammlung dessen, was über ein Gebiet bekannt ist. Eine Domäne ist das Gebiet selbst, hier die Dienstplanung deiner Abteilung. Die Folie nennt für die Wissensmodellierung sieben Schritte.[^k9-10]

1. Fragen identifizieren
2. Wissen erwerben
3. Vokabular festlegen
4. Wissen kodieren
5. Instanzen beschreiben
6. Abfragen und Inferenz
7. Evaluieren

Für den Dienstplan lauten die Fragen etwa, wer an einem Tag Dienst hat und ob jede Schicht besetzt ist. Das Vokabular legt fest, was Dienst, Schicht und Vertretung heißen. Das kodierte Wissen enthält Regeln wie Ruhezeiten. Die Instanzen sind die einzelnen Einträge der Liste. Mit Abfragen und einer Prüfung am Ende zeigt sich, ob die Wissensbasis die Abteilung richtig abbildet.

#### Persönliches Informationssystem

> Umgang mit eigener Information über Formate und Orte hinweg, im Dienst von Zielen und Rollen.

Ein persönliches Informationssystem ordnet deine eigene Information. Die Folie nennt vier Tätigkeiten.[^k9-11]

- Erwerben und erstellen
- Speichern und organisieren
- Pflegen und wiederfinden
- Nutzen und verteilen

> Kernproblem: Fragmentierung

Fragmentierung heißt, dass deine Information an vielen Orten verstreut liegt. Der Dienstplan steht in Excel, Urlaubsanträge stehen in Mails und Absprachen im Kalender.

> Kernkonzept: Personal Information Collection

Eine Personal Information Collection ist eine Sammlung eigener Information, die für einen Zweck zusammengestellt ist. Dein Ordner `knowledge/` ist eine solche Sammlung für dein Projekt.

#### Projektmanagement

> Systematische Planung, Steuerung und Kontrolle von Vorhaben innerhalb definierter Rahmenbedingungen.

Ein Vorhaben durchläuft nach der Folie fünf Phasen.[^k9-12]

1. Initiierung
2. Planung
3. Durchführung
4. Überwachung und Steuerung
5. Abschluss

Dein Use Case ist ein solches Vorhaben. Sein Stand gehört deshalb an einen festen Ort.

### Agentisches Wissensmanagement

[Zur Folie „Agentisches Wissensmanagement“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_22)

Hier lernst du, wie Obsidian und Claude Code zusammen die drei Aufgaben des vorigen Abschnitts bedienen.

> Obsidian ist eine Notiz- und Wissensmanagement-Anwendung, die Notizen als Markdown-Dateien in einem lokalen Ordner speichert, dem Vault. Weil die Daten als einfache Textdateien auf dem eigenen Computer liegen, kann Claude Code sie direkt lesen und bearbeiten.

Ein Vault ist der Ordner, den Obsidian als Sammlung deiner Notizen öffnet, samt seinen Unterordnern. Im Abschnitt „Hands-on 6: Obsidian einrichten“ wird dein Ordner `knowledge/` mit `data.md`, `journal.md` und deinen Notizen zum Vault. Den Begriff brauchst du, um zu wissen, welcher Ordner für Obsidian und Claude Code gemeinsam das Projektwissen ist.

> Wissensmodellierung: Links, Tags und Ordnerhierarchien bilden Relationen, die sich an das jeweilige Fachgebiet anpassen lassen und die Claude Code beim Arbeiten nutzen kann.

Ein Link verbindet zwei Notizen. Ein Tag ist ein Schlagwort, das eine Notiz einem Thema zuordnet. Mit beidem und mit Ordnern beschreibst du, wie die Dinge deines Fachgebiets zusammenhängen. Claude Code folgt diesen Verbindungen, wenn es Wissen sucht.

> Persönliches Informationssystem: Organisation der eigenen Notizen und Forschung.

Der Vault ist der eine Ort, an dem deine Notizen und Recherchen liegen. Das ist die Antwort auf die Fragmentierung aus dem vorigen Abschnitt.

> Projektmanagement: strategisch die Organisation von Projekten, operativ die Planung und Aufgaben laufender Arbeit.

Strategisch hält der Vault fest, wie deine Projekte organisiert sind. Operativ steht darin, was als Nächstes zu tun ist.

Zusammen ergibt das agentisches Wissensmanagement. Du pflegst dein Arbeitswissen in einem Vault, und ein AI Agent liest und bearbeitet es mit dir. Schreibst du in den Vault, dass Teilzeitkräfte freitags keinen Spätdienst haben, und verlinkst die Dienstvereinbarung als Beleg, kann jede spätere Session damit arbeiten. So bleibt der Überblick über ein Projekt auch über lange Sessions und Pausen hinweg erhalten.[^k9-13]

Eine Einführung gibt das Video „Wissens- und Projektmanagement mit Obsidian und Claude Code“ unter den Quellen. Obsidian lädst du unter https://obsidian.md herunter.

### Wie Steph Ango Obsidian nutzt

[Zur Folie „How Steph Ango uses Obsidian“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_30)

Wie man einen Vault organisiert, ist eine Frage des Stils. Hier lernst du einen veröffentlichten Stil kennen und warum dein Kursprojekt davon abweicht. Der CEO von Obsidian beschreibt seine eigenen Regeln so.[^k9-14]

> - “Avoid splitting content into multiple vaults.”
> - “Avoid folders for organization.”
> - “Avoid non-standard Markdown.”
> - “Always pluralize categories and tags.”
> - “Use internal links profusely.”
> - “Use YYYY-MM-DD dates everywhere.”
> - “Use the 7-point scale for ratings.”
> - “Keep a single to-do list per week.”

Er empfiehlt also einen einzigen Vault ohne Ordner und nur Standard-Markdown. Kategorien und Tags setzt er in den Plural. Er verlinkt viel, schreibt Datumsangaben im Format Jahr-Monat-Tag, bewertet auf einer Skala mit sieben Stufen und führt eine einzige Aufgabenliste pro Woche.

Einige Regeln begründet er. Ordner meidet er, weil viele Einträge zu mehr als einem Gedankenbereich gehören. Tags setzt er in den Plural, damit er bei einem neuen Tag nie überlegen muss, wie er heißt. Über die Links verfolgt er, wie Ideen entstanden sind. Ein einheitlicher Stil nimmt ihm viele spätere Entscheidungen ab.

> Seine Empfehlungen spiegeln einen minimalistischen, linkbasierten Ansatz. Das ist ein möglicher Stil unter mehreren. Die Prinzipien sind Ausgangspunkte für eigene Entscheidungen.

Du kannst also einzelne Regeln übernehmen. Das Datumsformat lohnt sich auch für den Dienstplan. 2026-12-02 ist eindeutig und sortiert sich richtig.

> Wir nutzen trotzdem drei kleine Ordner, weil Projektwissen, Quellen und eigene Notizen verschiedene Zwecke haben.

Dein Vault im Ordner `kursprojekt` weicht hier ab. Er hat drei kleine Ordner, weil Projektwissen, Quellen und eigene Notizen verschiedenen Zwecken dienen.

### Hands-on 6: Obsidian einrichten

[Zur Folie „Hands-on 6: Obsidian einrichten“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_37)

In diesem Hands-on macht Claude aus deinem Ordner `knowledge/` einen Obsidian-Vault. Darin liest du dein Projektwissen, siehst den Stand der Arbeit und legst eigene Notizen ab. Du brauchst Obsidian auf deinem Rechner.

> Claude macht aus deinem knowledge/-Ordner einen Obsidian-Vault. Die Struktur legst du gemeinsam mit Claude fest.

Der Text deiner Dokumente bleibt dabei erhalten. Claude ergänzt nur Kopf und Links.

1. Kopiere den Ordner `knowledge` im Explorer und nenn die Kopie `knowledge-sicherung`.
2. Schick den Prompt ab.
3. Lies den Vorschlag, beantworte die Fragen und gib dein OK.
4. Starte Obsidian und klick bei „Ordner als Vault öffnen“ auf „Öffnen“. Wähl den Ordner `knowledge` und nicht `kursprojekt`, sonst behandelt Obsidian das ganze Projekt als Vault.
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

- Die Sicherungskopie aus Schritt 1 entsteht vor dem Prompt, damit du den alten Stand hast, falls beim Umbau etwas schiefgeht.
- Ist dir die vorgeschlagene Struktur zu verzweigt, um sie ohne Hilfe weiterzupflegen, sag es, bevor du dein OK gibst.
- Vergleiche zwei, drei Dokumente mit ihrer Kopie in `knowledge-sicherung`. Der Text darunter ist unverändert, neu sind nur Kopf und Links.
- Findet Claude Code deine neue Notiz, arbeiten Obsidian und Claude Code auf denselben Dateien, und der Vault ist richtig eingebunden.

### Die Vorlage Second Brain Vault

[Zur Folie „Second Brain Vault“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_46)

Hier lernst du die Vorlage kennen, an der sich das Hands-on 6 orientiert hat.

> Ein Second Brain ist eine persönliche, digitale Wissenssammlung, in der du Notizen, Ideen und Quellen so ablegst und verknüpfst, dass du sie später wiederfindest und weiterverwendest.

Die Mitarbeiterin legt dort neben dem Dienstplan-Projekt etwa ihre Notizen zu Dienstvereinbarungen und Besprechungen ab. Im nächsten Jahr findet sie sie wieder. Mit dem Begriff ordnest du deinen Projekt-Vault in eine größere Sammlung ein, die über ein einzelnes Projekt hinaus wächst.

> Der Second Brain Vault ist eine Vorlage dafür, ein Obsidian-Vault, den du gemeinsam mit AI Agents (z. B. Claude Code) pflegst.

Eine Vorlage ist ein fertiger Aufbau, den du übernimmst und an dich anpasst. Der Second Brain Vault gibt dir Aufbau und Regeln für einen Vault vor, den du zusammen mit einem Agent wie Claude Code pflegst.[^k9-15]

> Schriftliche Regeln legen fest, wo Wissen hingehört und wie es sich ändern darf.
> Die Agents schlagen vor, du entscheidest, was gilt.

Eine Regel kann etwa sagen, dass Notizen zu Dienstvereinbarungen in einen bestimmten Ordner gehören. Schlägt der Agent vor, eine Notiz zu ändern, entscheidest du, ob die Änderung gilt.

Die Vorlage ist für eine Person gebaut, die ein oder mehrere Projekte führt, und lässt sich verkleinern. Projekte mit eigenem Repository behalten ihr Wissen dabei im eigenen Ordner `knowledge/`, so wie dein Kursprojekt.[^k9-16] Dein Projekt-Vault aus dem Hands-on 6 ist also schon die kleinste Form eines solchen Systems. Wächst er über ein Projekt hinaus, zeigt die Vorlage, welche Regeln und Orte du ergänzen kannst.

### Ein Wissensdokument im Vault

[Zur Folie „Wissensdokument im Vault“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_54)

Ein Wissensdokument im Vault besteht aus einem Kopf mit Angaben über das Dokument und dem Text darunter. Hier lernst du die Teile kennen, die Claude im Hands-on 6 ergänzt hat. Das Beispiel der Folie sieht so aus:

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

Die Folie benennt daneben fünf Teile, den Header in YAML, die Tags, den sprechenden Titel, den Fließtext und die Relationen.

> Der Header steht ganz oben zwischen zwei Zeilen aus drei Strichen. Er hält in YAML fest, was für ein Dokument das ist, etwa Typ, Status und Datum.

YAML ist ein einfaches Textformat für Angaben der Form `name: wert`. Im Beispiel sagt der Header, dass das Dokument ein Wissensdokument ist, im Entwurf steht und am 26. November 2026 zuletzt geändert wurde. Obsidian nennt diese Angaben Properties.

> Tags ordnen das Dokument Themen zu. Wenige feste Tags helfen beim Wiederfinden mehr als viele freie.

Mit vielen freien Tags entstehen leicht Varianten wie `dienstplan` und `dienstplaene` nebeneinander. Dann findest du mit dem einen Tag nur die Hälfte der Dokumente.

> Über Header und Tags lässt sich der Vault filtern und durchsuchen, von dir in Obsidian und von Claude Code.

Du kannst dir zum Beispiel alle Dokumente mit dem Status `draft` anzeigen lassen. Claude Code kann auf dieselbe Weise suchen.

> Der Fließtext darunter bleibt, wie er war. Jede Datei behandelt ein Thema.

Der sprechende Titel sagt, worum es in der Datei geht. Den Fließtext hat Claude im Hands-on nicht verändert, es hat nur Kopf und Links ergänzt.

> Relationen entstehen durch Links, überall dort, wo das Dokument ein anderes nennt. Obsidian zeigt dir auch, welche Dokumente auf dieses verweisen.

Eine Relation ist eine Beziehung zwischen zwei Dokumenten. Ein Dokument zu den Schichtregeln verlinkt etwa `data.md` und die Notiz zur Dienstvereinbarung. Die Ansicht Backlinks in Obsidian zeigt dir, welche Dokumente auf das geöffnete verweisen.

### Aufbau des Vaults

[Zur Folie „Aufbau des Vaults“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_65)

Der Vault deines Projekts ist der Ordner `knowledge/` selbst. Hier lernst du, wie er aufgebaut ist und wie ein Agent sich darin zurechtfindet. Im Hands-on 6 kann etwa dieser Aufbau entstehen:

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

> Eine Map of Content (MOC) ist eine Notiz, die Links auf verwandte Notizen ordnet und beim Navigieren hilft. In deinem Projekt ist die Startseite die MOC, mit einer Zeile Erläuterung je Link.

In deinem Projekt ist `index.md` die Startseite und damit die MOC. Eine Zeile darin lautet etwa „data.md, wie die Dienstplanliste aufgebaut ist“.

> Für Agents ist die MOC ein Wegweiser. Das Context Window fasst einen größeren Vault nicht vollständig, der Agent startet an einem Einstiegspunkt und folgt den Links.

Claude Code liest also zuerst `index.md`. Von dort folgt es den Links zu den Dokumenten, die es für die Aufgabe braucht.

In `active-work.md` steht der Stand der Arbeit, in `plan.md` der Plan und in `journal.md` der Verlauf. Wer nach einer Pause oder in einer neuen Session weitermacht, findet dort den Überblick, der in langen Sessions sonst verloren geht. Die Dokumente zu Anforderungen und Daten stehen auf der obersten Ebene. Quellen, eigene Notizen und Vorlagen liegen in eigenen Ordnern.

> Obsidian und Claude Code arbeiten auf denselben Dateien. Was du in Obsidian schreibst, kann Claude Code lesen, und umgekehrt.

Deine Notiz aus Schritt 6 des Hands-on 6 hat das gezeigt.

> Den Ordner .obsidian/ legt der Agent einmal an, danach gehört er Obsidian.

Im Ordner `.obsidian/` stehen die Einstellungen des Vaults, etwa Tastenkürzel, Designs und Plugins. Obsidian verwaltet ihn selbst.

> Markdown-Links funktionieren in Obsidian, auf GitHub und für Claude Code.

Die Links in deinem Vault sind deshalb Markdown-Links mit relativem Pfad. Ein relativer Pfad beschreibt den Weg zu einer Datei vom aktuellen Dokument aus, etwa `notizen/dienstvereinbarung.md`.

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
- Obsidian. https://obsidian.md
- OpenAI: Memories. https://learn.chatgpt.com/docs/customization/memories
- Russell, Stuart und Peter Norvig (2020): Artificial Intelligence. A Modern Approach. 4. Aufl. https://aima.cs.berkeley.edu
- Second Brain Vault (o. J.): Website und Repository. https://chpollin.github.io/second-brain-vault und https://github.com/chpollin/second-brain-vault
- Skills vs MCP vs RAG vs Memory. What AI Agents Need to Know (Video). https://youtu.be/X4FVEEegCbk
- Woodlock, Don: What is RAG? (Retrieval Augmented Generation) (Video). https://youtu.be/u47GtXwePms
- Woodlock, Don: How to set up RAG. Retrieval Augmented Generation (demo) (Video). https://youtu.be/P8tOjiYEFqU
- Wissens- und Projektmanagement mit Obsidian und Claude Code. Einführung (Video, 17.04.2026). https://youtu.be/31Y6uRLnkQA

[^k9-1]: Die Unterscheidung nach der Frage, wer unterwegs entscheidet, folgt der Seite „Run agents in parallel“ der Dokumentation von Claude Code (Anthropic 2026).

[^k9-2]: Die Folie sagt „Helfer“. Das Skriptum verwendet durchgehend Subagent, weil die Folie im Abschnitt „Subagents“ diesen Begriff definiert.

[^k9-3]: Dass die Funktion standardmäßig ausgeschaltet ist und jedes Teammitglied Tokens wie eine eigene Session verbraucht, steht auf der Seite „Orchestrate teams of Claude Code sessions“ der Dokumentation (Anthropic 2026).

[^k9-4]: Befehl und Verbrauch stehen auf der Seite „Orchestrate subagents at scale with dynamic workflows“ der Dokumentation (Anthropic 2026).

[^k9-5]: Wie du echte Daten von Claude Code fernhältst, steht im Kapitel „Mit echten Daten arbeiten“, besonders im Abschnitt „Entwicklung und Produktivsystem“.

[^k9-6]: Das Video „Skills vs MCP vs RAG vs Memory“ unter den Quellen stellt die drei Wege zusammen mit Skills nebeneinander.

[^k9-7]: Die Folie sagt „Tools führt das LLM aus“. Das Skriptum folgt der Erklärung im Abschnitt „AI Agent und Tool Use“. Das LLM fordert ein Werkzeug an, und der Harness führt es aus.

[^k9-8]: Ablage, Inhaltsverzeichnis und der Befehl `/memory` sind auf der Seite „How Claude remembers your project“ der Dokumentation beschrieben (Anthropic 2026). Die Folie nennt dazu auch die Seite „Memories“ von OpenAI, die das Skriptum nicht gelesen hat.

[^k9-9]: Die Erläuterung des Zettelkastens stammt vom Skriptum, die Folie nennt das Wort nur.

[^k9-10]: Die Folie stützt die sieben Schritte auf Russell und Norvig (2020).

[^k9-11]: Die Folie stützt Definition, Tätigkeiten, Kernproblem und Kernkonzept auf Jones et al. (2017).

[^k9-12]: Die Folie stützt Definition und Phasen auf Kuster et al. (2022).

[^k9-13]: Die Folie zeigt dazu die Ordner- und Graphansicht des Vaults des Autors.

[^k9-14]: Die Regeln und ihre Begründungen stehen auf der Seite „How Steph Ango uses Obsidian“ (Ango o. J.).

[^k9-15]: Die Folie verweist auf die Website https://chpollin.github.io/second-brain-vault und das Repository https://github.com/chpollin/second-brain-vault.

[^k9-16]: Die Folie sagt, die Vorlage passe „für eine Person oder ein Team“. Die Website der Vorlage beschreibt sie für eine Person, die den Vault mit einem AI Agent führt, und erwähnt keine Teams. Geprüft wurde das am 2. Dezember 2026 nur über eine zusammenfassende Abfrage der Startseite. Das Skriptum folgt der Website, bis der Widerspruch geklärt ist.
