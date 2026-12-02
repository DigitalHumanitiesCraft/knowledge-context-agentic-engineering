---
title: "Korrekturliste zum Deck Agentic Engineering für Hochschulen"
created: 2026-12-02
status: draft
---

# Korrekturliste zum Deck Agentic Engineering für Hochschulen

Die Liste sammelt, was beim Schreiben und Prüfen des Skriptums am Deck „Agentic Engineering für Hochschulen. Materialien der Schulungswoche“ aufgefallen ist. Das Deck ist abgenommen und wird nur auf ausdrücklichen Auftrag geändert. Jeder Punkt nennt die Folie über ihren Titel und die Grundlage des Befunds.

## Sachliche Korrekturen

1. „Permission Modes und Autonomie in Claude Code“ geht davon aus, dass eine Session im Modus Manual beginnt. Laut Dokumentation von Claude Code beginnen aktuelle Versionen im Modus Auto. Die Dokumentation nennt außerdem einen sechsten Modus `dontAsk`, und die Bezeichnungen der Oberfläche lauten in VS Code „Edit automatically“ und überall „Bypass permissions“. Grundlage ist die Prüfung gegen die Dokumentation vom 2. Dezember 2026, bei der die Seite zu den Permission Modes zum Teil nur über zusammenfassende Antworten gelesen wurde.
2. „Hands-on 0: Arbeitsordner anlegen und absichern“ nennt keine Vertrauensabfrage. VS Code öffnet einen neuen Ordner im eingeschränkten Modus, in dem die Extension nicht läuft, und Claude Code stellt eine eigene Abfrage. Die Schutzeinstellungen des Startordners setzen eine aktuelle Version von Claude Code voraus. Grundlage ist dieselbe Prüfung.
3. Die Folie mit `start.bat` verwendet einen festen Port. Im Test vom 2. Dezember 2026 startete ein zweiter Server auf demselben Port ohne Fehlermeldung, und die Startdatei des Entwicklungsordners öffnete die Seite des Produktivordners. Getestet ist eine Fassung, die den Port aus einer unversionierten Datei `port.txt` liest und den Ordner im Fenstertitel zeigt.
4. Die Folien zum Datenpfad passen nicht zusammen. Mit `--directory app` kann die Seite den Ordner `data/` nicht lesen, während die Vorlagen des Kurses ihre Daten mit `fetch('../data/…')` laden. Im Test funktionierte nur die Auswahl der Datei im Browser zuverlässig. Welcher Weg gilt, ist eine offene Entscheidung.
5. Der Refactoring-Prompt bricht nach „Liste und begründe“ ab.
6. Die Jahreszahl zu Sapkota et al. lautet auf der Folie 2025 und im Skriptum 2026. Welche stimmt, ist am Original zu prüfen.
7. Der Satz „Tools führt das LLM aus“ widerspricht der Erklärung des Harness auf anderen Folien. Werkzeuge führt der Harness aus.

## Begriffe

1. Promptotyping heißt an zwei Stellen „Methode“. In Manuskript, Vault und Glossar der Lehrlinie gilt seit 28. Oktober 2026 Arbeitspraxis.
2. Das Context Window wird auf drei Folien verschieden bestimmt, als begrenzter Arbeitsbereich, als Textumfang und als Aufmerksamkeitsspanne.
3. Eine Folie sagt „Helfer“ für Subagent.
4. Der Folientitel „Subagent als LLM-as-a-Judge“ setzt zwei Dinge gleich, die das Glossar der Lehrlinie trennt. Ein Judge bewertet vorgelegte Ausgaben, ein agentischer Review untersucht.

## Form

1. Tippfehler „Promptotpying“ und „vorvorgegebenes“.
2. Der Link zur Playlist auf „Materialien“ ist abgeschnitten.
3. Fünf Folien haben keinen Titel, darunter die Governance-Matrix und die zweite Folie zum Context Window. Das Skriptum führt sie unter den Arbeitstiteln „AI Governance“ und „Das Context Window managen“.
4. Die Folie zum Context Window kommt zweimal vor. Ob das Absicht ist, ist offen.
5. Auf „Datei und Version“ schließt Version 2 der XML-Datei mit `<q>` statt mit `</q>`.
6. Der Prompt auf „Hands-on 4“ verweist mit „vorherige Folie“ auf etwas, das Claude nicht sieht.
7. Die Liste der LLMs nennt „Kimi K3.1 Pro“ und „GPT-6.2 Sol“, der Satz zu Artificial Analysis „Kimi K3“, das Kostenbeispiel und sein Link „GPT-6.1 Sol“. Ob das verschiedene Versionen oder Versehen sind, ist offen.
8. Im Link zu Karpathys „Intro to Large Language Models“ fehlt vermutlich `watch?v=`.
9. „Second Brain Vault“ sagt „für eine Person oder ein Team“. Die Website der Vorlage beschreibt den Vault für eine Person. Grundlage ist eine zusammenfassende Abfrage der Startseite vom 2. Dezember 2026.
10. Auf „Follow-up-Prompts“ endet der README-Prompt mit „Lege es an“ ohne Punkt.

## Stellen, an denen das Skriptum von den Folien abweicht

Diese Abweichungen sind im Skriptum gewollt. Ob die Folien nachgezogen werden, entscheidet der Autor.

1. Die Startdatei auf „Lokaler Webserver und start.bat“ hat den festen Port 8100. Im Test startete ein zweiter Server auf demselben Port ohne Fehlermeldung, und die Startdatei des Entwicklungsordners öffnete die Seite des Produktivordners. Das Skriptum zeigt deshalb eine geänderte, getestete Fassung, die den Port aus `port.txt` liest.
2. Für den Weg zu den Daten nennt das Skriptum die Auswahl der Datei im Browser, weil im Test nur sie zuverlässig funktionierte. Die Folie legt das Laden aus dem Ordner `data` nahe.
3. Sätze der Folien, die nur in der Schulung galten, übernimmt das Skriptum nicht, darunter „Nach der Woche kannst du …“ und zwei Zeilen zum Ablauf im Kurs.
4. Der Prompt zum Refactoring ist im Skriptum zu einem vollständigen Satz ergänzt.
5. Welche Teile der Folie zur Ordnerstruktur in Petrol hervorgehoben sind, ist im Folienexport nicht erkennbar. Das Skriptum nennt die Farbe nicht.

## Folientitel

Die Überschriften des Skriptums sind seit 2. Dezember 2026 maßgeblich, die Folientitel werden an sie herangezogen. Die Liste steht in `skriptum-machart.md` unter „Titelliste“. Die Folien werden erst umbenannt, wenn der Autor die Überschriften im Skriptum gelesen hat.

## Vorschläge aus der Arbeit am Skriptum

1. Die Empfehlung, nach der Schulung mit Claude Code in der Cloud zu arbeiten, steht im Skriptum im Abschnitt „Claude Code starten“ und auf keiner Folie.
2. Knowledge Engineering steht im Titel der Materialien und kommt in der Tabelle „Agentic Engineering“ nicht als eigene Zeile vor. Ob es dort eine bekommt, entscheidet der Autor.
3. Die Folie zur Vorlage Second Brain Vault sagt „für eine Person oder ein Team“. Die README der Vorlage (https://github.com/chpollin/second-brain-vault, gelesen am 2. Dezember 2026 über eine zusammenfassende Abfrage) beschreibt sie für eine Person und sagt, dass die Arbeit im Team nicht beschrieben ist.
4. Die Tabelle „Agentic Engineering“ zeigt die Zeile „Projektdateien (.md)“. Das Skriptum sagt darunter „die Anweisungsdatei und die Wissensdokumente“.
5. Die Folien nennen „Kimi K3“ und „Kimi K3.1 Pro“ sowie „GPT-6.1 Sol“ und „GPT-6.2 Sol“. Alle vier Namen stehen auf den Seiten der Anbieter als verschiedene Versionen, die Folien widersprechen sich hier also nicht. Dass Mistral Large 4 im Chatbot des Anbieters fehlt, ließ sich an den Seiten von Mistral nicht bestätigen.
6. Die Adresse der Playlist auf der Folie „Wo du alles findest“ ist vollständig. Sie führt zur Playlist „Knowledge, Context and Agentic Engineering for Knowledge Work“.

## Voraussetzung für die Folienlinks

Das Skriptum verlinkt jeden Abschnitt mit seiner Folie. Die Links funktionieren für Leserinnen nur, wenn das Deck für sie lesbar ist. Die Freigabe liegt beim Autor.
