---
title: "Agentic Engineering für Hochschulen. Skriptum, Kapitel 7 und 8"
created: 2026-12-02
language: de
status: draft
---

## 7. Versionieren

Nach diesem Kapitel hältst du die Stände deines Projekts mit Git fest, und eine Kopie liegt in einem privaten Repository auf GitHub. In GitHub Desktop siehst du Änderungen an, hältst sie fest, lädst sie hoch und gleichst sie mit GitHub ab. Du weißt, was bei einem Konflikt zu tun ist. Ein gewachsenes Projekt räumst du kontrolliert auf, und offene Aufgaben hältst du als Issues fest.

### Datei und Version

[Zur Folie „Datei und Version“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_0)

Hier lernst du, was eine Version ist und warum sie zählt, sobald ein AI Agent deine Dateien ändert. Eine Datei ist ein benannter Inhalt auf deinem Rechner, etwa Text (.txt), Bild (.jpg), Musik (.mp3), TEI XML (.xml) oder JavaScript (.js).

Eine Version ist der Inhalt einer Datei zu einem bestimmten Zeitpunkt. Jede Änderung erzeugt eine neue Version. Schon ein einziges geändertes Zeichen genügt dafür. Die beiden folgenden Versionen derselben CSV-Datei mit dem Dienstplan unterscheiden sich in einer Zeile.

Version 1:

```
Datum;Name;Dienst
2026-11-10;Birke;Frühdienst
2026-11-10;Linde;Spätdienst
2026-11-11;Birke;Frühdienst
```

Version 2:

```
Datum;Name;Dienst
2026-11-10;Birke;Frühdienst
2026-11-10;Linde;Urlaub
2026-11-11;Birke;Frühdienst
```

Jede Zeile ist ein Eintrag mit Datum, Name und Dienst, die erste Zeile nennt die Spalten. In Version 1 hat Frau Linde am 10. November Spätdienst. In Version 2 steht dort Urlaub, alle anderen Zeilen sind gleich. Diesen Unterschied zwischen zwei Versionen zeigt dir Git Zeile für Zeile an.

Ändert Claude die Seite, die deinen Dienstplan im Browser zeigt, entsteht ebenso eine neue Version der Datei. Passt die Änderung nicht, brauchst du die alte Version. In deinem Ordner liegt aber nur der jeweils letzte Stand jeder Datei. Frühere Stände hält erst Git fest, sobald du sie dort sicherst.

### Git und GitHub

[Zur Folie „Git und GitHub“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.git1_slide)

Hier lernst du, wie Git die Versionen deines ganzen Projekts festhält und wozu GitHub dient.

Git hält jeden Stand deines Ordners auf deinem Rechner fest. Git ist eine Versionsverwaltung, also ein Programm, das Änderungen an Dateien über die Zeit aufzeichnet. Gemeint ist jeder Stand, den du ausdrücklich festhältst. Was du nicht festhältst, kann Git auch nicht zurückholen.

Ein **Repository** ist ein Projektordner, dessen Fassungen das Programm Git festhält. Dein Ordner `kursprojekt` mit der Dienstplan-Übersicht, den Wissensdokumenten und den Beispieldaten wird zu einem Repository, sobald du Git dafür einrichtest. Verbindest du es mit GitHub und lädst es hoch, gibt es das Repository zweimal, auf deinem Rechner und als Kopie auf einem Remote-Server. Ein Remote-Server ist ein Rechner im Netz, etwa bei GitHub.

Ein **Commit** ist ein festgehaltener Stand mit kurzer Nachricht. Du kommst zu jedem Stand zurück. Ein Commit hält dabei den Stand deines ganzen Repositorys fest. Hat Claude die Übersicht um einen Filter nach Wochentagen ergänzt und du hast ihn geprüft, hältst du diesen Stand mit der Nachricht „Filter nach Wochentagen ergänzt“ fest. Zwischen zwei Commits siehst du, was sich geändert hat.

Für Promptotyping heißt das, dass ein Commit die lauffähige Übersicht zusammen mit den Beispieldaten, den Wissensdokumenten und den Tests sichert, aus denen sie entstanden ist. Macht eine spätere Änderung des Agents etwas schlechter, vergleichst du mit dem letzten guten Commit und nimmst die Änderung zurück.

**Push** lädt deine Commits auf GitHub oder GitLab, **Pull** holt neue Stände. GitLab ist ein Dienst wie GitHub. Arbeitest du im Büro und zu Hause an der Übersicht, lädst du im Büro mit Push hoch und holst die Stände zu Hause mit Pull. Auch eine Cloud-Session von Claude Code arbeitet mit einem solchen Repository auf GitHub.

```
Dein Rechner  -- Push -->   GitHub            -- Pull -->   Anderer Rechner
(Commits)     <-- Pull --   (Remote-Server)   <-- Push --
```

Lade nur hoch, was keine Daten der Hochschule enthält. Was du auf GitHub hochlädst, liegt auf den Servern eines externen Anbieters. Ein Repository zu deiner Arbeit legst du deshalb immer privat an. Hinein kommen nur erfundene Daten oder bereits veröffentlichte, deren Lizenz die Nutzung erlaubt. Echte Daten, etwa der wirkliche Dienstplan mit den Namen deiner Kolleginnen und Kollegen, bleiben auf deinem Rechner, auch bei einem privaten Repository und bei einer Cloud-Session.

### Ein Projekt aufräumen

[Zur Folie „Aufräumrunde Prompt“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h55c9e99441d68041_0_108)

Hier lernst du, ein gewachsenes Projekt aufräumen zu lassen, ohne dabei Wissen zu verlieren. Nach längerer Arbeit enthält ein Projekt Doppeltes und Überholtes. Im Dienstplan-Projekt liegen dann etwa zwei Wissensdokumente, die beide die Dienstarten beschreiben, eine alte Testseite und Gestaltungsregeln im CSS, die keine Seite mehr verwendet.

Eine solche Runde hat zwei Ziele, Redundanzen auflösen und Dateien löschen. Claude verteilt die Analyse auf Subagents und liest zuerst nur. Erst wenn du die begründete Liste gesehen und freigegeben hast, ändert es etwas.

1. Ist dein Projekt schon mit Git versioniert, halt den aktuellen Stand vorher mit einem Commit fest. Dann kannst du jede Änderung mit dem Stand davor vergleichen und notfalls zurücknehmen.
2. Schick den Prompt ab.
3. Lies die Liste. Prüf bei jedem Dokument, das zusammengeführt werden soll, wo jede seiner Aussagen danach steht.
4. Gib frei, was du übernehmen willst, und streich den Rest.
5. Öffne danach die Übersicht im Browser und prüf, ob sie wie vorher funktioniert.

```
Wir machen eine kontrollierte Aufräumrunde in diesem gewachsenen Projekt. Orchestriere dafür Subagents und analysiere zuerst nur lesend:
* Wo gibt es Redundanzen in den Wissensdokumenten und welche Dokumente können wir zusammenführen? Liste und begründe das!
* Wo gibt es Code (CSS, HTML, JS etc.), den wir löschen können?
* Welche Dateien können wir grundsätzlich löschen?
Lege mir die Ergebnisse als begründete Liste vor und warte auf meine Freigabe, bevor du etwas änderst. Stelle sicher, dass beim Löschen und Zusammenführen keine wichtigen Informationen verloren gehen.
```

Derselbe Ablauf aus Analyse, begründeter Liste und Freigabe eignet sich für ein *Refactoring*, also einen Umbau des Codes, nach dem sich sein Verhalten nicht geändert hat. Claude fasst etwa drei fast gleiche Funktionen, die je eine Dienstart einfärben, zu einer zusammen, und die Übersicht sieht danach genauso aus wie vorher. Der Prompt dafür lautet:

```
Refactore das HTML, CSS und JavaScript, ohne das Verhalten der Seite zu ändern. Liste und begründe jede geplante Änderung und warte auf meine Freigabe, bevor du etwas änderst.
```

### Hands-on 5: GitHub einrichten

[Zur Folie „Hands-on 5: GitHub einrichten“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.git3_slide)

Hier gibst du deinem Projekt eine Versionsgeschichte und eine Kopie in einem privaten Repository auf GitHub. Claude Code führt dich durch die Befehle. Konto, Passwort und Anmeldung erledigst du selbst. Anmeldedaten gibst du nie in den Chat ein, weil alles im Chat an den Anbieter des LLM geht. Git muss auf deinem Rechner installiert sein. Ist es das nicht, bittest du deine IT darum.

1. Leg auf https://github.com/signup selbst ein Konto mit deiner Hochschuladresse an.
2. Schick Prompt 1 ab. Claude prüft, ob Git installiert ist, und führt dich dann durch das Anlegen eines neuen Repositorys, die Verbindung deines Projekts damit und den ersten Commit.
3. Leg das Repository auf github.com selbst an, wenn Claude dich dazu auffordert. Über das Plus-Symbol oben rechts wählst du „New repository“, gibst einen der vorgeschlagenen Namen ein und stellst die Sichtbarkeit auf privat. Die Optionen für README, `.gitignore` und Lizenz lässt du leer. Eine `.gitignore` ist eine Datei, die Git sagt, welche Dateien es übergehen soll. Dann klickst du „Create repository“.
4. Sieh dir die Liste der Dateien an, die Claude vor dem ersten Commit zeigt, und gib erst danach frei.
5. Verlangt Git beim ersten Push eine Anmeldung bei GitHub, meldest du dich selbst im Browser an.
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

- In der Dateiliste des ersten Commits stehen weder Schlüssel noch echte Daten. Was einmal in einem Commit steht, bleibt in der Versionsgeschichte, auch wenn du die Datei später entfernst. Schlägt Claude eine `.gitignore` vor, lass dir jeden Eintrag erklären.
- Das Repository ist auf github.com als privat gekennzeichnet.
- Der Hook deines abgesicherten Arbeitsordners sperrt Befehle, die aus dem Ordner hinausführen, und kann dabei auch Git-Befehle treffen. Meldet Claude eine Sperre, lass dir erklären, welcher Befehl gesperrt wurde und warum. Die Sperre liegt im Ordner `.claude`, den die Einstellungen für Änderungen durch Claude sperren. Für eine Anpassung wendest du dich an die Person, die deinen Startordner eingerichtet hat.
- Die Commit-Regel steht in der `CLAUDE.md`, und der Rest der Datei, insbesondere der Abschnitt zu den Grenzen, ist unverändert.

### GitHub Desktop

[Zur Folie „GitHub Desktop“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_202)

Hier lernst du, Commits zu machen, sie hochzuladen und die Versionsgeschichte anzusehen, ohne einen Befehl einzutippen. GitHub Desktop ist ein Programm von GitHub, das Git-Vorgänge als Fenster und Schaltflächen zeigt. Dort siehst du vor dem Festhalten, was geändert wurde, von Claude Code oder von dir.

GitHub Desktop lädst du unter https://desktop.github.com herunter. Auf einem Dienstrechner bittest du deine IT um die Installation. Bei GitHub Desktop meldest du dich selbst mit deinem GitHub-Konto an. Dein Projekt fügst du unter Windows über „File > Add local repository“ hinzu, wählst mit „Choose...“ den Ordner `kursprojekt` und bestätigst mit „Add repository“.[^k7-1]

Unter „Changes“ stehen die geänderten Dateien, rechts die geänderten Zeilen. Hat Claude die Farben der Dienstarten geändert, siehst du etwa in der CSS-Datei, welche Zeilen weggefallen und welche hinzugekommen sind.

Für einen Commit heißt es Häkchen setzen, Nachricht schreiben, „Commit to main“. Das Häkchen setzt du bei den Dateien, die in den Commit sollen. Die kurze Nachricht schreibst du in das Feld „Summary“. `main` ist der Name des Hauptstrangs deiner Versionsgeschichte.

„Push origin“ oben rechts lädt deine Commits auf GitHub. `origin` ist der übliche Name, unter dem Git in deinem Ordner das Repository auf GitHub führt.

Unter „History“ stehen alle Commits. Ein Klick zeigt die Änderungen. Dort stehen auch die Commits, die Claude im Terminal gemacht hat, jeweils mit Nachricht und Zeitpunkt. Deshalb lohnt eine Nachricht, die sagt, was sich geändert hat.

### Stände abgleichen und Konflikte lösen

[Zur Folie „Abgleichen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_230)

Hier lernst du, den Stand auf GitHub mit deinem Ordner abzugleichen und mit einem Konflikt umzugehen. Sobald dein Repository auf GitHub liegt, kann sich dort etwas ändern, während dein Ordner auf dem alten Stand bleibt.

„Fetch origin“ fragt GitHub, ob es neue Commits gibt. Ein *Fetch* ändert an deinen Dateien nichts. Hast du am Vorabend zu Hause an der Übersicht gearbeitet, zeigt dir „Fetch origin“ am Morgen im Büro, dass auf GitHub neue Commits liegen.

Gibt es welche, holt „Pull origin“ sie in deinen Ordner. Machst du vor dem Weiterarbeiten einen Fetch und, wenn es neue Commits gibt, einen Pull, arbeitest du auf dem aktuellen Stand weiter.

So spielst du das einmal nach:

1. Öffne dein Repository auf github.com, bearbeite dort `README.md` und halt die Änderung mit einem Commit fest.
2. Klick in GitHub Desktop auf „Fetch origin“.
3. Klick auf „Pull origin“.
4. Öffne `README.md` in deinem Ordner und prüf, ob die Änderung angekommen ist.

Ein Konflikt entsteht, wenn zwei Änderungen sich nicht von selbst zusammenführen lassen. Das passiert vor allem, wenn mehrere an einem Repository arbeiten.

Änderungen an verschiedenen Zeilen führt Git selbst zusammen. Ändert deine Kollegin auf GitHub die Überschrift der Übersicht und du in deinem Ordner die Farbe einer Dienstart, liegen die Änderungen in verschiedenen Zeilen. Das gilt auch für Änderungen an verschiedenen Dateien.

Ändern zwei Personen dieselbe Zeile, entscheidest du, welche Fassung bleibt, oder lässt Claude zusammenführen. Ändert deine Kollegin die Überschrift der Übersicht und du dieselbe Zeile anders, meldet Git einen Konflikt. Dann hilft dieser Prompt:

```
Git meldet einen Konflikt. Zeig mir für jede betroffene Stelle beide Fassungen nebeneinander und erklär mir in einfachen Worten, worin sie sich unterscheiden. Schlag mir eine zusammengeführte Fassung vor und warte auf meine Freigabe, bevor du etwas änderst oder committest.
```

### Aufgaben als Issues festhalten

[Zur Folie „Issues“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h43dbed36a0029f98_0_308)

Hier lernst du, offene Aufgaben so festzuhalten, dass alle mit Zugriff auf das Repository neben dem Code sehen, was offen ist und was dazu besprochen wurde.

Ein **Issue** ist eine Aufgabe im Repository, mit Beschreibung, Checkliste und Kommentaren. Für die Dienstplan-Übersicht wäre ein Issue etwa „Feiertage in der Übersicht markieren“. Die Checkliste enthält dann die Punkte Feiertagsliste anlegen, Feiertage farbig hervorheben und Ansicht prüfen.

1. Lass Claude mit dem Prompt Vorschläge für Issues aus deinem Journal formulieren.
2. Öffne dein Repository auf github.com, wähl den Reiter „Issues“ und klick „New issue“.
3. Trag den Titel ein und füg die Beschreibung mit der Checkliste in das Textfeld ein. Ein Punkt der Checkliste beginnt mit `- [ ]` und wird auf GitHub zu einem Kästchen, das du abhaken kannst.
4. Klick auf „Submit new issue“.

```
Lies knowledge/journal.md und sammle die offenen Punkte. Formuliere für jeden einen Vorschlag für ein GitHub Issue mit kurzem Titel, einer Beschreibung in zwei bis drei Sätzen und einer Checkliste im Format - [ ]. Lass Namen und echte Daten weg. Die Issues lege ich selbst auf github.com an.
```

Ein Issue liegt wie der Code auf den Servern von GitHub, auch in einem privaten Repository. Namen und echte Daten bleiben deshalb draußen.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Blischak, John D., Emily R. Davenport und Greg Wilson (2016): A quick introduction to version control with Git and GitHub. https://doi.org/10.1371/journal.pcbi.1004668
- Chacon, Scott und Ben Straub (2014): Pro Git. https://git-scm.com/book
- openHPI (o. J.): Let’s Git. Versionsverwaltung und OpenSource. https://open.hpi.de/courses/git2020
- W3Schools (o. J.): Git and GitHub Introduction. https://www.w3schools.com/git/git_intro.asp?remote=github
- Amigoscode (2021): Git and GitHub Tutorial For Beginners. Full Course. https://www.youtube.com/watch?v=3fUbBnN_H2c

## 8. Mit echten Daten arbeiten

Nach diesem Kapitel kannst du einen Prototyp mit echten Daten testen und hältst diese Daten dabei aus dem Context Window von Claude Code heraus, so weit es lokal möglich ist. Du trennst dafür einen Entwicklungsordner von einem Produktivordner, startest die Anwendung über einen lokalen Webserver und hältst eine Regel für echte Daten in der `CLAUDE.md` fest. Auffälligkeiten aus dem Test gibst du in Worten an Claude zurück, und die Runde wiederholt sich, bis die Anwendung mit den echten Daten so arbeitet, wie sie soll.

### Entwicklung und Produktivsystem

[Zur Folie „Entwicklung und Produktivsystem“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h66a494d156b51de8_0_163)

Hier lernst du, warum Claude Code auch dann nur mit erfundenen oder bereits veröffentlichten Daten arbeitet, wenn dein Prototyp echte Daten verarbeiten soll, und wie weit die Absicherung deines Ordners reicht.

Ein Produktivsystem ist die Fassung einer Anwendung, mit der echte Arbeit läuft. Die Dienstplan-Übersicht im Produktivsystem liest die echte Excel-Liste mit Namen, Diensten und Abwesenheiten. In der Entwicklung baut Claude an einer Liste mit erfundenen Namen. Echte Daten liegen nur im Produktivsystem, und Claude Code arbeitet nur in der Entwicklung.

#### Umwege zu den echten Daten

Ein Hook oder eine Regel schützt nicht zu 100 %. Auf zwei Umwegen kann Claude Code trotzdem an echte Daten kommen.

Claude schreibt ein Python-Skript, das Dateien außerhalb des Arbeitsordners liest. Der Hook prüft dabei nur den Aufruf des Skripts und nicht, welche Dateien das Skript danach öffnet.

Claude ruft *localhost* auf, während der Prototyp mit den echten Daten läuft. Localhost ist die Adresse deines eigenen Rechners. Läuft dort die Dienstplan-Übersicht mit der echten Liste, kann ein Aufruf dieser Adresse die echten Daten zurückgeben.

#### Lösungen in drei Stufen

Gegen diese Umwege gibt es drei Stufen der Absicherung, und jede höhere schließt mehr aus.

1. Das Minimum sind eine Regel in der CLAUDE.md, Zugriffssperren in den Einstellungen und abgeschaltete Automatik-Modi, am besten über verwaltete Einstellungen, die das Projekt nicht überschreiben kann. Die Regel sagt Claude, wo es nicht zugreift, und die Sperren setzen das technisch durch. Ohne die Automatik-Modi wie Auto fragt Claude, bevor es Dateien ändert oder Befehle ausführt, die du noch nicht freigegeben hast. Eine neue Session beginnt allerdings im Modus Auto, und Lesebefehle im Terminal laufen in jedem Modus ohne Rückfrage. Verwaltete Einstellungen (*Managed Settings*) kann die IT deiner Hochschule zentral verteilen. Projekt- und Benutzereinstellungen können sie nicht überschreiben. Bei wenigen sicherheitsrelevanten Schlüsseln gilt der strengere Wert.[^k8-1]
2. Besser ist es, echte Daten nur während des Tests einzubinden, zum Beispiel über ein verschlüsseltes Laufwerk, sie danach auszuhängen und den Webserver zu beenden. Ein verschlüsseltes Laufwerk ist ein geschützter Speicherbereich, den du mit einem Passwort öffnest (einbindest) und danach wieder schließt (aushängst). Die echten Daten sind dann nur während des Tests erreichbar, und ein Umweg findet außerhalb des Tests nichts.
3. Sauber ist es, Claude komplett einzuschließen, im Dev Container (Docker) oder in der Cloud. Dann existiert der Produktivordner für Claude gar nicht. Ein *Dev Container* ist eine abgeschottete Umgebung, die das Programm Docker auf deinem Rechner bereitstellt. Die Cloud meint eine Cloud-Session von Claude Code, in der der Agent in einer abgeschotteten Umgebung arbeitet.

#### Grenzen

Unter Windows gibt es die eingebaute Sandbox nur über WSL2. Eine **Sandbox** ist ein abgegrenzter Bereich, der die Datei- und Netzwerkzugriffe der Befehle begrenzt, die Claude Code im Terminal ausführt. Solche Befehle reichen dann nicht über die Grenzen hinaus, die die Sandbox setzt, auch wenn kein Hook sie erkennt. WSL2 ist das Windows-Subsystem für Linux, eine Linux-Umgebung innerhalb von Windows, die auf dem Rechner eigens eingerichtet sein muss. Unter macOS und Linux gibt es die Sandbox ebenfalls. Unter Windows ohne WSL2 führt Claude Code Befehle ohne Sandbox aus, und im Arbeitsordner übernehmen Einstellungen und Hook diese Aufgabe nur so weit, wie sie reichen. Ob WSL2 auf deinem Dienstrechner eingerichtet werden kann, klärst du mit deiner IT.

Was Claude einmal gelesen hat, ist an das LLM übertragen. Keine Sperre holt es zurück.

Ruft der Prototyp selbst die API eines LLM auf, gehen die echten Daten dorthin, egal wie gut der Ordner gesperrt ist. Die Sperre des Ordners richtet sich nur gegen Claude Code.

Lokal gibt es keine hundertprozentige Sperre. Je sensibler die Daten, desto höher die Stufe. Claude Code in der Cloud ist eine Lösung. Für den Dienstplan mit Krankmeldungen heißt das, dass echte Daten den Entwicklungsordner nie betreten und an keinen Cloud-Dienst gehen, den deine Hochschule nicht freigegeben hat.

### Fehler, die erst mit echten Daten auffielen

[Zur Folie „Fehler, die erst mit echten Daten auffielen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.prod_probe_slide)

Hier lernst du zwei Fehlerarten kennen, die erst im Test mit echten Daten sichtbar werden, und wie du sie zurückmeldest. Beispieldaten erfindest du nach deiner Beschreibung der echten Daten, und diese Beschreibung weicht an manchen Stellen von der Wirklichkeit ab.

Claude schrieb Inhalte ab und zu fest in die Seite, statt sie aus den Daten zu lesen. Mit den Beispieldaten fiel das nicht auf. Enthält die Beispielliste drei erfundene Personen, stehen in der Personenauswahl der Übersicht vielleicht genau diese drei Namen im Code. Mit der echten Liste fehlen dann alle anderen.

Erfundene und echte Daten waren ab und zu unterschiedlich aufgebaut. Die Beispielliste hat etwa eine Zeile je Dienst und die echte eine Spalte je Tag.

In beiden Fällen brauchte es nach dem Test mit echten Daten eine weitere Feedback-Runde im Entwicklungsordner. Das Feedback an Claude beschreibt den Fehler in Worten, ohne echte Werte. Ohne echte Werte heißt ohne Namen, Zahlen oder Screenshots aus der echten Liste. „Die Personenauswahl zeigt nur die Personen aus den Beispieldaten, in der echten Liste stehen mehr“ reicht Claude, um den Fehler an den Beispieldaten nachzustellen und zu beheben.

Ein solcher Fehler zeigt meist auch eine Lücke in deinem aufgeschriebenen Wissen. Lass deshalb zusammen mit der Korrektur die Beschreibung der Daten in `data.md` und die Beispieldaten anpassen. Dann geht die nächste Runde vom richtigen Aufbau aus.

### Lokaler Webserver und start.bat

[Zur Folie „Lokaler Webserver und start.bat“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.lws_slide)

Hier lernst du, wie ein lokaler Webserver deine Prototypen ausliefert und wie du ihn mit einem Doppelklick startest und wieder beendest. Deine Prototypen sind Webseiten, die du im Browser öffnest.

Ein **Webserver** ist ein Programm, das die Dateien eines Ordners an den Browser gibt. Für die Prototypen läuft er auf dem eigenen Rechner unter einer Adresse wie http://127.0.0.1:8100. Die Dienstplan-Übersicht erscheint dann im Browser unter dieser Adresse.

127.0.0.1 steht für den eigenen Rechner, die Zahl nach dem Doppelpunkt ist der Port. Über den Port unterscheidet der Rechner mehrere Programme.

`start.bat` ist eine Textdatei mit Befehlen, die Windows nach einem Doppelklick ausführt. Sie startet den Webserver und öffnet die Seite im Browser. Wer ihr Fenster schließt, beendet den Server.

Mit der Angabe `--bind 127.0.0.1` antwortet der Server nur dem eigenen Rechner. Ohne sie ist er an alle Netzwerkadressen des Rechners gebunden. Dann könnten andere Geräte im selben Netz die Seite abrufen.

Windows startet einen zweiten Server auf einem belegten Port ohne Fehlermeldung, und welcher der beiden antwortet, ist nicht festgelegt. Deshalb hat jeder Ordner seinen eigenen Port, und es läuft immer nur ein Server.

#### Die Startdatei

Mit dem festen Port 8100 öffnete in einem Test die Startdatei des Entwicklungsordners die Seite des Produktivordners. Die folgende Fassung ist getestet und verwendet einen eigenen Port je Ordner. Sie startet den Webserver mit Python, das deshalb auf deinem Rechner installiert sein muss. Ist es das nicht, bittest du deine IT darum.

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
- `title` zeigt Ordner und Port im Fenstertitel. `echo %CD%> app\ordner.txt` schreibt den Ordnerpfad in eine Datei, die die Seite anzeigt. Dieser Pfad enthält meist deinen Windows-Benutzernamen.
- `--directory app` liefert nur den Ordner `app` aus. Ohne diese Angabe gibt der Server den ganzen Projektordner heraus, samt `data/` und `CLAUDE.md`.
- Weil der Browser vor dem Server startet, erscheint die Seite manchmal erst nach einem Neuladen.

Haben zwei Ordner dieselbe Zahl in `port.txt` oder läuft ein vergessener Server noch, zeigt die Seite ohne Warnung den falschen Ordner. Prüf deshalb vor jedem Test Fenstertitel und Ordneranzeige.

### Entwicklung und Produktiv trennen

[Zur Folie „Entwicklung und Produktiv trennen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.eup_slide)

Hier richtest du die Trennung von Entwicklungsordner und Produktivordner ein.

Im Entwicklungsordner arbeitet Claude Code mit Beispieldaten. Der Produktivordner ist eine zweite Kopie der Anwendung für die echten Daten, und Claude Code öffnet ihn nie. Dort arbeitest nur du.

Die Anwendung liegt in `app/`, die Daten in `data/`. Die Seite zeigt an, in welchem der beiden Ordner sie läuft. Weil beide Ordner gleich aufgebaut sind, erkennst du an dieser Anzeige, welche Fassung du vor dir hast.

`data/` steht in `.gitignore`, bevor der Produktivordner entsteht. Git lässt den Ordner dann aus, und die Daten kommen nicht ins Repository.

Der Produktivordner ist ein zweiter Klon des Repositorys, angelegt mit GitHub Desktop. Ein Klon ist eine Kopie des Repositorys, die mit demselben Repository auf GitHub verbunden ist. Den Ordner `data/` legst du im Produktivordner selbst an. Leg den zweiten Klon unter einem anderen Ordnernamen und außerhalb deines Arbeitsordners an, weil echte Daten außerhalb des Arbeitsordners von Claude Code liegen.

„Pull origin“ bringt eine neue Fassung der Anwendung in den Produktivordner und lässt die Daten unberührt. Commit und Push finden nur im Entwicklungsordner statt. Verbessert Claude dort die Übersicht, machst du Commit und Push und holst die neue Fassung im Produktivordner mit „Pull origin“.

Die Seite lädt ihre Daten über eine Dateiauswahl. Du klickst auf der Seite auf die Schaltfläche zur Dateiauswahl, wählst die Liste in `data/`, und der Browser liest sie auf deinem Rechner. Diesen Weg brauchst du, weil der Server nur `app/` ausliefert und `data/` deshalb nicht erreicht. Die geladenen Daten liegen dann nur in deinem Browserfenster und nicht als Datei in `app/`. Ein Aufruf von localhost bekommt nur, was der Server ausliefert, also die Dateien in `app/`. Das gilt nur, solange keine echten Daten in `app/` liegen. Legt ein Skript sie dort als Datei ab, liefert der Server sie aus, und Git erfasst sie als Änderung. Im Produktivordner schreibt deshalb kein Skript echte Daten nach `app/`. Ob das zutrifft, prüfst du nach einer Testrunde in GitHub Desktop. Steht im Produktivordner unter „Changes“ eine Datei in `app/`, ist dort etwas abgelegt oder geändert worden, und du siehst nach, was es ist.

Den Umbau des Entwicklungsordners übernimmt Claude mit diesem Prompt:

```
Bereite dieses Projekt auf einen getrennten Produktivordner vor. Leg die ganze Anwendung in app/. Trag data/ und port.txt in .gitignore ein und nimm die Beispieldaten aus der Versionierung, ohne sie zu löschen. Die Seite lädt ihre Daten über eine Dateiauswahl im Browser und liest nichts aus data/ über den Webserver. Leg eine start.bat an, die an 127.0.0.1 gebunden ist und den Port aus port.txt liest. Zeig im Fenstertitel und auf der Seite an, in welchem Ordner sie läuft. Sag mir vorher, was du änderst.
```

Danach prüfst du:

- Die Beispieldaten liegen weiter im Entwicklungsordner. Aus der Versionierung genommen heißt nur, dass Git sie nicht mehr erfasst.
- Lies den Änderungsplan, bevor du zustimmst, vor allem, welche Dateien nach `app/` wandern.
- Schreibt `start.bat` den Ordnerpfad in eine Datei wie `app\ordner.txt`, steht auch diese Datei in `.gitignore`. Fehlt der Eintrag, kommt dein Pfad mit dem nächsten Commit auf GitHub, und im Produktivordner ist nach jedem Start eine versionierte Datei geändert. Bitte Claude dann, den Eintrag zu ergänzen.
- Leg in Entwicklungs- und Produktivordner je eine `port.txt` mit einer eigenen Zahl an. Achte darauf, dass die Datei wirklich `port.txt` heißt. Blendet der Explorer Dateiendungen aus, entsteht leicht `port.txt.txt`, und die Startdatei nimmt dann ohne Meldung 8151.

### Regel für echte Daten in der CLAUDE.md

[Zur Folie „Regel für echte Daten in der CLAUDE.md“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.regel_slide)

Hier lernst du, was die Regel für echte Daten in der `CLAUDE.md` festhält und wo ihre Grenze liegt. Sie kommt zur Trennung der Ordner hinzu.

Die Regel steht in der CLAUDE.md des Entwicklungsordners. Sie sagt Claude Code, dass echte Daten außerhalb des Arbeitsordners liegen und dass es dort nicht zugreift. Die Regel nennt auch die Umwege ausdrücklich, Skripte und einen laufenden Webserver.

Weil das LLM eine solche Regel nur meistens berücksichtigt, braucht sie die technischen Sperren daneben, etwa eine Deny-Regel. Der folgende Prompt lässt Claude die Regel an dein Projekt anpassen, und der Platzhalter `<PFAD>` darin steht für den Ort des Produktivordners. Prompt und Regel gibst du zusammen ein.

```
Bitte nimm die Regel unten in die CLAUDE.md dieses Projekts auf und passe sie an. Lies dafür nur die CLAUDE.md und die Projektdoku, keine Datendateien. Wo echte Daten liegen und an welche Adressen der Code Daten schicken darf, entnimm der Doku. Steht es dort nicht, frag mich, statt zu raten. Ergänze, welche echten Werte hier besonders heikel sind, und führe die Regel mit Bestehendem zusammen, ohne etwas zu doppeln. Zeig mir die Fassung, bevor du die Datei änderst. Probier nicht aus, ob die Regel oder eine technische Sperre hält, und sag mir, falls im Projekt keine technische Sperre (Hook, Einstellungen) eingerichtet ist.

## Echte Daten

Echte oder vertrauliche Daten liegen nie in diesem Arbeitsordner, sondern außerhalb (in diesem Projekt: `<PFAD>`). Greif auf nichts außerhalb des Arbeitsordners zu, weder direkt noch über Skripte, Verknüpfungen, Umgebungsvariablen, Netzwerkpfade oder einen laufenden Webserver. Skripte, die du schreibst oder startest, öffnen nur Dateien im Arbeitsordner. Code, den du schreibst, schickt Daten nur an die Adressen, die in der Projektdokumentation genannt sind. Zeigt die Person dir echte Werte (Screenshot, Fehlermeldung, Zahlen, Namen), verarbeite sie nicht weiter und bitte um eine Beschreibung in Worten ohne echte Werte. Sperrt eine technische Regel einen Zugriff, erkläre kurz, was und warum, statt einen Umweg zu suchen.
```

Danach prüfst du:

- Dass Claude nicht ausprobieren soll, ob die Sperre hält, ist Absicht. Ein solcher Test würde genau den Zugriff versuchen, den die Regel verhindern soll.
- Die Adressen, an die Code Daten schicken darf, betreffen vor allem Prototypen, die selbst die API eines LLM aufrufen. Für eine Dienstplan-Übersicht, die nur im Browser läuft, bleibt die Liste leer.
- Als heikle Werte nennst du für den Dienstplan etwa Namen, Krankmeldungen und Gründe für Abwesenheiten.
- Meldet Claude, dass keine technische Sperre eingerichtet ist, holst du das mit Deny-Regeln oder einem Hook nach. Im abgesicherten Arbeitsordner sind beide schon vorhanden.

### Eine Testrunde mit echten Daten

[Zur Folie „Eine Testrunde mit echten Daten“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.test_slide)

Hier lernst du den Ablauf einer Testrunde mit echten Daten. Sie läuft im Produktivordner, und Claude Code bleibt dabei außen vor.

Das Feedback geht im Entwicklungsordner an Claude. Die nächste Runde beginnt wieder mit dem Pull. Die Runde wiederholt sich, bis die Anwendung mit den echten Daten so arbeitet, wie sie soll. Mit kleinen Runden und wenigen Änderungen behältst du den Überblick.

1. Hol im Produktivordner mit „Pull origin“ in GitHub Desktop die aktuelle Fassung.
2. Arbeitest du mit einem verschlüsselten Laufwerk, häng es jetzt ein.
3. Öffne die Anwendung mit einem Doppelklick auf `start.bat`.
4. Prüf im Fenstertitel und auf der Seite, dass der Produktivordner antwortet.
5. Lad die echten Daten über die Dateiauswahl und geh die Anwendung einmal ganz durch.
6. Notier Auffälligkeiten in Worten, ohne echte Werte.
7. Schließ das Fenster von `start.bat` und häng das verschlüsselte Laufwerk wieder aus.
8. Gib das Feedback im Entwicklungsordner an Claude, etwa mit dem folgenden Prompt.

```
Im Test mit echten Daten ist mir Folgendes aufgefallen, beschrieben ohne echte Werte: [hier deine Beschreibung]. Stell den Fehler mit den Beispieldaten nach und erklär mir die Ursache, bevor du etwas änderst. Weicht der Aufbau der Beispieldaten vom beschriebenen ab, schlag mir eine Ergänzung für data.md und die Beispieldaten vor.
```

Schritt 7 beendet den Server. Lädt die Seite ihre Daten über den Server statt über die Dateiauswahl, könnte ein Aufruf von localhost sie sonst abrufen, solange der Server läuft.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Microsoft (2025): Using SO_REUSEADDR and SO_EXCLUSIVEADDRUSE. https://learn.microsoft.com/en-us/windows/win32/winsock/using-so-reuseaddr-and-so-exclusiveaddruse
- Python Software Foundation (2026): http.server. https://docs.python.org/3/library/http.server.html

[^k7-1]: Die Namen der Bereiche und Schaltflächen geben den Stand vom November 2026 wieder. Spätere Versionen von GitHub Desktop können sie anders benennen.

[^k8-1]: Anthropic (2026): Settings files and precedence. Claude Code Docs. https://code.claude.com/docs/en/settings
