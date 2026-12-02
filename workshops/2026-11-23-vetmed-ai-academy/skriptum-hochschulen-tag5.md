---
title: "Agentic Engineering für Hochschulen. Skriptum, Tag 5"
created: 2026-12-02
language: de
status: superseded
superseded-by: lecture-notes.md
---

## Tag 5

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.tag5_divider)
<!-- Folie 65 ist der Trenner für Tag 5, ihr Link steht unter der Tagesüberschrift -->

Nach diesem Tag kannst du einen Prototyp mit echten Daten testen, ohne dass Claude Code diese Daten zu sehen bekommt. Dafür trennst du einen Entwicklungsordner von einem Produktivordner, startest die Anwendung über einen lokalen Webserver und gibst Auffälligkeiten in Worten an Claude zurück. Du kennst die Wege, auf denen ein AI Agent Arbeit auf weitere Agents verteilt, an andere Programme angeschlossen wird oder sich etwas über eine Session hinaus merkt. Am Ende hast du aus deinem Ordner `knowledge/` einen Vault in Obsidian gemacht, in dem du dein Projektwissen liest und selbst weiterführst.

In der Schulungswoche stockte die Arbeit meist an zwei Stellen. In langen Sessions ging der Überblick verloren, wenn der Stand nirgends aufgeschrieben war, und manchmal fehlte Fachwissen, das erst aufgebaut werden musste. Beides ist eine Frage der Arbeitsweise, und dieser Tag übt sie. Du schreibst Wissen auf, gehst in kleinen Schritten vor und prüfst an echten Daten. Nach der Woche arbeitest du allein an deinem Use Case weiter, als Teil einer Gemeinschaft der Teilnehmenden.

### Entwicklung und Produktivsystem

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_163)

Bis hierhin hat Claude Code nur mit Beispieldaten gearbeitet. Hier lernst du, warum das auch dann so bleibt, wenn dein Prototyp echte Daten verarbeiten soll, und wie weit die Absicherung deines Ordners reicht. Ein Produktivsystem ist die Fassung einer Anwendung, mit der echte Arbeit läuft. Die Dienstplan-Übersicht im Produktivsystem liest die echte Excel-Liste mit Namen, Diensten und Abwesenheiten, während Claude in der Entwicklung an einer Liste mit erfundenen Namen baut. Mit dieser Unterscheidung legst du fest, wo echte Daten liegen dürfen und wo Claude Code arbeitet.

Ein Hook oder eine Regel schützt nicht vollständig, und Claude Code kann auf Umwegen an echte Daten kommen. Es kann ein Python-Skript schreiben, das Dateien außerhalb des Arbeitsordners liest, während der Hook nur den Aufruf des Skripts sieht. Es kann auch localhost aufrufen, die Adresse deines eigenen Rechners, während dort der Prototyp mit den echten Daten läuft. Die Gegenmaßnahmen lassen sich in drei Stufen ordnen:

1. Das Minimum sind eine Regel in der CLAUDE.md, Zugriffssperren in den Einstellungen und abgeschaltete Automatik-Modi wie Auto. Am besten kommen die Sperren aus verwalteten Einstellungen (Managed Settings), die deine Hochschule verteilt und die keine Projekt- oder Benutzereinstellung überschreiben kann.
2. Besser ist es, die echten Daten nur während des Tests einzubinden, etwa als verschlüsseltes Laufwerk, und danach das Laufwerk auszuhängen und den Webserver zu beenden. Ein Umweg findet dann außerhalb des Tests nichts.
3. Sauber ist es, Claude Code ganz einzuschließen, in einem Dev Container, einer abgeschotteten Umgebung, die das Programm Docker auf deinem Rechner bereitstellt, oder in einer Cloud-Session. Der Produktivordner existiert für Claude Code dann gar nicht.

Auch diese Stufen haben Grenzen. Die eingebaute Sandbox von Claude Code gibt es unter Windows nur in WSL2, dem Windows-Subsystem für Linux, unter nativem Windows führt Claude Code Befehle ohne Sandbox aus. Was Claude Code einmal gelesen hat, ist an das LLM übertragen, und keine spätere Sperre holt es zurück. Ruft der Prototyp selbst die API eines LLM auf, gehen die echten Daten an diesen Dienst, gleichgültig, wie gut der Ordner gegen Claude Code gesperrt ist.

Lokal gibt es also keine vollständige Sperre, und je sensibler die Daten sind, desto höher wählst du die Stufe. Für den Dienstplan mit Krankmeldungen heißt das, dass echte Daten den Entwicklungsordner nie betreten und an keinen Cloud-Dienst gehen, den deine Hochschule nicht freigegeben hat.

### Fehler, die erst mit echten Daten auffielen

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.prod_probe_slide)

Beispieldaten erfindest du nach deiner Beschreibung der echten Daten, und diese Beschreibung weicht an manchen Stellen von der Wirklichkeit ab. Hier lernst du die zwei Fehlerarten kennen, die in der Schulungswoche erst im Test mit echten Daten sichtbar wurden, und wie du sie zurückmeldest.

Claude schrieb Inhalte ab und zu fest in die Seite, statt sie aus den Daten zu lesen. Enthält die Beispielliste drei erfundene Personen, stehen in der Personenauswahl der Übersicht vielleicht genau diese drei Namen im Code. Mit den Beispieldaten sieht alles richtig aus, mit der echten Liste fehlen alle anderen. Außerdem waren erfundene und echte Daten ab und zu unterschiedlich aufgebaut. Die Beispielliste hat etwa eine Zeile je Dienst und die echte eine Spalte je Tag, oder das Datum steht einmal als 2026-12-02 und einmal als 02.12.

In beiden Fällen brauchte es nach dem Test eine weitere Feedback-Runde im Entwicklungsordner. Dein Feedback beschreibt den Fehler in Worten, ohne echte Werte, also ohne Namen, Zahlen oder Screenshots aus der echten Liste. „Die Personenauswahl zeigt nur die Personen aus den Beispieldaten, in der echten Liste stehen mehr“ reicht Claude, um den Fehler an den Beispieldaten nachzustellen und zu beheben.

Ein solcher Fehler zeigt meist auch eine Lücke in deinem aufgeschriebenen Wissen. Lass deshalb zusammen mit der Korrektur die Beschreibung der Daten in `data.md` und die Beispieldaten anpassen, damit die nächste Runde vom richtigen Aufbau ausgeht.

### Lokaler Webserver und start.bat

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.lws_slide)

Deine Prototypen sind Webseiten, die du im Browser öffnest. Hier lernst du, wie ein lokaler Webserver sie ausliefert und wie du ihn mit einem Doppelklick startest und wieder beendest. Ein lokaler Webserver ist ein Programm auf deinem Rechner, das die Dateien eines Ordners an deinen Browser gibt. Die Dienstplan-Übersicht erscheint dann unter einer Adresse wie http://127.0.0.1:8100. Du brauchst ihn, weil eine Seite, die du direkt als Datei öffnest, im Browser oft nicht alles darf, was sie zum Laufen braucht.

127.0.0.1 steht für den eigenen Rechner, die Zahl nach dem Doppelpunkt ist der Port. Über den Port unterscheidet der Rechner mehrere Programme. `start.bat` ist eine Textdatei mit Befehlen, die Windows nach einem Doppelklick ausführt. Sie startet den Server und öffnet die Seite im Browser, und wer ihr Fenster schließt, beendet den Server.

Die Folie zeigt eine Fassung mit dem festen Port 8100. In einem Test startete ein zweiter Server auf demselben Port ohne Fehlermeldung, und die Startdatei des Entwicklungsordners öffnete die Seite des Produktivordners. Welcher von zwei Servern auf einem gemeinsam belegten Port antwortet, ist unter Windows nicht festgelegt (Microsoft 2025). Getestet ist deshalb diese Fassung:

```
@echo off
rem in den Ordner dieser Datei wechseln
cd /d "%~dp0"
rem Port: 8151, oder der Wert aus port.txt (nicht versioniert)
set PORT=8151
if exist port.txt set /p PORT=<port.txt
rem Ordner und Port im Fenstertitel zeigen, Ordner für die Seite festhalten
title Webserver %CD% Port %PORT%
echo %CD%> app\ordner.txt
rem die Seite im Browser öffnen
start "" http://127.0.0.1:%PORT%
rem den Webserver starten, nur für diesen Rechner und nur für app
python -m http.server %PORT% --bind 127.0.0.1 --directory app
```

- Der Port steht in `port.txt`, einer Datei mit nur einer Zahl, die Git nicht versioniert. So hat jeder Ordner seinen eigenen Port, etwa 8100 im Entwicklungsordner und 8101 im Produktivordner, und eine neue Fassung aus Git überschreibt ihn nicht. Fehlt die Datei, gilt 8151.
- `title` zeigt Ordner und Port im Fenstertitel. `echo %CD%> app\ordner.txt` schreibt den Ordnerpfad in eine Datei, die die Seite anzeigt.
- `--bind 127.0.0.1` sorgt dafür, dass nur dein eigener Rechner die Seite abrufen kann. Ohne diese Angabe ist der Server an alle Netzwerkadressen des Rechners gebunden, und andere Geräte im selben Netz könnten die Seite abrufen (Python Software Foundation 2026).
- `--directory app` liefert nur den Ordner `app` aus. Ohne diese Angabe gibt der Server den ganzen Projektordner heraus, samt `data/` und CLAUDE.md. Verknüpfungen auf andere Ordner folgt der Server, deshalb legst du in `app` keine an.
- Weil der Browser vor dem Server startet, erscheint die Seite manchmal erst nach einem Neuladen.

Das Risiko bleibt, dass zwei Ordner dieselbe Zahl in `port.txt` haben oder ein vergessener Server noch läuft, und dann zeigt die Seite ohne Warnung den falschen Ordner. Prüfe deshalb vor jedem Test Fenstertitel und Ordneranzeige, und lass immer nur einen Server laufen.

### Entwicklung und Produktiv trennen

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.eup_slide)

Hier richtest du die Trennung ein, die die vorigen Abschnitte begründen. Im Entwicklungsordner arbeitet Claude Code mit Beispieldaten. Der Produktivordner ist eine zweite Kopie der Anwendung für die echten Daten, und Claude Code öffnet ihn nie. In beiden Ordnern liegt die Anwendung in `app/` und liegen die Daten in `data/`, und die Seite zeigt an, in welchem der beiden Ordner sie läuft.

`data/` steht in `.gitignore`, der Liste der Dateien und Ordner, die Git auslassen soll, und zwar bevor der Produktivordner entsteht. So kommen die Daten nie ins Repository. Den Produktivordner legst du mit GitHub Desktop als zweiten Klon des Repositorys an, also als zweite Kopie, die mit demselben Repository auf GitHub verbunden ist. Den Ordner `data/` legst du dort selbst an. „Pull origin“ holt eine neue Fassung der Anwendung in den Produktivordner und lässt die Daten unberührt. Commit und Push finden nur im Entwicklungsordner statt. Im Kurs wurde der Produktivordner von Hand kopiert.

Die Seite lädt ihre Daten über eine Dateiauswahl. Du klickst auf der Seite auf die Schaltfläche zur Dateiauswahl, wählst die Liste in `data/`, und der Browser liest sie auf deinem Rechner. Diesen Weg brauchst du, weil der Server nur `app/` ausliefert und `data/` deshalb nicht erreicht. Im Test funktionierte nur die Auswahl im Browser zuverlässig. Vermutlich liefert damit auch ein Aufruf von localhost keine echten Daten aus, weil sie nur in deinem Browserfenster geladen sind.

Den Umbau des Entwicklungsordners übernimmt Claude mit diesem Prompt. Er weicht in zwei Punkten von der Folie ab, im Port aus `port.txt` und in der Dateiauswahl.

```
Bereite dieses Projekt auf einen getrennten Produktivordner vor. Leg die ganze Anwendung in app/. Trag data/ und port.txt in .gitignore ein und nimm die Beispieldaten aus der Versionierung, ohne sie zu löschen. Die Seite lädt ihre Daten über eine Dateiauswahl im Browser und liest nichts aus data/ über den Webserver. Leg eine start.bat an, die an 127.0.0.1 gebunden ist und den Port aus port.txt liest. Zeig im Fenstertitel und auf der Seite an, in welchem Ordner sie läuft. Sag mir vorher, was du änderst.
```

Danach prüfst du:

- Aus der Versionierung genommen heißt, dass Git die Beispieldaten nicht mehr erfasst. Sie bleiben im Entwicklungsordner liegen.
- Lies den Änderungsplan, bevor du zustimmst, vor allem, welche Dateien nach `app/` wandern.
- Leg in Entwicklungs- und Produktivordner je eine `port.txt` mit einer eigenen Zahl an.

### Regel für echte Daten in der CLAUDE.md

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.regel_slide)

Zur Trennung der Ordner kommt eine Regel in der CLAUDE.md des Entwicklungsordners. Hier lernst du, was sie Claude sagt und wo ihre Grenze liegt. Die Regel sagt Claude Code, dass echte Daten außerhalb des Arbeitsordners liegen und dass es dort nicht zugreift, auch nicht über Skripte oder einen laufenden Webserver. Der Platzhalter `<PFAD>` steht für den Ort des Produktivordners.

Eine Regel in der CLAUDE.md befolgt Claude meistens, weil sie als Kontext wirkt. Was immer gelten muss, setzt eine Einstellung technisch durch, etwa eine Deny-Regel oder der Hook aus deinem Startordner. Der folgende Prompt lässt Claude die Regel an dein Projekt anpassen. Prompt und Regel gibst du zusammen ein.

```
Bitte nimm die Regel unten in die CLAUDE.md dieses Projekts auf und passe sie an. Lies dafür nur die CLAUDE.md und die Projektdoku, keine Datendateien. Wo echte Daten liegen und an welche Adressen der Code Daten schicken darf, entnimm der Doku. Steht es dort nicht, frag mich, statt zu raten. Ergänze, welche echten Werte hier besonders heikel sind, und führe die Regel mit Bestehendem zusammen, ohne etwas zu doppeln. Zeig mir die Fassung, bevor du die Datei änderst. Probier nicht aus, ob die Regel oder eine technische Sperre hält, und sag mir, falls im Projekt keine technische Sperre (Hook, Einstellungen) eingerichtet ist.

## Echte Daten

Echte oder vertrauliche Daten liegen nie in diesem Arbeitsordner, sondern außerhalb (in diesem Projekt: `<PFAD>`). Greif auf nichts außerhalb des Arbeitsordners zu, weder direkt noch über Skripte, Verknüpfungen, Umgebungsvariablen, Netzwerkpfade oder einen laufenden Webserver. Skripte, die du schreibst oder startest, öffnen nur Dateien im Arbeitsordner. Code, den du schreibst, schickt Daten nur an die Adressen, die in der Projektdokumentation genannt sind. Zeigt die Person dir echte Werte (Screenshot, Fehlermeldung, Zahlen, Namen), verarbeite sie nicht weiter und bitte um eine Beschreibung in Worten ohne echte Werte. Sperrt eine technische Regel einen Zugriff, erkläre kurz, was und warum, statt einen Umweg zu suchen.
```

Danach prüfst du:

- Dass Claude nicht ausprobieren soll, ob die Sperre hält, ist Absicht. Ein solcher Test würde genau den Zugriff versuchen, den die Regel verhindern soll.
- Die Adressen, an die Code Daten schicken darf, betreffen vor allem Prototypen, die selbst die API eines LLM aufrufen. Für eine Dienstplan-Übersicht, die nur im Browser läuft, bleibt die Liste leer.
- Als heikle Werte nennst du für den Dienstplan etwa Namen, Krankmeldungen und Gründe für Abwesenheiten.
- Meldet Claude, dass keine technische Sperre eingerichtet ist, holst du das mit Deny-Regeln oder einem Hook nach. Im Startordner aus Hands-on 0 sind beide schon vorhanden.

### Eine Testrunde mit echten Daten

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.test_slide)

Eine Testrunde findet vollständig im Produktivordner statt, und Claude Code bleibt dabei außen vor. Hier lernst du den Ablauf einer Runde. Erst das Ergebnis geht, in Worten beschrieben, zurück in den Entwicklungsordner, und die Runde wiederholt sich, bis die Anwendung mit den echten Daten so arbeitet, wie sie soll. Kleine Runden mit wenigen Änderungen halten dabei den Überblick.

1. Hol im Produktivordner mit „Pull origin“ in GitHub Desktop die aktuelle Fassung.
2. Arbeitest du mit einem verschlüsselten Laufwerk, häng es jetzt ein.
3. Öffne die Anwendung mit einem Doppelklick auf `start.bat`.
4. Prüf im Fenstertitel und auf der Seite, dass der Produktivordner antwortet.
5. Lade die echten Daten über die Dateiauswahl und geh die Anwendung einmal ganz durch.
6. Notiere Auffälligkeiten in Worten, ohne echte Werte.
7. Schließ das Fenster von `start.bat` und häng das verschlüsselte Laufwerk wieder aus.
8. Gib das Feedback im Entwicklungsordner an Claude, etwa mit dem folgenden Prompt. Die nächste Runde beginnt wieder mit dem Pull.

```
Im Test mit echten Daten ist mir Folgendes aufgefallen, beschrieben ohne echte Werte: [hier deine Beschreibung]. Stell den Fehler mit den Beispieldaten nach und erklär mir die Ursache, bevor du etwas änderst. Weicht der Aufbau der Beispieldaten vom beschriebenen ab, schlag mir eine Ergänzung für data.md und die Beispieldaten vor.
```

Schritt 7 ist wichtig, weil ein laufender Server mit geladenen echten Daten genau der Umweg über localhost ist, den der Abschnitt Entwicklung und Produktivsystem beschreibt.

### Subagents

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_184)

Subagents kennst du aus Hands-on 2, wo Claude die Webrecherche auf zwei Subagents verteilt hat. Hier lernst du zwei weitere Formen kennen, in denen Claude Code Arbeit auf mehrere Agents verteilt. Die drei Formen unterscheiden sich darin, wer unterwegs entscheidet, wie es weitergeht (Anthropic 2026, Run agents in parallel).

Bei Subagents entscheidet der Hauptagent nach jedem Ergebnis, was als Nächstes passiert. Jeder Subagent kennt nur seinen Auftrag und gibt eine Zusammenfassung zurück, sodass sein Lesen das Context Window des Hauptagenten nicht füllt. Für die Dienstplan-Übersicht kann ein Subagent die Beispieldaten mit `data.md` abgleichen, während der Hauptagent an der Seite weiterarbeitet.

Ein Agent Team besteht aus einer Session als Team Lead und weiteren eigenständigen Sessions, die sich über eine gemeinsame Aufgabenliste und direkte Nachrichten selbst abstimmen. Drei Teammitglieder können die fertige Übersicht aus Sicht der Abteilungsleitung, der Beschäftigten und des Datenschutzes prüfen und ihre Befunde gegenseitig infrage stellen. Agent Teams eignen sich für ein Review aus mehreren Blickwinkeln und für konkurrierende Hypothesen bei einer Fehlersuche. Die Funktion ist experimentell und standardmäßig ausgeschaltet, und jedes Teammitglied verbraucht Tokens wie eine eigene Session (Anthropic 2026, Orchestrate teams of Claude Code sessions).

Bei einem Dynamic Workflow schreibt Claude ein Skript, das den Ablauf vorab festlegt und viele Subagents steuert, und unterwegs entscheidet kein Agent mehr. Sollen alle Dienstanweisungen der Abteilung einzeln nach Regeln für den Dienstplan durchsucht und die Funde gegeneinander abgeglichen werden, legt das Skript diese Schritte fest. Workflows brauchst du für Aufgaben, die mehr Agents verlangen, als eine Unterhaltung Schritt für Schritt koordinieren kann. Mit dem Schalter Ultracode, den du mit `/effort ultracode` einschaltest, plant Claude für jede größere Aufgabe selbst einen Workflow. Das verbraucht mehr Tokens und erschöpft dein Nutzungskontingent schneller (Anthropic 2026, Orchestrate subagents at scale with dynamic workflows).

Für alle drei Formen gilt, was du über Daten weißt. Jeder Agent liest, was du ihm gibst, und es geht an den Anbieter des LLM.

### Model Context Protocol (MCP)

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_199)

Ein LLM kennt nur, was in seinem Context Window liegt, und behält von einem Aufruf zum nächsten nichts. Hier lernst du drei Wege kennen, auf denen ein Agent darüber hinaus an Fähigkeiten und Wissen kommt. Das Video „Skills vs MCP vs RAG vs Memory“ unter den Quellen stellt sie zusammen mit Skills nebeneinander.

MCP ist ein offener Standard, über den ein AI Agent an andere Programme und Datenquellen angeschlossen wird. Läge der Dienstplan in einem gemeinsamen Kalender, könnte ein MCP-Server für diesen Kalender Claude die Einträge lesen lassen, ohne dass du eine Liste exportierst. Den Begriff brauchst du, um zu entscheiden, welche Dienste ein Agent erreichen darf. Ein MCP-Server bietet drei Arten von Fähigkeiten an:

- Tools sind Funktionen, die das LLM anfordert, etwa eine Berechnung oder ein neuer Kalendereintrag. Ausgeführt werden sie vom Harness über den MCP-Server.
- Resources liefern Inhalte, die die Anwendung dem LLM als Kontext gibt, etwa eine Dokumentation.
- Prompts sind Vorlagen, die Nutzende ausdrücklich aufrufen, etwa Stilregeln für Code. Anwendungen bieten sie oft als Slash Command an.

In deinem Startordner sind alle MCP-Werkzeuge gesperrt (`mcp__*` unter `deny`). Einen Konnektor freizugeben ist eine Entscheidung über Zugriff im Sinne der AI Governance, weil der Agent darüber Kalender, Mail oder Datenbanken erreicht.

Retrieval-Augmented Generation (RAG) gibt einem LLM Zugriff auf eigene Dokumente, aus denen es zu einer Frage passende Abschnitte heraussucht. Fragst du, wie viele Nachtdienste in Folge eine Dienstvereinbarung erlaubt, findet das System den passenden Absatz, und das LLM antwortet mit Verweis darauf. Mit dem Begriff schätzt du ein, wovon die Qualität solcher Antworten abhängt. Die Dokumente, etwa Word-, PowerPoint- oder Excel-Dateien, werden einmal aufbereitet und in einem Suchspeicher abgelegt. Bei einer Frage findet das System passende Textabschnitte (Retrieval), ergänzt damit den Prompt (Augmentation), und das LLM erzeugt daraus die Antwort samt Quellen (Generation). Wie gut die Dokumente aufbereitet sind, bestimmt, wie gut die Antworten werden.

Memory sind Notizen, die das System selbst über einzelne Sessions hinweg anlegt. Korrigierst du Claude, dass die Dienstwoche am Montag beginnt, kann es das als Notiz speichern und in der nächsten Session berücksichtigen. Mit dem Begriff erkennst du, woher ein Agent etwas weiß, das du ihm in dieser Session nicht gesagt hast. Claude Code legt die Notizen als Markdown-Dateien in einem Ordner je Projekt ab, lädt zu Beginn einer Session ein Inhaltsverzeichnis und liest einzelne Notizen bei Bedarf. Mit `/memory` kannst du sie einsehen, ändern und löschen (Anthropic 2026, How Claude remembers your project). Memory wirkt wie die CLAUDE.md als Kontext, sicher verhindern lässt sich etwas nur mit einem Hook. Weil diese Notizen außerhalb deines Projektordners liegen, gehört Wissen, das bleiben soll, vermutlich besser in ein Wissensdokument, wo du es liest und prüfst.

### Obsidian

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_0)

Seit Tag 1 sammelt dein Projekt sein Wissen in `knowledge/`, und je größer der Ordner wird, desto wichtiger ist, dass du und Claude darin finden, was ihr sucht. Die folgenden Abschnitte zeigen, wie du ihn mit Obsidian ordnest und pflegst. Obsidian ist eine Anwendung für Notizen, die jede Notiz als Markdown-Datei in einem Ordner auf deinem Rechner speichert. Deine Notiz zum Gespräch mit der Abteilungsleitung über Wochenenddienste liegt dann als Datei neben `data.md`, und Claude Code kann sie lesen. Mit Obsidian liest, verlinkst und ergänzt du dein Projektwissen selbst, ohne Claude dafür zu brauchen. Die Folie nennt Obsidian einen digitalen Zettelkasten, ein Bild für eine Sammlung kurzer Notizen, die aufeinander verweisen.

### Wissensmodellierung

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_4)

Ein Ordner mit Projektwissen dient drei Aufgaben, die jeweils ein eigenes Fachgebiet beschreibt. Hier lernst du sie kennen, weil jede eine andere Frage an deinen Ordner stellt.

Wissensmodellierung ist die Konstruktion einer Wissensbasis. Die Konzepte eines Gebiets werden dabei bestimmt, formal dargestellt und abfragbar gemacht. Die Folie nennt dafür sieben Schritte nach Russell und Norvig (2020):

1. Fragen identifizieren
2. Wissen erwerben
3. Vokabular festlegen
4. Wissen kodieren
5. Instanzen beschreiben
6. Abfragen und Inferenz
7. Evaluieren

Für den Dienstplan lauten die Fragen etwa, wer an einem Tag Dienst hat und ob jede Schicht besetzt ist. Das Vokabular legt fest, was Dienst, Schicht und Vertretung heißen, das kodierte Wissen enthält Regeln wie Ruhezeiten, und die Instanzen sind die Einträge der Liste. Mit Abfragen und einer Prüfung am Ende zeigt sich, ob die Wissensbasis die Abteilung richtig abbildet.

Ein persönliches Informationssystem ist der Umgang mit eigener Information über Formate und Orte hinweg, im Dienst von Zielen und Rollen (Jones et al. 2017). Information wird erworben und erstellt, gespeichert und organisiert, gepflegt und wiedergefunden, genutzt und verteilt. Das Kernproblem ist Fragmentierung. Der Dienstplan steht in Excel, Urlaubsanträge in Mails und Absprachen im Kalender. Als Kernkonzept nennt die Folie die Personal Information Collection, eine Sammlung eigener Information, die für einen Zweck zusammengestellt ist.

Projektmanagement ist die systematische Planung, Steuerung und Kontrolle von Vorhaben innerhalb definierter Rahmenbedingungen (Kuster et al. 2022). Ein Vorhaben durchläuft Initiierung, Planung, Durchführung, Überwachung und Steuerung sowie Abschluss. Dein Use Case ist ein solches Vorhaben, und sein Stand gehört an einen festen Ort.

### Agentisches Wissensmanagement

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_22)

Ein Vault ist der Ordner, den Obsidian als Sammlung deiner Notizen öffnet, samt seinen Unterordnern. In Hands-on 6 wird dein Ordner `knowledge/` mit `data.md`, `journal.md` und deinen Notizen zum Vault. Den Begriff brauchst du, um zu wissen, welcher Ordner für Obsidian und Claude Code gemeinsam das Projektwissen ist. Hier lernst du, wie Obsidian und Claude Code zusammen die drei Aufgaben des vorigen Abschnitts bedienen.

Weil die Notizen als einfache Textdateien auf deinem eigenen Rechner liegen, kann Claude Code sie direkt lesen und bearbeiten. Für die Wissensmodellierung bilden Links, Tags und Ordner Beziehungen zwischen Dokumenten, die du an dein Fachgebiet anpasst und die Claude Code beim Arbeiten nutzt. Als persönliches Informationssystem ordnet der Vault deine eigenen Notizen und Recherchen. Für das Projektmanagement hält er strategisch fest, wie Projekte organisiert sind, und operativ die Planung und die Aufgaben der laufenden Arbeit.

Was du hier tust, ist Knowledge Engineering, wie du es aus Tag 2 kennst, jetzt für dein ganzes Arbeitswissen statt für ein einzelnes Projekt. Schreibst du in den Vault, dass Teilzeitkräfte freitags keinen Spätdienst haben, und verlinkst die Dienstvereinbarung als Beleg, kann jede spätere Session damit arbeiten. Mit dem Begriff benennst du die Arbeit, die den Überblick über ein Projekt auch über lange Sessions und Pausen hinweg sichert.
Eine Einführung gibt das Video „Wissens- und Projektmanagement mit Obsidian und Claude Code“ unter den Quellen. Obsidian lädst du unter https://obsidian.md herunter.

### How Steph Ango uses Obsidian

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_30)

Wie man einen Vault organisiert, ist eine Frage des Stils. Hier lernst du einen veröffentlichten Stil kennen und warum das Kursprojekt davon abweicht. Der CEO von Obsidian beschreibt seine eigenen Regeln so (Ango o. J.):

- “Avoid splitting content into multiple vaults.”
- “Avoid folders for organization.”
- “Avoid non-standard Markdown.”
- “Always pluralize categories and tags.”
- “Use internal links profusely.”
- “Use YYYY-MM-DD dates everywhere.”
- “Use the 7-point scale for ratings.”
- “Keep a single to-do list per week.”

Er empfiehlt also einen einzigen Vault ohne Ordner, nur Standard-Markdown, Kategorien und Tags im Plural, viele interne Links, Datumsangaben im Format Jahr-Monat-Tag, Bewertungen auf einer Skala mit sieben Stufen und eine einzige Aufgabenliste pro Woche. Einige Regeln begründet er. Ordner meidet er, weil viele Einträge zu mehr als einem Gedankenbereich gehören. Tags setzt er in den Plural, damit er bei einem neuen Tag nie überlegen muss, wie er heißt, und über die Links verfolgt er, wie Ideen entstanden sind. Ein einheitlicher Stil nimmt ihm viele spätere Entscheidungen ab.

Das ist ein minimalistischer, linkbasierter Stil unter mehreren, und seine Regeln sind Ausgangspunkte für eigene Entscheidungen. Das Datumsformat lohnt sich auch für den Dienstplan, weil 2026-12-02 eindeutig ist und sich richtig sortiert. Im Kursprojekt nutzt der Vault trotzdem drei kleine Ordner, weil Projektwissen, Quellen und eigene Notizen verschiedene Zwecke haben.

### Hands-on 6: Obsidian einrichten

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_37)

In diesem Hands-on macht Claude aus deinem Ordner `knowledge/` einen Obsidian-Vault, in dem du dein Projektwissen liest, den Stand der Arbeit siehst und eigene Notizen ablegst. Die Struktur legst du gemeinsam mit Claude fest, und der Text deiner Dokumente bleibt erhalten. Du brauchst Obsidian auf deinem Rechner.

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

### Second Brain Vault

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_46)

Ein Second Brain ist eine persönliche, digitale Wissenssammlung, in der du Notizen, Ideen und Quellen so ablegst und verknüpfst, dass du sie später wiederfindest und weiterverwendest. Die Mitarbeiterin legt dort neben dem Dienstplan-Projekt etwa ihre Notizen zu Dienstvereinbarungen und Besprechungen ab und findet sie im nächsten Jahr wieder. Mit dem Begriff ordnest du deinen Projekt-Vault in eine größere Sammlung ein, die über ein einzelnes Projekt hinaus wächst. Hier lernst du die Vorlage kennen, an der sich Hands-on 6 orientiert hat.

Der Second Brain Vault ist eine Vorlage für einen Obsidian-Vault, den du gemeinsam mit AI Agents wie Claude Code pflegst (Second Brain Vault o. J.). Schriftliche Regeln legen fest, wo Wissen hingehört und wie es sich ändern darf. Die Agents schlagen vor, und du entscheidest, was gilt. Die Vorlage ist für eine Person gebaut, die ein oder mehrere Projekte führt, und lässt sich verkleinern. Projekte mit eigenem Repository behalten ihr Wissen dabei im eigenen Ordner `knowledge/`, so wie dein Kursprojekt.

Für deine weitere Arbeit heißt das, dass dein Projekt-Vault aus Hands-on 6 schon die kleinste Form eines solchen Systems ist. Wächst er über ein Projekt hinaus, zeigt die Vorlage, welche Regeln und Orte du ergänzen kannst.

### Wissensdokument im Vault

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_54)
<!-- Folie 80 ohne Titel, Arbeitsüberschrift aus dem Folientext -->

Ein Wissensdokument im Vault besteht aus einem Kopf mit Angaben über das Dokument und dem Text darunter. Hier lernst du die Teile kennen, die Claude in Hands-on 6 ergänzt hat. Das Beispiel der Folie sieht so aus:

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

Der Header steht ganz oben zwischen zwei Zeilen aus drei Strichen. Er hält in YAML, einem einfachen Textformat für Angaben der Form `name: wert`, fest, was für ein Dokument das ist, etwa Typ, Status und Datum. Obsidian nennt diese Angaben Properties. Tags ordnen das Dokument Themen zu. Wenige feste Tags helfen beim Wiederfinden mehr als viele freie, weil sonst Varianten wie `dienstplan` und `dienstplaene` nebeneinander entstehen. Über Header und Tags lässt sich der Vault filtern und durchsuchen, von dir in Obsidian und von Claude Code.

Der sprechende Titel sagt, worum es geht, und jede Datei behandelt ein Thema. Der Fließtext darunter bleibt, wie er war, weil Claude im Hands-on nur Kopf und Links ergänzt hat. Beziehungen entstehen durch Links, überall dort, wo das Dokument ein anderes nennt. Ein Dokument zu den Schichtregeln verlinkt etwa `data.md` und die Notiz zur Dienstvereinbarung. Obsidian zeigt dir in der Ansicht Backlinks auch, welche Dokumente auf das geöffnete verweisen.

### Aufbau des Vaults

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_65)
<!-- Folie 81 ohne Titel, Arbeitsüberschrift aus dem Folientext -->

Der Vault deines Projekts ist der Ordner `knowledge/` selbst. Hier lernst du, wie er aufgebaut ist und wie ein Agent sich darin zurechtfindet. Im Hands-on kann etwa dieser Aufbau entstehen:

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

Eine Map of Content (MOC) ist eine Notiz, die Links auf verwandte Notizen ordnet und beim Navigieren hilft. In deinem Projekt ist die Startseite `index.md` die MOC, mit einer Zeile Erläuterung je Link, etwa „data.md, wie die Dienstplanliste aufgebaut ist“. Für Agents ist die MOC ein Wegweiser. Das Context Window fasst einen größeren Vault nicht vollständig, deshalb startet der Agent an diesem Einstiegspunkt und folgt den Links zu den Dokumenten, die er für die Aufgabe braucht.

In `active-work.md` steht der Stand der Arbeit, in `plan.md` der Plan und in `journal.md` der Verlauf. Wer nach einer Pause oder in einer neuen Session weitermacht, findet dort den Überblick, der in langen Sessions sonst verloren geht. Die Dokumente zu Anforderungen und Daten stehen auf der obersten Ebene, Quellen, eigene Notizen und Vorlagen in eigenen Ordnern.

Obsidian und Claude Code arbeiten auf denselben Dateien. Was du in Obsidian schreibst, kann Claude Code lesen, und umgekehrt. Den Ordner `.obsidian/` mit den Einstellungen des Vaults, etwa Tastenkürzeln, Designs und Plugins, legt der Agent einmal an, danach gehört er Obsidian. Die Links sind Markdown-Links mit relativem Pfad, weil diese in Obsidian, auf GitHub und für Claude Code gleichermaßen funktionieren.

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
- Microsoft (2025): Using SO_REUSEADDR and SO_EXCLUSIVEADDRUSE. https://learn.microsoft.com/en-us/windows/win32/winsock/using-so-reuseaddr-and-so-exclusiveaddruse
- Obsidian. https://obsidian.md
- OpenAI: Memories. https://learn.chatgpt.com/docs/customization/memories
- Python Software Foundation (2026): http.server. https://docs.python.org/3/library/http.server.html
- Russell, Stuart und Peter Norvig (2020): Artificial Intelligence. A Modern Approach. 4. Aufl. https://aima.cs.berkeley.edu
- Second Brain Vault (o. J.): Website und Repository. https://chpollin.github.io/second-brain-vault und https://github.com/chpollin/second-brain-vault
- Skills vs MCP vs RAG vs Memory. What AI Agents Need to Know (Video). https://youtu.be/X4FVEEegCbk
- Woodlock, Don: What is RAG? (Retrieval Augmented Generation) (Video). https://youtu.be/u47GtXwePms
- Woodlock, Don: How to set up RAG. Retrieval Augmented Generation (demo) (Video). https://youtu.be/P8tOjiYEFqU
- Wissens- und Projektmanagement mit Obsidian und Claude Code. Einführung (Video, 17.04.2026). https://youtu.be/31Y6uRLnkQA
