---
title: "Agentic Engineering für Hochschulen. Skriptum, Kapitel 7 und 8"
created: 2026-12-02
language: de
status: draft
---

## 7. Versionieren

Nach diesem Kapitel hält Git jeden Stand deines Projekts fest, und eine Kopie davon liegt in einem privaten Repository auf GitHub. Du kannst in GitHub Desktop Änderungen ansehen, festhalten, hochladen und mit GitHub abgleichen. Du weißt, was bei einem Konflikt zu tun ist. Ein gewachsenes Projekt räumst du in einer kontrollierten Aufräumrunde auf, und offene Aufgaben hältst du als Issues im Repository fest.

### Datei und Version

[Zur Folie „Datei und Version“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_0)

Hier lernst du, was eine Version ist und warum sie zählt, sobald ein AI Agent deine Dateien ändert. Eine Datei ist ein benannter Inhalt auf deinem Rechner. Die Folie nennt als Beispiele Text (.txt), Bild (.jpg), Musik (.mp3), TEI XML (.xml) und JavaScript (.js).

> Der Inhalt einer Datei zu einem bestimmten Zeitpunkt

So bestimmt die Folie eine Version. Eine Datei hat also im Lauf der Zeit viele Versionen. Jede hält fest, wie die Datei zu einem bestimmten Zeitpunkt aussah.

> Jede Änderung erzeugt eine neue Version

Schon ein einziges geändertes Zeichen ergibt eine neue Version. Die Folie zeigt dieselbe XML-Datei in zwei Versionen.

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

Version 2:[^k7-1]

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

Die erste Zeile weist die Datei als XML in der Zeichenkodierung UTF-8 aus. Das Element `memo` umschließt den Text, `body` seinen Hauptteil und `p` einen Absatz. In Version 1 steht das Zitat in typografischen Anführungszeichen. In Version 2 ist es mit dem Element `q` ausgezeichnet. So kann ein Programm es als Zitat erkennen. Alles andere ist gleich geblieben. Genau diesen Unterschied zwischen zwei Versionen zeigt dir Git später Zeile für Zeile an.

Mit dem Begriff Version kannst du benennen, was ein Agent verändert hat und wohin du zurückwillst. Ändert Claude die Seite, die deinen Dienstplan im Browser zeigt, entsteht eine neue Version der Datei. Passt die Änderung nicht, brauchst du die alte Version. Dein Ordner allein kennt aber nur den jeweils letzten Stand jeder Datei. Die früheren Stände hält erst Git fest.

### Git und GitHub

[Zur Folie „Git und GitHub“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.git1_slide)

Hier lernst du, wie Git die Versionen deines ganzen Projekts festhält und wozu GitHub dient.

> Git hält jeden Stand deines Ordners auf deinem Rechner fest.

Git ist eine Versionsverwaltung. Das ist ein System, das Änderungen an Dateien über die Zeit aufzeichnet. Damit kannst du frühere Versionen zurückholen und Stände miteinander vergleichen.[^k7-2]

Ein Repository ist ein Ordner, dessen Versionsgeschichte Git führt. Dein Ordner `kursprojekt` mit der Dienstplan-Übersicht, den Wissensdokumenten und den Beispieldaten wird im Abschnitt „Hands-on 5: GitHub einrichten“ zu einem Repository. Mit dem Begriff unterscheidest du das Repository auf deinem Rechner von seiner Kopie auf einem Remote-Server. Ein Remote-Server ist ein Rechner im Netz, etwa bei GitHub, der eine Kopie deines Repositorys bereithält.[^k7-3]

> Commit: ein festgehaltener Stand mit kurzer Nachricht. Du kommst zu jedem Stand zurück.

Ein Commit hält den Stand deines ganzen Repositorys fest. Hat Claude die Übersicht um einen Filter nach Wochentagen ergänzt und du hast ihn geprüft, hältst du diesen Stand mit der Nachricht „Filter nach Wochentagen ergänzt“ fest. Zu jedem Commit kommst du zurück. Zwischen zwei Commits siehst du, was sich geändert hat.

Für Promptotyping heißt das, dass ein Commit die lauffähige Übersicht zusammen mit den Beispieldaten, den Wissensdokumenten und den Tests sichert, aus denen sie entstanden ist. Macht eine spätere Änderung des Agents etwas schlechter, vergleichst du mit dem letzten guten Commit und nimmst die Änderung zurück.

> Push lädt deine Commits auf GitHub oder GitLab, Pull holt neue Stände.

GitHub und GitLab sind Plattformen, die Repositories im Netz bereitstellen. Push heißt, deine Commits dorthin hochzuladen. Pull heißt, neue Commits von dort in deinen Ordner zu holen. Arbeitest du im Büro und zu Hause an der Übersicht, lädst du im Büro mit Push hoch und holst die Stände zu Hause mit Pull. So bleiben dein Rechner, GitHub und ein anderer Rechner auf demselben Stand. Die Folie zeigt das als Bild.

```
Dein Rechner  -- Push -->   GitHub            -- Pull -->   Anderer Rechner
(Commits)     <-- Pull --   (Remote-Server)   <-- Push --
```

Ein Repository auf GitHub ist auch das, womit eine Cloud-Session von Claude Code arbeitet. Beim Start einer solchen Session wählst du ein Repository statt eines Ordners auf deinem Rechner, und der Agent arbeitet in einer abgeschotteten Umgebung. Wie du eine Cloud-Session startest, steht im Abschnitt „Claude Code starten“. Bis dein Projekt ein Repository auf GitHub hat, arbeitest du lokal.

> Lade nur hoch, was keine Daten der Universität enthält.

Was du auf GitHub hochlädst, liegt auf den Servern eines externen Anbieters. Lade deshalb nur hoch, was keine Daten deiner Hochschule enthält. Ein Repository zu deiner Arbeit legst du immer privat an. Echte Daten, etwa der wirkliche Dienstplan mit den Namen deiner Kolleginnen und Kollegen, kommen nie auf GitHub, auch nicht in ein privates Repository. Das gilt auch für ein Repository, mit dem eine Cloud-Session arbeitet. Zum Weiterlernen nennt die Folie ein Buch, einen Onlinekurs, einen Überblicksartikel und zwei Tutorials. Sie stehen unter „Quellen und Weiterführendes“ am Ende des Kapitels.

### Ein Projekt aufräumen

[Zur Folie „Aufräumrunde Prompt“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h55c9e99441d68041_0_108)

Nach längerer Arbeit enthält ein Projekt Doppeltes und Überholtes. Hier lernst du, es aufräumen zu lassen, ohne dabei Wissen zu verlieren. Im Dienstplan-Projekt liegen dann etwa zwei Wissensdokumente, die beide die Schichtarten beschreiben, eine alte Testseite und Gestaltungsregeln im CSS, die keine Seite mehr verwendet.

Die Folie nennt zwei Ziele einer solchen Runde, Redundanzen auflösen und Dateien löschen. Claude verteilt die Analyse auf Subagents und liest zuerst nur. Erst wenn du die begründete Liste gesehen und freigegeben hast, ändert es etwas. So entscheidest du über jede Löschung und jede Zusammenführung selbst.

1. Ist dein Projekt schon mit Git versioniert (Abschnitt „Hands-on 5: GitHub einrichten“), halte den aktuellen Stand vorher mit einem Commit fest. Dann kannst du jeden Schritt der Aufräumarbeit mit dem Stand davor vergleichen und notfalls zurücknehmen.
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

Derselbe Ablauf aus Analyse, begründeter Liste und Freigabe eignet sich für ein Refactoring. Refactoring heißt, Code umzubauen, ohne dass sich sein Verhalten ändert.[^k7-4] Claude fasst etwa drei fast gleiche Funktionen, die je eine Schichtart einfärben, zu einer zusammen, und die Übersicht sieht danach genauso aus wie vorher. Mit dem Begriff trennst du das Aufräumen des Codes von einer Änderung dessen, was das Werkzeug tut. Der Beispiel-Prompt dafür lautet:[^k7-5]

```
Refactore das HTML, CSS und JavaScript, ohne das Verhalten der Seite zu ändern. Liste und begründe jede geplante Änderung und warte auf meine Freigabe, bevor du etwas änderst.
```

### Hands-on 5: GitHub einrichten

[Zur Folie „Hands-on 5: GitHub einrichten“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.git3_slide)

In diesem Hands-on bekommt dein Projekt eine Versionsgeschichte und eine Kopie in einem privaten Repository auf GitHub. Claude Code führt dich durch die Befehle. Konto, Passwort und Anmeldung erledigst du selbst. Claude bekommt keine Anmeldedaten zu sehen, weil alles im Chat an den Anbieter des LLM geht. Git muss auf deinem Rechner installiert sein. Ist es das nicht, bittest du deine IT darum.[^k7-6]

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

- In der Dateiliste des ersten Commits stehen weder Schlüssel noch echte Daten. Was einmal in einem Commit steht, bleibt in der Versionsgeschichte, auch wenn du die Datei später entfernst. Schlägt Claude eine Datei `.gitignore` vor, lass dir jeden Eintrag erklären. Diese Datei sagt Git, welche Dateien es übergehen soll.
- Das Repository ist auf github.com als privat gekennzeichnet.
- Der Hook aus dem Abschnitt „Hands-on 0: Arbeitsordner anlegen und absichern“ sperrt Befehle, die aus deinem Arbeitsordner hinausführen, und kann dabei auch Git-Befehle treffen.[^k7-7] Meldet Claude eine Sperre, lass dir erklären, welcher Befehl gesperrt wurde und warum. Claude kann die Sperre nicht selbst lockern, weil der Ordner `.claude` gesperrt ist. Für eine Anpassung wendest du dich an die Person, die deinen Startordner eingerichtet hat.
- Die Commit-Regel steht in der CLAUDE.md, und der Rest der Datei, insbesondere der Abschnitt zu den Grenzen, ist unverändert.

### GitHub Desktop

[Zur Folie „GitHub Desktop“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_202)

GitHub Desktop ist ein Programm von GitHub, das Git-Vorgänge als Fenster und Schaltflächen zeigt. Hier lernst du, damit Commits zu machen, sie hochzuladen und die Versionsgeschichte anzusehen, ohne einen Befehl einzutippen. Das ist nützlich, weil du dort siehst, was Claude Code oder du selbst geändert habt, bevor es festgehalten wird.

Bei GitHub Desktop meldest du dich selbst mit deinem GitHub-Konto an. Dein Projekt fügst du unter Windows über File > Add local repository hinzu, wählst mit Choose... den Ordner `kursprojekt` und bestätigst mit Add repository.[^k7-8]

> Unter Changes stehen die geänderten Dateien, rechts die geänderten Zeilen.

Im Bereich Changes stehen links die geänderten Dateien. Rechts siehst du die geänderten Zeilen der ausgewählten Datei. Hat Claude die Farben der Schichtarten geändert, siehst du etwa in der CSS-Datei, welche Zeilen weggefallen und welche hinzugekommen sind.

> Häkchen setzen, Nachricht schreiben, Commit to main.

So machst du einen Commit. Du setzt bei den Dateien, die in den Commit sollen, ein Häkchen. In das Feld Summary schreibst du eine kurze Nachricht. Dann klickst du Commit to main. `main` ist der Name des Hauptstrangs deiner Versionsgeschichte.

> Push origin oben rechts lädt deine Commits auf GitHub.

`origin` ist der übliche Name, unter dem dein Ordner das Repository auf GitHub kennt. Push origin lädt also deine Commits in dieses Repository.

> Unter History stehen alle Commits. Ein Klick zeigt die Änderungen.

Unter History stehen alle Commits mit Nachricht und Zeitpunkt, auch die, die Claude im Terminal gemacht hat. Ein Klick auf einen Commit zeigt die Änderungen, die er enthält. Die History ist der Ort, an dem du nachliest, was in deinem Projekt wann geschehen ist. Deshalb lohnt eine Nachricht, die sagt, was sich geändert hat. Eine Nachricht wie „Filter nach Wochentagen ergänzt“ verstehst du auch nach drei Wochen noch.

### Stände abgleichen und Konflikte lösen

[Zur Folie „Abgleichen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_230)

Sobald dein Repository auf GitHub liegt, kann sich dort etwas ändern, ohne dass dein Ordner es weiß. Hier lernst du, beide Stände abzugleichen und mit einem Konflikt umzugehen.

> Fetch origin fragt GitHub, ob es neue Commits gibt.

Fetch heißt, bei GitHub nachzufragen, ob es neue Commits gibt. An deinen Dateien ändert Fetch dabei nichts.[^k7-9] Hast du am Vorabend zu Hause an der Übersicht gearbeitet, zeigt dir Fetch origin am Morgen im Büro, dass auf GitHub neue Commits liegen.

> Gibt es welche, holt Pull origin sie in deinen Ordner.

Erst Pull origin verändert deinen Ordner. Ein Fetch vor dem Weiterarbeiten verhindert, dass du auf einem veralteten Stand aufbaust.

So spielst du das einmal nach:[^k7-10]

1. Öffne dein Repository auf github.com, bearbeite dort README.md und halte die Änderung mit einem Commit fest.
2. Klick in GitHub Desktop auf Fetch origin.
3. Klick auf Pull origin.
4. Öffne README.md in deinem Ordner und prüfe, ob die Änderung angekommen ist.

Ein Konflikt entsteht, wenn zwei Änderungen sich nicht von selbst zusammenführen lassen.[^k7-11]

> Änderungen an verschiedenen Zeilen führt Git selbst zusammen.

Ändert deine Kollegin auf GitHub die Überschrift der Übersicht und du in deinem Ordner die Farbe einer Schichtart, liegen die Änderungen in verschiedenen Zeilen. Git führt sie zusammen, ohne dich zu fragen. Das gilt auch für Änderungen an verschiedenen Dateien.

> Ändern zwei Personen dieselbe Zeile, entscheidest du, welche Fassung bleibt, oder lässt Claude zusammenführen.

Ändert deine Kollegin die Überschrift der Übersicht und du dieselbe Zeile anders, kann Git nicht wissen, welche Fassung gilt. Dann entscheidest du. Meldet Git einen Konflikt, hilft dieser Prompt:

```
Git meldet einen Konflikt. Zeig mir für jede betroffene Stelle beide Fassungen nebeneinander und erklär mir in einfachen Worten, worin sie sich unterscheiden. Schlag mir eine zusammengeführte Fassung vor und warte auf meine Freigabe, bevor du etwas änderst oder committest.
```

> Das passiert vor allem, wenn mehrere an einem Repository arbeiten.

Wer allein an einem Rechner arbeitet, begegnet einem Konflikt selten.

### Aufgaben als Issues festhalten

[Zur Folie „Issues“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_308)

Hier lernst du, offene Aufgaben so festzuhalten, dass du und andere mit Zugriff auf das Repository neben dem Code sehen, was offen ist und was dazu besprochen wurde.

> Ein Issue ist eine Aufgabe im Repository, mit Beschreibung, Checkliste und Kommentaren.

Für die Dienstplan-Übersicht wäre ein Issue etwa „Feiertage in der Übersicht markieren“. Die Checkliste enthält dann drei Punkte, Feiertagsliste anlegen, Feiertage farbig hervorheben und Ansicht prüfen. In den Kommentaren hältst du fest, was dazu besprochen wurde.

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

## 8. Mit echten Daten arbeiten

Nach diesem Kapitel kannst du einen Prototyp mit echten Daten testen, ohne dass Claude Code diese Daten zu sehen bekommt. Du trennst dafür einen Entwicklungsordner von einem Produktivordner und startest die Anwendung über einen lokalen Webserver. Eine Regel in der CLAUDE.md sagt Claude, wo es nicht zugreift. Auffälligkeiten aus dem Test gibst du in Worten an Claude zurück, und die Runde wiederholt sich, bis die Anwendung mit den echten Daten so arbeitet, wie sie soll.

### Entwicklung und Produktivsystem

[Zur Folie „Entwicklung und Produktivsystem“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_163)

Bis hierhin hat Claude Code nur mit Beispieldaten gearbeitet. Hier lernst du, warum das auch dann so bleibt, wenn dein Prototyp echte Daten verarbeiten soll, und wie weit die Absicherung deines Ordners reicht.

Ein Produktivsystem ist die Fassung einer Anwendung, mit der echte Arbeit läuft.[^k7-12] Die Dienstplan-Übersicht im Produktivsystem liest die echte Excel-Liste mit Namen, Diensten und Abwesenheiten. In der Entwicklung baut Claude an einer Liste mit erfundenen Namen. Mit dieser Unterscheidung legst du fest, wo echte Daten liegen dürfen und wo Claude Code arbeitet.

#### Umwege zu den echten Daten

> Ein Hook oder eine Regel schützt nicht zu 100 %.

Die Folie nennt das Problem und zwei Umwege, auf denen Claude Code trotzdem an echte Daten kommen kann.

> Claude schreibt ein Python-Skript, das Dateien außerhalb des Arbeitsordners liest.

Der Hook sieht in diesem Fall nur den Aufruf des Skripts. Was das Skript danach liest, prüft er nicht.

> Claude ruft localhost auf, während der Prototyp mit den echten Daten läuft.

Localhost ist die Adresse deines eigenen Rechners. Läuft dort die Dienstplan-Übersicht mit der echten Liste, kann ein Aufruf dieser Adresse die echten Daten zurückgeben.

#### Lösungen in drei Stufen

> Minimum: Regel in der CLAUDE.md, Zugriffssperren in den Einstellungen, Automatik-Modi abschalten (am besten über verwaltete Einstellungen, die das Projekt nicht überschreiben kann).

Das Minimum besteht aus drei Teilen. Die Regel in der CLAUDE.md sagt Claude, wo es nicht zugreift. Die Zugriffssperren in den Einstellungen setzen das technisch durch. Abgeschaltete Automatik-Modi wie Auto sorgen dafür, dass Claude vor heiklen Schritten fragt. Verwaltete Einstellungen (Managed Settings) verteilt deine Hochschule zentral. Sie lassen sich durch keine Projekt- oder Benutzereinstellung überschreiben.[^k7-13]

> Besser: Echte Daten nur während des Tests einbinden (z. B. verschlüsseltes Laufwerk), danach aushängen und den Webserver beenden.

Die echten Daten sind dann nur während des Tests erreichbar. Ein Umweg findet außerhalb des Tests nichts.

> Sauber: Claude komplett einschließen, im Dev Container (Docker) oder in der Cloud. Dann existiert der Produktivordner für Claude gar nicht.

Ein Dev Container ist eine abgeschottete Umgebung, die das Programm Docker auf deinem Rechner bereitstellt.[^k7-14] Die Cloud meint eine Cloud-Session von Claude Code, wie sie der Abschnitt „Claude Code starten“ beschreibt. In beiden Fällen sieht Claude Code nur, was in dieser Umgebung liegt.

#### Grenzen

> Unter Windows gibt es die eingebaute Sandbox nur über WSL2.

WSL2 ist das Windows-Subsystem für Linux. Unter nativem Windows führt Claude Code Befehle ohne Sandbox aus.[^k7-13]

> Was Claude einmal gelesen hat, ist an das LLM übertragen.

Keine spätere Sperre holt es zurück.

> Ruft der Prototyp selbst die API eines LLM auf, gehen die echten Daten dorthin, egal wie gut der Ordner gesperrt ist.

Die Sperre des Ordners richtet sich gegen Claude Code. Schickt der Prototyp selbst Daten an einen Dienst, hält ihn diese Sperre nicht auf.

> Fazit: Lokal gibt es keine hundertprozentige Sperre. Je sensibler die Daten, desto höher die Stufe.

Die Folie schließt mit dem Satz „Claude Code in der Cloud ist eine Lösung“. Für den Dienstplan mit Krankmeldungen heißt das, dass echte Daten den Entwicklungsordner nie betreten und an keinen Cloud-Dienst gehen, den deine Hochschule nicht freigegeben hat.

### Fehler, die erst mit echten Daten auffielen

[Zur Folie „Fehler, die erst mit echten Daten auffielen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.prod_probe_slide)

Beispieldaten erfindest du nach deiner Beschreibung der echten Daten, und diese Beschreibung weicht an manchen Stellen von der Wirklichkeit ab. Hier lernst du zwei Fehlerarten kennen, die erst im Test mit echten Daten sichtbar wurden, und wie du sie zurückmeldest.[^k7-15]

> Claude schrieb Inhalte ab und zu fest in die Seite, statt sie aus den Daten zu lesen. Mit den Beispieldaten fiel das nicht auf.

Enthält die Beispielliste drei erfundene Personen, stehen in der Personenauswahl der Übersicht vielleicht genau diese drei Namen im Code. Mit den Beispieldaten sieht alles richtig aus. Mit der echten Liste fehlen alle anderen.

> Erfundene und echte Daten waren ab und zu unterschiedlich aufgebaut.

Die Beispielliste hat etwa eine Zeile je Dienst und die echte eine Spalte je Tag. Oder das Datum steht einmal als 2026-12-02 und einmal als 02.12.

> In beiden Fällen brauchte es nach dem Test mit echten Daten eine weitere Feedback-Runde im Entwicklungsordner.

> Das Feedback an Claude beschreibt den Fehler in Worten, ohne echte Werte.

Ohne echte Werte heißt ohne Namen, Zahlen oder Screenshots aus der echten Liste. „Die Personenauswahl zeigt nur die Personen aus den Beispieldaten, in der echten Liste stehen mehr“ reicht Claude, um den Fehler an den Beispieldaten nachzustellen und zu beheben.

Ein solcher Fehler zeigt meist auch eine Lücke in deinem aufgeschriebenen Wissen. Lass deshalb zusammen mit der Korrektur die Beschreibung der Daten in `data.md` und die Beispieldaten anpassen. Dann geht die nächste Runde vom richtigen Aufbau aus.

### Lokaler Webserver und start.bat

[Zur Folie „Lokaler Webserver und start.bat“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.lws_slide)

Deine Prototypen sind Webseiten, die du im Browser öffnest. Hier lernst du, wie ein lokaler Webserver sie ausliefert und wie du ihn mit einem Doppelklick startest und wieder beendest.

> Ein Webserver ist ein Programm, das die Dateien eines Ordners an den Browser gibt. Für die Prototypen läuft er auf dem eigenen Rechner unter einer Adresse wie http://127.0.0.1:8100.

Die Dienstplan-Übersicht erscheint dann im Browser unter dieser Adresse. Du brauchst den Webserver, weil eine Seite, die du direkt als Datei öffnest, im Browser oft nicht alles darf, was sie zum Laufen braucht.

> 127.0.0.1 steht für den eigenen Rechner, die Zahl nach dem Doppelpunkt ist der Port. Über den Port unterscheidet der Rechner mehrere Programme.

In der Adresse http://127.0.0.1:8100 ist 8100 also der Port. Laufen zwei Webserver, braucht jeder seinen eigenen Port.

> start.bat ist eine Textdatei mit Befehlen, die Windows nach einem Doppelklick ausführt. Sie startet den Webserver und öffnet die Seite im Browser. Wer ihr Fenster schließt, beendet den Server.

Du startest die Übersicht also mit einem Doppelklick auf `start.bat`. Solange ihr Fenster offen ist, läuft der Server.

> Mit der Angabe --bind 127.0.0.1 antwortet der Server nur dem eigenen Rechner. Ohne sie ist er an alle Netzwerkadressen des Rechners gebunden.

Ohne diese Angabe könnten andere Geräte im selben Netz die Seite abrufen.[^k7-16]

> Windows startet einen zweiten Server auf einem belegten Port ohne Fehlermeldung, und welcher der beiden antwortet, ist nicht festgelegt. Deshalb hat jeder Ordner seinen eigenen Port, und es läuft immer nur ein Server.

Startest du einen zweiten Server auf demselben Port, kann also der falsche Ordner antworten.[^k7-17]

#### Die Startdatei

Die Folie zeigt eine Startdatei mit dem festen Port 8100. In einem Test startete ein zweiter Server auf demselben Port ohne Fehlermeldung, und die Startdatei des Entwicklungsordners öffnete die Seite des Produktivordners.[^k7-18] Getestet ist deshalb diese Fassung:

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
- `--bind 127.0.0.1` sorgt dafür, dass nur dein eigener Rechner die Seite abrufen kann.
- `--directory app` liefert nur den Ordner `app` aus. Ohne diese Angabe gibt der Server den ganzen Projektordner heraus, samt `data/` und CLAUDE.md. Verknüpfungen auf andere Ordner folgt der Server, deshalb legst du in `app` keine an.
- Weil der Browser vor dem Server startet, erscheint die Seite manchmal erst nach einem Neuladen.

Das Risiko bleibt, dass zwei Ordner dieselbe Zahl in `port.txt` haben oder ein vergessener Server noch läuft. Dann zeigt die Seite ohne Warnung den falschen Ordner. Prüfe deshalb vor jedem Test Fenstertitel und Ordneranzeige, und lass immer nur einen Server laufen.

### Entwicklung und Produktiv trennen

[Zur Folie „Entwicklung und Produktiv trennen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.eup_slide)

Hier richtest du die Trennung ein, die die vorigen Abschnitte begründen.

> Im Entwicklungsordner arbeitet Claude Code mit Beispieldaten. Der Produktivordner ist eine zweite Kopie der Anwendung für die echten Daten, und Claude Code öffnet ihn nie.

Für die Dienstplan-Übersicht heißt das, dass Claude nur die Liste mit erfundenen Namen kennt. Die echte Liste liegt im Produktivordner, und dort arbeitest nur du.

> Die Anwendung liegt in app/, die Daten in data/. Die Seite zeigt an, in welchem der beiden Ordner sie läuft.

Beide Ordner sind gleich aufgebaut. An der Anzeige auf der Seite erkennst du, ob du gerade die Entwicklungsfassung oder die Produktivfassung vor dir hast.

> data/ steht in .gitignore, bevor der Produktivordner entsteht. Git lässt den Ordner dann aus, und die Daten kommen nicht ins Repository.

`.gitignore` ist die Liste der Dateien und Ordner, die Git auslassen soll. Der Eintrag muss dort stehen, bevor du echte Daten in einen Ordner `data/` legst.

> Der Produktivordner ist ein zweiter Klon des Repositorys, angelegt mit GitHub Desktop. Den Ordner data/ legt man dort selbst an.

Ein Klon ist eine Kopie des Repositorys, die mit demselben Repository auf GitHub verbunden ist.[^k7-19] Den zweiten Klon legst du mit GitHub Desktop an. Darin legst du den Ordner `data/` selbst an.

> „Pull origin“ bringt eine neue Fassung der Anwendung in den Produktivordner und lässt die Daten unberührt. Commit und Push finden nur im Entwicklungsordner statt.

Verbessert Claude die Übersicht im Entwicklungsordner, machst du dort Commit und Push. Im Produktivordner holst du die neue Fassung dann mit Pull origin.[^k7-20]

Die Seite lädt ihre Daten über eine Dateiauswahl. Du klickst auf der Seite auf die Schaltfläche zur Dateiauswahl, wählst die Liste in `data/`, und der Browser liest sie auf deinem Rechner. Diesen Weg brauchst du, weil der Server nur `app/` ausliefert und `data/` deshalb nicht erreicht.[^k7-21] Vermutlich liefert damit auch ein Aufruf von localhost keine echten Daten aus, weil sie nur in deinem Browserfenster geladen sind.

Den Umbau des Entwicklungsordners übernimmt Claude mit diesem Prompt. Er weicht in zwei Punkten vom Prompt der Folie ab, im Port aus `port.txt` und in der Dateiauswahl.[^k7-22]

```
Bereite dieses Projekt auf einen getrennten Produktivordner vor. Leg die ganze Anwendung in app/. Trag data/ und port.txt in .gitignore ein und nimm die Beispieldaten aus der Versionierung, ohne sie zu löschen. Die Seite lädt ihre Daten über eine Dateiauswahl im Browser und liest nichts aus data/ über den Webserver. Leg eine start.bat an, die an 127.0.0.1 gebunden ist und den Port aus port.txt liest. Zeig im Fenstertitel und auf der Seite an, in welchem Ordner sie läuft. Sag mir vorher, was du änderst.
```

Danach prüfst du:

- Aus der Versionierung genommen heißt, dass Git die Beispieldaten nicht mehr erfasst. Sie bleiben im Entwicklungsordner liegen.
- Lies den Änderungsplan, bevor du zustimmst, vor allem, welche Dateien nach `app/` wandern.
- Leg in Entwicklungs- und Produktivordner je eine `port.txt` mit einer eigenen Zahl an.

### Regel für echte Daten in der CLAUDE.md

[Zur Folie „Regel für echte Daten in der CLAUDE.md“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.regel_slide)

Zur Trennung der Ordner kommt eine Regel in der CLAUDE.md. Hier lernst du, was sie Claude sagt und wo ihre Grenze liegt.

> Die Regel steht in der CLAUDE.md des Entwicklungsordners. Sie sagt Claude Code, dass echte Daten außerhalb des Arbeitsordners liegen und dass es dort nicht zugreift.

Die Regel nennt auch die Umwege ausdrücklich. Claude greift weder über Skripte noch über einen laufenden Webserver auf die echten Daten zu.

> Der Platzhalter <PFAD> steht für den Ort des Produktivordners.

An dieser Stelle steht in deiner Regel der Pfad zu deinem Produktivordner.

> Eine Regel in der CLAUDE.md befolgt Claude meistens. Was immer gelten muss, setzt eine Einstellung technisch durch.

Die Regel wirkt als Kontext. Claude liest sie und richtet sich meistens danach. Eine Einstellung wirkt dagegen außerhalb des LLM, etwa eine Deny-Regel oder der Hook aus deinem Startordner. Der folgende Prompt lässt Claude die Regel an dein Projekt anpassen. Prompt und Regel gibst du zusammen ein.

```
Bitte nimm die Regel unten in die CLAUDE.md dieses Projekts auf und passe sie an. Lies dafür nur die CLAUDE.md und die Projektdoku, keine Datendateien. Wo echte Daten liegen und an welche Adressen der Code Daten schicken darf, entnimm der Doku. Steht es dort nicht, frag mich, statt zu raten. Ergänze, welche echten Werte hier besonders heikel sind, und führe die Regel mit Bestehendem zusammen, ohne etwas zu doppeln. Zeig mir die Fassung, bevor du die Datei änderst. Probier nicht aus, ob die Regel oder eine technische Sperre hält, und sag mir, falls im Projekt keine technische Sperre (Hook, Einstellungen) eingerichtet ist.

## Echte Daten

Echte oder vertrauliche Daten liegen nie in diesem Arbeitsordner, sondern außerhalb (in diesem Projekt: `<PFAD>`). Greif auf nichts außerhalb des Arbeitsordners zu, weder direkt noch über Skripte, Verknüpfungen, Umgebungsvariablen, Netzwerkpfade oder einen laufenden Webserver. Skripte, die du schreibst oder startest, öffnen nur Dateien im Arbeitsordner. Code, den du schreibst, schickt Daten nur an die Adressen, die in der Projektdokumentation genannt sind. Zeigt die Person dir echte Werte (Screenshot, Fehlermeldung, Zahlen, Namen), verarbeite sie nicht weiter und bitte um eine Beschreibung in Worten ohne echte Werte. Sperrt eine technische Regel einen Zugriff, erkläre kurz, was und warum, statt einen Umweg zu suchen.
```

Danach prüfst du:

- Dass Claude nicht ausprobieren soll, ob die Sperre hält, ist Absicht. Ein solcher Test würde genau den Zugriff versuchen, den die Regel verhindern soll.
- Die Adressen, an die Code Daten schicken darf, betreffen vor allem Prototypen, die selbst die API eines LLM aufrufen. Für eine Dienstplan-Übersicht, die nur im Browser läuft, bleibt die Liste leer.
- Als heikle Werte nennst du für den Dienstplan etwa Namen, Krankmeldungen und Gründe für Abwesenheiten.
- Meldet Claude, dass keine technische Sperre eingerichtet ist, holst du das mit Deny-Regeln oder einem Hook nach. Im Startordner aus dem Abschnitt „Hands-on 0: Arbeitsordner anlegen und absichern“ sind beide schon vorhanden.

### Eine Testrunde mit echten Daten

[Zur Folie „Eine Testrunde mit echten Daten“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.test_slide)

Eine Testrunde findet vollständig im Produktivordner statt, und Claude Code bleibt dabei außen vor. Hier lernst du den Ablauf einer Runde.

> Das Feedback geht im Entwicklungsordner an Claude. Die nächste Runde beginnt wieder mit dem Pull.

Erst das Ergebnis geht also, in Worten beschrieben, zurück in den Entwicklungsordner. Die Runde wiederholt sich, bis die Anwendung mit den echten Daten so arbeitet, wie sie soll. Kleine Runden mit wenigen Änderungen halten dabei den Überblick.[^k7-23]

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

Schritt 7 ist wichtig, weil ein laufender Server mit geladenen echten Daten genau der Umweg über localhost ist, den der Abschnitt „Entwicklung und Produktivsystem“ beschreibt.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Microsoft (2025): Using SO_REUSEADDR and SO_EXCLUSIVEADDRUSE. https://learn.microsoft.com/en-us/windows/win32/winsock/using-so-reuseaddr-and-so-exclusiveaddruse
- Python Software Foundation (2026): http.server. https://docs.python.org/3/library/http.server.html

[^k7-1]: Auf der Folie schließt das Zitat in Version 2 mit `<q>` statt mit `</q>`. Das Skriptum zeigt die korrekte Form.

[^k7-2]: Die Bestimmung folgt Chacon und Straub (2014).

[^k7-3]: Die Folie nennt Repository und Remote-Server nur. Die Erläuterung beider Begriffe stammt vom Skriptum.

[^k7-4]: Die Folie nennt Refactoring nur im Beispiel-Prompt. Die Erläuterung stammt vom Skriptum.

[^k7-5]: Der Prompt auf der Folie bricht nach „Liste und begründe“ ab. Das Skriptum ergänzt ihn um die Bedingung, das Verhalten der Seite nicht zu ändern, und um die Freigabe vor jeder Änderung.

[^k7-6]: Im Kurs hatte die IT Git auf allen Rechnern installiert. Die Folie sagt dazu: „Git ist installiert, das hat die IT erledigt.“

[^k7-7]: Im Kurs hat der Hook funktioniert und war für Git fast zu streng. Die Folie sagt dazu: „Der Hook hat funktioniert und war für Git fast zu streng. Im Kurs haben wir die Sperre angepasst.“ Die angepasste Fassung gab die Kursleitung aus.

[^k7-8]: Die Namen der Bereiche und Schaltflächen geben den Stand November 2026 wieder.

[^k7-9]: So beschreiben es Chacon und Straub (2014).

[^k7-10]: Im Kurs lief dieser Ablauf als Demo. Die Kursleitung änderte README.md auf github.com und holte die Änderung in den Ordner.

[^k7-11]: Die Folie nennt den Konflikt als Überschrift und bestimmt ihn nicht in einem Satz. Die Erläuterung stammt vom Skriptum.

[^k7-12]: Die Folie verwendet den Begriff im Titel und bestimmt ihn nicht. Die Erläuterung stammt vom Skriptum.

[^k7-13]: Die Aussagen zu verwalteten Einstellungen und zur Sandbox unter Windows stammen von der Folie und aus der früheren Fassung des Skriptums. Für diese Fassung sind sie nicht erneut an der Dokumentation von Claude Code geprüft.

[^k7-14]: Die Folie nennt Dev Container und Docker nur. Die Erläuterung stammt vom Skriptum.

[^k7-15]: Beide Fehlerarten traten in der Schulung auf, als die Teilnehmenden ihre Prototypen zum ersten Mal mit echten Daten testeten.

[^k7-16]: Python Software Foundation (2026).

[^k7-17]: Dass unter Windows nicht festgelegt ist, welcher von zwei Servern auf einem gemeinsam belegten Port antwortet, beschreibt Microsoft (2025).

[^k7-18]: Der Test fand am 2. Dezember 2026 statt. Die Korrekturliste zum Deck führt den festen Port als sachliche Korrektur.

[^k7-19]: Die Folie nennt den Klon nur. Die Erläuterung stammt vom Skriptum.

[^k7-20]: Im Kurs wurde der Produktivordner von Hand kopiert.

[^k7-21]: Im Test vom 2. Dezember 2026 funktionierte nur die Auswahl der Datei im Browser zuverlässig. Die Vorlagen des Kurses laden ihre Daten dagegen mit `fetch('../data/…')`, was mit `--directory app` nicht funktioniert. Welcher Weg künftig gilt, ist noch nicht entschieden.

[^k7-22]: Der Prompt auf der Folie verlangt eine `start.bat` mit festem Port und sagt nichts darüber, wie die Seite ihre Daten lädt.

[^k7-23]: Die Folie zählt die Schritte der Runde in sechs Sätzen auf. Das Skriptum ergänzt das verschlüsselte Laufwerk aus dem Abschnitt „Entwicklung und Produktivsystem“ und die Prüfung, welcher Ordner antwortet, aus dem Abschnitt „Lokaler Webserver und start.bat“.
