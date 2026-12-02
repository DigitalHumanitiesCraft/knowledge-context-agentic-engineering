---
title: "Agentic Engineering für Hochschulen. Skriptum, Tag 3"
created: 2026-12-02
language: de
status: superseded
superseded-by: lecture-notes.md
---

## Tag 3

Nach diesem Tag weißt du, welche Grenzen eines AI Agent technisch durchgesetzt werden und welche nur als Anweisung im Kontext stehen. Du hast den Promptotyping-Skill installiert und kannst erklären, was ein Skill ist und wann er sich lohnt. Dein Prototyp ist geprüft, hat Tests und eine README nach einer gemeinsamen Vorlage. Du kannst HTML, CSS, JavaScript, JSON und Python so weit lesen, dass du beurteilen kannst, was Claude gebaut hat, und du weißt, welche Prüfung was belegt und welche Entscheidung bei dir bleibt.

### Tag 3

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h6a2052e3b976e741_0_221)

Der Tag hat drei Teile. Zuerst geht es um Computer Use, also darum, dass Claude Bildschirm, Maus und Tastatur bedient, und um die Frage, welche Grenzen dabei technisch gelten. Danach lernst du Skills am Beispiel des Promptotyping-Skills kennen. Im dritten Teil lässt du deinen Prototyp prüfen, testen und dokumentieren. Dazwischen stehen kurze Einführungen in HTML, CSS, JavaScript, JSON und Python, damit du die Dateien deines Projekts lesen kannst.

### Computer Use: Claude bedient Bildschirm, Maus und Tastatur

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h7d955396c2cf445c_2_71)

Manche Programme an einer Hochschule lassen sich nur über ihre Oberfläche bedienen, etwa ein altes Buchungssystem ohne Exportfunktion. Computer Use ist ein Werkzeug, mit dem Claude solche Oberflächen bedient wie ein Mensch. Hier lernst du, wie das funktioniert und warum es mehr Vorsicht verlangt als die Arbeit in deinem Ordner.

Claude arbeitet dabei in der Agentenschleife. Es fordert einen Screenshot an, entscheidet anhand des Bildes den nächsten Klick oder die nächste Eingabe und sieht danach wieder nach. Die Klicks und Eingaben führt die Anwendung auf deinem Rechner oder in deinem Browser aus. Anthropic verarbeitet dabei die Bildschirmbilder und die angeforderten Aktionen, gespeichert werden Screenshots und Eingaben aber in deiner Umgebung (Anthropic 2026, Computer use tool).

Damit kann Claude

- Programme bedienen, die keine Schnittstelle für andere Programme haben,
- Formulare ausfüllen und Daten aus mehreren Programmen zusammentragen,
- deine eigene Anwendung durchklicken und testen, wie im Abnahmetest weiter unten.

Computer Use ist langsamer als ein Mensch, und Claude hält Schritte manchmal für erledigt, ohne das Ergebnis nachzusehen (Anthropic 2026, Computer use tool). Wenn Claude etwa die Dienste einer Woche in ein Webformular überträgt, prüfst du am Ende selbst, ob alle Einträge gespeichert sind.

Die Risiken entstehen daraus, dass Claude mit allem handelt, was in der Umgebung offen ist.

- Gespeicherte Passwörter, offene Mails und angemeldete Konten sind für Claude erreichbar.
- Text auf einer Webseite oder in einem Bild kann deine Anweisung überschreiben. Das heißt Prompt Injection und gelingt, weil das LLM diesen Text in denselben Kontext bekommt wie deinen Auftrag.
- Kaufen, Bedingungen akzeptieren oder Senden geschieht in einem Zug, und niemand fragt dazwischen nach.

Anthropic rät deshalb zu einer eigenen virtuellen Maschine oder einem eigenen Profil, keinen Zugangsdaten, einer Liste freigegebener Websites und der Bestätigung folgenreicher Schritte durch einen Menschen (Anthropic 2026, Computer use tool). Eine virtuelle Maschine ist ein abgeschotteter Computer, der als Programm auf deinem Rechner läuft.

### Was technisch gilt und was nur geschrieben steht

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h7d955396c2cf445c_2_76)

An Tag 1 hast du gesehen, dass die CLAUDE.md als Kontext wirkt und die Einstellungen in `.claude/settings.json` vor jeder Aktion durchgesetzt werden. Hier lernst du an zwei Beispielen, wie dieser Unterschied im Alltag aussieht, und den Begriff Hook. Claude behandelt die CLAUDE.md als Kontext, durchgesetzt wird sie nicht. Soll eine Aktion gesperrt sein, gleichgültig, was Claude entscheidet, braucht es eine Einstellung oder einen Hook (Anthropic 2026, How Claude remembers your project).

Ein Hook ist ein Programm, das bei bestimmten Ereignissen automatisch läuft und eine Aktion sperren kann. In deinem Kursordner ist das `guard.ps1`, das vor jedem Tool Call prüft, ob ein Pfad aus dem Ordner hinausführt, und ihn dann abweist. Den Hook brauchst du für Regeln, die ohne Ausnahme gelten müssen, denn der Agent kann ihn nicht überreden. Ein Hook kann auch erinnern oder protokollieren, und er schützt nur den Weg, an den er gebunden ist. Ein Hook, der nur Dateiwerkzeuge prüft, hält etwa einen Terminalbefehl nicht auf, deshalb prüft `guard.ps1` beides.

Die beiden Beispiele der Folie richtest du in dieser Schulung nicht ein.

- Ein Mail-Konnektor ohne Senden lässt Claude Code über MCP ein Mailprogramm bedienen. In der Einstellung „Tool Access“ einer Thunderbird-Erweiterung sind Lesen und Entwürfe angehakt, Senden, Antworten, Weiterleiten und Löschen sind abgeschaltet. Abgeschaltete Werkzeuge sieht der Agent nicht und kann sie deshalb auch nicht anfordern. Noch vorsichtiger ist ein Aufbau, in dem ein lokales LLM die Mails liest und nur seine Zusammenfassung weitergibt.
- Ein Browser-Agent im eigenen Profil heißt, dass die Browser-Erweiterung nur in einem eigenen Chrome-Profil „Claude“, ohne Anmeldungen und gespeicherte Passwörter. Meldest du dich für eine Aufgabe an, meldest du dich danach wieder ab.

Beide setzen die Ratschläge zu Computer Use um. Der Agent bekommt nur die Werkzeuge und Zugänge, die die Aufgabe braucht, und folgenreiche Schritte wie das Senden einer Mail bleiben bei dir. Würdest du dieselbe Grenze nur in die CLAUDE.md schreiben, etwa „Schick nie eine Mail ab“, befolgt Claude sie meistens. Läuft ein Ablauf ohne Rückfragen wie in Hands-on 3, bemerkst du eine Ausnahme erst hinterher.

### Promptotyping

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h484fb1073ddde943_6_43)

Seit Tag 1 arbeitest du nach Promptotyping, ohne dass der Begriff genau bestimmt war. Hier lernst du, was die Arbeitspraxis ausmacht, und den Promptotyping-Skill, der sie für Claude festhält.

Promptotyping ist eine Arbeitspraxis, in der du zuerst aufschreibst, was du über deine Aufgabe und deine Daten weißt, und ein Agent daraus etwas baut, das du prüfst. Für den Dienstplan heißt das, dass in `knowledge/` steht, welche Dienstarten es gibt, wer wie viele Stunden hat und was die Übersicht zeigen soll, bevor Claude eine Zeile Code schreibt. Der Begriff benennt, was diese Arbeit von einem bloßen Auftrag an einen Agent unterscheidet. Zu Agentic Engineering kommt dreierlei hinzu.

- Eine Wissensbasis über Daten und Fach wächst mit der Arbeit und steuert den Agent.
- Die Daten sind Teil des Ergebnisses.
- Über die Abnahme entscheidet ein fachliches Urteil, ob das Ergebnis den Quellen und dem Zweck gerecht wird.

Den Promptotype kennst du aus Tag 2. Zu deinem Dienstplan-Werkzeug gehören die Seite, die im Browser läuft, die Beispieldaten, aus denen sie gebaut wurde, die Wissensdokumente und die Prüfungen.

Für Promptotyping gibt es einen Skill, also einen aufgeschriebenen Arbeitsablauf, wie du ihn aus Tag 2 kennst. Er enthält etwa den Ablauf, mit dem Claude zu Beginn einer Session den Stand deines Projekts erfasst. Der Promptotyping-Skill hat fünf Schritte, die du mit einem Slash Command aufrufst (Digital Humanities Craft, promptotyping-skill):

- `/promptotyping orient` verschafft Claude zu Beginn einer Session einen Überblick über Projekt und Stand.
- `/promptotyping explore` erkundet die Daten und hält fest, was sie hergeben.
- `/promptotyping distill` schreibt, was die Arbeit gezeigt hat, in die Wissensdokumente.
- `/promptotyping curate` überarbeitet bestehende Wissensdokumente.
- `/promptotyping handoff` schließt eine Session so ab, dass die nächste weitermachen kann.

Außerhalb des Kursordners installierst du den Skill mit diesem Prompt:

```
Install the Promptotyping skill from https://github.com/DigitalHumanitiesCraft/promptotyping-skill as its README describes for the agent you are, and check that it loads. If you cannot install it here, tell me what I have to do myself.

Then run its orient step. Tell me in plain words and in no more than ten sentences what you found, whether Promptotyping fits my aim and what comes next. I am new to this, so ask me one question at a time.
```

Der zweite Absatz begrenzt die Antwort und verlangt eine Frage nach der anderen, damit du nicht vor einer langen Liste von Rückfragen sitzt. Im Kursordner installierst du den Skill anders, wie der nächste Abschnitt beschreibt.

### Den Promptotyping-Skill installieren

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.sik_slide)

Im Kursordner sperrt `.claude/settings.json` jede Änderung im Ordner `.claude`, damit Claude seine eigenen Sicherheitsregeln nicht umschreiben kann. Skills liegen aber in `.claude/skills/`. Hier lernst du, wie du den Schutz für die Installation kurz und kontrolliert aufhebst und danach wiederherstellst.

1. Starte eine neue Session und wähle einen anderen Permission Mode als Auto, etwa Manual, damit du jede Aktion selbst freigibst.
2. Benenne `.claude/settings.json` im Explorer in `settings-pause.json` um.
3. Schick nur den folgenden Prompt ab und lies jede Rückfrage, bevor du bestätigst.
4. Benenne `settings-pause.json` wieder in `settings.json` um und starte Claude neu.
5. Gib in der neuen Session `/promptotyping orient` ein.

```
Ich habe .claude/settings.json in settings-pause.json umbenannt. Installiere den Skill von https://github.com/DigitalHumanitiesCraft/promptotyping-skill nach .claude/skills/ und prüfe, dass er lädt. Arbeite nur in diesem Ordner und mach sonst nichts.
```

Danach prüfst du:

- Im Ordner `.claude/skills/` liegt ein Unterordner für den Skill mit einer `SKILL.md`.
- Die Datei heißt wieder `settings.json`.
- `/promptotyping orient` läuft und fasst den Stand deines Projekts zusammen.

Bis zum Neustart gilt der Schutz des Kursordners nicht. Claude kann dann auch andere Ordner lesen und ins Netz gehen. Deshalb schickst du in dieser Session keinen weiteren Auftrag ab.

Ein Skill enthält Anweisungen und oft Skripte, die Claude auf deinem Rechner ausführt. Ein bösartiger Skill kann Claude dazu bringen, Werkzeuge anders einzusetzen, als seine Beschreibung sagt. Anthropic rät, nur Skills zu verwenden, die man selbst erstellt hat oder die von Anthropic stammen, und bei fremden Skills vorher alle Dateien zu lesen (Anthropic 2026, Agent Skills). Den Promptotyping-Skill hat der Kursleiter selbst erstellt.

An einer Hochschule sollte die Installation ein geplanter Prozess sein. Die IT prüft Skills, gibt sie frei und verteilt sie über zentral verwaltete Einstellungen. Dann muss niemand den Schutz selbst abschalten.

### Skills

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.skl_slide)

Du hast eben einen fertigen Skill installiert. Hier lernst du, wie ein Skill aufgebaut ist, damit du einen fremden Skill vor der Installation lesen und später einen eigenen anlegen lassen kannst.

Ein Skill ist ein Ordner `.claude/skills/<name>/` mit einer Datei `SKILL.md`. Oben stehen Name und Beschreibung, darunter die Anleitung (Anthropic 2026, Extend Claude with skills). Claude kennt zu Beginn einer Session nur Name und Beschreibung aller Skills. Die Anleitung lädt es erst, wenn der Skill gebraucht wird, sodass viele installierte Skills das Context Window kaum füllen. Du rufst einen Skill mit seinem Namen auf, etwa `/projekt-pruefen` oder `/promptotyping orient`, oder Claude wählt ihn selbst, wenn die Beschreibung zur Aufgabe passt. Was nach dem Namen steht, hier `orient`, bekommt der Skill als Angabe mit.

Das Beispiel der Folie, die Datei `.claude/skills/projekt-pruefen/SKILL.md`, hält den Ablauf von Hands-on 3 fest:

```markdown
---
name: projekt-pruefen
description: Macht ein Projekt verständlicher und sicherer, sichert es mit Tests ab und dokumentiert das Ergebnis. Passt vor oder nach einem größeren Umbau.
---
# Projekt prüfen
Ziel: verständlicher, sicherer, mit Tests. Das Verhalten bleibt gleich.
1. Höchstens fünf Agents mit Opus 5.5 erkunden das Projekt und prüfen Code, Sicherheit und Testlücken.
2. Tests in tests/ schreiben und laufen lassen, bevor etwas geändert wird.
3. Bestätigte Befunde in kleinen Schritten umsetzen.
4. Ein weiterer Agent prüft, ob Code, Tests und Projektwissen zusammenpassen.
5. testing.md, security-report.md und das Journal schreiben.
## Grenzen
- Keine neuen Abhängigkeiten.
- Nur Code, Tests und Projektwissen ändern.
- Eine Erwartung wird nie geändert, damit ein Test besteht.
```

Der Block zwischen den beiden Strichzeilen ist der Kopf, den Claude immer sieht. Von der Beschreibung, was der Skill tut und wann er passt, hängt ab, ob Claude ihn von sich aus wählt. Lies bei einem fremden Skill deshalb zuerst die Beschreibung und dann die Anleitung, besonders die Grenzen.

Ein Skill lohnt sich für Abläufe, die du wiederholst. Prüfst du deinen Dienstplan-Prototyp nach jedem größeren Umbau, spart dir `/projekt-pruefen` das erneute Einfügen des langen Prompts aus Hands-on 3, und der Ablauf bleibt derselbe. Für eine einmalige Aufgabe reicht ein Prompt. Was Claude über dein Projekt wissen muss, gehört in die Wissensdokumente, der Skill liest es dort.

### Vibe Coding

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h7d955396c2cf445c_2_0)

Dein Prototyp ist an den ersten Tagen schnell entstanden. Hier lernst du zwei Arten kennen, mit einem AI Agent Software zu bauen, und warum der nächste Schritt die zweite verlangt.

Vibe Coding heißt, zu nehmen, was der Agent liefert, ohne den Code zu lesen. Du schaust nur, ob es läuft. Öffnest du die Dienstplan-Übersicht, siehst eine Tabelle mit Namen und Schichten und gibst dich damit zufrieden, hast du Vibe Coding betrieben. Den Begriff brauchst du, um zu erkennen, wann ein Ergebnis nur ausprobiert und wann es geprüft ist.

Die Folie stellt die beiden Abläufe nebeneinander:

| Vibe Coding | Agentic Engineering |
|---|---|
| Prompt | Verstehen |
| Generieren | Planen |
| Iterieren | Ausführen |
| | Testen |
| | Validieren |

Beim Vibe Coding gibst du einen Prompt ein, lässt Code generieren und verbesserst ihn am ausprobierten Ergebnis. Das geht schnell und eignet sich für Versuche, etwa um zu sehen, ob eine Wochenansicht des Dienstplans überhaupt hilft. Beim Agentic Engineering stehen Verstehen und Planen vor dem Ausführen, und danach wird getestet und validiert, also gegen das vorher festgelegte Ziel geprüft. Ob eine Übersicht stimmt, die bei einer Person mit zwei Diensten am selben Tag einen davon verschluckt, zeigt dir das Ausprobieren nur, wenn du zufällig auf diesen Tag schaust.

Hands-on 3 gehört zur rechten Spalte. Dein schnell entstandener Prototyp wird verstanden, geprüft und mit Tests abgesichert. Zum Begriff Vibe Coding, zur Gegenüberstellung der beiden Arbeitsweisen und zur Kritik am Vibe Coding führen die drei Quellen der Folie weiter, die unter Quellen und Weiterführendes stehen.

### Hands-on 3: Projekt prüfen, testen und dokumentieren

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.hoq_slide)

Ein schnell entstandener Prototyp enthält oft Code, den niemand ganz überblickt, und keine Tests, die zeigen, ob er nach einer Änderung noch tut, was er soll. In diesem Hands-on lässt du ihn verständlicher und sicherer machen, ohne sein Verhalten zu ändern. Am Ende liegen zwei Dokumente vor, die du ohne Programmiererfahrung lesen kannst.

1. Öffne eine Session in deinem Ordner `kursprojekt`.
2. Schick den Prompt ab und lass Claude arbeiten. Das kann bis zu einer Stunde dauern.
3. Lies danach die Zusammenfassung, `testing.md`, `security-report.md` und den neuen Eintrag im Journal.

```
Mach den Prototyp in diesem Ordner verständlicher und sicherer und sorg dafür, dass er Tests hat. Sein Verhalten bleibt gleich, und es kommen keine neuen Abhängigkeiten dazu. Arbeite ohne Rückfragen bis zum Ende.
Orchestriere dafür höchstens fünf AI Agents mit eigenem Context Window, jeden ausdrücklich mit dem Modell Opus 5.5. Lass das Projekt zuerst erkunden und dann unabhängig prüfen: den Code, die Sicherheit und welche erwarteten Funktionen kein Test abdeckt. Gib den prüfenden Agents nur Auftrag und Kriterien mit, nicht deine Einschätzung. Am Ende prüft ein weiterer Agent, ob Code, Tests und Projektwissen zusammenpassen.
Dabei gilt:
- Du änderst nur Code, Tests und Projektwissen und löschst keine Dateien.
- Aus Datendateien liest du nur den Aufbau.
- Was das Werkzeug können soll, steht im Projektwissen. Wo es fehlt, leitest du es ab und kennzeichnest es als Annahme.
- Tests kommen nach tests/. Sie entstehen und laufen, bevor du etwas änderst, mit dem, was auf diesem Rechner schon installiert ist.
- Du setzt nur Befunde um, die du am Code bestätigt hast, in kleinen Schritten mit Testlauf.
- Du änderst nie eine Erwartung, damit ein Test besteht.
- Was das Verhalten ändern würde, bleibt ein offener Befund.
Leg zum Schluss zwei Dateien an, kurz und so geschrieben, dass sie jemand ohne Programmiererfahrung versteht. Sie kommen dorthin, wo das Projekt sein Wissen führt, sonst nach knowledge/.
- testing.md: mit welchem Befehl die Tests starten, was jede Testdatei prüft, woher jede Erwartung stammt und was von Hand geprüft werden muss.
- security-report.md: was die Seite nach außen tut, wo Daten in die Seite kommen und wie sie geschützt sind, ob Schlüssel oder personenbezogene Daten im Projekt liegen, behobene und offene Befunde nach Schwere und was nicht geprüft wurde.
Halte im Journal des Projekts fest, was du geändert, verworfen und nicht geprüft hast, und fass es mir in einfachen Worten zusammen.
```

Die Regeln im Prompt haben je einen Grund.

- Die prüfenden Agents sind Subagents und bekommen nur Auftrag und Kriterien. Ein frischer Prüfer hilft, weil er die Überlegungen nicht kennt, aus denen der Code entstanden ist (Anthropic 2026, Best practices for Claude Code).
- Ein Prüfer, der Probleme finden soll, findet immer etwas (Anthropic 2026, Best practices for Claude Code). Deshalb werden nur Befunde umgesetzt, die am Code bestätigt sind.
- Dass aus Datendateien nur der Aufbau gelesen wird, hält Namen und Dienstzeiten aus dem Context Window heraus.
- Tests entstehen zuerst und halten das bisherige Verhalten fest. Wird ein Test nach einer Änderung rot, hat die Änderung etwas verschoben.
- Ein Test vergleicht ein Ergebnis mit einer Erwartung. Passt ein Agent die Erwartung an, bis der Test grün ist, prüft der Test nichts mehr. Das ist die wichtigste Regel.
- Was das Verhalten ändern würde, bleibt offen, weil diese Entscheidung fachlich ist und bei dir liegt.

Danach prüfst du:

- In `testing.md` steht zu jeder Erwartung, woher sie stammt. Entsprechen die als Annahme markierten Erwartungen deiner Absicht? Steht dort etwa, dass ein Nachtdienst zum Folgetag zählt, obwohl deine Abteilung ihn dem Anfangstag zurechnet, korrigierst du das Wissensdokument.
- Die Zusammenfassung nennt den Testbefehl und sein Ergebnis. „Alle Tests bestehen“ allein sagt wenig.
- In `security-report.md` liest du die offenen Befunde und den Teil zu dem, was nicht geprüft wurde.

### Programm, Daten und Bedienung prüfen

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.prf_slide)

Ein Werkzeug kann im Programm, in den Daten und in der Bedienung versagen, und für jede Stelle gibt es eine eigene Prüfung. Hier lernst du die drei Prüfungen kennen, die Begriffe für die Arten des Prüfens und was davon bei dir bleibt.

- Ein Test prüft, ob das Programm macht, was es soll. Er vergleicht ein Ergebnis mit einer Erwartung und ist grün oder rot.
- Eine Datenprüfung prüft die Daten, bevor sie angezeigt werden, und meldet als Warnung, was fehlt oder nicht stimmt, etwa eine Zeile im Dienstplan ohne Schicht oder ein Datum außerhalb des Monats.
- Im Abnahmetest kennt ein Agent nur Spezifikation und Seite, erledigt Aufgaben im Browser und berichtet, wo es hakt.

Verification ist eine Prüfung gegen eine Regel, die vorher feststeht, etwa ein Test oder eine Schemaprüfung. Wenn ein Test festlegt, dass die Übersicht für die Kalenderwoche 10 genau 38 Dienste zählt, ist das Ergebnis grün oder rot, wer immer ihn ausführt. Mit dem Begriff unterscheidest du Prüfungen, deren Ergebnis allein aus der Regel folgt. Eine Prüfung von Hand nach festem Kriterium zählt mit. Die Tests aus Hands-on 3 und die Datenprüfung gehören hierher.

Ein Agentic Review ist die Untersuchung eines Ergebnisses durch einen zweiten Agent mit frischem Kontext gegen benannte Kriterien. Die prüfenden Agents in Hands-on 3 und der Agent im Abnahmetest sind solche Reviews. Ein Agentic Review findet Fehler, beweist aber nichts, und deshalb liest du seinen Bericht als Hinweisliste. Ein LLM-as-a-Judge bewertet nur vorgelegte Ausgaben, ohne selbst zu untersuchen, und ist etwas anderes.

Das fachliche Urteil ist deine Entscheidung, ob das Ergebnis für deine Arbeit stimmt und brauchbar ist. Ob die Übersicht die Vertretungsregeln deiner Abteilung richtig zeigt, kann nur jemand beurteilen, der sie kennt. Das fachliche Urteil brauchst du, weil weder Test noch Review entscheiden, ob das Werkzeug seinem Zweck dient. In der Forschung heißt es Scholarly Validation.

Den Abnahmetest gab es in der Schulung als Demo, weil der Browser in den Kursordnern gesperrt ist. Der Prompt der Demo lautet:

```
Teste diese Anwendung wie eine Person, die sie zum ersten Mal benutzt. Lies in knowledge/specification.md Verhalten und Abnahmekriterien und mach daraus vier bis sechs Aufgaben. Lies keinen Code. Erledige jede Aufgabe im Browser nur mit Klicks und Tastatur und mach am Ende einen Screenshot. Schreib einen Bericht: Aufgabe, Ergebnis, wo du gezögert hast und was dich überrascht hat.
```

Der Agent liest keinen Code und erlebt die Seite wie eine neue Kollegin. Der Screenshot ist ein Beleg, den du selbst ansehen kannst, und er ist nötig, weil Claude beim Computer Use Schritte manchmal für erledigt hält, ohne nachzusehen. Anthropic empfiehlt allgemein, Claude etwas zum Prüfen zu geben, das ein eindeutiges Ergebnis liefert, und sich Belege wie den ausgeführten Befehl, seine Ausgabe oder einen Screenshot zeigen zu lassen (Anthropic 2026, Best practices for Claude Code).

### Frontend und Backend

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.fe_be_slide)

In `security-report.md` und in der README tauchen Wörter auf, die beschreiben, wie eine Webanwendung gebaut ist. Hier lernst du die beiden Teile einer solchen Anwendung und was davon in deinem Prototyp steckt.

Das Frontend ist der Teil, der im Browser läuft und den man sieht und bedient. Es besteht aus HTML, CSS und JavaScript. Das Backend läuft auf einem Server. Es speichert Daten in einer Datenbank, prüft Anmeldungen und gibt dem Frontend die Daten, die es anzeigt. Das Personalverwaltungssystem deiner Hochschule hat beides, du siehst im Browser nur das Frontend.

Die Prototypen der Schulung bestehen nur aus einem Frontend. Ihre Daten kommen aus einer Excel- oder CSV-Datei, die die Rolle der Datenbank übernimmt. Deine Dienstplan-Übersicht liest also die Liste, die du in Excel führst oder als CSV gespeichert hast, und zeigt sie an.

Daraus folgen zwei Dinge, die du wissen solltest.

- Die Seite liest die Datei nur. Trägst du in der Seite einen Diensttausch ein, ist er beim Neuladen wieder weg, sofern das Projekt keinen Export hat. Änderungen machst du weiter in der Excel-Liste.
- Ohne Backend gibt es keine Anmeldung. Wer die Seite samt Daten bekommt, sieht alles, was darin steht.

Ein reines Frontend braucht keinen eigenen Server mit Datenbank, was den Betrieb für die IT einfach hält. Soll das Werkzeug später Eingaben speichern oder nur bestimmten Personen Daten zeigen, braucht es ein Backend, und das ist eine Entscheidung, die du mit der IT triffst.

### HTML

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.hc4815a5f0d2d053_0_0)

Die Dateien deines Prototyps sind Text, den du lesen kannst. Hier lernst du, wie HTML aufgebaut ist, damit du in `index.html` erkennst, welche Teile die Seite hat.

HTML (HyperText Markup Language) beschreibt Inhalt und Aufbau einer Webseite, also Überschriften, Absätze, Listen und Knöpfe. Als Bild ist HTML der Rohbau eines Hauses. Er legt fest, welche Räume es gibt, und wie sie aussehen, bestimmt CSS. Das Beispiel der Folie ist eine kleine Seite, die Befunde zu einer Datei anzeigt:

```html
<h1>Datei prüfen</h1>

<button id="knopf">
  Befunde anzeigen
</button>

<ul id="liste" hidden>
  <li>Zeile 1: Angabe fehlt</li>
</ul>
```

- Die meisten Elemente stehen zwischen einem öffnenden und einem schließenden Tag. `<h1>` und `</h1>` umschließen die Hauptüberschrift.
- `<button>` ist ein Knopf. Mit `id="knopf"` bekommt er einen Namen, über den JavaScript ihn findet.
- `<ul>` ist eine Liste und `<li>` ein Eintrag darin. `hidden` versteckt die Liste, bis JavaScript sie sichtbar macht.

Der Browser öffnet `index.html`, und diese Datei lädt `style.css` für die Gestaltung und `app.js` für das Verhalten. Die Zeilen, die das tun, stehen in der vollständigen Datei weiter oben und fehlen im Ausschnitt.

In deiner Dienstplan-Übersicht findest du entsprechend eine Überschrift, vielleicht eine Auswahl für die Woche und eine Tabelle (`<table>`), deren Zeilen JavaScript aus den Daten füllt. Wenn du Claude um eine Änderung bittest, kannst du die Stelle über ihre `id` benennen, etwa „Füge über der Tabelle mit `id="wochenplan"` einen Knopf zum Drucken ein“.

### CSS

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.hc4815a5f0d2d053_0_7)

Wie deine Seite aussieht, steht in einer eigenen Datei. Hier lernst du, sie zu lesen, damit du Gestaltungswünsche gezielt formulieren kannst.

CSS (Cascading Style Sheets) bestimmt Farben, Schriften, Abstände und Anordnung. Im Bild des Hauses ist CSS Farbe und Einrichtung, und derselbe Rohbau kann damit ganz unterschiedlich aussehen. Das Beispiel gestaltet die Seite aus dem Abschnitt HTML:

```css
h1 {
  font-size: 28px;
}

button {
  background: teal;
  color: white;
  border-radius: 6px;
}

li {
  color: grey;
}
```

Vor den geschweiften Klammern steht, was gestaltet wird, darin steht, wie.

- `h1` setzt die Schriftgröße jeder Hauptüberschrift auf 28 Pixel.
- `button` gibt jedem Knopf einen blaugrünen Hintergrund (`teal`), weiße Schrift und um 6 Pixel abgerundete Ecken (`border-radius`).
- `li` macht jeden Listeneintrag grau.

Jede Regel gilt für alle Elemente ihrer Art. Bittest du Claude, die Überschrift des Dienstplans größer zu machen, ändert es vermutlich die Regel für `h1`, und jede andere Hauptüberschrift der Seite ändert sich mit. Fallen dir solche Nebenwirkungen auf, sag Claude, welches Element du meinst.

Beim Lesen von CSS lohnt ein Blick auf Kontraste. Graue Schrift auf weißem Grund ist für manche Menschen schwer lesbar. Ob die Farben deiner Seite genug Kontrast haben, kannst du Claude prüfen lassen. Deckt kein Test das ab, sollte `testing.md` es unter dem nennen, was von Hand zu prüfen ist.

### JavaScript

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.hc4815a5f0d2d053_0_14)

Dass deine Seite auf Klicks reagiert und Daten anzeigt, steht in der JavaScript-Datei. Hier lernst du, einen kurzen Ausschnitt davon zu lesen.

JavaScript ist eine Programmiersprache, die im Browser läuft. Sie reagiert auf Klicks, lädt Daten und verändert die Seite. Im Bild des Hauses ist JavaScript die Elektrik, denn erst sie sorgt dafür, dass beim Druck auf den Schalter das Licht angeht. Im Beispiel wird die versteckte Liste sichtbar, wenn jemand auf den Knopf klickt:

```javascript
// Wenn jemand auf den Knopf klickt …
knopf.onclick = () => {
  // … zeige die Liste der Befunde
  liste.hidden = false;
};
```

- Zeilen mit `//` sind Kommentare für Menschen, die der Browser überspringt. Bitte Claude, schwierige Stellen so zu kommentieren, dann kannst du sie lesen.
- `knopf` und `liste` sind die Elemente mit `id="knopf"` und `id="liste"` aus dem HTML. Der Browser macht Elemente mit `id` unter diesem Namen verfügbar. Im Code von Claude steht dafür oft ausführlicher `document.getElementById("knopf")`.
- `knopf.onclick` legt fest, was bei einem Klick geschieht. Das steht zwischen den geschweiften Klammern.
- `liste.hidden = false;` nimmt der Liste das Versteckt-Sein, und der Befund aus dem HTML wird sichtbar.

In deinem Projekt lädt JavaScript meist auch die Daten aus einer JSON-Datei und baut daraus die Tabelle des Dienstplans. Rechnet die Seite etwas, etwa die Stunden einer Person pro Woche, steht die Rechnung ebenfalls in JavaScript. Solche Stellen sollten Tests abdecken, und in `testing.md` siehst du, ob sie es tun.

### JSON

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.hc4815a5f0d2d053_0_21)

Deine Daten liegen für die Seite meist in einer JSON-Datei. Hier lernst du, sie zu lesen, damit du prüfen kannst, ob deine Excel-Liste richtig übernommen wurde.

JSON (JavaScript Object Notation) ist ein Textformat für Daten. Menschen können es lesen, Programme können es verarbeiten. JSON gleicht einem ausgefüllten Formular, in dem jedes Feld einen Namen und einen Wert hat.

```json
[
  {
    "id": "A",
    "werte": null
  },
  {
    "id": "B",
    "werte": ["x", "y"]
  }
]
```

- Die eckigen Klammern außen umschließen eine Liste von Einträgen. Jedes Paar geschweifter Klammern ist ein Formular.
- Jedes Feld besteht aus einem Namen in Anführungszeichen, einem Doppelpunkt und dem Wert.
- Im ersten Eintrag steht als Wert `null`, also nicht erfasst. Daraus macht die Seite den Befund aus dem HTML-Beispiel.
- Im zweiten Eintrag ist der Wert selbst eine Liste mit zwei Einträgen.

In deinem Dienstplan wäre ein Eintrag etwa eine Person an einem Tag, mit Feldern für Datum, Name und Dienst. Fehlt in der Excel-Liste der Dienst, steht in der JSON-Datei `null`, und die Datenprüfung kann daraus eine Warnung machen. Vergleiche einige Einträge mit deiner Excel-Liste. Fehlen Umlaute, sind Datumsangaben verschoben oder ist ein leeres Feld zu einem Wert geworden, liegt der Fehler meist im Skript, das die Datei erzeugt.

Meist erzeugt ein Skript in `scripts/` die JSON-Datei aus deinen Daten in `data/`. Wer die Seite bekommt, bekommt auch diese Daten. Deshalb gehört in die JSON-Datei nichts, was nicht weitergegeben werden darf, und in der Schulung nur erfundene Namen.

### Python

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.pyth_slide)

Bevor die Seite deine Daten anzeigen kann, müssen sie oft umgewandelt werden. Hier lernst du, ein kurzes Python-Skript zu lesen, das diese Arbeit erledigt.

Python ist eine Programmiersprache, die auf deinem Rechner läuft, außerhalb des Browsers. Sie liest Dateien wie Excel oder CSV, rechnet, prüft und schreibt das Ergebnis in eine neue Datei. Sind HTML, CSS und JavaScript Rohbau, Einrichtung und Elektrik des Hauses, ist Python die Werkstatt daneben, in der die Teile entstehen, bevor sie ins Haus kommen. Python eignet sich, um Daten umzuwandeln, Statistik und Auswertungen zu rechnen und viele Dateien auf einmal zu prüfen.

Das Beispiel liest die Eingabetabelle aus `data/` und schreibt daraus `eintraege.json`, die die Seite anzeigt. Du startest es im Terminal mit `python scripts/eintraege.py`.

```python
import csv, json

# Eingabetabelle lesen
with open("data/eingabe.csv",
          encoding="utf-8") as f:
    eintraege = list(csv.DictReader(f))

# Werte als Liste, leere als null
for p in eintraege:
    q = p["werte"]
    p["werte"] = q.split() or None

# als JSON für die Seite speichern
with open("app/eintraege.json", "w",
          encoding="utf-8") as f:
    json.dump(eintraege, f, indent=2,
              ensure_ascii=False)
```

- `import csv, json` lädt die Werkzeuge von Python für CSV- und JSON-Dateien. Zeilen mit `#` sind Kommentare.
- Der erste `with open`-Block öffnet `data/eingabe.csv` mit der Zeichenkodierung UTF-8, damit Umlaute richtig gelesen werden. `csv.DictReader` macht aus jeder Zeile ein Formular mit den Feldnamen aus der Kopfzeile.
- Die Schleife `for p in eintraege` geht jeden Eintrag durch. `q.split()` zerlegt den Text im Feld `werte` an den Leerzeichen in eine Liste. Ist das Feld leer, setzt `or None` den Wert „nicht erfasst“, der in JSON als `null` erscheint.
- Der zweite `with open`-Block öffnet `app/eintraege.json` zum Schreiben (`"w"`). `json.dump` schreibt die Einträge hinein, `indent=2` rückt sie lesbar ein, und `ensure_ascii=False` lässt Umlaute als Umlaute stehen.

Das Skript schreibt in `app/` eine Kopie deiner Daten, und diese Kopie liefert die Seite aus. Änderst du die Excel- oder CSV-Datei, musst du das Skript erneut ausführen, sonst zeigt die Seite den alten Stand. Steht in deinem Projekt ein solches Skript, sollte die README unter „Ordner und Skripte“ sagen, wann und wie du es startest.

### README.md

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.rdm_slide)

Ein Werkzeug, das nur du starten kannst, hilft der Abteilung wenig. Hier lernst du die README kennen, die Datei, über die andere dein Projekt verstehen, und die Vorlage, nach der alle Projekte der Schulung sie schreiben.

Die README.md ist die erste Datei, die jemand in deinem Ordner öffnet. Sie sagt, was das Werkzeug ist, wie man es startet und was es braucht. Sie richtet sich an drei Leserkreise.

- Du selbst findest in drei Monaten über die README wieder in dein Projekt.
- Kolleginnen und Kollegen sehen, ob das Werkzeug zu ihrer Aufgabe passt und wie sie es starten.
- Die IT liest in der Tabelle „Technik auf einen Blick“, welche Sprachen, Abhängigkeiten und Verbindungen nach außen ein Betrieb mit sich bringt.

Die Vorlage (Digital Humanities Craft 2026, README-Vorlage für Hochschulprojekte):

```markdown
# Name des Werkzeugs
Ein Satz: was es tut und für wen.

## Stand
Prototyp, Datum, fachlich geprüft, Freigabe

## Starten
Schritte für eine andere Person

## Technik auf einen Blick
Art der Anwendung, Sprachen, Abhängigkeiten,
Verbindungen nach außen, LLM zur Laufzeit,
Datenhaltung, Anmeldung, Bedarf im Betrieb

## Daten
Herkunft, echt oder erfunden, Personenbezug

## Ordner und Skripte
Je Skript Zweck, Eingabe, Ausgabe, Aufruf

## Geprüft
knowledge/testing.md, knowledge/security-report.md

## Grenzen und offene Fragen

## Zuständig und Entstehung
```

„Stand“ sagt, ob das Werkzeug fachlich geprüft und freigegeben ist, damit niemand einen Prototyp für ein freigegebenes Werkzeug hält. „Geprüft“ verweist auf die beiden Dateien aus Hands-on 3.

Für die Dienstplan-Übersicht stünde unter „Technik auf einen Blick“ etwa, dass sie ein reines Frontend aus HTML, CSS und JavaScript ist, ihre Daten aus einer CSV-Datei liest und keine Anmeldung hat. „LLM zur Laufzeit“ fragt, ob das fertige Werkzeug selbst ein LLM aufruft. Claude hat die Übersicht gebaut, aber die Seite schickt beim Anzeigen nichts an einen Anbieter, und dann steht dort „keins“. Diese Unterscheidung ist für die IT und für den Datenschutz entscheidend.

### Hands-on 4: README nach der Vorlage schreiben

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.ho6_slide)

In diesem Hands-on ersetzt Claude die bisherige README durch eine nach der gemeinsamen Vorlage. Alle Projekte bekommen eine README nach derselben Vorlage. Wer dein Werkzeug nachnutzt oder online stellt, findet Technik, Daten und Grenzen an derselben Stelle wie bei allen anderen Projekten.

1. Schick den Prompt ab und lass Claude arbeiten.
2. Lies die neue README.md.
3. Prüf in „Technik auf einen Blick“ vor allem die Zeilen zu Verbindungen nach außen und LLM zur Laufzeit.
4. Ergänze, was als „offen“ markiert ist und nur du weißt, etwa die Zuständigkeit und den Stand der fachlichen Prüfung.

```
Schreib die README.md dieses Projekts neu. Ändere sonst keine Datei.
1. Verwende die Gliederung der vorherigen Folie: Stand, Starten, Technik auf einen Blick, Daten, Ordner und Skripte, Geprüft, Grenzen und offene Fragen, Zuständig und Entstehung.
2. Lies knowledge/ und den Code. Übernimm aus der alten README, was stimmt.
3. Belege jede Zeile der Tabelle „Technik auf einen Blick“ mit einer Datei. Nenne zu jeder Abhängigkeit Version und Lizenz.
4. Was du nicht belegen kannst, steht als „offen“ da. Schätze nichts.
5. Erklär mir zum Schluss in einfachen Worten, was jede Zeile der Tabelle bedeutet, welche Angaben offen geblieben sind und wer sie klären kann.
```

Die Gliederung steht im Prompt ausgeschrieben, deshalb braucht Claude die Folie nicht zu kennen. Dass jede Zeile der Tabelle mit einer Datei belegt sein muss, verhindert, dass Claude Angaben aus allgemeinem Wissen ergänzt, die für dein Projekt nicht stimmen. Eine Abhängigkeit ist fremder Code, den dein Werkzeug mitbenutzt, etwa eine Bibliothek für Tabellen. Version und Lizenz braucht die IT, um zu beurteilen, ob sie ihn betreiben darf.

Danach prüfst du:

- Die Verbindungen nach außen und ein LLM zur Laufzeit entscheiden darüber, ob Daten deinen Rechner verlassen. Diese Zeilen liest die IT zuerst. Vergleiche sie mit `security-report.md`.
- Steht in der Tabelle eine Angabe ohne Beleg durch eine Datei im Projekt, frag Claude, woher sie stammt.
- Unter „Daten“ steht, dass die Daten erfunden sind.
- Unter „Stand“ trägst du selbst ein, ob du das Werkzeug fachlich geprüft hast. Das ist dein fachliches Urteil, und Claude kann es dir nicht abnehmen.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Anthropic (2026): Agent Skills. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Anthropic (2026): Best practices for Claude Code. https://code.claude.com/docs/en/best-practices
- Anthropic (2026): Computer use tool. https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
- Anthropic (2026): Extend Claude with skills. https://code.claude.com/docs/en/skills
- Anthropic (2026): How Claude remembers your project. https://code.claude.com/docs/en/memory
- Digital Humanities Craft: Promptotyping. https://dhcraft.org/Promptotyping/
- Digital Humanities Craft: promptotyping-skill. https://github.com/DigitalHumanitiesCraft/promptotyping-skill
- Digital Humanities Craft (2026): README-Vorlage für Hochschulprojekte.
- IBM Technology: Vibe Coding vs. Agentic Coding: Which Should You Use? https://youtu.be/h4tHDFCPmQE
- Karpathy, Andrej: Vibe Coding. https://x.com/karpathy/status/1886192184808149383
- Pollin, Christopher (2025): „Haters gonna hate“: Warum die Kritik an Vibe Coding berechtigt ist – und welche Proto-AGI-Potenziale sie übersieht. https://dhcraft.org/excellence/blog/Vibe-Coding
