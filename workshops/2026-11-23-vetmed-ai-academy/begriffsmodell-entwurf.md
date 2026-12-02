---
title: "Begriffsmodell für die Skripten. Arbeitsentwurf"
created: 2026-12-02
status: draft
---

# Begriffsmodell für die Skripten. Arbeitsentwurf

Dieses Dokument ist die Arbeitsgrundlage der Begriffsrunde für die drei Skripten (Hochschulfassung, Webentwicklung Graz, Seminar Klagenfurt). Es ordnet die Begriffe in eine Hierarchie und führt sie danach als Glossar. Das maßgebliche Glossar der Lehrlinie bleibt `knowledge/terms.md`. Was hier entschieden wird, wird dort und in den Vault-Atomen nachgezogen, und dieses Dokument wird danach aufgelöst.

Die zitierten Fassungen stammen aus einer Sammlung vom 2. Dezember 2026. Die Zitate sind noch nicht einzeln an den Dateien nachgeprüft, und der Vergleich der Paperfassungen 1.3 und 1.4 fehlt noch.

## Hierarchie

Die Einrückung bedeutet „gehört zu“ oder „ist ein Fall von“. Ein Stern markiert Begriffe mit offener Entscheidung.

```
A  Arbeitsweise
   A1  Agentic Engineering                     Oberbegriff der Praxis
       A1.1  Promptotyping *                   Arbeitspraxis mit Wissensbasis
             A1.1.1  Promptotype *             Ergebnis einer Iteration
       A1.2  Agentic Coding *                  Agentic Engineering für Software
   A2  Vibe Coding                             Gegenpol zu A1
       A2.1  Informed Vibe Coding *            früherer Name im Kurs Graz

B  Wissen
   B1  Knowledge Engineering *                 Wissen erheben und festhalten
       B1.1  Wissensdokument (Knowledge Document) *
             B1.1.1  declarative knowledge document     Wissen über den Gegenstand
             B1.1.2  process knowledge document         Wissen über den Arbeitsverlauf
             B1.1.3  agent instruction document         Wissen über das Handeln
                     B1.1.3.1  Anweisungsdatei (CLAUDE.md, AGENTS.md)
       B1.2  Wissensbasis des Projekts (Ordner knowledge/)
       B1.3  Destillieren, Kuratieren
   B2  Context Engineering                     Wissen dem Agenten bereitstellen
       B2.1  Context Window *
       B2.2  Context Rot
   B3  Epistemische Infrastruktur *            Rahmen, in dem Wissen entsteht und gilt
       B3.1  Grounded Vault
       B3.2  Research Mission Control

C  Prüfen und Rollen
   C1  Prüfen
       C1.1  Verification                      entscheidbar, ausführbar
       C1.2  Agentic Review                    Untersuchung durch einen Agenten
             C1.2.1  LLM-as-a-Judge            bewertet nur, untersucht nicht
       C1.3  Scholarly Validation *            fachliches Urteil
   C2  Rollen
       C2.1  Critical Expert in the Loop *
   C3  Literacies
       C3.1  Literacies für agentische Wissensarbeit *   Dach, neun Felder
             C3.1.1  AI Literacy
             C3.1.2  Data Literacy
             C3.1.3  Computational Literacy
             C3.1.4  AI Coding Literacy                  sieben Dimensionen

D  Maschine
   D1  Large Language Model (LLM)
       D1.1  Token, Next Token Prediction
       D1.2  Jagged Intelligence *
   D2  AI Agent
       D2.1  Subagent
       D2.2  Personal AI Agent
   D3  AI Harness
       D3.1  Tool Use, Tool Call
       D3.2  Permission Mode
       D3.3  Hook
       D3.4  Skill
       D3.5  Slash Command, MCP
```

Drei Zuordnungen in dieser Hierarchie sind eigene Vorschläge und noch nicht entschieden: Promptotyping als Fall von Agentic Engineering (A1.1), Literacies für agentische Wissensarbeit als Dach über AI Literacy (C3.1) und LLM-as-a-Judge als Unterfall von Agentic Review (C1.2.1).

## Glossar

Jeder Eintrag nennt zuerst die Fassung, die heute gilt, dann ihren Ort, die Abweichungen in anderen Texten, einen Vorschlag für einen einfachen Satz in der Lehre und die offene Entscheidung.

### A Arbeitsweise

#### A1 Agentic Engineering

„The practice of directing AI agents in an AI harness and of checking what they produce.“

- Die Fassung steht im Vault-Atom Agentic Engineering als Kurzfassung für Lehr- und Antragstexte, neben einer längeren Fassung.
- Der Foliensatz hat keinen Definitionssatz und zeigt nur die Stichworte Verstehen, Planen, Ausführen, Testen, Validieren. `knowledge/terms.md` hat eine eigene längere Fassung.
- Für die Lehre: „Agentic Engineering heißt, einen AI Agent planvoll anzuleiten und zu prüfen, was er abliefert.“

#### A1.1 Promptotyping

„Promptotyping is a working practice in which research data and their contexts are translated into research artefacts with frontier Large Language Model (LLM) agents, so that the artefacts fit the purposes of the researchers and the ways in which they work.“

- Die Fassung steht im Promptotyping-Skill. Das Vault-Atom nennt zusätzlich Knowledge Engineering, Context Engineering und Agentic Engineering als Mittel.
- Der Foliensatz sagt an zwei Stellen „Methode“. `knowledge/terms.md` und das alte Skriptum haben je eine eigene Fassung.
- Für die Lehre: „Du schreibst zuerst auf, was du über deine Aufgabe und deine Daten weißt, und ein Agent baut daraus etwas, das du prüfst.“
- Offen ist das Verhältnis zu Agentic Engineering und ein Wort für Leserinnen außerhalb der Forschung anstelle von Forschungsdaten und Forschungsartefakt.

#### A1.1.1 Promptotype

Das Ergebnis einer Iteration, bestehend aus einem nutzbaren und einsehbaren Prototyp, den Daten, aus denen er gebaut wurde, und der Wissensbasis des Projekts, zusammen versionierbar.

- Die Fassung steht im Promptotyping-Skill.
- Foliensatz und altes Skriptum verwenden den Begriff nicht.
- Offen ist, ob die Lehre ihn braucht.

#### A1.2 Agentic Coding

Softwareentwicklung, bei der LLM-basierte Agenten Programmieraufgaben teilautonom ausführen.

- Die Fassung steht im Vault-Atom Agentic Coding.
- Das Kursmaterial Graz von 2026 meint damit einen Chat-Ablauf, aus dem Code von Hand kopiert wird.
- Offen ist, ob der Begriff neben Agentic Engineering bleibt. Er steht im Titel der Lehrveranstaltung.

#### A2 Vibe Coding

Code im Gespräch mit einem LLM erzeugen und ungelesen übernehmen, bis er meistens läuft.

- Die Fassung steht in `knowledge/terms.md`.
- Das Kursmaterial Graz von 2026 beschreibt Vibe Coding als exploratives Programmieren.
- Für die Lehre: „Vibe Coding heißt, zu nehmen, was der Agent liefert, ohne es zu lesen oder zu prüfen.“

#### A2.1 Informed Vibe Coding

Iterative, LLM-gestützte Programmierung unter Beibehaltung kritischen Urteilsvermögens.

- Die Fassung steht im Vault-Atom AI Coding Literacy und ist der erklärte Ansatz des Kursmaterials Graz von 2026.
- Foliensatz, `knowledge/terms.md` und altes Skriptum verwenden den Begriff nicht.
- Offen ist, ob der Begriff aufgegeben wird.

### B Wissen

#### B1 Knowledge Engineering

Eine Definition ist in der Sammlung nicht erfasst. Das Promptotyping-Atom nennt den Begriff als eines der drei Mittel.

- Offen ist die Definition selbst.

#### B1.1 Wissensdokument (Knowledge Document)

Eine begrenzte, strukturierte und überarbeitbare Darstellung von relevantem Wissen, aus einem größeren Bestand destilliert, von Menschen geprüft und als Kontext für LLM-basierte Systeme nutzbar.

- Die Fassung steht in `knowledge/terms.md`.
- Der frühere Name Promptotyping Document gilt dort seit 5. November 2026 als abgelöst. Die Vault-Konvention heißt noch so und vermerkt selbst, dass sie teilweise überholt ist. Der Foliensatz verwendet Wissensdokumente ohne Definition.
- Für die Lehre: „Ein Wissensdokument ist eine kurze Textdatei im Projekt, in der steht, was du und der Agent über die Aufgabe wissen müssen.“
- Offen ist, welcher Name im Skriptum gilt.

#### B1.1.1 bis B1.1.3 Die drei Dokumenttypen

Declarative knowledge documents halten Wissen über den Gegenstand, process knowledge documents Wissen über den Arbeitsverlauf, agent instruction documents Wissen über das Handeln.

- Die Fassung steht in der Vault-Konvention und in `knowledge/terms.md`.
- Die Promptotyping-Seite verwendet die Kurznamen Declarative, Process und Action Documents.
- Offen ist, ob die Lehre die drei Typen nennt oder nur Wissen und Anweisung unterscheidet.

#### B1.1.3.1 Anweisungsdatei (CLAUDE.md, AGENTS.md)

Markdown-Dateien mit dauerhaften Anweisungen für einen AI Agent, mit Projektzweck, Arbeitsregeln und Verweisen auf Wissen.

- Die Fassung steht im Foliensatz und stimmt in der Sache mit `knowledge/terms.md` überein.

#### B2 Context Engineering

„Systematically selecting, structuring and managing task-relevant information within an LLM’s context window for each inference step.“

- Die Fassung steht im Vault-Atom Context Engineering.
- Im Foliensatz steht der Begriff nur als Tabellenzelle über den Projektdateien, im alten Skriptum fehlt er.
- Für die Lehre: „Context Engineering heißt, dafür zu sorgen, dass der Agent zur richtigen Zeit das Richtige vor sich hat.“

#### B2.1 Context Window

Der begrenzte Arbeitsbereich des LLM, mit der Eingabe und den bisher erzeugten Tokens.

- Die Fassung steht im Foliensatz und stimmt in der Sache mit Atom und `knowledge/terms.md` überein.
- Eine zweite Folie sagt „Textumfang, den ein LLM gleichzeitig berücksichtigt“, eine dritte „Aufmerksamkeitsspanne“. `knowledge/terms.md` vermerkt „Kontextfenster“ als deutsche Form.
- Offen ist ein einheitliches Wort für alle Texte.

#### B3 Epistemische Infrastruktur

Die Formation, die Praktiken und Orte verbindet, an denen Wissen über ein epistemisches Objekt erzeugt, validiert und erhalten wird (Bueger, 2015).

- Die Fassung steht im Vault-Glossar und im Atom Epistemic Infrastructure.
- `knowledge/terms.md` bestimmt den Begriff in der Sache anders, als Anordnung von Wissensdokumenten, Daten, Werkzeugen, Agenten und menschlichem Urteil, unter der eine erzeugte Darstellung geprüft und angenommen werden kann.
- Offen ist, welche Bestimmung gilt. Die Frage betrifft das Paper direkt und die Skripten kaum.

#### B3.1 Grounded Vault

Eine Architektur für Wissensbasen, in der jede inhaltliche Aussage einen maschinell auflösbaren Anker zu ihrer Quelle hat.

- Die Fassung steht in `knowledge/terms.md`. Das Vault-Dokument beschreibt Grounded Vault als Forschungs- und Methodenprojekt.

#### B3.2 Research Mission Control

Eine handlungsorientierte Methode zur Koordination menschlicher und agentischer Wissensarbeit.

- Die Fassung steht im Vault und nennt sich dort einen Definitionsvorschlag.

### C Prüfen und Rollen

#### C1.1 Verification

Verification stellt fest, ob ein Artefakt formalisierten Anforderungen entspricht, durch Schemata, Constraints, Tests und reproduzierbare Messungen.

- Die Fassung steht im Vault-Atom Verification, Agentic Review und Scholarly Validation.
- `knowledge/terms.md` sagt Technical Verification. In älteren Texten ist Verifikation der Oberbegriff für alle drei Prüfformen.
- Für die Lehre: „Eine Prüfung, die ein Programm ausführen kann und die jedes Mal dasselbe Ergebnis hat.“

#### C1.2 Agentic Review

Die Untersuchung eines Artefakts, seines Codes, seiner Daten oder seiner Wissensdokumente durch einen LLM-Agenten gegen benannte Kriterien.

- Die Fassung steht im selben Vault-Atom.
- Der Foliensatz nennt die Sache „Subagent als LLM-as-a-Judge“. `knowledge/terms.md` trennt beides, weil ein Judge vorgelegte Ausgaben bewertet und ein Review untersucht.
- Für die Lehre: „Ein zweiter Agent liest das Ergebnis mit frischem Blick gegen eine Liste von Kriterien. Er findet Fehler, garantiert aber nichts.“

#### C1.3 Scholarly Validation

Das Urteil der Fachleute, ob Darstellungen, Anforderungen und Kriterien von den Quellen gedeckt und dem Forschungszweck angemessen sind.

- Die Fassung steht im selben Vault-Atom.
- `knowledge/terms.md` sagt Scholarly or Domain Validation, deutsch fachliche und wissenschaftliche Validierung.
- Für die Lehre außerhalb der Forschung: „Dein fachliches Urteil, ob das Ergebnis für deine Arbeit stimmt und taugt.“
- Offen ist der Name außerhalb der Forschung, etwa fachliche Validierung.

#### C2.1 Critical Expert in the Loop

Eine Rolle in LLM-assistierten Workflows, die Domänenexpertise, technisches Modellverständnis und metakognitive Wachsamkeit verbindet.

- Die Fassung steht im Vault-Atom.
- `knowledge/terms.md` sagt Critical Expert und bestimmt die Rolle über ihre Funktion. Foliensatz und altes Skriptum verwenden den Begriff nicht.
- Für die Lehre: „Du bist die Person, die fachlich entscheidet und verantwortet, was gilt.“
- Offen ist, ob der Begriff in der Lehre vorkommt.

#### C3.1 Literacies für agentische Wissensarbeit

Die verbundenen Wissens-, Deutungs- und Handlungsfähigkeiten, die Menschen brauchen, um wissensintensive Aufgaben mit LLMs und AI Agents fachlich kontrolliert zu bearbeiten.

- Die Fassung steht im Vault-Dokument gleichen Namens, mit neun Feldern in drei Ebenen.
- Offen ist das Verhältnis zu AI Literacy und zu AI Coding Literacy.

#### C3.1.1 AI Literacy

Die Kompetenzen, mit denen Menschen AI-Technologien kritisch bewerten, mit AI kommunizieren und zusammenarbeiten und sie als Werkzeug einsetzen (Long & Magerko, 2020).

- Die Fassung steht im Vault-Atom AI Literacy.
- Der Foliensatz verwendet AI Literacy als Überschrift einer Lernzielgruppe ohne Definition.

#### C3.1.2 Data Literacy

Der Blick auf die Form des Arbeitsmaterials, also Datenqualität, Vollständigkeit, Bias, Provenienz, Lizenzen, Formate und Schemata.

- Die Fassung steht im Literacies-Dokument.

#### C3.1.3 Computational Literacy

Ein Grundverständnis von Berechnung und Automation, verbunden mit der Fähigkeit, computationelle Repräsentationen zu lesen und zu gestalten.

- Die Fassung steht im Literacies-Dokument.

#### C3.1.4 AI Coding Literacy

Die Fähigkeit, LLM-basierte Coding-Assistenten kompetent und reflektiert für die Softwareentwicklung einzusetzen, in sieben Dimensionen.

- Die Fassung steht im Vault-Atom AI Coding Literacy.

### D Maschine

#### D1.2 Jagged Intelligence

Das ungleichmäßige Fähigkeitsprofil von LLMs, überragende Leistung in manchen Bereichen neben Versagen bei scheinbar einfacheren Aufgaben.

- Die Fassung steht im Vault-Atom.
- `knowledge/terms.md` führt den Eintrag unter Jagged Capability, der Foliensatz sagt „Jagged Alien Intelligences“.
- Offen ist ein einheitlicher Name.

#### D2 AI Agent

Ein System, in dem ein LLM die nächsten Schritte plant und Werkzeuge nutzt, um ein vorgegebenes Ziel mit einem gewissen Maß an Autonomie zu verfolgen.

- Die Fassung steht im Foliensatz und stimmt in der Sache mit Atom und `knowledge/terms.md` überein.

#### D2.1 Subagent

Ein AI Agent, dem ein anderer Agent eine abgegrenzte Aufgabe überträgt. Er arbeitet in einem eigenen Context Window und gibt sein Ergebnis zurück.

- Die Fassung steht im Foliensatz. Eine andere Folie sagt „Helfer“.

#### D3 AI Harness

Die Software um ein LLM, die die Agentenschleife ausführt, Kontext und Werkzeuge bereitstellt und Grenzen durchsetzt.

- Die Fassung steht im Foliensatz und stimmt in der Sache mit Atom und `knowledge/terms.md` überein.

#### D3.3 Hook

Ein Skript, das der Harness bei bestimmten Ereignissen ausführt, etwa vor jedem Werkzeugaufruf. Es läuft außerhalb des LLM und kann eine Aktion sperren.

- Die Fassung steht im alten Skriptum und stimmt in der Sache mit `knowledge/terms.md` überein.

#### D3.4 Skill

Ein Ordner mit einer `SKILL.md`, die einen wiederkehrenden Arbeitsablauf festhält und erst geladen wird, wenn sie gebraucht wird.

- Die Fassung steht im Foliensatz und stimmt in der Sache mit `knowledge/terms.md` überein.

## Offene Entscheidungen im Überblick

1. Verhältnis von Promptotyping zu Agentic Engineering (A1.1)
2. Wort für Forschungsdaten und Forschungsartefakt außerhalb der Forschung (A1.1)
3. Promptotype in der Lehre (A1.1.1)
4. Agentic Coding neben Agentic Engineering (A1.2)
5. Informed Vibe Coding aufgeben (A2.1)
6. Definition von Knowledge Engineering (B1)
7. Name Wissensdokument, Knowledge Document oder Promptotyping Document (B1.1)
8. Drei Dokumenttypen in der Lehre (B1.1.1 bis B1.1.3)
9. Context Window oder Kontextfenster (B2.1)
10. Bestimmung von epistemischer Infrastruktur (B3)
11. Name der fachlichen Validierung außerhalb der Forschung (C1.3)
12. Critical Expert in the Loop in der Lehre (C2.1)
13. Verhältnis der drei Literacy-Modelle (C3.1)
14. Jagged Intelligence, Jagged Capability oder Jagged Alien Intelligences (D1.2)

## Fassungen des Promptotyping-Papers

Das Google-Dokument des Papers enthält am 2. Dezember 2026 keinen Reiter 1.4. Es gibt drei Stände. „Freigegeben“ ist der am 16. November 2026 vom Autor abgenommene Text, eingefroren im Repository des Papers und im Vault-Master. „Reiter 1.3“ ist derselbe Reiter im heutigen, nach der Freigabe geänderten Stand. „1.5“ ist der Arbeitsentwurf vom 29. November 2026, der auf dem geänderten Reiter aufbaut. Wo nichts vermerkt ist, sind alle drei wortgleich. Die Wortlaute stammen aus einem Vergleich vom 2. Dezember 2026 und sind noch nicht einzeln nachgeprüft.

#### Promptotyping

„Promptotyping is a working practice for translating research data and their contexts, with frontier LLM agents, into research artefacts that fit the researchers' purposes and ways of working. I call it a working practice, since it has not been evaluated as a method, against a benchmark or in a study of its users.“

- Der Text fährt fort: „It rests on three kinds of engineering, which concern the project's knowledge, the agents' context, and the organisation of their work, and proceeds in four recurrent forms of work.“
- Das Abstract von 1.5 sagt: „Promptotyping is a working practice in which researchers and large language model agents translate research data and their contexts into artefacts for a scholarly purpose. A research question guides what is modelled.“
- Eine Fußnote hält fest: „The three terms name kinds of work here and claim no engineering discipline.“

#### Promptotype

„An iteration ends with a Promptotype, a prototype that can be used and inspected, taken together with the project knowledge base and the research data from which it was built, so that each such state can be versioned as a whole. The prototype is a means of knowing.“

- Zur Passung heißt es: „An artefact fits when it is warranted by the sources and adequate to the research purpose and to the way the researchers work, and the researchers judge this on the prototype.“

#### Research artefact

„Digital research artefacts are the forms in which models of the domain and its data become operational and through which researchers work with research data for a defined scholarly purpose. Examples are digital editions, interactive visualisations, data workflows, project-specific schemas or ontologies, and tools.“

- Nur 1.5 ergänzt: „A data workflow can itself be the research artefact in this account.“

#### Project knowledge base und knowledge documents

„The resulting project knowledge base consists of natural-language documents that record how the data are understood, which decisions were taken, and which questions remain open.“

- Die drei Typen sind declarative knowledge documents, die sagen, was gilt, process knowledge documents, die sagen, was offen ist und wie das Verständnis entstand, und agent instruction documents, die sagen, wie Agenten arbeiten sollen. Der Text nennt sie Funktionen ohne vorgeschriebene Dateistruktur.
- Distillation ist bestimmt als „condenses what the work has shown into the knowledge documents from which building and checking proceed“, knowledge curation als „the revision of the project knowledge in light of what the sources, checking, and work with the artefacts reveal“.
- Die Ausdrücke Promptotyping Documents und document chain kommen in keinem Stand vor.

#### Context Engineering

„Context Engineering brings this knowledge into a form an LLM can process and decides what an agent receives for a task, so that the right text reaches the context window at the right time and in the right amount.“

#### Agentic Engineering

„Agentic Engineering denotes the organisation of this work, how tasks are divided among agents, how state is preserved across steps, how researchers guide the work, and how results are checked. It differs from agentic coding, the mode of development in which agents plan, write, run, and revise code over many steps.“

- Die freigegebene Fassung sagt im Mittelteil „how state carries across steps, where researchers enter“.

#### Vibe coding, spec-driven development und Promptotyping

„In vibe coding, what decides is how the running software behaves. Spec-driven development treats a specification as the source of truth, so that what decides is the document. In Promptotyping, what decides lies outside both, in the researchers' judgement of the artefact against the sources and the research purpose.“

#### Verification, agentic review, scholarly validation

- Verification lautet im Reiter 1.3 und in 1.5 „Verification checks whether a result meets conditions the project has specified“, freigegeben „Verification establishes whether a result conforms to a standard the project has accepted“.
- Agentic review lautet „the examination of code, data, or knowledge documents by an LLM agent, often with a fresh context, that searches, compares with the sources, runs executable checks, and reports findings and suspected errors“. Die freigegebene Fassung ergänzt, dass keine Studie zeigt, wie weit ein solcher Review unabhängig ist.
- Scholarly validation lautet „the judgement of people with knowledge of the sources and the field on whether a result is warranted by the sources and adequate to the research purpose“.
- Die drei Fragen an einen Promptotype sind „Does it do what it claims?“, „Is it warranted by the sources?“ und „Is it adequate to the purpose?“.
- Nur die freigegebene Fassung kennt drei Status eines Ergebnisses, proposal, doubted und confirmed. Reiter 1.3 und 1.5 haben den Absatz gestrichen und verweisen an zwei späteren Stellen noch auf ihn.

#### Rollen

„Agents can propose a model, and the researchers decide what it should represent and answer for it.“

- Critical Expert in the Loop steht nur in einer Fußnote zur Begriffsgeschichte als frühere Bezeichnung. Epistemic infrastructure kommt in keinem der drei Stände vor.
- Asymmetric amplification ist bestimmt als „the expectation that the benefits of these systems will be unevenly distributed, towards those with greater domain knowledge, technical fluency, time, funding, and freedom to experiment“.

## Noch nicht erfasst

- eine Definition von Knowledge Engineering
- unstrittige Begriffe des Skriptums wie Use Case, Destillieren, Kuratieren, Permission Mode, Tool Use, Epic und User Story
