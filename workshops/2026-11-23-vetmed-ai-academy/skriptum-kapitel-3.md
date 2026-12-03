---
title: "Agentic Engineering für Hochschulen. Skriptum, Kapitel 3"
created: 2026-12-02
language: de
status: draft
---

## 3. LLMs verstehen

Nach diesem Kapitel kannst du erklären, wie ein Large Language Model (LLM) Text erzeugt, woher sein Wissen stammt und was seine Nutzung kostet. Du behältst das Context Window in Claude Code im Blick und weißt, wo du ein Ergebnis nachprüfen musst. Am Ende lässt du Claude eine erste Webrecherche zu deinem *Use Case* durchführen.

### Was es heißt, dass ein LLM „versteht“

[Zur Folie „LLMs “verstehen”“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_619)

Hier lernst du, warum das Wort „verstehen“ im Titel der Folie in Anführungszeichen steht.

Ob ein LLM in einem menschlichen Sinn versteht, was es schreibt, ist ungeklärt. Ein LLM kann eine Dienstanweisung flüssig zusammenfassen und dabei eine Ausnahmeregel verdrehen, etwa die für Feiertage. Die Zusammenfassung klingt trotzdem, als hätte es alles verstanden.

Wörter wie „weiß“, „denkt“ oder „vergisst“ legen nahe, dass in einem LLM etwas vorgeht wie in einem Menschen. Begegnet dir ein solches Wort, frag dich, welcher Text dem LLM gerade vorliegt und welche Datei Claude Code liest oder schreibt.

### Das Context Window im Überblick

[Zur Folie „Context Window managen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h12e2fdceb49c1c3a_3_27)

Hier lernst du zwei Befehle, mit denen du das Context Window in einer langen Session im Blick behältst und wieder Platz schaffst.

Das **Context Window** ist der begrenzte Arbeitsbereich des LLM. Es enthält alles, was dem LLM gerade vorliegt. Sein Platz wird in Tokens gemessen. Ein **Token** ist die Einheit, in die ein LLM Text zerlegt, meist ein Wort oder ein Wortteil.

Bei der Arbeit mit einem Agent füllt sich das Context Window schnell, weil der Harness dem LLM bei jedem Schritt der Agentenschleife den ganzen bisherigen Verlauf wieder vorlegt. Liest Claude für eine Aufgabe zehn Dateien, liegen danach alle zehn darin.

In Claude Code zeigt `/context`, wie voll das Context Window ist und womit. So siehst du, ob eine lange Datei oder der Verlauf den meisten Raum einnimmt.

`/compact` fasst den Verlauf zusammen und schafft so wieder Platz im Context Window. Projektanweisungen bleiben erhalten. Claude Code liest dafür die `CLAUDE.md` des Projektordners neu von der Platte und liest bis zu fünf der zuletzt gelesenen oder bearbeiteten Dateien wieder ein.[^k3-2] Was nur im Gespräch stand, bleibt dagegen nur als Zusammenfassung erhalten. Hast du früher in der Session mit Claude vereinbart, dass Teilzeitkräfte keine Nachtdienste bekommen, und steht das nirgends in einer Datei, kann diese Abmachung nach `/compact` fehlen.

Was auf Dauer gelten soll, schreibst du deshalb in eine Datei im Projekt, denn eine Datei kann Claude jederzeit neu lesen. Berücksichtigt Claude eine frühere Abmachung nicht mehr, hältst du sie dort fest und beginnst eine neue Session.

So gehst du vor, wenn eine Session lang geworden ist:

1. Gib `/context` ein und sieh nach, wie voll das Context Window ist.
2. Ist es weitgehend gefüllt, lass Claude die Ergebnisse der Session in den Wissensdokumenten festhalten.
3. Prüf die Wissensdokumente.
4. Gib `/compact` ein.

### LLMs und Chatbots unterscheiden

[Zur Folie „Large Language Models (LLMs) und Chatbots“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_514)

Hier lernst du, die Begriffe rund um LLMs auseinanderzuhalten und wo du LLMs vergleichen kannst.

Ein Chatbot ist die Anwendung, über die du mit einem LLM sprichst. claude.ai ist ein Chatbot, Claude Opus 5.5 ist eines der LLMs darin. Jeder große Anbieter hat mehrere LLMs. Sie unterscheiden sich in Leistung, Geschwindigkeit und Preis, und ihre Namen ändern sich schnell. Zu den aktuellen LLMs gehören diese, jeweils mit der Adresse des Chatbots:

- Claude Fable 5.2, Claude Opus 5.5, Claude Sonnet 5.5. https://claude.ai
- Gemini 4 Carbon, Gemini 4 Argon, Gemini 4 Hydrogen. https://gemini.google.com
- GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra. https://chatgpt.com
- Qwen4-Max, Qwen3.8-Max. https://chat.qwen.ai
- Kimi K3.1 Pro. https://www.kimi.com
- DeepSeek V4 Pro, DeepSeek V4.1 Flash. https://chat.deepseek.com
- GLM-5.3, GLM-5.3-Flash. https://chat.z.ai
- Mistral Large 4 (nur über die API). https://docs.mistral.ai/models/mistral-large-4

API steht für Application Programming Interface. Das ist eine Schnittstelle, über die ein Programm ein LLM ohne Chatoberfläche aufruft. Mistral Large 4 erreichst du also nur aus einem Programm heraus und nicht über einen Chatbot.

Die Reihe ChatGPT ≠ AI ≠ GPT ≠ Machine Learning ≠ LLM ≠ Open Source ≠ Open Weights ≠ … hält fest, dass diese Wörter Verschiedenes bezeichnen, auch wenn sie im Alltag oft gleich gebraucht werden. ChatGPT ist ein Produkt, der Chatbot von OpenAI. GPT ist eine Familie von LLMs desselben Anbieters. *Machine Learning* bezeichnet Verfahren, bei denen ein Programm aus Daten lernt. LLMs sind ein Teil von Machine Learning, und Machine Learning ist ein Teilgebiet von AI. Steht in einer Dienstvereinbarung „ChatGPT“, klärst du deshalb, ob das Produkt gemeint ist oder AI allgemein.

*Open Weights* heißt, dass die Gewichte eines LLM veröffentlicht sind und jede sie herunterladen kann. Gewichte sind die Zahlenwerte, die beim Training entstanden sind. Wie das LLM trainiert wurde und mit welchen Daten, kann trotzdem verborgen bleiben. Das ist weniger als ein vollständig offenes Open-Source-Projekt.

Artificial Analysis vergleicht LLMs nach “Intelligenz”, Geschwindigkeit und Kosten pro Aufgabe und führt für LLMs mit offenen Gewichten eine eigene Rangliste. Deren Spitzenreiter wie GLM-5.3 und Kimi K3.1 Pro liegen hinter den führenden proprietären LLMs, kosten pro Aufgabe aber deutlich weniger (Stand Oktober 2026). Proprietär heißt, dass die Gewichte nicht veröffentlicht sind. „Intelligenz“ steht in Anführungszeichen, weil damit eine Punktzahl in Tests gemeint ist.

### Wie ein LLM Text erzeugt

[Zur Folie „Wie LLMs funktionieren“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_624)

Hier lernst du, was ein LLM tut, wenn es dir antwortet. Das hilft dir bei jeder Entscheidung, ob du einer Antwort trauen kannst.

LLMs betreiben *Next Token Prediction*. Ein LLM hat eine einzige Grundfähigkeit. Es bekommt einen Text und sagt vorher, wie er weitergeht. Dabei rechnet es mit Tokens, also mit Wörtern und Wortteilen. Das Wort „Dienstplan“ kann zum Beispiel aus zwei Tokens bestehen, „Dienst“ und „plan“.

Next Token Prediction heißt also, das nächste Token vorherzusagen. Schreibst du „Der Dienstplan für nächste“, dann ist „Woche“ ein sehr wahrscheinliches nächstes Token. „Banane“ ist sehr unwahrscheinlich. Das LLM wählt unter den wahrscheinlichen Fortsetzungen aus.

Auf Basis ihrer Trainingsdaten sagen sie das nächste Token einer Tokenfolge voraus (~ Kontext). Die Tokenfolge, an die das LLM anschließt, ist sein Kontext. Die Wahrscheinlichkeiten stammen aus dem Training. Dafür wurden dem LLM sehr große Mengen Text vorgelegt, etwa Bücher, Webseiten und Programmcode. An diesen Texten hat es gelernt, welche Tokens üblicherweise aufeinander folgen. Niemand hat ihm einzelne Antworten einprogrammiert.

Ein LLM schlägt deshalb beim Antworten nirgends nach.[^k3-1] Fragst du, welche Ruhezeit zwischen zwei Diensten an deiner Hochschule gilt, bekommst du eine flüssige Antwort. Die Dienstvereinbarung deiner Hochschule liegt dem LLM dabei aber nicht vor. Es schreibt, was bei solchen Fragen üblicherweise steht. Die Antwort kann stimmen oder falsch sein, und sie klingt in beiden Fällen gleich sicher.

Jedes vorhergesagte Token wird Teil des Kontexts für die nächste Vorhersage (autoregressiv). Ein LLM schreibt seine Antwort also Token für Token. Es sagt ein Token vorher, hängt es an den Text an, verarbeitet den ganzen Text samt dem neuen Token und sagt das nächste vorher. Du siehst das, wenn die Antwort im Chat Wort für Wort erscheint.

Was das LLM einmal geschrieben hat, bestimmt deshalb mit, was danach kommt. Beginnt eine Antwort mit einer falschen Annahme, baut der Rest oft darauf auf.

Durch massive Skalierung entstehen aus diesem einfachen Mechanismus die beobachteten “schwach emergenten” Eigenschaften. Heutige LLMs sind mit enormen Textmengen und enormer Rechenleistung trainiert. Dabei zeigen sich Fähigkeiten, die niemand einzeln eingebaut hat. Ein LLM kann zusammenfassen, übersetzen, einen Plan gliedern und Programmcode schreiben. Solche Fähigkeiten nennt man emergent, sie entstehen aus dem Zusammenspiel und stehen in keinem einzelnen Teil. „Schwach“ heißt hier, dass sich diese Fähigkeiten grundsätzlich aus dem Mechanismus erklären lassen, auch wenn sie überraschen.

Ein LLM kann deshalb aus deiner Excel-Liste eine brauchbare Übersicht für den Browser bauen, obwohl es nur Text fortsetzt. Was es abliefert, prüfst du trotzdem, weil es sein Ergebnis nicht von sich aus an einer Quelle prüft.

### Was die Nutzung kostet

[Zur Folie „Tokenkosten und Subscriptions“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h318710e0a9968ff0_6_84)

Hier lernst du, wie du für LLMs bezahlst und warum ein Agent viel mehr verbraucht als eine einzelne Frage im Chat.

*Subscriptions* bieten Zugang zu Anwendungen und ein Nutzungskontingent. Höhere Tarife unterscheiden sich durch Nutzungslimits, verfügbare LLMs und Zusatzfunktionen. Subscription ist das englische Wort für Abo. Das Nutzungskontingent ist die Menge an Nutzung, die im Preis enthalten ist. Drei Anbieter haben diese Tarife:

- OpenAI / Codex: Plus 20 USD, Pro 100, 200 oder 500 USD monatlich.
- Anthropic / Claude Code: Pro 20 USD, Max 100 USD, Ultra 200 USD monatlich.
- Google / Antigravity: Google AI Pro und Ultra mit unterschiedlichen Nutzungslimits. Regionale Preise im Konto prüfen.

Stand 10. November 2026. USD-Preise bei monatlicher Zahlung; regionale Endpreise und Steuern können abweichen. Codex und Antigravity sind die Angebote von OpenAI und Google, die Claude Code entsprechen. Vor einer Entscheidung siehst du auf den Seiten der Anbieter nach.

API-Nutzung wird nach Verbrauch abgerechnet. Enthaltenes API-Guthaben hängt vom Abo ab. Rufst du ein LLM über die API auf, bezahlst du also jedes einzelne Token. Für GPT-6.1 Sol bei Standardverarbeitung gelten diese Preise:

- Input: 2 USD pro Million Tokens für übergebene Inhalte.
- Output: 10 USD pro Million Tokens für erzeugte Ausgaben.

20.000 Input- und 5.000 Output-Tokens kosten rechnerisch 0,09 USD, ohne zusätzliche Werkzeuggebühren. *Input* sind die Tokens, die du dem LLM übergibst. *Output* sind die Tokens, die es erzeugt. Übergibst du deinen Dienstplan und bittest um eine Zusammenfassung, ist der Dienstplan samt Bitte der Input und die Zusammenfassung der Output. Der Input kostet 20.000 mal 2 USD geteilt durch eine Million, also 0,04 USD. Der Output kostet 5.000 mal 10 USD geteilt durch eine Million, also 0,05 USD. Ein einzelner Aufruf ist also billig, und Ausgabe ist teurer als Eingabe.

Agents benötigen viele LLM-Aufrufe. Lange Kontexte, Subagents und erneute Versuche erhöhen den Verbrauch. Wiederverwendete Eingaben können durch Caching günstiger werden. Ein Abo bedeutet keine unbegrenzte Nutzung.

Bei einem Agent wird das LLM in jedem Schritt der Agentenschleife neu aufgerufen. Soll Claude aus deinem Dienstplan eine Übersicht bauen, liest es die Datei, schreibt eine Seite, startet sie, sieht nach und bessert nach, und jeder dieser Schritte ist ein eigener Aufruf. Weil der Harness dabei jedes Mal den bisherigen Verlauf wieder vorlegt, kostet ein langer Kontext bei jedem Schritt erneut.

Subagents sind weitere Agents, denen Claude eine Teilaufgabe überträgt, und jeder von ihnen verbraucht eigene Tokens. Beim *Caching* speichert der Anbieter bereits verarbeitete Teile zwischen und berechnet sie beim nächsten Aufruf günstiger. Den Verbrauch zeigt dir Claude Code in der Anzeige von *Usage*.

### Woher ein LLM sein Wissen hat

[Zur Folie „Pre-Training Wissen aus großen Datenmengen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_632)

Hier lernst du, wie ein LLM entsteht. Es durchläuft zwei Trainingsphasen, das *Pre-Training* und das *Post-Training*, und jede gibt ihm etwas anderes mit.

Large Language Models sind verlustbehaftete, probabilistische Kompressionen (‚.zip‘) möglichst vieler hochwertiger Textdaten. Eine ZIP-Datei packt Dateien kleiner zusammen. Packst du sie aus, bekommst du die Dateien genau so zurück, wie sie waren. Ein LLM ist eine Kompression in einem ähnlichen Sinn. Im Pre-Training sind sehr große Textmengen in seine Gewichte eingegangen. Verlustbehaftet heißt, dass dabei etwas verloren geht und das LLM seinen Inhalt nicht exakt zurückgibt. Probabilistisch heißt, dass es das Verlorene nach Wahrscheinlichkeit ergänzt. Häufiges bleibt gut erhalten, Seltenes nur ungefähr.

Der übliche Aufbau einer Dienstvereinbarung ist in einem LLM deshalb gut abgebildet, weil viele solche Texte in den Trainingsdaten standen. Die Paragraphennummer einer Regel an deiner Hochschule kann es aber falsch rekonstruieren. Solche Angaben gibst du ihm als Dokument mit oder lässt sie nachschlagen.

Nach dem Pre-Training kann das LLM Text fortsetzen, aber noch nicht als Assistent antworten. Das Pre-Training läuft in großen Rechenzentren. Ein LLM nur mit Pre-Training setzt eine Frage womöglich mit weiteren Fragen fort, wie sie in einer Liste stehen könnten. Das Antworten lernt es erst im Post-Training.

Im Post-Training lernt das LLM aus Beispielen und Feedback. Ein Verfahren dafür heißt *Reinforcement Learning from Human Feedback* (RLHF). Menschen bewerten dabei Antworten des LLM, und das LLM lernt, Antworten zu geben, die gut bewertet werden. So lernt es, Anweisungen zu folgen. Anbieter formen dabei auch, wie das LLM auftritt, seinen „Charakter“. Mit *Constitutional AI* richtet Anthropic das LLM an schriftlichen Grundsätzen aus. Zum Post-Training gehört außerdem Training für *Reasoning* und Tool Use. Darauf beruht, dass ein LLM in Claude Code einen Plan aus Schritten erzeugen und Werkzeuge anfordern kann.

### Das Context Window managen

[Zur Folie „Das Context Window managen“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_652)

Hier lernst du, wie das LLM mit dem Inhalt des Context Window arbeitet und warum ein volles Context Window schaden kann, selbst wenn noch Platz ist.

Das Context Window ist der begrenzte Arbeitsbereich des LLMs. Es enthält die Eingabe und die bisher erzeugten Tokens. Über Self-Attention nutzt das LLM diese Tokens, um das nächste Token vorherzusagen.

Begrenzt heißt, dass das Context Window eine feste Obergrenze hat. Die Eingabe ist alles, was das LLM bekommt, also `CLAUDE.md`, deine Prompts, gelesene Dateien und der bisherige Verlauf. Die bisher erzeugten Tokens sind der Teil der Antwort, den das LLM schon geschrieben hat. Weil das LLM autoregressiv arbeitet, liegt jedes neue Token sofort mit im Context Window.

*Self-Attention* ist das Verfahren, mit dem das LLM jedes Token zu den übrigen in Beziehung setzt. Es gewichtet dabei, welche anderen Tokens für die nächste Vorhersage wichtig sind. Nimm den Satz „Die Pförtnerin tauscht ihren Dienst mit dem Hausmeister, weil sie am Freitag verhindert ist.“ Damit die Fortsetzung zu „sie“ passt, muss das LLM dieses Token mit „Pförtnerin“ in Beziehung setzen. Self-Attention gehört zur Transformer-Architektur, der Bauweise heutiger LLMs.

Das Tokenbudget ist die Zahl der Tokens, die ins Context Window passt. Bei einem Context Window von 8K, also 8000 Tokens, passen 6000 Tokens Eingabe und 1500 Tokens Antwort hinein, denn 6000 + 1500 < 8000. Bei 10000 Tokens Eingabe ist kein Platz mehr für die Antwort, denn 10000 + 1500 > 8000. Wie ein überschrittenes Tokenbudget behandelt wird, hängt von LLM und Harness ab. Reale Context Windows sind viel größer als 8000 Tokens. In einer langen Session füllen sie sich aber ebenso.

**Context Rot** beschreibt, wie die Fähigkeit des LLMs zum Abruf und zur Nutzung relevanter Informationen mit wachsender Tokenzahl im Context Window abnehmen kann. Das gilt auch dann, wenn das Tokenbudget reicht. Rot ist englisch für Fäulnis. Abruf heißt, dass das LLM eine Information im Context Window für die nächste Vorhersage heranzieht. Nutzung heißt, dass sie richtig in die Antwort eingeht.

Für deine Arbeit lässt sich daraus ableiten, dass weniger Kontext oft besser ist. Für eine Frage zu den Diensten im März gibst du Claude vermutlich besser das Blatt für März als die Liste des ganzen Jahres.

### Wo LLMs stark sind und wo sie scheitern

[Zur Folie „LLMs bzw. AI Agents als “Jagged Alien ‘Intelligences’”“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h390651351694a178_0_642)

Hier lernst du, mit welchen Eigenschaften eines LLM du bei der Arbeit rechnen musst und warum seine Stärken und Schwächen schwer vorherzusagen sind.

LLMs und AI Agents heißen im Titel „Jagged Alien ‘Intelligences’“. Jagged ist englisch für gezackt. Alien heißt fremd. Das Wort „Intelligences“ steht in Anführungszeichen, weil offen ist, wie weit es auf LLMs passt.

#### Gezackte Fähigkeiten

**Jaggedness** heißt ein gezacktes Fähigkeitenprofil. Ein Fähigkeitenprofil zeigt, was jemand gut kann und was weniger gut. Von einer Kollegin, die einen Dienstplan sauber gliedert, erwartest du, dass sie die Dienste darin auch richtig zählt. Bei einem LLM kannst du das nicht erwarten. Sein Profil ist gezackt, hohe Spitzen und tiefe Einschnitte liegen dicht nebeneinander. Ein LLM baut dir aus der Excel-Liste eine übersichtliche Seite für den Browser und gibt dann für die Nachtdienste einer Person eine falsche Zahl an. Fremd ist dieses Profil, weil seine Lücken an anderen Stellen liegen, als du sie bei einem Menschen erwarten würdest. Eine gute Leistung bei einer Aufgabe sagt deshalb wenig Sicheres über eine andere.

#### Eigenschaften des LLM

Probabilistisch heißt hier, dass die Wahl unter den wahrscheinlichen Fortsetzungen nicht jedes Mal gleich ausfällt. Bittest du zweimal um eine Zusammenfassung desselben Dienstplans, bekommst du zwei verschieden formulierte Texte. Für einen Entwurf ist das gleichgültig. Für eine Auswertung, die jedes Mal gleich ausfallen soll, lässt du besser ein Programm rechnen.

Konfabulation heißt, dass das LLM plausibel klingende Inhalte erfindet. Oft liest man dafür auch Halluzination. Das LLM setzt fort, was an dieser Stelle üblicherweise steht, auch wenn die Antwort weder in den Trainingsdaten noch im Context Window steht. Deshalb prüfst du Zahlen, Daten und Zitate an ihrer Quelle.

*Bias* heißt Verzerrung. Ein LLM übernimmt Verzerrungen aus seinen Trainingsdaten. Was in diesen Texten häufig vorkommt, gibt es auch häufiger aus. Lässt du dir erfundene Namen für einen Test-Dienstplan erzeugen, können sie einseitig ausfallen, etwa nur Namen aus einem Sprachraum. Geht es um Entscheidungen über Menschen, etwa wer welche Dienste bekommt, achtest du besonders darauf.

*Blackbox* heißt, dass man in das LLM nicht hineinsehen kann. Fragst du, warum es eine Kollegin auf den Sonntag gesetzt hat, bekommst du eine Begründung. Diese Begründung ist aber selbst erzeugter Text und muss nicht zeigen, wie das Ergebnis tatsächlich zustande kam. Nachvollziehbar wird ein Ergebnis eher, wenn du die Regeln aufschreibst und das Ergebnis an ihnen prüfst.

Kann ein LLM rechnen? Ein LLM erzeugt auch das Ergebnis einer Rechnung Token für Token, als Fortsetzung eines Textes. Daraus folgt, dass es dabei anders vorgeht als ein Taschenrechner. Sollen die Stunden aller Mitarbeitenden eines Monats summiert werden, bittest du Claude deshalb, ein kleines Programm zu schreiben und auszuführen. Eine Zeile prüfst du trotzdem von Hand nach, weil auch das Programm falsch gebaut sein kann.

*Sycophancy* ist englisch und heißt etwa Anbiederung. Gemeint ist, dass ein LLM bevorzugt Antworten erzeugt, die den Erwartungen der fragenden Person entsprechen. Fragst du „Der Plan ist doch fair verteilt, oder?“, folgt leicht eine Bestätigung. Fragst du stattdessen „Prüfe, ob die Wochenenddienste gleich verteilt sind, und nenne jede Abweichung“, gibst du dem LLM keine Antwort vor.

Ein LLM hat eine andere Art von “Weltmodell”. Ein Weltmodell ist ein inneres Bild davon, wie die Welt funktioniert. Ein Mensch bildet es aus Erfahrung. Was ein LLM über Nachtdienste enthält, stammt allein aus Texten, in denen Nachtdienste vorkommen. Sein „Weltmodell“ deckt sich deshalb nur teilweise mit dem Weltwissen eines Menschen. Daraus lässt sich ableiten, dass du Selbstverständliches ausdrücklich aufschreibst. Gilt in deiner Abteilung, dass nach einem Nachtdienst kein Frühdienst folgt, gehört das in die Beschreibung deines Use Case.

#### Eigenschaften der Interaktion

Diese Eigenschaften betreffen das LLM im Gebrauch, also im Zusammenspiel mit dir und mit dem Harness.

**Tool Use** heißt, dass das LLM Werkzeuge wie eine Websuche oder das Programmieren anfordert. Der Harness führt sie aus und legt dem LLM das Ergebnis vor. Fragst du, welche Feiertage in den nächsten Monat fallen, antwortet ein LLM ohne Werkzeuge aus seinem Trainingswissen. Mit einer Websuche kann Claude nachsehen, mit Programmieren deine Excel-Liste einlesen und auswerten. Was das Werkzeug zurückgibt, prüfst du trotzdem, denn auch eine Webseite kann falsch sein.

Das Bild der „Aufmerksamkeitsspanne“ steht hier für das Context Window. Ein LLM ermüdet nicht wie ein Mensch. Das Bild meint Context Rot, also dass ein LLM Inhalte in langen Kontexten schlechter nutzen kann.

Der *Knowledge Cut-Off* ist der Zeitpunkt, an dem die Trainingsdaten enden. Was danach geschehen ist, steht nicht in ihnen. Hat deine Hochschule im letzten Monat eine Regel geändert, fehlt die Änderung im Trainingswissen des LLM. Aktuelles kommt nur über Websuche oder Dateien in den Kontext.

Kein kontinuierliches Lernen heißt, dass sich das LLM im Gebrauch nicht dauerhaft verändert. Was ihm vorliegt, steht in seinen Gewichten oder im Kontext, den der Harness ihm vorlegt. Eine Korrektur von heute liegt einer neuen Session deshalb nur vor, wenn sie in einer Datei steht, die Claude Code beim Start lädt oder bei Bedarf liest, etwa in der `CLAUDE.md` oder in einem Wissensdokument.

Reasoning heißt Schlussfolgern. Bei einem LLM läuft “Reasoning” als “Thinking” Tokens ab. Das sind Tokens, die das LLM vor der eigentlichen Antwort zusätzlich erzeugt, eine Art Notizzettel mit Zwischenschritten. Die Anführungszeichen zeigen, dass offen ist, ob es sich um Denken im menschlichen Sinn handelt. Der *Effort*, den du in Claude Code einstellst, legt fest, wie gründlich das LLM vor seiner Antwort durchdenkt, was zu tun ist. Technisch steuert er, wie viele solche Tokens das LLM vor der Antwort erzeugt. Sollen die Wochenenddienste gerecht verteilt werden, erzeugt das LLM mit höherem Effort erst Zwischenschritte und dann die Antwort. Mehr Effort verbraucht mehr Tokens und Zeit und garantiert kein richtiges Ergebnis.

### Hands-on 2: Webrecherche zu deinem Use Case

[Zur Folie „Hands-on 2: Webrecherche zu deinem Use Case“](https://docs.google.com/presentation/d/12eSl9WyYNmaPtdnuGZGfkd1cs8u3pICQJ2_2tlEriss/edit#slide=id.h15d8f34a66fc9694_1_114)

Hier lernst du, Claude im Web recherchieren zu lassen, was zu deinem Use Case noch fehlt. Dafür brauchst du einen Use Case, den du mit Claude schon geklärt hast. Claude verteilt die Arbeit auf zwei Subagents und legt die Quellen als Dateien im Ordner `sources/` ab. Mit dem Prompt hältst du Claude mehrmals an, damit du die Fragen und den Rechercheplan mitbestimmst, bevor die Recherche beginnt. Danach steuerst du mit zwei Follow-up-Prompts, also Prompts, die auf ein schon geliefertes Ergebnis antworten.

1. Arbeite in der Session weiter, in der du deinen Use Case geklärt hast. Hast du inzwischen eine neue begonnen, liest Claude deinen Use Case aus der `CLAUDE.md`.
2. Kopier den Prompt und schick ihn ab.
3. Wähl zwei oder drei der vorgeschlagenen Fragen aus.
4. Prüf den Rechercheplan, den Claude daraufhin vorlegt. Passen die vorgeschlagenen Qualitätskriterien nicht zu deinem Fachgebiet, korrigier sie. Die Prüfung des Datums an der Quelle kostet Zeit und verringert das Risiko, dass falsche Datumsangaben aus den Berichten der Subagents übernommen werden. Besteh darauf, auch wenn der Plan sie weglässt. Schick dann den ersten Follow-up-Prompt.
5. Beantworte die Rückfragen von Claude und gib die Recherche mit dem zweiten Follow-up-Prompt frei.
6. Prüf an den Werkzeugaufrufen im Verlauf, ob die Recherche begonnen hat, und lass sie weiterlaufen.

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

Während die Subagents arbeiten, siehst du im Verlauf, welches LLM im Einsatz ist. Mit `/context` siehst du, wie sich das Context Window füllt. Die Suchanfragen der Websuche gehen ins Web hinaus, und eine Absicherung, die Claude Code auf einen Ordner begrenzt, gilt für sie nicht.

Danach prüfst du:

- Öffne einige Dateien in `sources/` und vergleich sie mit der Liste der Links und Abrufdaten.
- Sieh in der Anzeige von Usage nach, wie viel die Recherche verbraucht hat.

### Quellen und Weiterführendes

Die Links geben den Stand vom November 2026 wieder.

- 3Blue1Brown (o. J.): But what is a GPT? Visual intro to transformers. Chapter 5, Deep Learning. https://youtu.be/wjZofJX0v4M
- Anthropic (o. J.): Claude’s Character. https://www.anthropic.com/research/claude-character
- Anthropic (o. J.): Claude’s Constitution. https://www.anthropic.com/constitution
- Artificial Analysis (2026): LLM Leaderboard. https://artificialanalysis.ai
- Askell, Amanda (o. J.): Claude’s Character. https://youtu.be/ugvHCXCOmm4
- CTOL Digital (o. J.): Meta Builds Manhattan-Sized AI Data Centers in Multi-Billion Dollar Tech Race. https://www.ctol.digital/news/meta-builds-manhattan-sized-ai-data-centers-tech-race/
- Dell’Acqua, Fabrizio et al. (2026): Navigating the Jagged Technological Frontier. Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality. Organization Science 37, no. 2, 403–23. https://doi.org/10.1287/orsc.2025.21838
- Gans, Joshua (2026): A Model of Artificial Jagged Intelligence. arXiv:2601.07573. https://doi.org/10.48550/arXiv.2601.07573
- Hong, Kelly, Anton Troynikov und Jeff Huber (2025): Context Rot. How Increasing Input Tokens Impacts LLM Performance. Chroma. https://research.trychroma.com/context-rot
- IBM Technology (2025): What is a Context Window? Unlocking LLM Secrets. https://youtu.be/-QVoIxEpFkM
- Karpathy, Andrej (o. J.): Deep Dive into LLMs like ChatGPT. https://youtu.be/7xTGNNLPyMI
- Karpathy, Andrej (o. J.): How I use LLMs. https://youtu.be/EWvNQjAaOHw
- Karpathy, Andrej (o. J.): Intro to Large Language Models. https://www.youtube.com/watch?v=zjkBMFhNj_g
- Mollick, Ethan (o. J.): Thinking Like an AI. A little intuition can help. https://www.oneusefulthing.org/p/thinking-like-an-ai
- o. A. (o. J.): Context Engineering for AI Agents. 4 Failure Modes to Avoid. https://www.youtube.com/watch?v=BwXremQ-i6I
- OpenAI (o. J.): GPT-6.1 Sol. https://developers.openai.com/api/docs/models/gpt-6.1-sol
- Summerfield, Christopher (2025): These Strange New Minds. How AI Learned to Talk and What It Means. Viking.
- Vaswani et al. (2017): Attention Is All You Need. https://arxiv.org/abs/1706.03762

[^k3-1]: Das gilt für das LLM allein. Sobald ein LLM Werkzeuge bekommt, etwa eine Websuche oder Zugriff auf deine Dateien, kann es nachsehen.

[^k3-2]: Anthropic (o. J.): Explore the context window. https://code.claude.com/docs/en/context-window
