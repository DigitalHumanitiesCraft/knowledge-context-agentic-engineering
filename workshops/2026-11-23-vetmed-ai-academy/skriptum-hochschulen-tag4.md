---
title: "Agentic Engineering für Hochschulen. Skriptum, Tag 4"
created: 2026-12-02
language: de
status: superseded
superseded-by: lecture-notes.md
---

## Tag 4

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.hc4815a5f0d2d053_0_36)
<!-- Folie 57 ist die Trennfolie des Tages, ihr Link steht hier statt unter einem eigenen Abschnitt -->

Nach diesem Tag hält Git jeden Stand deines Projekts fest, und eine Kopie davon liegt in einem privaten Repository auf GitHub. Du kannst in GitHub Desktop Änderungen ansehen, festhalten, hochladen und mit GitHub abgleichen und weißt, was bei einem Konflikt zu tun ist. Ein gewachsenes Projekt räumst du in einer kontrollierten Aufräumrunde auf, und offene Aufgaben hältst du als Issues im Repository fest.

### Datei und Version

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_0)

Hier lernst du, was eine Version ist und warum sie zählt, sobald ein AI Agent deine Dateien ändert. Eine Datei ist ein benannter Inhalt auf deinem Rechner, etwa Text (.txt), ein Bild (.jpg), Musik (.mp3), TEI XML (.xml) oder JavaScript (.js).

Eine Version ist der Inhalt einer Datei zu einem bestimmten Zeitpunkt. Jede Änderung erzeugt eine neue Version. Die Folie zeigt dieselbe XML-Datei in zwei Versionen.

Version 1:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<memo>
  <body>
     <p>Yoda says,
       “For your support thank I must!”
     </p>
  </body>
</memo>
```

Version 2:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<memo>
  <body>
     <p>Yoda says,
       <q>For your support thank I must!</q>
     </p>
  </body>
</memo>
```

Die erste Zeile weist die Datei als XML in der Zeichenkodierung UTF-8 aus. Das Element `memo` umschließt den Text, `body` seinen Hauptteil und `p` einen Absatz. In Version 1 steht das Zitat in typografischen Anführungszeichen. In Version 2 ist es mit dem Element `q` ausgezeichnet, sodass ein Programm es als Zitat erkennen kann. Alles andere ist gleich geblieben. Genau diesen Unterschied zwischen zwei Versionen zeigt dir Git später Zeile für Zeile an.

Mit dem Begriff Version kannst du benennen, was ein Agent verändert hat und wohin du zurückwillst. Ändert Claude die Seite, die deinen Dienstplan im Browser zeigt, entsteht eine neue Version der Datei. Passt die Änderung nicht, brauchst du die alte Version. Dein Ordner allein kennt aber nur den jeweils letzten Stand jeder Datei, die früheren hält erst Git fest.

### Git und GitHub

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.git1_slide)

Hier lernst du, wie Git die Versionen deines ganzen Projekts festhält und wozu GitHub dient. Git ist eine Versionsverwaltung, ein System, das Änderungen an Dateien über die Zeit aufzeichnet, sodass du frühere Versionen zurückholen und Stände miteinander vergleichen kannst (Chacon und Straub 2014). Git hält jeden Stand deines Ordners auf deinem Rechner fest.

Ein Repository ist ein Ordner, dessen Versionsgeschichte Git führt. Dein Ordner `kursprojekt` mit der Dienstplan-Übersicht, den Wissensdokumenten und den Beispieldaten wird in Hands-on 5 zu einem Repository. Mit dem Begriff unterscheidest du das Repository auf deinem Rechner von seiner Kopie auf einem Remote-Server, etwa bei GitHub.

Ein Commit ist ein festgehaltener Stand deines Repositorys mit einer kurzen Nachricht. Hat Claude die Übersicht um einen Filter nach Wochentagen ergänzt und du hast ihn geprüft, hältst du diesen Stand mit der Nachricht „Filter nach Wochentagen ergänzt“ fest. Zu jedem Commit kommst du zurück, und zwischen zwei Commits siehst du, was sich geändert hat.

Für Promptotyping heißt das, dass ein Commit den ganzen Promptotype sichert, also die lauffähige Übersicht zusammen mit den Beispieldaten, den Wissensdokumenten und den Prüfungen, aus denen sie entstanden ist. Macht eine spätere Änderung des Agents etwas schlechter, vergleichst du mit dem letzten guten Commit und nimmst die Änderung zurück.

Push heißt, deine Commits auf GitHub oder GitLab hochzuladen, Pull heißt, neue Commits von dort in deinen Ordner zu holen. Arbeitest du im Büro und zu Hause an der Übersicht, lädst du im Büro mit Push hoch und holst die Stände zu Hause mit Pull. So bleiben dein Rechner, GitHub und ein anderer Rechner auf demselben Stand. GitHub und GitLab sind Plattformen, die Repositories im Netz bereitstellen.

Was du auf GitHub hochlädst, liegt auf den Servern eines externen Anbieters. Lade deshalb nur hoch, was keine Daten der Hochschule enthält. Ein Repository zu deiner Arbeit legst du immer privat an, und echte Daten, etwa der wirkliche Dienstplan mit den Namen deiner Kolleginnen und Kollegen, kommen nie auf GitHub, auch nicht in ein privates Repository. Zum Weiterlernen nennt die Folie ein Buch, einen Onlinekurs, einen Überblicksartikel und zwei Tutorials (siehe Quellen).

### Aufräumrunde Prompt

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h55c9e99441d68041_0_108)

Nach einigen Tagen Arbeit enthält ein Projekt Doppeltes und Überholtes. Hier lernst du, es aufräumen zu lassen, ohne dabei Wissen zu verlieren. Im Dienstplan-Projekt liegen dann etwa zwei Wissensdokumente, die beide die Schichtarten beschreiben, eine alte Testseite und Gestaltungsregeln im CSS, die keine Seite mehr verwendet. Claude verteilt die Analyse auf Subagents und liest zuerst nur. Erst wenn du die begründete Liste gesehen und freigegeben hast, ändert es etwas. So entscheidest du über jede Löschung und jede Zusammenführung selbst.

1. Ist dein Projekt schon mit Git versioniert (Hands-on 5), halte den aktuellen Stand vorher mit einem Commit fest. Dann kannst du jeden Schritt der Aufräumarbeit mit dem Stand davor vergleichen und notfalls zurücknehmen.
2. Schick den Prompt ab.
3. Lies die Liste. Prüfe bei jedem Dokument, das zusammengeführt werden soll, wo jede seiner Aussagen danach steht.
4. Gib frei, was du übernehmen willst, und streiche den Rest.
5. Öffne danach die Übersicht im Browser und prüfe, ob sie wie vorher funktioniert.

```
Wir machen eine kontrollierte Aufräumrunde in diesem gewachsenen Projekt. Orchestriere dafür Subagents und analysiere zuerst nur lesend:
* Wo gibt es Redundanzen in den Wissensdokumenten und welche Dokumente können wir zusammenführen? Liste und begründe das!
* Wo gibt es Code (CSS, HTML, JS etc.), den wir löschen können?
* Welche Dateien können wir grundsätzlich löschen?
Lege mir die Ergebnisse als begründete Liste vor und warte auf meine Freigabe, bevor du etwas änderst. Stelle sicher, dass beim Löschen und Zusammenführen keine wichtigen Informationen verloren gehen.
```

Die Runde löst Redundanzen auf und löscht Dateien. Derselbe Ablauf aus Analyse, begründeter Liste und Freigabe eignet sich für ein Refactoring. Refactoring heißt, Code umzubauen, ohne dass sich sein Verhalten ändert. Claude fasst etwa drei fast gleiche Funktionen, die je eine Schichtart einfärben, zu einer zusammen, und die Übersicht sieht danach genauso aus wie vorher. Mit dem Begriff trennst du das Aufräumen des Codes von einer Änderung dessen, was das Werkzeug tut. Der Beispiel-Prompt dafür lautet:

```
Refactore das HTML, CSS und JavaScript, ohne das Verhalten der Seite zu ändern. Liste und begründe jede geplante Änderung und warte auf meine Freigabe, bevor du etwas änderst.
```

### Hands-on 5: GitHub einrichten

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.git3_slide)

In diesem Hands-on bekommt dein Projekt eine Versionsgeschichte und eine Kopie in einem privaten Repository auf GitHub. Claude Code führt dich durch die Befehle. Konto, Passwort und Anmeldung erledigst du selbst, und Claude bekommt keine Anmeldedaten zu sehen, weil alles im Chat an den Anbieter des LLM geht. Git muss auf deinem Rechner installiert sein. Im Kurs hatte das die IT erledigt, sonst bittest du deine IT darum.

1. Leg auf https://github.com/signup selbst ein Konto mit deiner Hochschuladresse an.
2. Schick Prompt 1 ab. Claude prüft, ob Git installiert ist, und führt dich durch drei Schritte, ein neues Repository anlegen, dein Projekt damit verbinden und den ersten Commit machen.
3. Leg das Repository auf github.com selbst an, wenn Claude dich dazu auffordert. Über das Plus-Symbol oben rechts wählst du New repository, gibst einen der vorgeschlagenen Namen ein und stellst die Sichtbarkeit auf privat. Die Optionen für README, `.gitignore` und Lizenz lässt du leer, weil sie beim ersten Hochladen eines bestehenden Projekts zu Fehlern führen können. Dann klickst du Create repository.
4. Sieh dir die Liste der Dateien an, die Claude vor dem ersten Commit zeigt, und gib erst danach frei.
5. Verlangt Git beim ersten Push eine Anmeldung bei GitHub, meldest du dich selbst an, im Browser und nie im Chat.
6. Vereinbar mit Prompt 2 eine Regel, wann und wie künftig committet wird.

Prompt 1:

```
Ich möchte dieses Projekt mit Git versionieren und in ein privates Repository auf GitHub hochladen. Ich habe Git noch nie benutzt, führ mich Schritt für Schritt durch und stell mir Fragen einzeln. Passwörter gebe ich nur im Browser ein, nie im Chat.

Prüf zuerst, ob Git installiert ist und du hier Git-Befehle ausführen darfst. Schlag mir dann drei kurze Namen für das Repository vor. Zeig mir vor dem ersten Commit, welche Dateien hineinkommen, und lass Schlüssel und vertrauliche Daten draußen. Das Repository auf github.com lege ich selbst an, sag mir, wie.
```

Prompt 2:

```
Lass uns eine Regel vereinbaren, wann und wie du künftig committest. Schlag mir eine kurze Regel vor: nach welchen Arbeitsschritten ein Commit sinnvoll ist, wie die Nachricht formuliert wird und dass du mir vor jedem Commit zeigst, welche Dateien hineinkommen. Wenn ich zustimme, halte die Regel in der CLAUDE.md fest und lass den Rest der Datei unverändert.
```

Danach prüfst du:

- In der Dateiliste des ersten Commits stehen weder Schlüssel noch echte Daten. Was einmal in einem Commit steht, bleibt in der Versionsgeschichte, auch wenn du die Datei später entfernst. Schlägt Claude eine Datei `.gitignore` vor, die Git sagt, welche Dateien es übergehen soll, lass dir jeden Eintrag erklären.
- Das Repository ist auf github.com als privat gekennzeichnet.
- Der Hook aus Hands-on 0 sperrt Befehle, die aus deinem Arbeitsordner hinausführen. Im Kurs hat er funktioniert und war für Git fast zu streng, deshalb wurde die Sperre dort angepasst. Meldet Claude eine Sperre, lass dir erklären, welcher Befehl gesperrt wurde und warum. Claude kann die Sperre nicht selbst lockern, weil der Ordner `.claude` gesperrt ist, und für die angepasste Fassung wendest du dich an die Kursleitung.
- Die Commit-Regel steht in der CLAUDE.md, und der Rest der Datei, insbesondere der Abschnitt zu den Grenzen, ist unverändert.

### GitHub Desktop

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_202)

GitHub Desktop ist ein Programm von GitHub, das Git-Vorgänge als Fenster und Schaltflächen zeigt. Hier lernst du, damit Commits zu machen, sie hochzuladen und die Versionsgeschichte anzusehen, ohne einen Befehl einzutippen. Das ist nützlich, weil du dort siehst, was Claude Code oder du selbst geändert habt, bevor es festgehalten wird. Bei GitHub Desktop meldest du dich selbst mit deinem GitHub-Konto an. Dein Projekt fügst du unter Windows über File > Add local repository hinzu, wählst mit Choose... den Ordner `kursprojekt` und bestätigst mit Add repository. Die Namen der Bereiche und Schaltflächen geben den Stand November 2026 wieder.

- Einen Commit machst du im Bereich Changes. Dort stehen links die geänderten Dateien und rechts die geänderten Zeilen der ausgewählten Datei. Hat Claude die Farben der Schichtarten geändert, siehst du etwa in der CSS-Datei, welche Zeilen weggefallen und welche hinzugekommen sind. Du setzt bei den Dateien, die in den Commit sollen, ein Häkchen, schreibst in das Feld Summary eine kurze Nachricht und klickst Commit to main. `main` ist der Name des Hauptstrangs deiner Versionsgeschichte.
- Push origin in der Leiste oben lädt deine Commits auf GitHub. `origin` ist der übliche Name, unter dem dein Ordner das Repository auf GitHub kennt.
- Unter History stehen alle Commits mit Nachricht und Zeitpunkt, auch die, die Claude im Terminal gemacht hat. Ein Klick auf einen Commit zeigt die Änderungen, die er enthält.

Die History ist der Ort, an dem du nachliest, was in deinem Projekt wann geschehen ist. Deshalb lohnt eine Nachricht, die sagt, was sich geändert hat. Eine Nachricht wie „Filter nach Wochentagen ergänzt“ verstehst du auch nach drei Wochen noch.

### Abgleichen

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_230)

Sobald dein Repository auf GitHub liegt, kann sich dort etwas ändern, ohne dass dein Ordner es weiß. Hier lernst du, beide Stände abzugleichen und mit einem Konflikt umzugehen.

Fetch heißt, bei GitHub nachzufragen, ob es neue Commits gibt, ohne an deinen Dateien etwas zu ändern (Chacon und Straub 2014). Hast du am Vorabend zu Hause an der Übersicht gearbeitet, zeigt dir Fetch origin am Morgen im Büro, dass auf GitHub neue Commits liegen. Gibt es welche, holt Pull origin sie in deinen Ordner. Ein Fetch vor dem Weiterarbeiten verhindert, dass du auf einem veralteten Stand aufbaust.

Ein Konflikt entsteht, wenn zwei Änderungen sich nicht von selbst zusammenführen lassen. Ändert deine Kollegin auf GitHub die Überschrift der Übersicht und du in deinem Ordner dieselbe Zeile anders, kann Git nicht wissen, welche Fassung gilt. Änderungen an verschiedenen Zeilen oder verschiedenen Dateien führt Git selbst zusammen. Bei derselben Zeile entscheidest du, welche Fassung bleibt, oder lässt Claude zusammenführen. Das passiert vor allem, wenn mehrere an einem Repository arbeiten, und wer allein an einem Rechner arbeitet, begegnet einem Konflikt selten.

In der Demo im Kurs wurde README.md auf github.com geändert und die Änderung in den Ordner geholt. So spielst du das nach:

1. Öffne dein Repository auf github.com, bearbeite dort README.md und halte die Änderung mit einem Commit fest.
2. Klick in GitHub Desktop auf Fetch origin.
3. Klick auf Pull origin.
4. Öffne README.md in deinem Ordner und prüfe, ob die Änderung angekommen ist.

Meldet Git einen Konflikt, hilft dieser Prompt:

```
Git meldet einen Konflikt. Zeig mir für jede betroffene Stelle beide Fassungen nebeneinander und erklär mir in einfachen Worten, worin sie sich unterscheiden. Schlag mir eine zusammengeführte Fassung vor und warte auf meine Freigabe, bevor du etwas änderst oder committest.
```

### Issues

[Zur Folie](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_308)

Ein Issue ist eine Aufgabe im Repository, mit Beschreibung, Checkliste und Kommentaren. Für die Dienstplan-Übersicht wäre das etwa „Feiertage in der Übersicht markieren“, mit einer Checkliste aus Feiertagsliste anlegen, Feiertage farbig hervorheben und Ansicht prüfen. Hier lernst du, offene Aufgaben so festzuhalten, dass du und andere mit Zugriff auf das Repository neben dem Code sehen, was offen ist und was dazu besprochen wurde.

1. Lass Claude mit dem Prompt Vorschläge für Issues aus deinem Journal formulieren.
2. Öffne dein Repository auf github.com, wähle den Reiter Issues und klicke New issue.
3. Trag den Titel ein und füge die Beschreibung mit der Checkliste in das Textfeld ein. Ein Punkt der Checkliste beginnt mit `- [ ]` und wird auf GitHub zu einem Kästchen, das du abhaken kannst.
4. Klick auf Submit new issue.

```
Lies knowledge/journal.md und sammle die offenen Punkte. Formuliere für jeden einen Vorschlag für ein GitHub Issue mit kurzem Titel, einer Beschreibung in zwei bis drei Sätzen und einer Checkliste im Format - [ ]. Lass Namen und echte Daten weg. Die Issues lege ich selbst auf github.com an.
```

Auch in einem privaten Repository gehören in ein Issue keine Namen und keine echten Daten, denn es liegt wie der Code auf den Servern von GitHub.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Blischak, John D., Emily R. Davenport und Greg Wilson (2016): A quick introduction to version control with Git and GitHub. PLoS Computational Biology 12(1), e1004668. https://doi.org/10.1371/journal.pcbi.1004668. Ein Überblicksartikel.
- Chacon, Scott und Ben Straub (2014): Pro Git. https://git-scm.com/book
- openHPI: Let’s Git. Versionsverwaltung und OpenSource. https://open.hpi.de/courses/git2020. Ein niederschwelliger Onlinekurs für den Einstieg.
- W3Schools: Git and GitHub Introduction. https://www.w3schools.com/git/git_intro.asp?remote=github. Ein Tutorial zum Nachklicken.
- Amigoscode (2021): Git and GitHub Tutorial For Beginners. Full Course. https://www.youtube.com/watch?v=3fUbBnN_H2c. Eine Einführung auf YouTube, die sich an Programmiererinnen und Programmierer richtet.
