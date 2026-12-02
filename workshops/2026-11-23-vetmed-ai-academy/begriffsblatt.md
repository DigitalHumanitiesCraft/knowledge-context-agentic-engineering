---
title: "Begriffsblatt für das Skriptum Agentic Engineering für Hochschulen"
created: 2026-12-02
language: de
status: draft
---

# Begriffsblatt für das Skriptum Agentic Engineering für Hochschulen

Dieses Blatt legt fest, wie das Skriptum seine Begriffe verwendet. Es fasst die Begriffsrunde vom 2. Dezember 2026 zusammen, also die Liste der unstrittigen Begriffe, die Rückmeldung des Autors dazu und die Durchsicht seiner Foliensätze aus 2026. Die genauen Wortlaute und ihre Quellen stehen in `begriffsmodell-entwurf.md`. Maßgeblich für die Lehrlinie bleibt `knowledge/terms.md`, in das die entschiedenen Fassungen später übernommen werden. Für den Text des Skriptums gilt `skriptum-machart.md`. Wo dieses Blatt davon abweicht, etwa bei Verweisen zwischen Abschnitten, bei Fußnoten und bei vermenschlichenden Verben, gilt die Machart.

## Regeln

1. Jeder Begriff wird im Skriptum einmal eingeführt, in drei Teilen. Zuerst steht ein Satz mit einem einzigen Gedanken, dann ein Beispiel aus der Arbeit der Leserin, dann ein Satz dazu, wozu man den Begriff braucht. Danach wird er ohne Erklärung verwendet.
2. Der Begriff taucht erst auf, wenn die Leserin die Sache schon vor sich hat.
3. Die einfache Fassung nennt dasselbe unterscheidende Merkmal wie die genaue. Sie darf weglassen, aber nichts Falsches sagen.
4. Wo eine anerkannte, zitierbare Fassung vorliegt, gilt sie vor einer eigenen. Eigene Fassungen sind als Arbeitsdefinition gekennzeichnet.
5. Bilder und Metaphern werden als Bild geführt, mit ihrem Vorbehalt.
6. Englische Fachbegriffe bleiben englisch (Context Window, AI Agent, AI Harness, Skill, Hook, Subagent, Tool Use, Permission Mode, Vibe Coding). Es heißt durchgehend LLM und nie „Modell“ für das Sprachmodell.
7. Das durchgehende Beispiel ist eine Mitarbeiterin der Verwaltung, die den Dienstplan ihrer Abteilung in einer Excel-Liste führt und daraus eine Übersicht im Browser haben möchte. Wo die Folie ein eigenes Beispiel hat, gilt das der Folie.

## Begriffe

### Large Language Model (LLM)

Ein LLM ist ein neuronales Netz, das an sehr viel Text gelernt hat, vorherzusagen, wie ein Text weitergeht. Seine Antworten hat niemand programmiert, sie ergeben sich aus dem Training. Es schlägt dabei nirgends nach. Der Begriff erklärt, warum eine Antwort flüssig klingen und trotzdem falsch sein kann.

### Token

Ein Token ist das Stück Text, mit dem ein LLM rechnet, meist ein Wort oder Wortteil. Platz und Kosten werden in Tokens gemessen.

### Context Window

Das Context Window ist alles, was das LLM in diesem Moment vor sich hat. Aus dem Training weiß es viel, über dein Projekt aber nur, was darin liegt. Genau gefasst ist es der begrenzte Arbeitsbereich des LLM mit der Eingabe und den bisher erzeugten Tokens. „Aufmerksamkeitsspanne“ ist ein Bild dafür, dass ein LLM Inhalte in langen Kontexten schlechter nutzt, und es ermüdet nicht wie ein Mensch. Die Formulierung „Textumfang“ wird nicht verwendet.

### AI Agent

Ein AI Agent ist ein LLM, das in einer Schleife Werkzeuge benutzt, um ein Ziel zu erreichen (nach Willison, 2025). Du sagst „Baue mir aus der Liste eine Übersicht“, und der Agent öffnet die Datei, schreibt eine Seite, startet sie und sieht nach, ob sie läuft. Ein Agent handelt, ein Chat antwortet.

### AI Harness

Der AI Harness ist die Software um das LLM herum, die die Agentenschleife ausführt, Kontext und Werkzeuge bereitstellt und Grenzen durchsetzt. Claude Code ist ein Harness. Werkzeuge führt der Harness aus und nie das LLM selbst.

### Tool Use

Das LLM fordert ein Werkzeug an, der Harness führt es aus und gibt das Ergebnis zurück.

### Permission Mode

Der Permission Mode legt fest, was der Agent ohne Rückfrage tun darf.

### Subagent

Ein Subagent ist ein zweiter Agent, dem ein Agent eine abgegrenzte Aufgabe überträgt. Er arbeitet in einem eigenen Context Window und gibt nur sein Ergebnis zurück. Das ist eine Arbeitsdefinition, die Literatur kennt bisher nur Herstellerdokumentation. Das Wort „Helfer“ wird nicht verwendet.

### Skill

Ein Skill ist ein aufgeschriebener Arbeitsablauf in einer `SKILL.md`, den der Agent erst lädt, wenn er ihn braucht. Ein Skill ist ein Verfahren, das die Wissensbasis liest, und gehört nicht zu ihr.

### Hook

Ein Hook ist ein Programm, das bei bestimmten Ereignissen automatisch läuft und eine Aktion sperren kann. Der Agent kann ihn nicht überreden. Ein Hook kann auch erinnern oder protokollieren, und er schützt nur den Weg, an den er gebunden ist.

### Wissensdokument

Ein Wissensdokument ist eine kurze Textdatei im Projekt, in der steht, was du und der Agent über die Aufgabe wissen müssen. Seine Aussagen bleiben auf Belege rückführbar, Annahmen und Unsicherheiten sind benannt. Das Skriptum sagt Wissensdokument. Der Name ist noch nicht abschließend entschieden.

### Wissensbasis des Projekts

Die Wissensbasis ist die Sammlung der Wissensdokumente eines Projekts, im Ordner `knowledge/`. Von dort geht der Agent in jeder neuen Session aus.

### Anweisungsdatei (CLAUDE.md, AGENTS.md)

Die Anweisungsdatei sagt dem Agenten, wie er in diesem Projekt arbeiten soll. Der Harness lädt sie zu Beginn jeder Session.

### Destillieren

Destillieren heißt, aus einer Arbeitsphase das Bleibende herauszuziehen und aufzuschreiben.

### Kuratieren

Kuratieren heißt, das Aufgeschriebene zu überarbeiten, sobald man es besser weiß.

### Knowledge Engineering

Knowledge Engineering heißt, das Wissen eines Projekts ausdrücklich aufzuschreiben, zu ordnen und zu pflegen, sodass Menschen und AI Agents damit arbeiten können. Destillieren und Kuratieren gehören dazu. Die Literatur bestimmt es als Disziplin, die Prozesse entwickelt und pflegt, in denen Wissen erzeugt und angewendet wird (Allen, Stork und Groth, 2023). Die Fassung des Skriptums ist die projektbezogene Präzisierung des Autors.

### Context Engineering

Context Engineering heißt, dafür zu sorgen, dass der Agent zur richtigen Zeit das Richtige vor sich hat. Es wählt aus und ordnet an, was ein Agent für eine Aufgabe bekommt. Das Aufschreiben und Verdichten selbst gehört zu Knowledge Engineering.

### Agentic Engineering

Agentic Engineering heißt, einen AI Agent planvoll anzuleiten und zu prüfen, was er abliefert. Der Mensch bestimmt Anforderungen und Handlungsspielraum und verantwortet die Prüfung.

### Vibe Coding

Vibe Coding heißt, zu nehmen, was der Agent liefert, ohne den Code zu lesen. Du schaust nur, ob es läuft (Karpathy, 2025).

### Promptotyping

Promptotyping ist eine Arbeitspraxis, in der du zuerst aufschreibst, was du über deine Aufgabe und deine Daten weißt, und ein Agent daraus etwas baut, das du prüfst. Es heißt Arbeitspraxis und nie Methode. Zu Agentic Engineering kommt dreierlei hinzu. Eine Wissensbasis über Daten und Fach wächst mit der Arbeit und steuert den Agenten. Die Daten sind Teil des Ergebnisses. Und über die Abnahme entscheidet ein fachliches Urteil, ob das Ergebnis den Quellen und dem Zweck gerecht wird. Wie das Verhältnis der beiden Begriffe im Paper gefasst wird, ist noch offen, das Skriptum verwendet diese vorläufige Fassung.

### Promptotype

Ein Promptotype ist ein Zwischenstand deines Projekts, der vollständig ist. Dazu gehören die lauffähige Fassung, die Daten, aus denen sie gebaut wurde, das aufgeschriebene Wissen und die Prüfungen. Die lauffähige Fassung allein wäre nur ein Prototyp.

### Verification

Verification ist eine Prüfung gegen eine Regel, die vorher feststeht, etwa ein Test oder eine Schemaprüfung. Das Ergebnis hängt an der Regel und nicht an einem Urteil. Eine Prüfung von Hand nach festem Kriterium zählt mit. Ob das Paper den festgelegten Maßstab oder die deterministische Ausführung als Merkmal nimmt, ist noch offen.

### Agentic Review

Ein Agentic Review ist die Untersuchung eines Ergebnisses durch einen zweiten Agenten mit frischem Kontext gegen benannte Kriterien. Er findet Fehler und beweist nichts. Ein LLM-as-a-Judge bewertet nur vorgelegte Ausgaben und untersucht nicht, die beiden werden nicht gleichgesetzt.

### Fachliches Urteil

Das fachliche Urteil ist deine Entscheidung, ob das Ergebnis für deine Arbeit stimmt und brauchbar ist. In der Forschung heißt es Scholarly Validation. Der Name außerhalb der Forschung ist noch offen.

### Jagged Intelligence

LLMs sind in manchen Aufgaben sehr stark und scheitern an scheinbar leichteren. Man kann vom einen nicht auf das andere schließen. „Jagged Alien Intelligences“ ist ein Bild und wird als Zitat geführt.

## Noch offen

- Verhältnis von Promptotyping zu Agentic Engineering im Paper
- Agentic Coding als eigener Begriff oder Ersatz durch Coding Agent
- Verification über den Maßstab oder über die deterministische Ausführung
- Informed Vibe Coding
- Name für Wissensdokument, Knowledge Document oder Promptotyping Document
- Name des fachlichen Urteils außerhalb der Forschung
- Verhältnis der Literacy-Modelle
- Promptotyping als Name außerhalb der Forschung
