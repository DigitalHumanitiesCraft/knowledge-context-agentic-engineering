---
title: "Prüfbefunde zum Skriptum AI Academy 2026 vom 2. Dezember 2026"
workshop: 2026-11-23-vetmed-ai-academy
created: 2026-12-02
language: de
generated-with: Claude Code (zwei unabhängige Leser, Claude Opus 5.5)
status: draft
---

# Prüfbefunde zum Skriptum AI Academy 2026 vom 2. Dezember 2026

Zwei unabhängige Leser haben die Fassung vom 2. Dezember 2026 gelesen, ohne die Überlegungen der schreibenden Session zu kennen. Ihre Berichte stehen unten unverändert. Es sind Befunde von Agents und keine geprüften Tatsachen. Aussagen über das Verhalten von Software haben die Leser nicht an der Dokumentation geprüft.

## Einstieg und Kapitel 1 bis 4

Gelesen habe ich die Dateien im Ordner `workshops/2026-11-23-vetmed-ai-academy/`. Maßstab war `skriptum-machart.md`, für den Quellenabgleich habe ich zusätzlich `skriptum-quellenstand.md` gelesen. Belegt sind nur Befunde am Text. Was ich über das Verhalten von Claude Code aus dem Gedächtnis vermute, ist als Vermutung markiert und mit „an der Dokumentation zu prüfen“ versehen. Die Dokumentation selbst habe ich nicht aufgerufen.

### 1. Sachlich falsch oder zweifelhaft

1. Einstieg, „Beispieldaten und echte Daten“: „in einem eigenen Produktivordner, den Claude Code nie öffnet“. Das widerspricht Kapitel 1–2, „Lokal arbeiten und den Zugriff begrenzen“. Dort heißt es: „Ohne weitere Einstellungen kann es aber auch Dateien außerhalb dieses Ordners lesen“. Auch der Einstieg sagt selbst, die Sperren schützen „nicht lückenlos“. Es handelt sich um einen Widerspruch mit einer Zusage, die die Leserin nicht einhalten kann. Ich bin mir sicher. Vorschlag: Statt „nie öffnet“ heißt es, der Produktivordner liegt außerhalb jedes Ordners, in dem Claude Code arbeitet.

2. Kapitel 1–2, „Die Anweisungsdatei CLAUDE.md“: „So kann Claude seine eigene Absicherung nicht umschreiben.“ Die Deny-Regel nennt nur `Edit(/.claude/**)`. Derselbe Abschnitt räumt ein, dass der Hook nur prüft, „was im Befehl ausdrücklich steht“. Ein Terminalbefehl oder ein Programm kann `.claude` also womöglich doch ändern. Das ist zu stark behauptet und widerspricht dem eigenen Text drei Absätze später. Ich bin mir sicher. Vorschlag: „erschwert es, dass Claude seine eigene Absicherung umschreibt“, mit Verweis auf die Grenzen im selben Abschnitt.

3. Kapitel 1–2, Einstellungen (JSON-Block). Folgende Schlüssel sind mir als Einstellungen von Claude Code nicht geläufig: `blockReadsOutsideWorkingDirectories`, `blockWritesOutsideWorkingDirectories`, `"args"` und `"onFailure"` im Hook. Unsicher ist auch, worauf sich der Pfad `/.claude/**` bezieht. Ich vermute, dass ein führender Schrägstrich relativ zur Settings-Datei gelesen wird, die Regel also ins Leere ginge. Das ist eine Vermutung. Die Leserin verlässt sich hier aber auf eine Sicherheitsfunktion, deshalb hat der Punkt Gewicht. An der Dokumentation zu prüfen und am laufenden Programm zu testen. Vorschlag: Jeden Schlüssel mit einem echten Sperrversuch in einer Session belegen, bevor der Text ihn erklärt.

4. Kapitel 1–2, „Lokal arbeiten …“ und „Permission Modes“. Zwei Sätze stehen ohne Einschränkung als Tatsache im Text: „Ohne weitere Einstellungen kann es aber auch Dateien außerhalb dieses Ordners lesen“ und „Aktuelle Versionen von Claude Code beginnen eine neue Session im Modus Auto“. Laut `skriptum-quellenstand.md` sind beide Aussagen „nicht geprüft“, und auf der ersten beruht die ganze Begründung für Hands-on 0. Ich bin mir sicher, dass sie ungeprüft sind. Ob sie stimmen, ist an der Dokumentation zu prüfen. Vorschlag: Beide an der Seite „Choose a permission mode“ und in einer frischen Session prüfen und erst dann stehen lassen.

5. Kapitel 4, „AGENTS.md und CLAUDE.md“: „Eine AGENTS.md liest aktuelles Claude Code dann, wenn weder im Arbeitsordner noch in einem Ordner darüber eine CLAUDE.md liegt.“ Ich habe den Eindruck, dass Claude Code eine AGENTS.md nicht selbst einliest, sondern einen Import oder Verweis aus der CLAUDE.md braucht. Das ist eine Vermutung. Die Fußnote verweist auf „How Claude remembers your project“, und diese Seite steht im Quellenstand nicht unter „Im Volltext gelesen“. An der Dokumentation zu prüfen. Vorschlag: Den Satz an der genannten Seite prüfen und bis dahin streichen.

6. Kapitel 3, „Wie ein LLM Text erzeugt“, letzter Absatz: „weil es nichts nachschlägt und sich nicht selbst kontrolliert“. Kapitel 1–2, „Was du am Ende kannst“, beschreibt dagegen ein Bild, das Claude „selbst geprüft“ hat. Kapitel 4, „Das eigene Ergebnis prüfen“, erklärt Self-Verification als Fall, in dem „das LLM sein eigenes Ergebnis überprüft“. Das ist ein Widerspruch zwischen den Kapiteln, und ich bin mir sicher. Die Stelle steht wortgleich im abgenommenen Muster der Machart. Vorschlag: „weil es sein Ergebnis nicht von sich aus an einer Quelle prüft“.

7. Kapitel 3, „Eigenschaften der Interaktion“, Knowledge Cut-Off: „liegt diese Korrektur einer neuen Session nur vor, wenn sie in der CLAUDE.md oder in einem Wissensdokument steht“. Kapitel 4, „Context Engineering“, beschreibt dagegen Memory, also Notizen, die Claude Code selbst anlegt und mit `MEMORY.md` beim Start lädt. Das ist ein Widerspruch, und ich bin mir sicher. Vorschlag: „… nur vor, wenn sie in einer Datei steht, die Claude Code beim Start lädt oder bei Bedarf liest“.

8. Kapitel 4, „Den Projektordner aufbauen“: „Fehlt die App, lässt sie sich neu erzeugen.“ und „baut Claude sie aus `knowledge/` und `data/` wieder auf“. Nach Kapitel 3, Abschnitt „Probabilistisch“, entsteht dabei eine andere Fassung, nicht dieselbe App. Das ist zu stark behauptet, und ich bin mir ziemlich sicher. Vorschlag: Ergänzen, dass eine neu gebaute Fassung anders aussehen kann und deshalb wieder gegen `reference/` und die Tests geprüft wird.

9. Kapitel 4, „Subagents in Claude Code“: „fängt diese Absicherung im Rahmen ihrer Grenzen auch ab, was beim schnellen Bestätigen durchrutscht“. Die Absicherung sperrt nur Zugriffe außerhalb des Ordners. Ein unbedacht freigegebener Löschbefehl innerhalb von `kursprojekt`, etwa auf `knowledge/`, kommt durch. Das ist zu stark behauptet, und ich bin mir sicher. Vorschlag: Ausdrücklich sagen, dass die Absicherung nur die Ordnergrenze schützt und nichts gegen Änderungen im Ordner selbst ausrichtet.

10. Kapitel 1–2, „Wo du alles findest“: Die Playlist-Adresse „https://www.youtube.com/playlist?list=PLXY4kw40KBaY“ wirkt abgeschnitten, weil YouTube-Playlist-Kennungen deutlich länger sind. Außerdem ist „Folien: https://chpollin.github.io/GM-DH“ nicht der Google-Slides-Foliensatz, auf den jede Linkzeile führt. Bei der Playlist handelt es sich um einen vermuteten Fehler, ich bin mir mittel sicher. Vorschlag: Beide Links im Browser öffnen und die Folienadresse eindeutig benennen.

11. Kapitel 3, „Hands-on 2“, Prüfliste: „Die Prüfung des Datums an der Quelle … verhindert, dass falsche Datumsangaben … übernommen werden“. Ebenda, „Kann ein LLM rechnen?“: „Das Programm rechnet zuverlässig.“ Beides ist zu stark behauptet, denn auch das Programm kann falsch gebaut sein. Ich bin mir sicher. Vorschlag: „verringert“ statt „verhindert“ und „rechnet jedes Mal gleich“ statt „zuverlässig“.

12. Kapitel 3, „LLMs und Chatbots unterscheiden“: „Mistral Large 4 … Es ist nur über die API erreichbar.“ Mistral betreibt einen eigenen Chatbot. Ob Large 4 dort fehlt, ist an der Quelle zu prüfen. Daneben gibt es Abweichungen zwischen den Folien. Die Liste nennt „GPT-6.2 Sol“ und „Kimi K3.1 Pro“, das Kostenbeispiel nennt „GPT-6.1 Sol“ und das Artificial-Analysis-Zitat „Kimi K3“. Das kann richtig sein, ist aber unklar, und ich bin mir unsicher. Vorschlag: Namen gegen die Anbieterseiten abgleichen oder als Stand der Folie kennzeichnen.

### 2. Redundanzen

1. Context Rot, `/compact` und `/context` werden an fünf Stellen erklärt. Kapitel 3 hat dafür zwei Abschnitte, „Das Context Window im Überblick“ und „Das Context Window managen“, die sich zu Context Rot und Kontextlänge decken. Hinzu kommen Kapitel 3, „Context Window als ‚Aufmerksamkeitsspanne‘“, Kapitel 2, „Wissen sichern“, mit der Definition von `/compact` und Kapitel 1–2, „Die Oberfläche …“, zu `/context`. Vorschlag: Der Abschnitt „Im Überblick“ behält nur die Befehle und die Vorgehensliste, Context Rot bleibt allein in „Das Context Window managen“.

2. Die Agentenschleife und Tool Call werden fünfmal erklärt. Die Stellen sind Kapitel 1–2, „Wer entscheidet …“ („Ein Tool-Aufruf, englisch Tool Call“), und „Die Oberfläche …“, dann Kapitel 3, „Tool Use“, und „Was die Nutzung kostet“, schließlich Kapitel 4, „Harness Engineering“ (Werkzeuge), und „AI Agent und Tool Use“ („Ein solcher Werkzeugaufruf heißt Tool Call“). Vorschlag: Die ausführliche Erklärung bleibt in „AI Agent und Tool Use“, die übrigen Stellen bekommen je einen Satz.

3. Unterschied von CLAUDE.md-Regel und Hook: Kapitel 1–2, „Die Anweisungsdatei CLAUDE.md“, Kapitel 4, „Harness Engineering“, und Kapitel 4, „AGENTS.md und CLAUDE.md“ („Eine Anweisungsdatei wirkt als Kontext … gehört zusätzlich in die Einstellungen“). Vorschlag: Die Stellen in Kapitel 1–2 und in „Harness Engineering“ bleiben, wie es die Machart vorsieht, und der Absatz am Ende von „AGENTS.md und CLAUDE.md“ fällt weg.

4. Der Subagent wird viermal definiert: Kapitel 3, „Was die Nutzung kostet“, Kapitel 4, „Wie man heute promptet“, „Harness Engineering“ und „Subagents“. Der Gedanke vom frischen Context Window steht doppelt, in „Prüfung durch einen Subagent“ und in „Subagents“. Vorschlag: Die Definition bleibt im Abschnitt „Subagents“, die anderen Stellen bekommen eine Halbsatz-Glosse.

5. „Alles, was Claude liest, geht an den Anbieter“ steht im Einstieg, in Kapitel 1–2 zweimal unter „Claude Code starten“, unter „Wer entscheidet …“ (dritte Zeile) und unter „Die Anweisungsdatei CLAUDE.md“. Die Begründung für Beispieldaten steht ebenfalls fünfmal. Vorschlag: Beides bleibt im Einstieg und im Governance-Beispiel mit den Krankenständen, sonst steht es nur noch als Halbsatz.

6. Die drei Zellen der Zeile „weitreichend“ („Schon Lesen ist sensibel“ usw.) stehen in Kapitel 1–2 zweimal als Zitat und werden zweimal erklärt, unter „Lokal arbeiten …“ und unter „Wer entscheidet …“. Die Machart verlangt diese Doppelung, deshalb ist das eher eine Geschmacksfrage. Vorschlag: In „Claude Code starten“ nur die Stufe nennen und die Zitate allein der Governance-Tabelle überlassen.

7. Promptotyping wird zweimal eingeführt, in Kapitel 2, „Arbeitsregeln für die Hands-ons“ („Der Begriff kommt aus der Forschung …“), und in Kapitel 4, „Promptotyping im Überblick“. Kuratieren und Destillieren stehen in Kapitel 2, „Wissen sichern“, und in Kapitel 4, „Wissen kuratieren“ und „Distillation“. Vorschlag: Kapitel 2 behält einen Satz zu Promptotyping, die Herleitung aus der Forschung bleibt nur in Kapitel 4.

8. Den YouTube-Kanal nennt der Einstieg und Kapitel 1–2, „Wo du alles findest“, zweimal, in der Liste und im Satz darunter. Vorschlag: Er bleibt nur in der Liste unter „Wo du alles findest“.

9. Die Ausschreibung von LLM steht im Einstieg, in Kapitel 1–2 als Folienzitat und Erklärsatz, in der Kapiteleinleitung von Kapitel 3 und in Kapitel 3, „Wie ein LLM Text erzeugt“ („LLM steht für Large Language Model“). Auch Prompt (Einstieg und Kapitel 4) und Slash Command (Kapitel 1–2, Kapitel 3, Kapitel 4) werden mehrfach definiert. Vorschlag: Jede Definition einmal an der ersten Stelle stehen lassen, die übrigen streichen, Folienzitate ausgenommen.

10. Effort wird in Kapitel 1–2, „Die Oberfläche …“, und in Kapitel 3, „‚Reasoning‘ als ‚Thinking‘ Tokens“, erklärt, beide Male mit dem Satz „garantiert kein richtiges Ergebnis“. Vorschlag: Der Satz bleibt nur in Kapitel 3.

11. Der Rechercheprompt aus Kapitel 4, „Wie man heute promptet“, ist fast wortgleich mit dem Prompt von Hands-on 2 in Kapitel 3. Die Leserin liest ihn zweimal. Vorschlag: In Kapitel 4 den Prompt aus Hands-on 2 nicht wiederholen, sondern ein anderes, kürzeres Beispiel nehmen. Bei einer Wiederholung muss der Text sagen, worin er sich unterscheidet.

### 3. Uneinheitliches

1. Die Wissensdokumente widersprechen sich. Die CLAUDE.md des Startordners nennt `project.md`, `data.md`, `specification.md` und `journal.md`. Hands-on 1 legt `one-pager.md` an. Die Ordnerstruktur in Kapitel 4, „Den Projektordner aufbauen“, kennt kein `project.md` und keinen One-Pager, dafür `architecture.md`, `design.md` und `plan.md`. Das ist sicher und führt die Leserin in die Irre. Vorschlag: Eine einzige Dokumentliste festlegen und in allen drei Stellen gleich führen.

2. Für dasselbe Ding stehen Tool Call, „Tool-Aufruf“, „Werkzeugaufruf“ und „Tool-Aufrufen“ (Kapitel 3, Hands-on 2, Schritt 6). In den Prompts steht „Subagenten“ (Kapitel 4, Follow-up-Prompt 4) neben „Subagents“ (Kapitel 4, „Subagents in Claude Code“). Vorschlag: Durchgehend Tool Call und Subagents schreiben.

3. Die Abschnittsanfänge weichen ab. Kapitel 4, „Follow-up-Prompts“, „Epics und User Stories“, „Den Projektordner aufbauen“, „Subagents in Claude Code“, „AI Agent und Tool Use“, „Markdown und Tokens“ und „AGENTS.md und CLAUDE.md“ setzen das Lernziel erst in den zweiten oder dritten Satz oder lassen es weg. Andere Abschnitte beginnen mit „Hier siehst du“ oder „Hier findest du“. Vorschlag: Jeden Abschnitt mit dem Lernzielsatz „Hier lernst du …“ beginnen.

4. Folienlisten sind uneinheitlich gesetzt. Manche stehen als Blockzitat (Governance-Fragen, Permission Modes), manche als einfache Liste (Harnesses, Personal Agents, LLM-Liste, Stationen „Few-shotted“, Forschungswerkzeuge), manche als Schrägstrichzeile („Probabilistisch / Konfabulation / Bias / Blackbox“). Die drei Zellen der Zeile „weitreichend“ stehen als drei getrennte Blockzitate. Vorschlag: Folieninhalt immer als Blockzitat setzen, Listen als Liste im Zitat.

5. Abschnitte ohne Folienzitat verstoßen gegen den Aufbau der Machart. Das betrifft Kapitel 3, „Was es heißt, dass ein LLM ‚versteht‘“, und „Das Context Window im Überblick“ für die Definition. In „Woher ein LLM sein Wissen hat“ wird der Folienteil zum Post-Training nur paraphrasiert. Vorschlag: Den zentralen Foliensatz jeweils als Blockzitat ergänzen.

6. Die Hands-ons sind verschieden gebaut. Hands-on 0 stellt den Prompt in Schritt 7, Hands-on 1 und 2 setzen die Prompts nach der Schrittliste, und „Follow-up-Prompts“ rückt Codeblöcke in die nummerierte Liste ein. Die Prüflisten mischen Prüfungen mit Anweisungen während der Arbeit. Vorschlag: Ein festes Schema verwenden, also Voraussetzungen, Schritte mit Prompt im jeweiligen Schritt und danach „Danach prüfst du“ nur mit Prüfungen.

7. Die Fußnoten folgen keinem einheitlichen Schema. In Kapitel 1–2 fehlen Nummern (k1-6, 7, 9, 10, 11, 14, 23, 24), k1-9 steht am Dateiende hinter k1-24, und k1-11 beginnt mit „Laut Anthropic (2026), …, lässt sich“, die anderen mit „Anthropic (2026), Titel.“ Vorschlag: Fortlaufend nummerieren, nach Nummer sortieren und alle in der Form Herausgeber, Jahr, Titel beginnen.

8. Die Quellenlisten sind uneinheitlich. Manche Einträge haben ein Jahr, viele nicht (Kapitel 3, „Anthropic: Claude’s Character“, Karpathy, Mollick). Autorennamen stehen mal ausgeschrieben, mal als Initialen (Hong u. a. gegenüber Sapkota u. a.). Einträge ohne URL stehen in Kapitel 1–2 („Beispielkonfiguration …“) und Kapitel 4 („ArtCraft: Crafting Apps“). Kapitel 3 zitiert in k3-1 „How Claude remembers your project“, ohne die Seite in seiner Quellenliste zu führen. „3Blue1Brown“ steht hinter Summerfield. Vorschlag: Ein einheitliches Format festlegen und jede in einer Fußnote zitierte Quelle in die Liste des Kapitels aufnehmen.

9. Die Imperative wechseln zwischen „Prüf“ und „Prüfe“, „Stell“ und „Stelle“, „Schreib“ und „Beschreibe“, innerhalb derselben Schrittlisten (Kapitel 3, Hands-on 2, Schritte 4 und 6). `CLAUDE.md` steht mal mit Backticks, mal ohne. Vorschlag: Eine Imperativform wählen und Dateinamen immer als Code setzen.

10. Die Linkzeilen setzen die Anführungszeichen verschieden. Kapitel 3 schachtelt „LLMs “verstehen”“ und „… “Jagged Alien ‘Intelligences’”“, Kapitel 4 lässt bei „Prompt Engineering ist so 2025!“ die Anführungszeichen des Folientitels weg. Vorschlag: Innere Anführungszeichen einheitlich als ‚…‘ setzen oder überall weglassen.

11. Die Abschnittslänge schwankt stark. „Claude Code starten“ hat vier Zwischenüberschriften und fünf Fußnoten, der Richtwert der Machart liegt bei zwei. „Desktop App und Cloud im Vergleich“ hat fünf Zeilen. Vorschlag: Die Fußnoten k1-9 bis k1-11 auf eine zusammenfassen, weil sie dieselbe Seite belegen.

### 4. Verstöße gegen die Machart

1. Es gibt Fußnoten auf Quellen, die laut Quellenstand nicht im Volltext gelesen sind. Kapitel 3 [^k3-1] und Kapitel 4 [^k4-1], [^k4-2] und [^k4-5] zitieren „How Claude remembers your project“, [^k4-4] zitiert „Orchestrate teams of Claude Code sessions“. Im Volltext gelesen sind laut Quellenstand nur die Seiten zu Cloud, Desktop und Schnellstart. Das Verhalten von `/compact` steht dort ausdrücklich unter „nicht geprüft“, wird von k3-1 aber belegt. `skriptum-quellenstand.md` widerspricht sich auch selbst. Zeile 13 sagt „Fußnoten nur bei Quellen, die im Volltext gelesen wurden“, Zeile 20 sagt „nur in Teilen gelesen … zeigen die Fußnoten“. Ich bin mir sicher. Vorschlag: Die Seiten im Volltext lesen und die Fußnoten danach bestätigen oder bis dahin entfernen.

2. Für Agentic Engineering stehen eigene Definitionssätze. In Kapitel 1–2, „Was du am Ende kannst“, steht „Bei Agentic Engineering arbeitest du mit einem AI Agent.“, in Kapitel 4, „Promptotyping im Überblick“, steht „Agentic Engineering umfasst die Arbeit mit dem Agent insgesamt.“ Die Machart verlangt die Einführung als Oberbegriff der drei Disziplinen und „kein eigener Definitionssatz“. Ich bin mir sicher. Vorschlag: Beide Sätze durch einen Bezug auf die drei Disziplinen ersetzen oder streichen.

3. Vermenschlichung außerhalb von Zitaten. In Kapitel 4, „AI Agent und Tool Use“, steht „welches Werkzeug es mit welchen Angaben aufrufen möchte“, wobei „möchte“ für „will“ steht. In Kapitel 4, „Epics und User Stories“, steht „hilft er dem Agent, … die passende zu wählen“, was dem Verbot von „entscheidet“ nahekommt. Nach dem Folienzitat „Hier wählt er die Befehle selbst …“ in „AI Agent und Tool Use“ folgt kein auflösender Satz. Ich bin mir sicher. Vorschlag: „welches Werkzeug es mit welchen Angaben anfordert“, und nach dem Zitat einen Satz ergänzen, dass „wählt“ die wahrscheinlichste Fortsetzung meint.

4. Zählankündigungen im Fließtext verbietet der Skill `writing-style`, auf den sich die Machart beruft. Betroffen sind „Die Datei legt vier Dinge fest.“ (Kapitel 1–2), „Zwei Wörter beschreiben, was dabei geschieht.“ (Kapitel 2), „Promptotyping hat drei Merkmale.“ und „Aus diesem Mechanismus folgt dreierlei.“ (Kapitel 4) sowie „Für deine Arbeit heißt das zweierlei.“ (Kapitel 3, aus dem Muster). Ich bin mir sicher. Vorschlag: Die Punkte als nummerierte Liste setzen oder die Ankündigung streichen.

5. Rahmungssätze statt Inhalt: „Das hat eine wichtige Folge.“, „Auch das hat eine Folge.“ (Kapitel 3), „Hier liegt ein wichtiger Unterschied.“ (Kapitel 4, „Harness Engineering“), „Ein Beispiel zeigt …“ dreimal (Kapitel 1–2 zweimal, Kapitel 3 einmal). Ich bin mir sicher. Vorschlag: Jeweils direkt mit der Folge oder dem Beispiel beginnen.

6. Pointen. In Kapitel 3, „Eine andere Art von ‚Weltmodell‘“, steht „einen Nachtdienst gearbeitet hat es nie“, in Kapitel 3, „Wie ein LLM Text erzeugt“, „Der Mechanismus ist einfach, die Größe macht den Unterschied.“ (wortgleich im abgenommenen Muster). Das ist teils Geschmack, ich bin mir mittel sicher. Vorschlag: Den Nachtdienst-Satz sachlich fassen. Das Muster lässt der Autor stehen oder ändert es ausdrücklich.

7. Zuspitzung durch Verneinung über zwei Sätze. In Kapitel 1–2 steht „Die Absicherung begrenzt also Versehen in einem Übungsordner. Den Computer als Ganzes schützt sie nicht.“, in Kapitel 4, „AGENTS.md …“, „schlägt `/init` Verbesserungen vor, statt sie zu überschreiben“. Ich bin mir mittel sicher. Vorschlag: Positiv sagen, was die Absicherung abdeckt und was `/init` tut.

8. Die Quellenliste enthält einen Vermerk über Ungeprüftes. In Kapitel 3, Karpathy, „Intro to Large Language Models“, steht „Die Folie gibt die Adresse als … an, die so vermutlich unvollständig ist.“ Laut Machart gehört so etwas in `skriptum-quellenstand.md`. Ich bin mir sicher. Vorschlag: Die richtige Adresse ermitteln oder den Vermerk ins Quellenstandsblatt verschieben.

9. Selbstbeschreibung des Dokuments. In Kapitel 3, „Was es heißt, dass ein LLM ‚versteht‘“, steht „Aus demselben Grund vermeidet dieses Skriptum Wörter wie …“ als Absatz über die eigene Schreibregel. Das ist Produktionsapparat im Haupttext und eher Geschmack, ich bin mir mittel sicher. Vorschlag: Auf einen Satz kürzen, der der Leserin sagt, wie sie solche Wörter selbst übersetzt.

10. Die Machart widerspricht sich selbst. Die vorgeschriebene Fettstelle beginnt mit „Meine Empfehlung für die Arbeit danach: Arbeite …“, also mit einem Doppelpunkt als Satzverbinder, den die Machart unter „Stil“ verbietet. Fußnote k4-3 nennt eine Folienabweichung, die nach dem Abschnitt „Fußnoten“ der Machart nicht in Fußnoten gehört, im Abschnitt „Begriffe“ aber ausdrücklich verlangt wird. Das Muster enthält in m-1 und m-2 Querverweise, die der Abschnitt „Aufbau“ verbietet. Ich bin mir sicher. Vorschlag: Der Autor entscheidet diese drei Fälle in der Machart ausdrücklich.

11. Implizite Rückbezüge auf Hands-on 0 stehen außerhalb von Voraussetzungssätzen: „Hooks wie in deinem Arbeitsordner“ (Kapitel 1–2, „Permission Modes“), „wie in deinem Startordner“ (Kapitel 4, „AGENTS.md …“), „Das ist eine Grenze der Absicherung deines Arbeitsordners“ (Kapitel 3). Das ist ein Grenzfall, ich bin mir unsicher. Vorschlag: Die Sätze so fassen, dass sie auch ohne Hands-on 0 gelten, etwa „Hooks wie im Startordner `kursprojekt`“.

### 5. Verständlichkeit für die Leserin

1. Kapitel 4, „Follow-up-Prompts“: „Nach dem ersten Durchlauf steht ein Prototyp“. In den Kapiteln 1 bis 4 baut kein Schritt diesen Prototyp. Hands-on 1 sagt ausdrücklich „Setz noch nichts um.“, und Hands-on 2 recherchiert nur. Die Leserin kann die Follow-up-Prompts deshalb nicht ausführen. Ich bin mir sicher. Vorschlag: Vor den Follow-up-Prompts einen Schritt mit dem Prompt ergänzen, der den ersten Prototyp aus `knowledge/` und `data/` bauen lässt.

2. Kapitel 1–2, „Claude Code starten“, Cloud-Schritte. „Repository“ und „GitHub-Konto“ stehen in Schritt 2, erklärt werden sie erst in Schritt 3. „Claude GitHub App“ und, in Fußnote k1-10, „Pull Request“ werden nicht erklärt. Schritt 7, „Stimme ihnen zu“, sagt nicht, wo und wie. Ich bin mir sicher. Vorschlag: Die Erklärung von Repository vor Schritt 2 ziehen und in Schritt 7 in einem Satz sagen, was Zustimmen technisch bedeutet.

3. Permission Mode und Manual werden in Kapitel 1–2, Cloud-Schritt 4 und Hands-on 0, Schritt 6, benutzt, bevor der Abschnitt „Permission Modes“ sie erklärt. Vorschlag: An der ersten Stelle einen Halbsatz zur Erklärung ergänzen.

4. Kapitel 3, „Hands-on 2“, „Danach prüfst du“: „korrigiere sie, bevor du dein OK gibst“ und „Bestehe darauf“ gehören in die Schritte 3 bis 5, nicht hinter die Recherche. Ebenso gehört in Hands-on 1 „Baut Claude trotz ‚Setz noch nichts um.‘ schon etwas“ in die laufenden Schritte. Ich bin mir sicher. Vorschlag: Diese Punkte in die betreffenden Schritte verschieben.

5. Kapitel 1–2, „Wo du alles findest“: „Technical Preparation for Context, Knowledge and Agentic Engineering“ hat keine Adresse. Hands-on 0 setzt voraus, dass VS Code, die Extension und das Abo vorhanden sind, ohne zu sagen, wie die Leserin dazu kommt. Vorschlag: Den Link ergänzen und in Hands-on 0 die Voraussetzungen mit diesem Dokument verknüpfen.

6. Hands-on 0: „Unter macOS greift der Hook des Startordners nicht.“ Was eine Mac-Nutzerin stattdessen tut, sagt der Text nicht. Vorschlag: Einen Satz ergänzen, wie sie vorgeht, etwa in einer Cloud-Session mit Beispieldaten arbeiten oder gar nicht lokal.

7. Hands-on 1 setzt One-Pager und Beispieldaten voraus („Kopiere deine Beispieldaten in den Ordner data“). Wie die Leserin eine Liste mit erfundenen Namen erstellt und wie sie in den Ordner kommt, sagt der Text nicht. Kapitel 4 nennt später `eingabe.csv` als „die aus Excel exportierte Liste“, ohne CSV oder den Export zu erklären. Vorschlag: Einen Prompt ergänzen, mit dem Claude eine erfundene Beispielliste erzeugt, und CSV beim ersten Auftreten in einem Satz erklären.

8. Kapitel 4, „AGENTS.md und CLAUDE.md“: Für eine Windows-Leserin ist „`~/.claude/CLAUDE.md` in deinem Benutzerordner“ nicht auflösbar. Vorschlag: Den Windows-Pfad mit Platzhalter für den Benutzernamen dazuschreiben.

9. Kapitel 2, „Wissen sichern“: Der Prompt „Arbeite nach Promptotyping. https://dhcraft.org/Promptotyping“ setzt voraus, dass Claude eine Webseite abrufen darf. Die CLAUDE.md des Startordners erlaubt nur „im Web suchen“. Ob der Hook den Abruf einer URL zulässt, ist eine Vermutung, am Startordner zu prüfen. Dasselbe gilt für „Webseite als Text“ in Hands-on 2. Vorschlag: Den Abruf im Startordner testen und das Ergebnis im Schritt sagen.

10. Einstieg: „sichere jeden Stand, der funktioniert … kannst jederzeit zu einem guten Stand zurückkehren“. In den Kapiteln 1 bis 4 erfährt die Leserin kein Mittel dafür, Git kommt erst später. Vorschlag: Bis zum Git-Kapitel eine einfache Sicherung nennen, etwa eine datierte Kopie des Ordners. Ob Claude Code eigene Rücksetzpunkte bietet, ist an der Dokumentation zu prüfen.

11. Kapitel 4: „Die Agent Map ist die Darstellung auf der Folie.“ Die Leserin weiß dadurch nicht, ob sie diese Ansicht in Claude Code findet. Bei „scripts/ Erzeugen Daten“ in der Ordnerstruktur bleibt offen, welche Daten gemeint sind. Vorschlag: Sagen, ob und wo die Agent Map in der Oberfläche erscheint, und `scripts/` mit einem Beispiel aus dem Dienstplan erklären.

12. Kapitel 1–2, Hands-on 0, Voraussetzungen: „Windows PowerShell 5.1. Das ist die Kommandozeile von Windows, also ein Terminal.“ Damit werden Shell und Terminal gleichgesetzt, obwohl der Text kurz zuvor „Terminal“ als Fenster definiert. Das ist eine Ungenauigkeit von geringem Gewicht. Vorschlag: „ein Programm, das im Terminal deine Befehle ausführt“.

### 6. Inhaltliche Lücken und Kürzungsvorschläge

1. Lücke: Es fehlt der Bauschritt für den ersten Prototyp (siehe 5.1). Ohne ihn hängt Kapitel 4 in der Luft. Vorschlag: Einen kurzen Hands-on-Schritt mit Prompt und Prüfung ergänzen.

2. Lücke: Eine Leserin, deren gesperrter Zugriff in Hands-on 0 nicht abgewiesen wird, erfährt nicht, was sie tun soll. Vorschlag: Einen Satz ergänzen, dass sie dann nicht weiterarbeitet und den Startordner neu entpackt oder Hilfe holt.

3. Lücke: Kapitel 1–2 empfiehlt die Cloud, die dafür nötige GitHub-Einrichtung fehlt aber in diesen Kapiteln. Die Machart erlaubt hier nur den Voraussetzungssatz. Vorschlag: Unter den Einschränkungen in einem Satz sagen, dass die Einrichtung eines GitHub-Kontos und Repositorys eigens beschrieben ist, ohne Abschnittsverweis.

4. Kürzung: Die Produktlisten der Harnesses und Personal AI Agents in Kapitel 1–2, „Was ein AI Harness ist“, mit acht und fünf Adressen veralten schnell und helfen der Leserin beim Handeln nicht. Vorschlag: Auf je einen Satz mit zwei Beispielen kürzen und die Listen in den Anhang „Weiterführendes Material“ verschieben.

5. Kürzung: Die LLM-Liste in Kapitel 3, „LLMs und Chatbots unterscheiden“, hat acht Zeilen mit Versionsnamen. Vorschlag: Auf die drei Chatbots kürzen, die die Leserin am ehesten trifft, und auf Artificial Analysis als aktuelle Quelle verweisen.

6. Kürzung: Die Liste in Kapitel 4, „Beispiele für Forschungswerkzeuge“, nennt teiCrafter, CorrespExplorer, die SZD-Pipeline und weitere Werkzeuge ohne Erklärung. Für eine Leserin aus der Verwaltung bleiben das Namen ohne Inhalt, auch „Regesten“ ist nicht erklärt. Vorschlag: Ein Werkzeug in zwei Sätzen beschreiben und die übrigen streichen.

7. Kürzung: Der letzte Absatz in Kapitel 4, „Software für die eigenen Arbeitsprozesse“, nennt Links, ohne zu sagen, was dort zu sehen ist. Vorschlag: Streichen und die Links nur in den Quellen führen.

8. Kürzung: In Kapitel 4, „System Prompts von Claude“, erklärt die Liste der sechs Abschnittsnamen jeden Namen mit seiner Übersetzung. Vorschlag: Auf `knowledge_cutoff` und `tone_and_formatting` kürzen, weil nur diese im Text etwas erklären. Die Aussage über den Inhalt von `tone_and_formatting` ist an der Quelle zu prüfen.

9. Kürzung: Im Einstieg schließt das Dokument mit dem Platzhalter `[[INHALT]]`. Ob das Build-Skript ihn ersetzt, habe ich nicht geprüft. Bleibt er stehen, sieht die Leserin eine Obsidian-Linksyntax. Vorschlag: Am Build-Ergebnis prüfen, ob dort das Inhaltsverzeichnis erscheint.

10. Kürzung: Im Einstieg heißt es „aus deinen echten Daten ein Werkzeug entstanden ist“, obwohl der Text die Entwicklung nur mit Beispieldaten erlaubt. Vorschlag: „ein Werkzeug, das mit deinen echten Daten funktioniert“.

11. Kürzung: Der Patreon-Link in Kapitel 1–2, „Wo du alles findest“, hat keinen Lernbezug. Vorschlag: Streichen oder in den Anhang verschieben.

### Gesamturteil

Die Abschnitte sind ruhig, in kurzen Sätzen und mit einem tragfähigen durchgehenden Beispiel geschrieben, und die Folienzitate sind meist sauber aufgelöst. Am schwersten wiegen einige Sicherheitsaussagen, die stärker formuliert sind, als der eigene Text und der Quellenstand sie decken: der Produktivordner, den Claude „nie öffnet“, die nicht umschreibbare Absicherung, die ungeprüften Settings-Schlüssel und Fußnoten auf nicht vollständig gelesene Dokumentation. Hinzu kommen der fehlende Bauschritt vor den Follow-up-Prompts und mehrfach erklärte Grundbegriffe, die sich beim Zusammenführen der Dateien noch deutlicher zeigen werden.

### Lesestand

Vollständig gelesen: `skriptum-machart.md`, `skriptum-einstieg.md`, `skriptum-kapitel-1-2.md`, `skriptum-kapitel-3.md`, `skriptum-kapitel-4.md` und als Abgleich `skriptum-quellenstand.md`, alle im Ordner `workshops/2026-11-23-vetmed-ai-academy/`.

Nicht gelesen: `deck-korrekturliste.md`, `slide-deck.md`, `begriffsblatt.md`, die Kapitel 5 bis 9 und den Anhang (Auftrag des zweiten Lesers), den Foliensatz selbst und die Seiten der Anthropic-Dokumentation. Daraus ergeben sich drei Lücken. Ob die Blockzitate wörtlich den Folien entsprechen, konnte ich nicht prüfen. Alle Aussagen zum Verhalten von Claude Code sind an der Dokumentation nicht verifiziert. Den Platzhalter `[[INHALT]]` habe ich nicht gegen `build_skriptum_html.py` abgeglichen.

## Kapitel 5 bis 9, Anhang und Glossar

Der Ordner ist workshops/2026-11-23-vetmed-ai-academy/. Die Zeilenangaben beziehen sich auf den Dateistand vom 2. Dezember 2026. Wo ich etwas nur vermute, steht das im jeweiligen Punkt.

### 1. Sachlich falsch oder zweifelhaft

1. Zwei Datenwege widersprechen sich (Kapitel 5 bis 6 und 7 bis 8). Im Abschnitt „Python“ (5-6, Z. 496–525) erzeugt `scripts/eintraege.py` aus `data/` die Datei `app/eintraege.json`. Der Text sagt selbst: „Liegen echte Daten in `data/`, schreibt ein solches Skript sie nach `app/`“. Im Abschnitt „Entwicklung und Produktiv trennen“ (7-8, Z. 403) lädt die Seite ihre Daten dagegen über eine Dateiauswahl, und die Sicherheit soll daraus folgen, dass „der Server nur `app/` ausliefert“. Läuft im Produktivordner das Skript, liegen die echten Daten in `app/`. Dann liefert localhost sie aus, und GitHub Desktop zeigt sie als Änderung. Das ist ein Widerspruch, und ich bin mir sicher. Die Leserin weiß nicht, welchen Weg ihr Prototyp nimmt. Vorschlag: In Kapitel 8 einen Satz ergänzen, dass im Produktivordner kein Skript echte Daten nach `app/` schreiben darf und dass der Umbau-Prompt eine vorhandene JSON-Pipeline auf die Dateiauswahl umstellt.

2. Die Datei `app\ordner.txt` aus der Startdatei steht nicht in `.gitignore` (7-8, „Die Startdatei“, Z. 364, und Umbau-Prompt Z. 408). Die Zeile `echo %CD%> app\ordner.txt` schreibt den vollständigen lokalen Pfad in einen versionierten Ordner. Ein solcher Pfad enthält meist den Windows-Benutzernamen. Laut Prompt kommen nur `data/` und `port.txt` in `.gitignore`. Daraus folgt durch Lesen des Codes zweierlei. Im Entwicklungsordner landet der Pfad mit dem nächsten Commit auf GitHub. Im Produktivordner ist nach jedem Start eine versionierte Datei lokal geändert, und GitHub Desktop meldet beim „Pull origin“ diese Änderung oder einen Konflikt. Das widerspricht dem Satz „Commit und Push finden nur im Entwicklungsordner statt“. Bei der Git-Mechanik bin ich mir sicher. Vorschlag: `app/ordner.txt` im Prompt ausdrücklich in `.gitignore` aufnehmen lassen.

3. Die Reihenfolge der Schritte im Abschnitt „Den Promptotyping-Skill installieren“ geht nicht auf (5-6, Z. 119–135). Schritt 1 startet die Session, erst Schritt 2 benennt `settings.json` um. Danach heißt es: „Bis zum Neustart gilt der Schutz des abgesicherten Arbeitsordners nicht.“ Werden die Einstellungen nur beim Start gelesen, gilt die Sperre weiter, und die Installation scheitert. Werden sie laufend neu gelesen, ist der Neustart in Schritt 4 nicht die Bedingung. `skriptum-quellenstand.md` führt genau dieses Nachladen als ungeprüft. Der Widerspruch im Ablauf ist sicher, das tatsächliche Verhalten ist an der Dokumentation zu prüfen. Vorschlag: erst umbenennen, dann die Session starten, und den Satz über den Neustart an das geprüfte Verhalten anpassen.

4. Im Abschnitt „Git und GitHub“ (7-8, Z. 66) steht ein Fehler: „wird zu einem Repository, sobald du Git dafür einrichtest. Ein Repository gibt es dann zweimal, auf deinem Rechner und als Kopie auf einem Remote-Server.“ Eine Kopie auf GitHub entsteht erst, wenn ein Remote eingerichtet und gepusht ist. Hier bin ich mir sicher. Vorschlag: „Verbindest du es mit GitHub und lädst es hoch, gibt es das Repository zweimal …“.

5. Ebenfalls im Abschnitt „Git und GitHub“ ist eine Aussage zu stark (7-8, Z. 54 und Z. 62–64). Dort steht „Die früheren Stände hält erst Git fest“ und als Folienzitat „Git hält jeden Stand deines Ordners … fest“. Git hält nur die Stände fest, die committet wurden. Die Leserin kann sonst glauben, Git sichere automatisch. Vorschlag: nach dem Zitat einen Satz einfügen, dass Git nur die Stände festhält, die du mit einem Commit festhältst.

6. Im Abschnitt „Skills“ widerspricht sich der Text (5-6, Z. 151 und Z. 189). Dort steht „Der Ablauf bleibt außerdem jedes Mal derselbe“, außerhalb des Zitats. Ein Skill steht aber wie die CLAUDE.md im Context Window. Im Abschnitt „Was technisch gilt …“ heißt es dazu, das LLM berücksichtige so etwas nur „meistens“. Vorschlag: „Der Ablauf ist jedes Mal gleich beschrieben“, und das Folienzitat „jedes Mal gleich ausführt“ im nächsten Satz auflösen.

7. Das Python-Beispiel scheitert vermutlich an einer CSV aus deutschem Excel (5-6, Z. 504–511). Deutsches Excel speichert eine CSV üblicherweise mit Semikolon als Trennzeichen, oft mit BOM (einem unsichtbaren Kennzeichen am Dateianfang) oder in Windows-1252. `csv.DictReader` mit Komma und `encoding="utf-8"` liefert dann eine einzige Spalte, und `p["werte"]` bricht ab. Mit dem Trennzeichen bin ich mir ziemlich sicher, das Verhalten der Excel-Version ist an der Leserin zu prüfen. Die Erklärung „damit Umlaute richtig gelesen werden“ verspricht mehr, als der Code leistet. Vorschlag: einen Satz ergänzen, dass eine CSV aus deutschem Excel `delimiter=";"` und `encoding="utf-8-sig"` braucht oder die Leserin Claude danach fragen soll.

8. Im Abschnitt „Computer Use“ ist eine Aussage zu stark (5-6, Z. 22): „Gespeicherte werden Screenshots und Eingaben aber in deiner Umgebung.“ Der Satz davor sagt, die Bilder gehen an Anthropic. Ob und wie lange der Anbieter sie aufbewahrt, regeln dessen Bedingungen. Das ist an der Dokumentation zu prüfen. Fußnote k5-1 stützt sich auf eine Seite, die laut Quellenstand nur in Teilen gelesen wurde. Vorschlag: den Satz streichen oder auf „Die Aktionen selbst führt deine Umgebung aus“ beschränken.

9. Der Abnahmetest unterläuft den Rat aus dem Abschnitt „Computer Use“ (5-6, Abschnitt „Programm, Daten und Bedienung prüfen“, Z. 309). Dort heißt es: „Er bedient die Seite mit Computer Use“. Den Rat von Anthropic, eine eigene virtuelle Maschine oder ein eigenes Profil zu nutzen (Z. 45), wendet der Abnahmetest nicht an. Außerdem verlangt der Prompt „im Browser“, was eher auf die Browser-Erweiterung im Profil „Claude“ passt. Vorschlag: einen Satz ergänzen, mit welchem Werkzeug und in welchem abgeschotteten Profil der Abnahmetest läuft.

10. Zwei Aussagen über Subagents sind zu stark. Kapitel 9, „Agent Teams und Workflows“ (Z. 24), sagt: „Im Context Window eines Subagent liegt nur sein Auftrag.“ Ein Subagent bekommt vermutlich auch System Prompt und Werkzeugdefinitionen, das ist an der Dokumentation zu prüfen. Kapitel 5 bis 6, Hands-on 3 (Z. 271), sagt: „Ein Subagent mit dem Auftrag, Probleme zu finden, meldet immer etwas.“ Das „immer“ ist stärker, als eine Quelle es vermutlich hergibt (Fußnote k5-7, Seite nur teilweise gelesen). Vorschlag: „vor allem sein Auftrag“ und „meldet fast immer etwas“.

11. Im Abschnitt „Lokaler Webserver und start.bat“ wird verallgemeinert (7-8, Z. 347). Das Zitat lautet: „Windows startet einen zweiten Server auf einem belegten Port ohne Fehlermeldung“. Ich vermute, dass das am Zusammenspiel liegt, wie Pythons `http.server` den Socket öffnet und wie Windows das behandelt, und nicht an Windows allgemein. Die gestützte Fußnote k7-5 nennt eine Quelle, die laut Quellenstand ungelesen ist. Das ist an der Dokumentation zu prüfen. Vorschlag: im Erklärsatz „Der Python-Webserver startet unter Windows …“ schreiben.

12. Folgende Aussagen sind an der Dokumentation zu prüfen und laut Quellenstand teils ungeprüft:
  - „eingebaute Sandbox nur über WSL2“ (7-8, Z. 287–289)
  - verwaltete Einstellungen lassen sich „durch keine Projekt- oder Benutzereinstellung überschreiben“ (Z. 275)
  - `/memory` „öffnet diesen Ordner“ (9, Z. 92)
  - `/effort ultracode` (9, Z. 46)
  - Agent Teams sind „standardmäßig ausgeschaltet“ (9, Z. 36)
  - die Syntax `mcp__*` unter `deny` (9, Z. 70)
  - der Modusname „Manual“ (5-6, Z. 119)
  - die Thunderbird-Einstellung „Tool Access“ (5-6, Z. 67)
  
  Vorschlag: diese Stellen vor der Freigabe gesammelt gegen die aktuelle Dokumentation prüfen und das Ergebnis im Quellenstand vermerken.

### 2. Redundanzen

1. Der Hook wird erneut eingeführt (5-6, „Was technisch gilt …“, Z. 53 und 59). Dort steht „Dazu kommt der Begriff Hook“ und „Ein Hook ist ein Programm, das …“. Kapitel 1 bis 2 (Z. 265) und Kapitel 4 (Z. 136) definieren den Hook bereits, das Glossar (Z. 247) ebenfalls. Vorschlag: In Kapitel 5 das Lernziel umformulieren und die Definition streichen. Stehen bleiben sollen nur die neuen Aussagen über die Reichweite von `guard.ps1`.

2. Das Folienzitat „Eine Regel in CLAUDE.md befolgt Claude meistens …“ steht zweimal, jeweils mit eigener Erklärung. Das ist in 5-6, Z. 55–57, und in 7-8, Z. 431–433, sowie sinngemäß in 9, Z. 96 („wirkt also wie eine Anweisung in der CLAUDE.md“). Vorschlag: In Kapitel 8 das Zitat behalten und die Erklärung auf den Halbsatz zur Deny-Regel kürzen.

3. Subagents werden mehrfach erklärt, obwohl Kapitel 1 bis 4 sie einführen. Das betrifft 9, „Agent Teams und Workflows“, Z. 20–24, 5-6, Hands-on 3, Z. 270, und das Glossar. Vorschlag: In Kapitel 9 nur den Unterschied zu Agent Teams und Dynamic Workflows erklären.

4. Port, Bindung und Portkollision werden im Abschnitt „Lokaler Webserver und start.bat“ drei- bis viermal erklärt. Die Portkollision steht in Z. 347, 349, 353 und 377, `--bind` in Z. 343, 345 und 373, der Port in Z. 335, 337 und 371. Vorschlag: Die Zitate behalten, nach jedem höchstens einen Satz setzen und die Aufzählung unter dem Code auf die Zeilen beschränken, die die Zitate nicht erklären.

5. Die Cloud-Session wird im Abschnitt „Git und GitHub“ wiederholt (7-8, Z. 83): „Beim Start einer solchen Session wählst du ein Repository statt eines Ordners … Bis dein Projekt ein Repository auf GitHub hat, arbeitest du lokal.“ Laut Machart steht das im Abschnitt „Claude Code starten“ und wird nicht wiederholt. Vorschlag: auf einen Satz kürzen („Eine Cloud-Session von Claude Code arbeitet mit einem solchen Repository.“).

6. Drei Definitionen stehen wörtlich doppelt. Promptotyping steht in 5-6, Z. 85, und im Glossar, Z. 295. Vibe Coding steht in 5-6, Z. 197, und im Glossar, Z. 351. Agentic Engineering steht in 5-6, Z. 197, und im Glossar, Z. 203, und vermutlich auch in Kapitel 4. Vorschlag: den Satz im Glossar behalten und im Fließtext auf die Anwendung am Dienstplan gehen.

7. Der Abnahmetest wird dreifach erklärt, in 5-6, Z. 30 („Im Abnahmetest bedient ein Agent …“), in 5-6, Z. 307–309, und im Glossar, Z. 195. Der Glossareintrag wiederholt das eigene Zitat in Paraphrase. Die Warnung, Computer Use melde Schritte als erledigt, steht in Z. 32–34 und in Z. 315. Vorschlag: In Kapitel 5 den Satz zum Abnahmetest streichen und im Glossar die Paraphrase streichen.

8. Der Satz „Was Claude liest, geht an den Anbieter des LLM“ kommt mindestens fünfmal vor. Die Stellen sind 7-8, Z. 121 und Z. 291–293, 9, Z. 48, Anhang Z. 14 und Z. 57. Wegen der Machart ohne Querverweise ist Wiederholung zum Teil nötig. Vorschlag: In Kapitel 9 (Z. 48) streichen und die übrigen Stellen auf je einen Satz halten.

9. In Kapitel 9 steht zweimal dasselbe. Obsidian wird in Z. 106 („eine Anwendung für Notizen“) und im Zitat Z. 169 erklärt, die Fragmentierung in Z. 143 und Z. 179. Vorschlag: den Abschnitt „Obsidian“ in „Agentisches Wissensmanagement“ aufgehen lassen oder die zweite Erklärung der Fragmentierung streichen.

10. MCP wird zweimal aufgelöst, in 5-6, Z. 67, und in 9, Z. 58–60. Klon und Klonen werden ebenfalls zweimal erklärt, in 7-8, Z. 397, und im Anhang, Z. 50. Localhost steht in 7-8, Z. 269, und 127.0.0.1 in Z. 335. Vorschlag: jeweils die zweite Stelle auf das Nötigste kürzen.

### 3. Uneinheitliches

1. Für den Arbeitsordner gibt es drei Namen. In 5-6 heißt er „abgesicherter Arbeitsordner“ (Z. 97, 107) und „Startordner“ (Z. 117). In 7-8 heißt er „abgesicherter Startordner“ (Z. 148, 448) und „Startordner“ (Z. 433), in 9, Z. 70, „abgesicherter Startordner“. Dazu kommen „kursprojekt“ und „Entwicklungsordner“. Vorschlag: einen Begriff festlegen, etwa „abgesicherter Arbeitsordner“, und „Startordner“ nur für das heruntergeladene Paket verwenden.

2. Der Kopf eines Dokuments hat drei Namen. Im Abschnitt „Skills“ (5-6, Z. 177) und in Hands-on 6 (9, Z. 222, 246) heißt er „Kopf“. Im Abschnitt „Ein Wissensdokument im Vault“ (9, Z. 301–305) heißt er „Header“ und „Properties“. Vorschlag: „Kopf“ durchziehen und „Header“ und „Properties“ einmal als Namen auf der Folie und in Obsidian einführen.

3. Der Hook heißt einmal „Programm“ (5-6, Z. 59) und einmal „Skript“ (Glossar Z. 247, Kapitel 4). Vorschlag: einheitlich „Skript“ oder einheitlich „kleines Programm“.

4. „Agent“ wird uneinheitlich gebeugt. In Kapitel 9 steht „des Hauptagenten“ und „über den Hauptagenten“ (Z. 24, 30), sonst „eines Subagent“ und „dem Agent“. Vorschlag: der Machart folgen und „Hauptagent“ ungebeugt verwenden.

5. Das Lernziel steht nicht an fester Stelle. In „Programm, Daten und Bedienung prüfen“ (5-6, Z. 287), „Frontend und Backend“, „Was in eine README gehört“, „Ein Projekt aufräumen“ (7-8, Z. 93) und „GitHub Desktop“ (Z. 155) folgt das „Hier lernst du“ erst nach einem Kontextsatz. Dem Abschnitt „Obsidian“ (9, Z. 102) fehlt es ganz. Hands-ons beginnen mit „In diesem Hands-on“ oder mit „Hier lässt du“ (Hands-on 3). Vorschlag: Jeder Abschnitt beginnt mit dem Lernzielsatz, Kontext kommt danach.

6. Die Hands-ons sind verschieden gebaut. Prompts stehen mal ohne Bezeichnung, mal unter „Prompt:“ (Hands-on 6, Anhang), mal unter „Prompt 1:“. „Danach prüfst du“ fehlt bei „Ein Projekt aufräumen“, „Aufgaben als Issues festhalten“ und „Eine Testrunde mit echten Daten“. Im Testlauf steht der Prompt in Schritt 8, sonst als Schritt „Schick den Prompt ab“. Vorschlag: ein festes Schema festlegen, also Schritte, dann den Prompt im Codeblock ohne Bezeichnung, dann „Danach prüfst du“.

7. Beschriftungen der Oberflächen sind uneinheitlich gesetzt. In 7-8 steht „Pull origin“ mal ohne (Z. 185–193), mal in Anführungszeichen (Z. 399, 460). In Kapitel 9 stehen „Ordner als Vault öffnen“ und „Öffnen“ in Anführungszeichen. „Commit to main“, „New repository“ und „File > Add local repository“ stehen ohne. Vorschlag: Beschriftungen einheitlich setzen, etwa immer in Anführungszeichen.

8. Die Quellenlisten folgen keiner einheitlichen Form. Einträge haben teils kein Jahr (Karpathy, IBM, „Digital Humanities Craft: Promptotyping“, Obsidian, OpenAI, Woodlock), teils „(o. J.)“, einmal ein Datum in Klammern hinter „Video“ (9, Z. 381). Nur in Kapitel 7 tragen Einträge einen Kommentar („Ein Überblicksartikel.“). Die README-Vorlage (5-6, Z. 614) hat keine URL. Vorschlag: einheitlich „Autor oder Herausgeber (Jahr oder o. J.): Titel. URL“ ohne Kommentare.

9. Die Glossareinträge haben drei Formen. Manche zitieren nur, manche zitieren und paraphrasieren (Abnahmetest, AGENTS.md, AI Harness, Jaggedness, Sandbox), manche sind eigene Prosa (Context, Harness und Loop Engineering, Hook, Repository, Wissensdokument). Drei Zitate definieren nicht. „Prompt Injection“ (Z. 291) beschreibt ein Risiko, „System Prompt“ (Z. 327) nur den Ort, und „Vault“ (Z. 347) definiert Obsidian. „Commit“ (Z. 223) trägt das Stichwort mit Doppelpunkt im Zitat. Vorschlag: Wo das Zitat nicht definiert, eine eigene Definition schreiben und Paraphrasen eines vorangehenden Zitats streichen.

10. Der Glossareintrag „Context Engineering“ (Z. 227) lautet „Dazu gehören Projektdateien, Memory und Skills“. Die Machart legt „die Anweisungsdatei und die Wissensdokumente, Memory und Skills“ fest. Vorschlag: den Wortlaut der Machart übernehmen.

11. Gliederung und Machart stimmen nicht überein. In der Titelliste der Machart ist „Glossar“ ein Abschnitt unter Anhang, in der Datei ist es ein eigenes `## Glossar`. „## Anhang“ trägt eine Folienlinkzeile, die die Machart nur für `###` vorsieht. Die Linkzeile „Wissensdokument im Vault“ weicht vom Titel „Ein Wissensdokument im Vault“ ab, obwohl die Titelliste keinen abweichenden Folientitel nennt. Vorschlag: Titelliste und Dateien angleichen.

12. Die Imperative schwanken zwischen „Prüf“ und „Prüfe“, „Klick“ und „klicke“ (7-8, Z. 225 und 227) sowie „Wähl“ und „Wähle“. Vorschlag: eine Form durchziehen.

### 4. Verstöße gegen die Machart

1. Fußnoten verweisen auf ungelesene Quellen (7-8, Z. 482–490). k7-1 und k7-3 nennen „Chacon und Straub, Pro Git“, k7-4 die Python-Dokumentation zu `http.server` und k7-5 die Microsoft-Seite zu SO_REUSEADDR. `skriptum-quellenstand.md` führt alle drei unter „Quellen der Folien, die nicht gelesen wurden“ und sagt dazu „Keine Aussage des Skriptums wird mit ihnen belegt.“ Hier bin ich mir sicher. Vorschlag: die vier Fußnoten streichen oder die Quellen lesen und den Quellenstand nachziehen.

2. Fußnote k5-9 („Die Vorlage der Folie lautet:[^k5-9]“, 5-6, Z. 541) nennt die Herkunft einer Vorlage. Sie belegt keine Sachaussage, und die Quelle ist ohne URL nicht auffindbar. Vorschlag: streichen.

3. Die Fußnoten k5-1 bis k5-8 und k9-1 bis k9-3 stützen sich auf Anthropic-Seiten. Laut Quellenstand wurden diese nur „in Teilen gelesen“. Ob jede belegte Aussage im gelesenen Teil steht, kann ich nicht prüfen. Vorschlag: je Fußnote im Quellenstand vermerken, welcher Teil gelesen wurde.

4. Agentic Engineering bekommt einen eigenen Definitionssatz. Das steht in 5-6, Z. 197 („Agentic Engineering ist der Oberbegriff für …“), und im Glossar, Z. 203. Die Machart sagt „Kein eigener Definitionssatz“. Vorschlag: in Kapitel 5 den Satz streichen und im Glossar auf die Folie „Agentic Engineering“ und ihre Tabelle stützen.

5. Ein Verweis auf eine Folie steht im Prompt von Hands-on 4 (5-6, Z. 593): „Verwende die Gliederung der vorherigen Folie“. Der Text sagt selbst, dass Claude die Folie nicht vorliegt. Vorschlag: „der vorherigen Folie“ streichen und „Name des Werkzeugs“ samt Einleitungssatz in die Liste aufnehmen.

6. Implizite Querverweise finden sich an zwei Stellen. In 9, Z. 253, steht „Der Prompt zum Einrichten deines Vaults orientiert sich an ihr“. In 5-6, Z. 107, weist „Im abgesicherten Arbeitsordner geht die Installation anders …“ auf den nächsten Abschnitt. Vorschlag: In Kapitel 9 den Satz durch eine Sachaussage über die Vorlage ersetzen, in Kapitel 5 den Satz in den Installationsabschnitt verschieben.

7. Einiges ist an den Kurs gebunden. Der Ordnername `kursprojekt` steht in 5-6, Z. 247, 7-8, Z. 66 und 157, und 9, Z. 227. Ebenso „an die Person, die deinen Startordner eingerichtet hat“ (7-8, Z. 148) und die durchgezählten „Hands-on 3“ bis „Hands-on 6“ ohne Hands-on 1 und 2 in diesen Dateien. Vorschlag: den Ordner neutral benennen, etwa „dein Projektordner“, oder die Herkunft einmal in der Voraussetzung nennen.

8. Außerhalb von Zitaten stehen vermenschlichende Wendungen. In 5-6, Z. 77, steht „befolgt Claude sie meistens“ und „wenn Claude sich einmal nicht an die Regel gehalten hat“. In 7-8, Z. 247, steht „ohne dass Claude Code diese Daten zu sehen bekommt“. Im Glossar, Z. 199, steht im Zitat zu Agent Team „selbst abstimmen“ ohne auflösenden Satz. Vorschlag: „das LLM berücksichtigt sie meistens“ und „ohne dass diese Daten in das Context Window gelangen“ schreiben und im Glossar einen auflösenden Satz anfügen.

9. Einige Sätze laufen als Pointe aus:
  - „Das ist die wichtigste Regel.“ (5-6, Z. 274)
  - „‚Alle Tests bestehen‘ allein sagt wenig.“ (Z. 280)
  - „Für die IT und für den Datenschutz ist diese Unterscheidung entscheidend.“ (Z. 574)
  - „Keine spätere Sperre holt es zurück.“ (7-8, Z. 293)
  - „Ein beendeter Server liefert gar nichts mehr aus.“ (Z. 473)
  - „So sitzt du nicht vor einer langen Liste von Rückfragen.“ (5-6, Z. 105)
  
  Vorschlag: jeweils durch die sachliche Begründung ersetzen oder streichen.

10. Zwei Stellen spitzen durch Verneinung zu. In 7-8, Z. 87, steht „kommen nie auf GitHub, auch nicht in ein privates Repository und auch nicht in eines, mit dem eine Cloud-Session arbeitet“, eine verneinende Reihe als Rhythmus. In 9, Z. 106, endet ein Satz mit „ohne Claude dafür zu brauchen“. Vorschlag: positiv fassen („Echte Daten bleiben auf deinem Rechner, auch bei privaten Repositories und Cloud-Sessions.“).

11. Die Stand-Fußnoten k7-2 und ka-1 („geben den Stand vom November 2026 wieder“) sind Vermerke. Sie liegen an der Grenze dessen, was die Machart als „Einschränkung, die die Leserin braucht“ zulässt. Vorschlag: ka-1 streichen, weil jede Quellenliste den Stand schon nennt, und k7-2 behalten.

### 5. Verständlichkeit für die Leserin

1. Python fehlt als Voraussetzung. `start.bat` (7-8, Z. 368) und `python scripts/eintraege.py` (5-6, Z. 496) setzen ein installiertes Python voraus. Für Git steht die Voraussetzung im Text (7-8, Z. 121), für Python nicht. Unter Windows öffnet `python` ohne Installation vermutlich den Microsoft Store, und das Fenster schließt sich. Vorschlag: im Abschnitt zur Startdatei die Voraussetzung nennen, so wie bei Git.

2. Ausgeblendete Dateiendungen in Explorer werden zur Falle. Betroffen sind „Benenne `.claude/settings.json` im Explorer in `settings-pause.json` um“ (5-6, Z. 120) und „Leg … je eine `port.txt` … an“ (7-8, Z. 415). Bei ausgeblendeten Endungen entsteht `settings-pause.json.json` oder `port.txt.txt`. Dann schlägt Schritt 4 fehl, und die Startdatei verwendet stillschweigend 8151. Vorschlag: einen Schritt „Dateiendungen in Explorer einblenden“ voranstellen.

3. Für den Produktivordner fehlen Ort und Schritte (7-8, Z. 395–397). „Den zweiten Klon legst du mit GitHub Desktop an“ sagt nicht, wie das geht, wo der Ordner liegen soll und wie er heißen soll. GitHub Desktop schlägt vermutlich denselben Ordnernamen am selben Ort vor wie beim ersten Klon. Der Ordner muss außerdem außerhalb der Reichweite von Claude Code liegen. Vorschlag: drei Schritte ergänzen, „Clone repository“, ein anderer Ordnername und ein Ort außerhalb des Arbeitsordners.

4. Einige Fachwörter bleiben beim ersten Auftreten unerklärt:
  - „Deny-Regel“ (7-8, Z. 433, 448; 9, Z. 70 `deny`)
  - „API“ (7-8, Z. 295)
  - „Sandbox“ (7-8, Z. 287)
  - `/effort` (9, Z. 46)
  - „Slash Command“ (5-6, Z. 87, erst vier Absätze später erklärt)
  
  Vorschlag: je einen Erklärsatz an der ersten Stelle.

5. Hands-on 3 nennt keinen Permission Mode (5-6, Z. 248–252). Der Prompt verlangt „Arbeite ohne Rückfragen bis zum Ende“, und die Arbeit dauert „bis zu einer Stunde“. Bei Manual kommen trotzdem fortlaufend Freigabefragen. Fünf Agents mit dem teuersten LLM belasten außerdem das Nutzungskontingent. Vorschlag: einen Satz zum Modus und einen zum Verbrauch ergänzen.

6. Wie man eine Änderung zurücknimmt, wird angekündigt, aber nicht gezeigt. „Zu jedem Commit kommst du zurück“ und „nimmst die Änderung zurück“ (7-8, Z. 68–72) sowie das Kapitelziel versprechen es, der Abschnitt „GitHub Desktop“ zeigt keinen Weg dorthin. Vorschlag: im Abschnitt „GitHub Desktop“ einen Schritt zum Rückgängigmachen eines Commits ergänzen, nach Prüfung der aktuellen Beschriftung.

7. Die Begründung im Abschnitt „PDF zu Markdown“ ist unklar (Anhang, Z. 96): „Die Konsole zeigt den Dateinamen an. Ein Dokument mit vertraulichem Namen benennst du deshalb vor dem Lauf um.“ Führt die Leserin den Lauf selbst aus, sieht Claude die Konsole nicht. Vorschlag: den Grund nennen, etwa dass die Konsolenausgabe später an Claude gehen könnte, oder den Satz streichen.

8. „Mitarbeiterliste“ (Anhang, Z. 40) ist für die Leserin nicht zuzuordnen. Gemeint ist laut README des Skills der Excel-Anhang der Testmail. Bei einer eigenen Mail gilt das nur mit `--xlsx`. Vorschlag: „nach Namen aus der angehängten Tabelle“.

9. Im Abschnitt „Ein Wissensdokument im Vault“ (9, Z. 313) steht „Du kannst dir zum Beispiel alle Dokumente mit dem Status `draft` anzeigen lassen“, ohne zu sagen, wie das in Obsidian geht. Vorschlag: den Suchausdruck oder den Weg in Obsidian nennen, nach Prüfung in der aktuellen Version.

10. Die englischen Regeln des Obsidian-CEO (9, Z. 195–202) stehen unübersetzt. Darunter ist „Use the 7-point scale for ratings“, das ohne Erklärung bleibt. Vorschlag: unter dem Zitat die acht Regeln in einer Zeile auf Deutsch zusammenfassen.

11. Im Abschnitt „Ausblick auf die Wissensarbeit“ bleiben Begriffe und Namen unerklärt (Anhang, Z. 136–174). Dazu gehören „METR Time Horizons“, „ARC-AGI-3“, „Navier–Stokes“, „OpenAI–HuggingFace-Vorfall und Agent Swarms“, „AI 2027“ und „80,000 Hours“. Die Leserin kann damit nichts anfangen und nichts nachschlagen. Vorschlag: entweder Links ergänzen oder den Abschnitt kürzen, siehe Gruppe 6.

12. `/promptotyping handoff` legt laut README des Skills einen Commit an. Das Skriptum sagt das nicht (5-6, Z. 93), und Git ist erst zwei Kapitel später eingerichtet. Vorschlag: einen Halbsatz ergänzen, dass handoff in einem Git-Repository einen Commit anlegt.

### 6. Inhaltliche Lücken und Kürzungsvorschläge

1. Lücke: Echte Daten erreichen Claude auch über den Browser. Kapitel 8 nennt als Umwege das Skript und localhost. Hat Claude über die Browser-Erweiterung oder Computer Use Zugriff auf das Fenster, in dem die echten Daten über die Dateiauswahl geladen sind, liegen sie dort offen. Das ist meine Folgerung aus dem Abschnitt „Computer Use“. Vorschlag: im Testlauf einen Schritt ergänzen, dass während des Tests kein Browserwerkzeug von Claude läuft.

2. Lücke: Im Kapitel „Entwicklung und Produktiv trennen“ fehlt eine `.gitignore`-Regel für alles, was beim Lauf entsteht. Betroffen sind `app/ordner.txt` und erzeugte JSON-Dateien. Vorschlag: im Umbau-Prompt verlangen, dass alle zur Laufzeit erzeugten Dateien in `.gitignore` stehen.

3. Lücke: Hands-on 6 sichert per Kopie innerhalb des Repositorys (9, Z. 224). Die Kopie `knowledge-sicherung` liegt im Projekt. Sie landet im nächsten Commit, und Claude Code liest Wissen doppelt, was die Aufräumrunde aus Kapitel 7 als Redundanz meldet. Vorschlag: Da Git zu diesem Zeitpunkt eingerichtet ist, vorher einen Commit machen statt einer Kopie.

4. Lücke: Im Glossar fehlen Begriffe dieser Kapitel:
  - Git, GitHub, Fetch, Konflikt, Klon, `.gitignore`
  - Frontend, Backend, Webserver-Port, Localhost, Produktivsystem
  - Computer Use, Konnektor, Deny-Regel, verwaltete Einstellungen
  - Dynamic Workflow, Obsidian, Tag, Ollama, Pipeline
  
  Vorschlag: mindestens Git, GitHub, Frontend, Backend, Localhost, Computer Use und Deny-Regel aufnehmen.

5. Lücke: Den Kapiteln 5 und 8 fehlen Quellen für ihre Sachaussagen. Für Managed Settings, Sandbox und WSL2, Permission Modes, Hooks und Dev Container steht in „Quellen und Weiterführendes“ keine Seite. Vorschlag: die Seiten der Dokumentation nennen, sobald sie gelesen sind.

6. Kürzung: „Ausblick auf die Wissensarbeit“ ist für die Leserin aus der Verwaltung ohne Handlungswert, und die meisten Titel haben keine URL. Damit kann die Leserin die Einschätzung der Folie nicht nachprüfen, obwohl der Lernzielsatz das verspricht (Z. 126). Vorschlag: den Abschnitt auf Zitat, Definition und eine verlinkte Leseliste von höchstens fünf Titeln kürzen oder streichen.

7. Kürzung: „Wissensmodellierung“ (Kapitel 9) bringt sieben Schritte, vier Tätigkeiten und fünf Phasen ohne Bezug zu einer Handlung der Leserin. Vorschlag: die drei Listen streichen und je Teilgebiet einen Satz mit Bezug auf `knowledge/` behalten.

8. Kürzung: „Datei und Version“ erklärt die XML-Elemente `memo`, `body` und `p` (7-8, Z. 52). Für die Leserin zählt nur, dass sich eine Zeile geändert hat. Vorschlag: den Satz zu den Elementen streichen.

9. Kürzung: Der Abschnitt „Obsidian“ (Kapitel 9) ist ein Kurzabsatz, dessen Inhalt der folgende Abschnitt wiederholt. Vorschlag: mit „Agentisches Wissensmanagement“ zusammenlegen, sofern die Machart eine Folie je Abschnitt hier lockern darf, sonst auf das Zitat und den Zettelkasten-Satz kürzen.

10. Kürzung: Der Einleitungsabsatz in „Weiterführendes Material“ (Anhang, Z. 22) erklärt „Open Models“ und die Abkürzung GLAM, beides nur für Linktitel. Vorschlag: auf einen Satz kürzen.

### Gesamturteil

Die Kapitel sind ruhig geschrieben, nah an den Folien und für die Leserin meist gut nachvollziehbar. Die gewichtigsten Mängel liegen in der Datensicherheit. Die JSON-Pipeline aus Kapitel 6 unterläuft die Trennung aus Kapitel 8, `ordner.txt` gerät in Git, und die Installationsschritte für den Skill haben eine unstimmige Reihenfolge. Danach folgen die Fußnoten auf ungelesene Quellen in Kapitel 7 bis 8 sowie Begriffs- und Formschwankungen, die sich mit einer Durchsicht nach festem Schema beheben lassen.

### Gelesen und nicht gelesen

Vollständig gelesen habe ich `skriptum-machart.md`, `skriptum-kapitel-5-6.md`, `skriptum-kapitel-7-8.md`, `skriptum-kapitel-9.md`, `skriptum-anhang-glossar.md` und `skriptum-quellenstand.md`.

Nur über Suchtreffer gesehen habe ich `skriptum-kapitel-1-2.md`, `skriptum-kapitel-3.md` und `skriptum-kapitel-4.md`, und zwar auf Hook, Manual, Startordner und Tool Call. Dazu kommen die README- und SKILL-Dateien der drei Skills unter `local-workflows/`, ebenfalls nur auf `--out`, Mitarbeiterliste und das Modell. Von `promptotyping-skill/README.md` kenne ich nur die Zeilen zu den fünf Schritten.

Nicht gelesen habe ich `deck-korrekturliste.md`, den Foliensatz und die Dokumentation von Anthropic, Python, Microsoft und GitHub. Alle Aussagen über diese Dokumentation sind deshalb als „an der Dokumentation zu prüfen“ markiert. Die Startdatei und den Python-Code habe ich nur durch Lesen geprüft, nicht ausgeführt.
