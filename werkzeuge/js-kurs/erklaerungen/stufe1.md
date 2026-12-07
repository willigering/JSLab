=== l01
## Lernziel
Du schreibst ein vollständiges Programm, das Text und Rechenergebnisse ausgibt.

## Das Problem
Ein Programm arbeitet unsichtbar. Damit ein Mensch etwas davon sieht, muss es ausdrücklich ausgeben. Das Textfenster dafür heißt **Konsole**.

## Das kleinste Programm
```js-run
console.log("Hallo, Welt!")
```
| Teil | Bedeutung | Fest oder frei? |
|---|---|---|
| `console` | das Objekt, das zur Konsole gehört | fest |
| `.log` | seine Funktion zum Ausgeben | fest |
| `( )` | hier steht, was ausgegeben wird | fest |
| `"Hallo, Welt!"` | ein Text, auch **String** genannt | der Inhalt ist frei |

Eine **Funktion** ist ein Befehl mit Namen. Sie auszuführen heißt **Aufruf**. Was in den Klammern steht, heißt **Argument**.

## Zeile für Zeile
```js-run
console.log("Eins")
console.log("Zwei")
console.log()
console.log("Drei")
```
Das Programm läuft von oben nach unten. Jeder Aufruf schreibt eine Zeile, ohne Argument eine leere.

## Text oder Rechnung
```js-run
console.log("7 * 6")
console.log(7 * 6)
console.log("Eine Woche hat", 7 * 24, "Stunden.")
```
Mit Anführungszeichen ist es Text. Ohne wird gerechnet. Mehrere Werte trennst du mit Kommas, JavaScript setzt Leerzeichen dazwischen. Die Rechenzeichen sind `+`, `-`, `*` und `/`.

## Anführungszeichen und Kommentare
```js-run
// Diese Zeile ist ein Kommentar und wird überlesen.
console.log('Er rief: "Halt!"')
console.log("Das ist Lenas 'Plan'.")
```
`"` und `'` sind gleichwertig. `//` leitet einen **Kommentar** ein.

## Semikolon
Ein `;` beendet einen Befehl. JavaScript setzt es am Zeilenende meist selbst, deshalb kannst du es hier weglassen. In fremdem Code siehst du es oft, beides ist üblich.

## Wo läuft JavaScript?
JavaScript braucht eine **Laufzeitumgebung**, ein Programm, das den Code ausführt.

| Umgebung | typisch für | zusätzlich vorhanden |
|---|---|---|
| Browser | Webseiten | die Seite selbst (DOM), `alert`, `prompt` |
| Node.js | Werkzeuge und Server | Dateien, Netzwerk |
| JSLab | dieser Kurs | läuft mit Node.js, dazu die Funktion `input` |

`console.log` gibt es überall. `input` gibt es **nur in JSLab**. Mehr zum Browser steht in der letzten Lektion.

## Typische Fehler
```js-fehler
Console.log("Hallo")
```
Groß- und Kleinschreibung zählt: `Console` ist ein unbekannter Name.
```js-fehler
console.log("Hallo)
```
Das zweite Anführungszeichen fehlt. Ein **SyntaxError** bedeutet: Die Schreibweise ist ungültig, nichts wird ausgeführt.

## Verstehst du es?
1. Was gibt `console.log("2 + 2")` aus?
2. Wie erzeugst du eine Leerzeile?
3. Gibt es `input` im Browser?

Antworten: den Text `2 + 2`. Mit `console.log()`. Nein, dort heißt es `prompt`.

## Zusammenfassung und weiter
`console.log` gibt aus. Als Nächstes merkst du dir Werte in **Variablen**.

=== l02
## Lernziel
Du speicherst Werte mit `const` und `let` und kennst die grundlegenden Datentypen.

## Das Problem
Werte, die du mehrfach brauchst, sollen an einer Stelle stehen und einen Namen haben.

## const und let
```js-run
const name = "Lena"
let punkte = 10
punkte = punkte + 5
console.log(name, punkte)
```
```muster
const name = wert
let name = wert
```
| Wort | Bedeutung |
|---|---|
| `const` | der Name bleibt bei diesem Wert |
| `let` | der Name darf später einen neuen Wert bekommen |
| `=` | **Zuweisung**: merke dir rechts unter links |

Nimm zuerst `const`. Wechsle zu `let`, wenn sich der Wert ändern soll. Das alte `var` verwendest du nicht mehr.

```js-fehler
const preis = 5
preis = 6
```

## Ändern
| Schritt | rechte Seite | `punkte` danach |
|---|---|---|
| `let punkte = 10` | `10` | 10 |
| `punkte = punkte + 5` | `10 + 5` | 15 |

Erst wird rechts gerechnet, dann gespeichert. Beim Ändern steht **kein** `let` mehr davor.

## Namen
Erlaubt sind Buchstaben, Ziffern, `_` und `$`, nicht mit einer Ziffer am Anfang. Üblich ist **camelCase**: `preisProStueck`. `alter` und `Alter` sind verschieden. Feste Wörter wie `class` oder `for` sind verboten.

## Datentypen
| Typ | Wofür | Beispiel |
|---|---|---|
| `number` | alle Zahlen, ganz oder mit Punkt | `42`, `3.5` |
| `string` | Text | `"42"` |
| `boolean` | Wahrheitswert | `true`, `false` |
| `undefined` | noch kein Wert | `let x` |
| `null` | absichtlich leer | `null` |

```js-run
console.log(typeof 42)
console.log(typeof "42")
console.log(typeof true)
let offen
console.log(offen, typeof offen)
console.log(typeof null)
```
`typeof` nennt den Typ. Die letzte Zeile ist ein bekannter Altfehler der Sprache: `null` meldet sich als `object`.

## Text und Zahl
```js-run
console.log("12" + "3")
console.log(12 + 3)
console.log("Alter: " + 31)
```
Ist bei `+` eine Seite Text, wird alles zu Text und aneinandergehängt. Das passiert ohne Fehlermeldung, achte darauf.

## Typische Fehler
```js-fehler
console.log(summe)
const summe = 5
```
Ein Name muss angelegt sein, bevor du ihn benutzt.

## Verstehst du es?
1. Wann nimmst du `let`?
2. Was ergibt `"4" + 4`?
3. Welchen Wert hat `let a` ohne Zuweisung?

Antworten: wenn sich der Wert ändert. Den Text `44`. `undefined`.

## Zusammenfassung und weiter
`const` für Festes, `let` für Veränderliches. Als Nächstes wird gerechnet.

=== l03
## Lernziel
Du rechnest mit allen Operatoren und sagst Ergebnis und Reihenfolge voraus.

## Operatoren
| Zeichen | Bedeutung | `7` und `2` |
|---|---|---|
| `+` `-` | plus, minus | 9, 5 |
| `*` | mal | 14 |
| `/` | geteilt | 3.5 |
| `%` | Rest | 1 |
| `**` | hoch | 49 |

```js-run
console.log(7 / 2)
console.log(8 / 2)
console.log(7 % 2)
console.log(2 ** 10)
```
JavaScript kennt nur einen Zahlentyp. Deshalb ergibt `7 / 2` direkt `3.5`.

## Ganzzahlig teilen
Einen eigenen Operator dafür gibt es nicht. Du teilst und schneidest ab:
```js-run
const minuten = 135
const stunden = Math.floor(minuten / 60)
const rest = minuten % 60
console.log(stunden, "Stunden und", rest, "Minuten")
```
`Math.floor` rundet nach unten.

## Reihenfolge
Klammern, dann `**`, dann `*` `/` `%`, zuletzt `+` `-`.
```js-run
console.log(2 + 3 * 4)
console.log((2 + 3) * 4)
console.log(10 - 4 - 3)
```

## Kurzschreibweisen
```js-run
let konto = 100
konto += 50
konto -= 30
konto *= 2
konto++
console.log(konto)
```
`konto++` erhöht um genau 1, `konto--` verringert um 1.

## Runden
```js-run
console.log(Math.round(3.6))
console.log(0.1 + 0.2)
console.log((0.1 + 0.2).toFixed(2))
console.log(typeof (3).toFixed(2))
```
Kommazahlen werden binär gespeichert, daher kleine Abweichungen. `toFixed(2)` liefert zur Anzeige einen **Text** mit zwei Nachkommastellen.

## Besondere Ergebnisse
```js-run
console.log(10 / 0)
console.log("abc" * 2)
```
Teilen durch null ist in JavaScript kein Absturz, sondern `Infinity`. Eine unsinnige Rechnung ergibt `NaN` („Not a Number"). Beides musst du selbst prüfen.

## Typische Fehler
```js-run
const preis = 2.5
console.log(preis * 2)
console.log(2,5 * 2)
```
Die letzte Zeile gibt zwei Werte aus. Kommazahlen schreibst du mit **Punkt**.

## Verstehst du es?
1. Was ergibt `17 % 5`?
2. Was ergibt `5 / 0`?
3. Welchen Typ liefert `toFixed`?

Antworten: 2. `Infinity`. `string`.

## Zusammenfassung und weiter
Rechne zuerst, formatiere zuletzt. Als Nächstes kommen Werte vom Menschen.

=== l04
note: input gibt es nur in JSLab. Beim Ausführen tippst du unten in das Eingabefeld und bestätigst mit Enter.
---
## Lernziel
Du liest Eingaben ein, wandelst sie in Zahlen um und rechnest damit.

## input
```js-run
const name = input("Wie heißt du? ")
console.log("Hallo", name)
```
```eingabe
Mira
```
1. `input` zeigt die Frage und wartet.
2. Du tippst und drückst Enter.
3. `input` liefert deine Zeile als **Text** zurück (der **Rückgabewert**).
4. Die Zuweisung speichert ihn.

## Immer Text
```js-run
const zahl = input("Zahl: ")
console.log(zahl + 1)
console.log(typeof zahl)
```
```eingabe
21
```
`"21" + 1` ergibt den Text `211`. Zum Rechnen wandelst du um:
```js-run
const zahl = Number(input("Zahl: "))
console.log(zahl + 1)
```
```eingabe
21
```
`Number(input("Zahl: "))` liest du von innen nach außen: fragen, umwandeln, speichern.

## Mehrere Eingaben
```js-run
const laenge = Number(input("Länge in m: "))
const breite = Number(input("Breite in m: "))
console.log("Fläche:", laenge * breite)
```
```eingabe
2.5
4
```

## Wenn der Text keine Zahl ist
```js-run
const preis = "2,5"
console.log(Number(preis))
console.log(Number(preis.replace(",", ".")))
console.log(Number("zwölf"))
```
Es gibt **keinen** Absturz. Das Ergebnis ist `NaN`, und jede Rechnung damit bleibt `NaN`. Ein Komma ersetzt du vorher durch einen Punkt. Wie du ungültige Eingaben erkennst, zeigt die Lektion über Typumwandlung.

## Im Browser
Dort heißt die entsprechende Funktion `prompt`. Sie liefert ebenfalls Text und bei Abbrechen `null`.

## Typische Fehler
Die Umwandlung vergessen: `input() + input()` hängt zwei Texte aneinander.

## Verstehst du es?
1. Welchen Typ liefert `input`?
2. Was ergibt `Number("7.5") * 2`?
3. Was ergibt `Number("x") + 1`?

Antworten: `string`. 15. `NaN`.

## Zusammenfassung und weiter
`input` liefert Text, `Number` macht Zahlen daraus. Als Nächstes gibst du Ergebnisse sauber aus.

=== l05
## Lernziel
Du setzt Werte direkt in Texte ein und formatierst Zahlen.

## Das Problem
`"Ich bin " + alter + " Jahre alt."` ist mühsam zu lesen. Mit Kommas setzt `console.log` Leerzeichen, auch vor Satzzeichen.

## Template-Strings
```js-run
const name = "Lea"
const alter = 30
console.log(`${name} ist ${alter} Jahre alt.`)
console.log(`Nächstes Jahr: ${alter + 1}.`)
console.log("Ohne Backticks: ${alter}")
```
- Der Text steht zwischen **Backticks** (Taste neben der Rücktaste, mit Umschalt).
- `${ }` setzt den Wert einer Variablen oder Rechnung ein.
- In normalen Anführungszeichen bleibt `${alter}` wörtlich stehen.

## Zahlen formatieren
```js-run
const preis = 3.5
console.log(`${preis} €`)
console.log(`${preis.toFixed(2)} €`)
console.log((10 / 3).toFixed(1))
```
`toFixed(n)` liefert einen Text mit `n` Nachkommastellen. Die Variable bleibt unverändert.

## Spalten
```js-run
console.log(`${"Apfel".padEnd(8)}|${String(5).padStart(4)}`)
console.log(`${"Kiwi".padEnd(8)}|${String(120).padStart(4)}`)
```
`padEnd` füllt rechts auf die Breite auf, `padStart` links. Beide gibt es für Texte, deshalb `String(5)`.

## Mehrzeilig und Sonderzeichen
```js-run
console.log(`Erste Zeile
Zweite Zeile`)
console.log("Eins\nZwei")
console.log("C:\\Daten")
```
| Schreibweise | ergibt |
|---|---|
| `\n` | Zeilenumbruch |
| `\t` | Tabulator |
| `\"` | Anführungszeichen |
| `\\` | Backslash |

## Typische Fehler
```js-fehler
const preis = "3.5"
console.log(preis.toFixed(2))
```
`toFixed` gibt es nur für Zahlen. Wandle zuerst mit `Number` um.

## Verstehst du es?
1. Welche Zeichen brauchst du für `${}`?
2. Was ergibt `(2).toFixed(2)`?
3. Ändert `toFixed` die Variable?

Antworten: Backticks. Den Text `2.00`. Nein.

## Zusammenfassung und weiter
Template-Strings verbinden Text und Werte. Als Nächstes bearbeitest du Texte.

=== l06
## Lernziel
Du bestimmst Länge, einzelne Zeichen und Teile eines Textes und erzeugst veränderte Kopien.

## Länge und Position
```js-run
const wort = "Python"
console.log(wort.length)
console.log(wort[0])
console.log(wort[wort.length - 1])
console.log(wort.at(-1))
```
`length` ist eine **Eigenschaft** und steht ohne Klammern. Der **Index** beginnt bei 0.

| Zeichen | P | y | t | h | o | n |
|---|---|---|---|---|---|---|
| Index | 0 | 1 | 2 | 3 | 4 | 5 |

## Ausschnitte
```js-run
const wort = "Python"
console.log(wort.slice(0, 3))
console.log(wort.slice(2))
console.log(wort.slice(-2))
```
`slice(start, ende)` beginnt bei `start` und endet **vor** `ende`.

## Methoden
Eine **Methode** ist eine Funktion, die zu einem Wert gehört.

| Methode | liefert |
|---|---|
| `toUpperCase()` | alles groß |
| `toLowerCase()` | alles klein |
| `trim()` | ohne Leerzeichen am Rand |
| `replace(alt, neu)` | erstes Vorkommen ersetzt |
| `replaceAll(alt, neu)` | alle ersetzt |
| `includes(teil)` | `true` oder `false` |
| `indexOf(teil)` | erste Position oder `-1` |

```js-run
const eingabe = "  Berlin  "
const sauber = eingabe.trim()
console.log(`[${sauber}]`)
console.log(sauber.toUpperCase())
console.log(sauber.includes("lin"), sauber.indexOf("lin"))
console.log("a-b-c".replace("-", " "))
console.log("a-b-c".replaceAll("-", " "))
```

## Texte ändern sich nicht
```js-run
let name = "lea"
name.toUpperCase()
console.log(name)
name = name.toUpperCase()
console.log(name)
```
Methoden liefern neue Texte. Zum Behalten weist du sie zu.

## Typische Fehler
```js-run
const wort = "Hi"
console.log(wort[5])
console.log(wort.Length)
```
Beides stürzt nicht ab, sondern ergibt `undefined`. Das macht solche Fehler tückisch.

## Verstehst du es?
1. Was ist `"Hallo".slice(1, 3)`?
2. Was liefert `indexOf`, wenn nichts gefunden wird?
3. Warum steht `length` ohne Klammern?

Antworten: `al`. -1. Es ist eine Eigenschaft, keine Funktion.

## Zusammenfassung und weiter
Index ab 0, Methoden liefern Kopien. Als Nächstes vergleichst du Werte.
