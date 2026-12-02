---
title: "Agentic Engineering für Hochschulen. Skriptum, Kapitel 3"
created: 2026-12-02
language: de
status: draft
---

## 3. LLMs verstehen

Nach diesem Kapitel weißt du, wie ein Large Language Model (LLM) Text erzeugt, woher sein Wissen stammt und was seine Nutzung kostet. Du kannst erklären, was das Context Window ist, und du behältst es in Claude Code im Blick. Du kennst typische Stärken und Schwächen von LLMs und weißt, wo du ein Ergebnis nachprüfen musst. Am Ende lässt du Claude eine erste Webrecherche zu deinem Use Case durchführen.

### Was es heißt, dass ein LLM „versteht“

[Zur Folie „LLMs “verstehen”“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_619)

Hier lernst du, warum das Wort „verstehen“ im Titel der Folie in Anführungszeichen steht.

Ein LLM kann eine Dienstanweisung flüssig zusammenfassen. Dabei kann es eine Ausnahmeregel verdrehen, etwa die für Feiertage. Die Zusammenfassung klingt trotzdem, als hätte es alles verstanden. Ob ein LLM in einem menschlichen Sinn versteht, was es schreibt, ist ungeklärt. Daher stehen die Anführungszeichen.

Aus demselben Grund vermeidet dieses Skriptum Wörter wie „weiß“, „versteht“, „denkt“, „will“, „merkt sich“, „vergisst“, „übersieht“ und „entscheidet“, wenn von einem LLM oder einem Agent die Rede ist. Solche Wörter legen nahe, dass im LLM etwas vorgeht wie in einem Menschen. Sie verdecken damit, was technisch geschieht. Das Skriptum sagt stattdessen, welcher Text dem LLM gerade vorliegt, welche Datei Claude Code liest oder schreibt und was nicht mehr vorliegt. Wo ein Satz einer Folie ein solches Wort enthält, bleibt er im Wortlaut stehen, und der Satz danach sagt, was gemeint ist.

Für deine Arbeit musst du die Frage nach dem Verstehen nicht entscheiden. Du brauchst ein Arbeitsbild davon, wie ein LLM Text erzeugt, woher sein Wissen stammt, was es kostet und wo es scheitert. Damit erkennst du, wo ein flüssiges Ergebnis nachzuprüfen ist.

### Das Context Window im Überblick

[Zur Folie „Context Window managen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h12e2fdceb49c1c3a_3_27)

Hier lernst du, warum in einer langen Session Inhalte vom Anfang schlechter genutzt werden. Du lernst auch zwei Befehle, mit denen du dagegen vorgehst.

Das LLM in Claude Code arbeitet mit einem begrenzten Arbeitsbereich. Er heißt Context Window. Darin liegt alles, was dem LLM gerade vorliegt. Dazu gehören die CLAUDE.md, deine Prompts, die gelesenen Dateien und Claudes eigene Antworten. Gemessen wird das Context Window in Tokens, also in Wörtern und Wortteilen.

Bei der Arbeit mit einem Agent füllt sich das Context Window schnell. Der Harness legt dem LLM bei jedem Schritt der Agentenschleife den ganzen bisherigen Verlauf wieder vor. Liest Claude für eine Aufgabe zehn Dateien, liegen danach alle zehn im Context Window. Je voller es ist, desto schlechter kann das LLM das Einzelne darin nutzen. Diesen Effekt nennt die Folie Context Rot.

Zwei Befehle helfen dir. Befehle an Claude Code selbst heißen Slash Commands. Sie beginnen mit einem Schrägstrich.

> In Claude Code zeigt /context, wie voll das Context Window ist und womit.

Du tippst `/context` in das Eingabefeld und schickst es ab. Claude Code zeigt dir dann, wie viel vom Context Window belegt ist. Es zeigt auch, womit der Platz belegt ist. So siehst du, ob eine lange Datei oder der Verlauf den meisten Raum einnimmt.

> /compact fasst den Verlauf zusammen. Projektanweisungen bleiben erhalten. Benötigte Dateien liest der Agent bei Bedarf erneut.

Mit `/compact` macht Claude Code aus dem langen Verlauf eine kurze Zusammenfassung. Danach ist im Context Window wieder Platz. Projektanweisungen wie deine CLAUDE.md bleiben erhalten. Dateien, die Claude weiter braucht, liest es bei Bedarf noch einmal. Was nur im Gespräch stand, kann bei der Zusammenfassung verloren gehen.[^k3-1] Hast du früher in der Session mit Claude vereinbart, dass Teilzeitkräfte keine Nachtdienste bekommen, und steht das nirgends in einer Datei, kann diese Abmachung nach `/compact` fehlen.

Was auf Dauer gelten soll, schreibst du deshalb in eine Datei im Projekt, denn eine Datei kann Claude jederzeit neu lesen. Berücksichtigt Claude eine frühere Abmachung nicht mehr, hältst du sie in einer Datei fest und beginnst eine neue Session.

So gehst du vor, wenn eine Session lang geworden ist:

1. Gib `/context` ein und sieh nach, wie voll das Context Window ist.
2. Ist es weitgehend gefüllt, lass Claude die Ergebnisse der Session in den Wissensdokumenten festhalten.
3. Prüfe die Wissensdokumente.
4. Gib `/compact` ein.

### LLMs und Chatbots unterscheiden

[Zur Folie „Large Language Models (LLMs) und Chatbots“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_514)

Hier lernst du, die Begriffe rund um LLMs auseinanderzuhalten. Du erfährst auch, wo du LLMs vergleichen kannst.

Ein Chatbot ist die Anwendung, über die du mit einem LLM sprichst. claude.ai ist ein Chatbot. Claude Opus 5.5 ist eines der LLMs darin. Jeder große Anbieter hat mehrere LLMs. Sie unterscheiden sich in Leistung, Geschwindigkeit und Preis, und ihre Namen ändern sich schnell. Die Folie nennt eine Auswahl, jeweils mit der Adresse des Chatbots:

- Claude Fable 5.2, Claude Opus 5.5, Claude Sonnet 5.5. https://claude.ai
- Gemini 4 Carbon, Gemini 4 Argon, Gemini 4 Hydrogen. https://gemini.google.com
- GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra. https://chatgpt.com
- Qwen4-Max, Qwen3.8-Max. https://chat.qwen.ai
- Kimi K3.1 Pro. https://www.kimi.com
- DeepSeek V4 Pro, DeepSeek V4.1 Flash. https://chat.deepseek.com
- GLM-5.3, GLM-5.3-Flash. https://chat.z.ai
- Mistral Large 4 (nur über die API). https://docs.mistral.ai/models/mistral-large-4

Mistral Large 4 hat keinen eigenen Chatbot auf der Liste. Es ist nur über die API erreichbar. API steht für Application Programming Interface. Das ist eine Schnittstelle, über die ein Programm ein LLM ohne Chatoberfläche aufruft.

> ChatGPT ≠ AI ≠ GPT ≠ Machine Learning ≠ LLM ≠ Open Source ≠ Open Weights ≠ …

Diese Zeile sagt, dass die Wörter Verschiedenes bezeichnen, auch wenn sie im Alltag oft gleich gebraucht werden. ChatGPT ist ein Produkt, der Chatbot von OpenAI. GPT ist eine Familie von LLMs desselben Anbieters. Machine Learning bezeichnet Verfahren, bei denen ein Programm aus Daten lernt. LLMs sind ein Teil von Machine Learning. Machine Learning wiederum ist ein Teilgebiet von AI. Steht in einer Dienstvereinbarung „ChatGPT“, klärst du deshalb, ob das Produkt gemeint ist oder AI allgemein.

Open Weights heißt, dass die Gewichte eines LLM veröffentlicht sind. Gewichte sind die Zahlenwerte, die beim Training entstanden sind. Das ist weniger als ein vollständig offenes Open-Source-Projekt. Die Gewichte eines solchen LLM kann jede herunterladen. Wie es trainiert wurde und mit welchen Daten, kann trotzdem verborgen bleiben.

> Artificial Analysis vergleicht LLMs nach “Intelligenz”, Geschwindigkeit und Kosten pro Aufgabe und führt für LLMs mit offenen Gewichten eine eigene Rangliste. Deren Spitzenreiter wie GLM-5.3 und Kimi K3 liegen hinter den führenden proprietären LLMs, kosten pro Aufgabe aber deutlich weniger (Stand Oktober 2026).

Artificial Analysis ist eine Website, die LLMs mit Tests vergleicht. „Intelligenz“ steht in Anführungszeichen, weil damit eine Punktzahl in diesen Tests gemeint ist. Proprietär heißt, dass die Gewichte nicht veröffentlicht sind. Welches LLM passt, hängt also auch davon ab, wie viel Leistung deine Aufgabe braucht und was sie kosten darf.

### Wie ein LLM Text erzeugt

[Zur Folie „Wie LLMs funktionieren“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_624)

Hier lernst du, was ein LLM tut, wenn es dir antwortet. Das hilft dir später bei jeder Entscheidung, ob du einer Antwort trauen kannst. Die Folie sagt es in vier Sätzen.

> LLMs betreiben Next Token Prediction.

LLM steht für Large Language Model. Ein LLM hat eine einzige Grundfähigkeit. Es bekommt einen Text und sagt vorher, wie er weitergeht. Dabei rechnet es mit Tokens. Ein Token ist die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder ein Wortteil. Das Wort „Dienstplan“ kann zum Beispiel aus zwei Tokens bestehen, „Dienst“ und „plan“.

Next Token Prediction heißt also, das nächste Token vorherzusagen. Schreibst du „Der Dienstplan für nächste“, dann ist „Woche“ ein sehr wahrscheinliches nächstes Token. „Banane“ ist sehr unwahrscheinlich. Das LLM wählt unter den wahrscheinlichen Fortsetzungen aus.

> Auf Basis ihrer Trainingsdaten sagen sie das nächste Token einer Tokenfolge voraus (~ Kontext).

Die Tokenfolge, an die das LLM anschließt, ist sein Kontext. Woher kommen die Wahrscheinlichkeiten? Aus dem Training. Dafür wurden dem LLM sehr große Mengen Text vorgelegt, etwa Bücher, Webseiten und Programmcode. An diesen Texten hat es gelernt, welche Tokens üblicherweise aufeinander folgen. Niemand hat ihm einzelne Antworten einprogrammiert. Es hat Muster gelernt, und aus diesen Mustern setzt es fort.

Das hat eine wichtige Folge. Ein LLM schlägt beim Antworten nirgends nach.[^k3-2] Fragst du, welche Ruhezeit zwischen zwei Diensten an deiner Hochschule gilt, bekommst du eine flüssige Antwort. Das LLM hat die Dienstvereinbarung deiner Hochschule aber nie gesehen. Es schreibt, was bei solchen Fragen üblicherweise steht. Die Antwort kann stimmen, sie kann auch falsch sein, und sie klingt in beiden Fällen gleich sicher.

> Jedes vorhergesagte Token wird Teil des Kontexts für die nächste Vorhersage (autoregressiv).

Ein LLM schreibt seine Antwort Token für Token. Es sagt ein Token vorher und hängt es an den Text an. Dann verarbeitet es den ganzen Text samt dem neuen Token und sagt das nächste vorher. Dieses Vorgehen heißt autoregressiv. Du siehst es, wenn die Antwort im Chat Wort für Wort erscheint.

Auch das hat eine Folge. Was das LLM einmal geschrieben hat, bestimmt mit, was danach kommt. Beginnt eine Antwort mit einer falschen Annahme, baut der Rest oft darauf auf.

> Durch massive Skalierung entstehen aus diesem einfachen Mechanismus die beobachteten “schwach emergenten” Eigenschaften.

Der Mechanismus ist einfach, die Größe macht den Unterschied. Heutige LLMs sind mit enormen Textmengen und enormer Rechenleistung trainiert. Dabei zeigen sich Fähigkeiten, die niemand einzeln eingebaut hat. Ein LLM kann zusammenfassen, übersetzen, einen Plan gliedern und Programmcode schreiben. Solche Fähigkeiten nennt man emergent, sie entstehen aus dem Zusammenspiel und stehen in keinem einzelnen Teil. „Schwach“ heißt hier, dass sich diese Fähigkeiten grundsätzlich aus dem Mechanismus erklären lassen, auch wenn sie überraschen.

Für deine Arbeit heißt das zweierlei. Ein LLM kann aus deiner Excel-Liste eine brauchbare Übersicht für den Browser bauen, obwohl es nur Text fortsetzt. Und du prüfst trotzdem, was es abliefert, weil es nichts nachschlägt und sich nicht selbst kontrolliert.

### Was die Nutzung kostet

[Zur Folie „Tokenkosten und Subscriptions“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h318710e0a9968ff0_6_84)

Hier lernst du, wie du für die Nutzung von LLMs bezahlst. Du erfährst auch, warum ein Agent viel mehr verbraucht als eine einzelne Frage im Chat.

> Subscriptions bieten Zugang zu Anwendungen und ein Nutzungskontingent. Höhere Tarife unterscheiden sich durch Nutzungslimits, verfügbare LLMs und Zusatzfunktionen.

Subscription ist das englische Wort für Abo. Mit einem Abo bekommst du Zugang zu Anwendungen wie Claude Code. Du bekommst auch ein Nutzungskontingent. Das ist die Menge an Nutzung, die im Preis enthalten ist. Ein höherer Tarif enthält mehr Nutzung und kann weitere LLMs oder Zusatzfunktionen freischalten. Die Folie nennt die Tarife dreier Anbieter:

> OpenAI / Codex: Plus 20 USD, Pro 100, 200 oder 500 USD monatlich.
>
> Anthropic / Claude Code: Pro 20 USD, Max 100 USD, Ultra 200 USD monatlich.
>
> Google / Antigravity: Google AI Pro und Ultra mit unterschiedlichen Nutzungslimits. Regionale Preise im Konto prüfen.
>
> Stand 10. November 2026. USD-Preise bei monatlicher Zahlung; regionale Endpreise und Steuern können abweichen.

Codex und Antigravity sind die Angebote von OpenAI und Google, die Claude Code entsprechen. Die Preise sind ein Stand. Vor einer Entscheidung siehst du auf den Seiten der Anbieter nach.

> API-Nutzung wird nach Verbrauch abgerechnet. Enthaltenes API-Guthaben hängt vom Abo ab.

Rufst du ein LLM über die API auf, bezahlst du jedes einzelne Token. Manche Abos enthalten ein Guthaben für diese Nutzung. Die Folie rechnet ein Beispiel vor:

> Beispiel GPT-6.1 Sol bei Standardverarbeitung:
>
> Input: 2 USD pro Million Tokens für übergebene Inhalte.
>
> Output: 10 USD pro Million Tokens für erzeugte Ausgaben.
>
> 20.000 Input- und 5.000 Output-Tokens kosten rechnerisch 0,09 USD, ohne zusätzliche Werkzeuggebühren.

Input sind die Tokens, die du dem LLM übergibst. Output sind die Tokens, die es erzeugt. Übergibst du deinen Dienstplan und bittest um eine Zusammenfassung, ist der Dienstplan samt Bitte der Input und die Zusammenfassung der Output. Die Rechnung der Folie geht so. 20.000 Input-Tokens kosten 20.000 mal 2 USD geteilt durch eine Million, also 0,04 USD. 5.000 Output-Tokens kosten 5.000 mal 10 USD geteilt durch eine Million, also 0,05 USD. Zusammen sind das 0,09 USD. Werden dabei Werkzeuge genutzt, können Gebühren dafür hinzukommen. Ein einzelner Aufruf ist also billig, und Ausgabe ist teurer als Eingabe.

> Agents benötigen viele LLM-Aufrufe. Lange Kontexte, Subagents und erneute Versuche erhöhen den Verbrauch. Wiederverwendete Eingaben können durch Caching günstiger werden. Ein Abo bedeutet keine unbegrenzte Nutzung.

Ein Agent ruft das LLM bei jedem Schritt seiner Agentenschleife auf. Soll Claude aus deinem Dienstplan eine Übersicht bauen, liest es die Datei, schreibt eine Seite, startet sie, sieht nach und bessert nach. Jeder dieser Schritte ist ein eigener Aufruf. Bei jedem Aufruf legt der Harness den bisherigen Verlauf wieder vor. Deshalb kostet ein langer Kontext bei jedem Schritt erneut.

Subagents sind weitere Agents, die Claude für Teilaufgaben startet. Jeder von ihnen verbraucht eigene Tokens. Erneute Versuche, etwa wenn ein Programm beim ersten Mal nicht läuft, verbrauchen ebenfalls. Caching kann wiederverwendete Eingaben verbilligen. Der Anbieter speichert dabei bereits verarbeitete Teile zwischen und berechnet sie beim nächsten Aufruf günstiger. Deshalb behältst du in Claude Code die Anzeige von Usage im Blick.

### Woher ein LLM sein Wissen hat

[Zur Folie „Pre-Training Wissen aus großen Datenmengen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_632)

Hier lernst du, wie ein LLM entsteht. Es durchläuft zwei Trainingsphasen, das Pre-Training und das Post-Training. Jede gibt ihm etwas anderes mit. Für das Pre-Training steht auf der Folie ein Merksatz.

> “Large Language Models sind verlustbehaftete, probabilistische Kompressionen (‚.zip‘) möglichst vieler hochwertiger Textdaten.”

Eine ZIP-Datei kennst du vielleicht. Sie packt Dateien kleiner zusammen. Packst du sie aus, bekommst du die Dateien genau so zurück, wie sie waren. Ein LLM ist eine Kompression in einem ähnlichen Sinn. Im Pre-Training sind sehr große Textmengen in seine Gewichte eingegangen. Verlustbehaftet heißt, dass dabei etwas verloren geht. Das LLM gibt seinen Inhalt nicht exakt zurück. Probabilistisch heißt, dass es das Verlorene nach Wahrscheinlichkeit ergänzt. Häufiges bleibt gut erhalten, Seltenes nur ungefähr.

Ein Beispiel zeigt die Folge. Der übliche Aufbau einer Dienstvereinbarung ist in einem LLM gut abgebildet, weil viele solche Texte in den Trainingsdaten standen. Die Paragraphennummer einer Regel an deiner Hochschule kann es aber falsch rekonstruieren. Solche Angaben gibst du ihm als Dokument mit oder lässt sie nachschlagen.

Das Pre-Training läuft in großen Rechenzentren. Danach kann das LLM Text fortsetzen, aber noch nicht als Assistent antworten. Das lernt es im Post-Training, das die Folie mit „Fähigkeiten und Verhalten“ überschreibt. Ein LLM nur mit Pre-Training setzt eine Frage womöglich mit weiteren Fragen fort, wie sie in einer Liste stehen könnten.

Im Post-Training lernt das LLM aus Beispielen und Feedback. Ein Verfahren dafür heißt Reinforcement Learning from Human Feedback (RLHF). Menschen bewerten dabei Antworten des LLM, und das LLM lernt, Antworten zu geben, die gut bewertet werden. So lernt es, Anweisungen zu folgen. Anbieter formen dabei auch, wie das LLM auftritt, seinen „Charakter“. Mit Constitutional AI richtet Anthropic das LLM an schriftlichen Grundsätzen aus. Zuletzt nennt die Folie Training für Reasoning und Tool Use. Darauf beruht, dass ein LLM in Claude Code Schritte planen und Werkzeuge anfordern kann.

### Das Context Window managen

[Zur Folie „Das Context Window managen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_652)

Hier lernst du genauer, was im Context Window geschieht. Du lernst auch, warum ein volles Context Window schaden kann, selbst wenn noch Platz ist.

> Das Context Window ist der begrenzte Arbeitsbereich des LLMs. Es enthält die Eingabe und die bisher erzeugten Tokens. Über Self-Attention nutzt das LLM diese Tokens, um das nächste Token vorherzusagen.

Der erste Satz sagt, dass das Context Window eine feste Obergrenze hat. Mehr Tokens als diese Grenze kann das LLM auf einmal nicht verarbeiten. Der zweite Satz sagt, was darin liegt. Die Eingabe ist alles, was das LLM bekommt, also CLAUDE.md, deine Prompts, gelesene Dateien und der bisherige Verlauf. Die bisher erzeugten Tokens sind der Teil der Antwort, den das LLM schon geschrieben hat. Weil das LLM autoregressiv arbeitet, liegt jedes neue Token sofort mit im Context Window.

Der dritte Satz sagt, wie das LLM diese Tokens nutzt. Self-Attention ist das Verfahren, mit dem das LLM jedes Token zu den übrigen in Beziehung setzt. Es gewichtet dabei, welche anderen Tokens für die nächste Vorhersage wichtig sind. Nimm den Satz „Die Pförtnerin tauscht ihren Dienst mit dem Hausmeister, weil sie am Freitag verhindert ist.“ Damit die Fortsetzung zu „sie“ passt, muss das LLM dieses Token mit „Pförtnerin“ in Beziehung setzen. Self-Attention gehört zur Transformer-Architektur, der Bauweise heutiger LLMs.

Die Folie zeigt dazu ein Rechenbeispiel mit einem Context Window von 8K Tokens. 8K steht für 8000. Im linken Beispiel bekommt das LLM 6000 Tokens Eingabe und schreibt 1500 Tokens Antwort. Das passt, denn 6000 + 1500 < 8000. Im rechten Beispiel bekommt es 10000 Tokens Eingabe. Mit 1500 Tokens Antwort wäre das zu viel, denn 10000 + 1500 > 8000.

> Zum rechten Beispiel: Wie ein überschrittenes Tokenbudget behandelt wird, hängt von LLM und Harness ab.

Das Tokenbudget ist die Zahl der Tokens, die ins Context Window passt. Reale Context Windows sind viel größer als 8000 Tokens. In einer langen Session füllen sie sich aber ebenso.

> Context Rot beschreibt, wie die Fähigkeit des LLMs zum Abruf und zur Nutzung relevanter Informationen mit wachsender Tokenzahl im Context Window abnehmen kann.

Auch wenn das Budget reicht, kann ein volles Context Window schaden. Rot ist englisch für Fäulnis. Abruf heißt, dass das LLM eine Information im Context Window für die nächste Vorhersage heranzieht. Nutzung heißt, dass sie richtig in die Antwort eingeht. Beides kann schlechter werden, je mehr Tokens im Context Window liegen.

Für deine Arbeit lässt sich daraus ableiten, dass weniger Kontext oft besser ist. Für eine Frage zu den Diensten im März gibst du Claude vermutlich besser das Blatt für März als die Liste des ganzen Jahres.

### Wo LLMs stark sind und wo sie scheitern

[Zur Folie „LLMs bzw. AI Agents als “Jagged Alien ‘Intelligences’”“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_642)

Hier lernst du, warum die Stärken und Schwächen eines LLM schwer vorherzusagen sind. Die Folie fasst das in einem Bild und listet dann Eigenschaften auf, mit denen du rechnen musst.

Der Titel nennt LLMs und AI Agents „Jagged Alien ‘Intelligences’“. Jagged ist englisch für gezackt. Alien heißt fremd. Das Wort „Intelligences“ steht in Anführungszeichen, weil offen ist, wie weit es auf LLMs passt.

#### Gezackte Fähigkeiten

> Jaggedness: gezacktes Fähigkeitenprofil

Ein Fähigkeitenprofil zeigt, was jemand gut kann und was weniger gut. Von einer Kollegin, die einen Dienstplan sauber gliedert, erwartest du, dass sie die Dienste darin auch richtig zählt. Bei einem LLM kannst du das nicht erwarten. Sein Profil ist gezackt, hohe Spitzen und tiefe Einschnitte liegen dicht nebeneinander. Ein LLM baut dir aus der Excel-Liste eine übersichtliche Seite für den Browser und gibt dann für die Nachtdienste einer Person eine falsche Zahl an. Fremd ist dieses Profil, weil seine Lücken an anderen Stellen liegen, als du sie bei einem Menschen erwarten würdest. Eine gute Leistung bei einer Aufgabe sagt deshalb nichts Sicheres über eine andere.

#### Eigenschaften des LLM

Die erste Gruppe der Folie betrifft das LLM selbst.

> Probabilistisch / Konfabulation / Bias / Blackbox

Probabilistisch heißt, dass das LLM nach Wahrscheinlichkeiten arbeitet. Es wählt unter den wahrscheinlichen Fortsetzungen aus, und diese Wahl fällt nicht jedes Mal gleich aus. Bittest du zweimal um eine Zusammenfassung desselben Dienstplans, bekommst du zwei verschieden formulierte Texte. Für einen Entwurf ist das gleichgültig. Für eine Auswertung, die jedes Mal gleich ausfallen soll, lässt du besser ein Programm rechnen.

Konfabulation heißt, dass das LLM plausibel klingende Inhalte erfindet. Oft liest man dafür auch Halluzination. Das LLM setzt fort, was an dieser Stelle üblicherweise steht, auch wenn die Antwort weder in den Trainingsdaten noch im Context Window steht. Fragst du nach der Regel deiner Hochschule für Dienste an Feiertagen, kann es eine Paragraphennummer und einen Wortlaut nennen, die es nicht gibt. Deshalb prüfst du Zahlen, Daten und Zitate an ihrer Quelle.

Bias heißt Verzerrung. Ein LLM übernimmt Verzerrungen aus seinen Trainingsdaten. Was in diesen Texten häufig vorkommt, gibt es auch häufiger aus. Lässt du dir erfundene Namen für einen Test-Dienstplan erzeugen, können sie einseitig ausfallen, etwa nur Namen aus einem Sprachraum. Geht es um Entscheidungen über Menschen, etwa wer welche Dienste bekommt, achtest du besonders darauf.

Blackbox heißt, dass man in das LLM nicht hineinsehen kann. Seine internen Berechnungen sind kaum einsehbar. Fragst du, warum es eine Kollegin auf den Sonntag gesetzt hat, bekommst du eine Begründung. Diese Begründung ist aber selbst erzeugter Text. Daraus folgt, dass sie nicht zeigen muss, wie das Ergebnis tatsächlich zustande kam. Nachvollziehbar wird ein Ergebnis eher, wenn du die Regeln aufschreibst und das Ergebnis an ihnen prüfst.

> Kann ein LLM rechnen?

Die Folie stellt diese Frage. Ein LLM erzeugt auch das Ergebnis einer Rechnung Token für Token, als Fortsetzung eines Textes. Daraus folgt, dass es dabei anders vorgeht als ein Taschenrechner. Sollen die Stunden aller Mitarbeitenden eines Monats summiert werden, bittest du Claude deshalb, ein kleines Programm zu schreiben und auszuführen. Das Programm rechnet zuverlässig. Eine Zeile prüfst du trotzdem von Hand nach.

> Sycophancy

Sycophancy ist englisch und heißt etwa Anbiederung. Gemeint ist, dass ein LLM bevorzugt Antworten erzeugt, die den Erwartungen der fragenden Person entsprechen. Fragst du „Der Plan ist doch fair verteilt, oder?“, folgt leicht eine Bestätigung. Fragst du stattdessen „Prüfe, ob die Wochenenddienste gleich verteilt sind, und nenne jede Abweichung“, gibst du dem LLM keine Antwort vor.

> Eine andere Art von “Weltmodell”

Ein Weltmodell ist ein inneres Bild davon, wie die Welt funktioniert. Ein Mensch bildet es aus Erfahrung. Ein LLM hat sein Bild aus Texten gewonnen. Das Wort Nachtdienst kommt in vielen seiner Trainingstexte vor, einen Nachtdienst gearbeitet hat es nie. Sein „Weltmodell“ deckt sich deshalb nur teilweise mit dem Weltwissen eines Menschen. Daraus lässt sich ableiten, dass du Selbstverständliches ausdrücklich aufschreibst. Gilt in deiner Abteilung, dass nach einem Nachtdienst kein Frühdienst folgt, gehört das in die Beschreibung deines Use Case.

#### Eigenschaften der Interaktion

Die zweite Gruppe der Folie betrifft das LLM im Gebrauch, also im Zusammenspiel mit dir und mit dem Harness.

> Tool Use (Websuche, Programmieren, …)

Tool Use heißt, dass das LLM Werkzeuge anfordert. Der Harness führt sie aus und legt dem LLM das Ergebnis vor. Fragst du, welche Feiertage in den nächsten Monat fallen, antwortet ein LLM ohne Werkzeuge aus seinem Trainingswissen. Mit einer Websuche kann Claude nachsehen. Mit Programmieren kann Claude deine Excel-Liste einlesen und auswerten. Tool Use erweitert also, was ein Agent kann. Was das Werkzeug zurückgibt, prüfst du trotzdem, denn auch eine Webseite kann falsch sein.

> Context Window als „Aufmerksamkeitsspanne“

Die Folie beschreibt das Context Window hier mit einem Bild. Eine Aufmerksamkeitsspanne ist beim Menschen die Zeit, die er sich auf etwas konzentrieren kann. Das Bild hat einen Vorbehalt. Ein LLM ermüdet nicht wie ein Mensch, und das Context Window ist ein begrenzter Arbeitsbereich. Das Bild meint, dass ein LLM Inhalte in langen Kontexten schlechter nutzen kann. Das ist der Effekt, den die Folie Context Rot nennt. Berücksichtigt Claude nach einer langen Session eine Abmachung vom Anfang nicht, liegt das vermutlich daran.

> Knowledge Cut-Off und kein kontinuierliches Lernen

Der Knowledge Cut-Off ist der Zeitpunkt, an dem die Trainingsdaten enden. Was danach geschehen ist, steht nicht in ihnen. Hat deine Hochschule im letzten Monat eine Regel geändert, fehlt die Änderung im Trainingswissen des LLM. Aktuelles kommt nur über Websuche oder Dateien in den Kontext.

Kein kontinuierliches Lernen heißt, dass sich das LLM im Gebrauch nicht dauerhaft verändert. Zwischen zwei Aufrufen bleibt im LLM nichts erhalten. Was ihm vorliegt, steht in seinen Gewichten oder im Kontext, den der Harness ihm vorlegt. Korrigierst du Claude heute, dass Teilzeitkräfte keine Nachtdienste bekommen, liegt diese Korrektur einer neuen Session nur vor, wenn sie in der CLAUDE.md oder in einem Wissensdokument steht.

> “Reasoning” als “Thinking” Tokens

Reasoning heißt Schlussfolgern. Bei einem LLM besteht es aus Thinking Tokens. Das sind Tokens, die das LLM vor der eigentlichen Antwort zusätzlich erzeugt, eine Art Notizzettel mit Zwischenschritten. Die Anführungszeichen der Folie zeigen, dass offen ist, ob es sich um Denken im menschlichen Sinn handelt. Wie viele solche Tokens das LLM erzeugt, steuert der Effort, den du in Claude Code einstellst. Sollen die Wochenenddienste gerecht verteilt werden, erzeugt das LLM mit höherem Effort erst Zwischenschritte und dann die Antwort. Mehr Effort verbraucht mehr Tokens und Zeit und garantiert kein richtiges Ergebnis.

### Hands-on 2: Webrecherche zu deinem Use Case

[Zur Folie „Hands-on 2: Webrecherche zu deinem Use Case“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_114)

In diesem Hands-on lässt du Claude im Web recherchieren, was zu deinem Use Case noch fehlt. Dafür brauchst du einen Use Case, den du mit Claude schon geklärt hast. Claude verteilt die Arbeit auf zwei Subagents und legt die Quellen als Dateien im Ordner `sources/` ab, wo du sie prüfen kannst. Der Prompt hält Claude mehrmals an. So bestimmst du die Fragen und den Rechercheplan mit, bevor die Recherche beginnt. Danach schickst du zwei Follow-up-Prompts. Ein Follow-up-Prompt antwortet auf ein Ergebnis, das Claude schon geliefert hat.

1. Arbeite in der Session weiter, in der du deinen Use Case geklärt hast. Hast du inzwischen eine neue begonnen, liest Claude deinen Use Case aus der CLAUDE.md.
2. Kopiere den Prompt und schick ihn ab.
3. Wähle zwei oder drei der vorgeschlagenen Fragen aus.
4. Prüfe den Rechercheplan, den Claude daraufhin vorlegt, und schick den ersten Follow-up-Prompt.
5. Beantworte die Rückfragen von Claude und gib die Recherche mit dem zweiten Follow-up-Prompt frei.
6. Prüf an den Tool-Aufrufen, ob die Recherche begonnen hat, und lass sie weiterlaufen.

Prompt:

```
Ich möchte die Wissensbasis zu meinem Use Case ausbauen.
Schlag mir drei bis fünf offene Fragen vor, zu denen für meinen Use Case noch Wissen fehlt.
Warte, bis ich zwei oder drei ausgewählt habe. Beantworte dann die folgenden Fragen und warte auf mein OK:
Wie teilst du die Recherche auf 2 Subagents (max. 8 Quellen pro Agent) auf?
Mit welchen drei Kriterien prüfst du die Qualität einer Quelle?
Wie organisierst du die Quellen?
Nach meinem OK recherchierst du im Web. Dabei gilt:
Datum an der Quelle geprüft.
Je Quelle das Original in sources/ (Webseite als Text), benannt nach Herausgeber, Datum und Kurztitel.
Halte in sources/ in einer Liste zu jeder Datei den Link und das Abrufdatum fest.
```

Follow-up-Prompts:

```
Können wir noch etwas optimieren? Liste und begründe! Definiere unser Ziel in einem Satz. Hast du noch konzeptuelle Fragen?
```

```
Übernimm die Verbesserungen und leg los!
```

Während die Subagents arbeiten, kannst du einiges beobachten. Du siehst, welches LLM arbeitet. Mit `/context` siehst du, wie sich das Context Window füllt. Im Verlauf erscheinen die Tool Calls der Websuche. Die Suchanfragen verlassen dabei deinen Ordner. Das ist eine Grenze der Absicherung deines Arbeitsordners.

Danach prüfst du:

- Passen die vorgeschlagenen Qualitätskriterien nicht zu deinem Fachgebiet, korrigiere sie, bevor du dein OK gibst.
- Die Prüfung des Datums an der Quelle kostet Zeit und verhindert, dass falsche Datumsangaben aus den Berichten der Subagents übernommen werden. Bestehe darauf.
- Öffne einige Dateien in `sources/` und vergleiche sie mit der Liste der Links und Abrufdaten.
- Sieh in der Anzeige von Usage nach, wie viel die Recherche verbraucht hat.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- Anthropic: Claude’s Character. https://www.anthropic.com/research/claude-character
- Anthropic: Claude’s Constitution. https://www.anthropic.com/constitution
- Artificial Analysis (2026): LLM Leaderboard. https://artificialanalysis.ai
- Askell, Amanda: Claude’s Character. Video. https://youtu.be/ugvHCXCOmm4
- Context Engineering for AI Agents. 4 Failure Modes to Avoid. Video. https://www.youtube.com/watch?v=BwXremQ-i6I
- CTOL Digital: Meta Builds Manhattan-Sized AI Data Centers in Multi-Billion Dollar Tech Race. https://www.ctol.digital/news/meta-builds-manhattan-sized-ai-data-centers-tech-race/
- Dell’Acqua, Fabrizio et al. (2026): Navigating the Jagged Technological Frontier. Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality. Organization Science 37, no. 2, 403–23. https://doi.org/10.1287/orsc.2025.21838
- Gans, Joshua (2026): A Model of Artificial Jagged Intelligence. arXiv:2601.07573. https://doi.org/10.48550/arXiv.2601.07573
- Hong, Kelly, Anton Troynikov und Jeff Huber (2025): Context Rot. How Increasing Input Tokens Impacts LLM Performance. Chroma. https://research.trychroma.com/context-rot
- IBM Technology (2025): What is a Context Window? Unlocking LLM Secrets. https://youtu.be/-QVoIxEpFkM
- Karpathy, Andrej: Deep Dive into LLMs like ChatGPT. https://youtu.be/7xTGNNLPyMI
- Karpathy, Andrej: How I use LLMs. https://youtu.be/EWvNQjAaOHw
- Karpathy, Andrej: Intro to Large Language Models. Vortrag, eine Stunde. Die Folie gibt die Adresse als https://www.youtube.com/zjkBMFhNj_g an, die so vermutlich unvollständig ist.
- Mollick, Ethan: Thinking Like an AI. A little intuition can help. https://www.oneusefulthing.org/p/thinking-like-an-ai
- OpenAI: GPT-6.1 Sol. https://developers.openai.com/api/docs/models/gpt-6.1-sol
- Summerfield, Christopher (2025): These Strange New Minds. How AI Learned to Talk and What It Means. Viking.
- 3Blue1Brown: But what is a GPT? Visual intro to transformers. Chapter 5, Deep Learning. https://youtu.be/wjZofJX0v4M
- Vaswani et al. (2017): Attention Is All You Need. https://arxiv.org/abs/1706.03762

[^k3-1]: Anthropic (2026), How Claude remembers your project. Nach `/compact` liest Claude Code die CLAUDE.md im Projektordner neu ein. Anweisungen, die nur im Gespräch standen, können danach fehlen.

[^k3-2]: Das gilt für das LLM allein. Sobald ein LLM Werkzeuge bekommt, etwa eine Websuche oder Zugriff auf deine Dateien, kann es nachsehen.
