=== l07
## Lernziel
Du vergleichst Werte mit `===`, verknüpfst Bedingungen und verstehst den Unterschied zu `==`.

## Vergleiche
```js-run
const alter = 17
console.log(alter >= 18)
console.log(alter === 17)
console.log(alter !== 17)
```
Ein Vergleich liefert `true` oder `false`.

| Zeichen | Frage |
|---|---|
| `===` | gleicher Typ und gleicher Wert? |
| `!==` | ungleich? |
| `<` `>` `<=` `>=` | Reihenfolge |

`=` speichert, `===` vergleicht.

## === oder ==
`==` wandelt vorher heimlich die Typen um:
```js-run
console.log("5" == 5)
console.log("5" === 5)
console.log(0 == "")
console.log(null == undefined)
```
| Vergleich | `==` | `===` |
|---|---|---|
| `"5"` und `5` | true | false |
| `0` und `""` | true | false |
| `null` und `undefined` | true | false |

Verwende `===` und wandle selbst um, wenn nötig. So siehst du, was verglichen wird.

## NaN ist nichts gleich
```js-run
const n = Number("x")
console.log(n === NaN)
console.log(Number.isNaN(n))
```
Ob etwas `NaN` ist, prüfst du mit `Number.isNaN`.

## Texte
```js-run
const antwort = "Ja"
console.log(antwort === "ja")
console.log(antwort.toLowerCase() === "ja")
```

## Verknüpfen
| A | B | `A && B` (und) | `A \|\| B` (oder) | `!A` (nicht) |
|---|---|---|---|---|
| true | true | true | true | false |
| true | false | false | true | false |
| false | true | false | true | true |
| false | false | false | false | true |

```js-run
const alter = 20
const mitglied = false
console.log(alter >= 18 && mitglied)
console.log(alter >= 18 || mitglied)
console.log(!mitglied)
```
`&&` bindet stärker als `||`. Bei Mischungen setzt du Klammern.

## Typische Fehler
```js-run
const zahl = 50
console.log(1 < zahl < 10)
console.log(1 < zahl && zahl < 10)
```
Die erste Zeile ist falsch gedacht: Zuerst wird `1 < 50` zu `true`, dann `true < 10`. Bereiche brauchen zwei Vergleiche mit `&&`.

## Verstehst du es?
1. Was ergibt `"1" === 1`?
2. Wann ist `a || b` falsch?
3. Wie prüfst du auf `NaN`?

Antworten: `false`. Nur wenn beide falsch sind. Mit `Number.isNaN`.

## Zusammenfassung und weiter
`===` vergleicht ehrlich. Als Nächstes entscheidet dein Programm.

=== l08
## Lernziel
Du lässt abhängig von Bedingungen unterschiedliche Blöcke laufen.

## if und else
```js-run
const alter = Number(input("Alter: "))
if (alter < 12) {
    console.log("Kinderpreis")
} else {
    console.log("Normalpreis")
}
console.log("Viel Spaß!")
```
```eingabe
10
```
```muster
if (bedingung) {
    befehle bei wahr
} else {
    befehle sonst
}
```
| Teil | Bedeutung |
|---|---|
| `( )` | die Bedingung, die Klammern sind Pflicht |
| `{ }` | der **Block**: alles dazwischen gehört zusammen |
| `else` | läuft, wenn die Bedingung falsch ist |

Die Einrückung hilft nur beim Lesen. Was zusammengehört, bestimmen die geschweiften Klammern.

## else if
```js-run
const punkte = Number(input("Punkte: "))
let note
if (punkte >= 90) {
    note = "sehr gut"
} else if (punkte >= 50) {
    note = "bestanden"
} else {
    note = "nicht bestanden"
}
console.log(note)
```
```eingabe
95
```
Es läuft **der erste** wahre Zweig.

| `punkte` | `>= 90` | `>= 50` | Ergebnis |
|---|---|---|---|
| 95 | wahr | nicht geprüft | sehr gut |
| 60 | falsch | wahr | bestanden |
| 20 | falsch | falsch | nicht bestanden |

Prüfe die strengste Bedingung zuerst.

## switch
Für den Vergleich eines Werts mit festen Möglichkeiten:
```js-run
const tag = "Sa"
switch (tag) {
    case "Sa":
    case "So":
        console.log("Wochenende")
        break
    default:
        console.log("Werktag")
}
```
`switch` vergleicht mit `===`. Ohne `break` läuft der nächste Fall mit.

## Kurzform
```js-run
const n = 7
console.log(n % 2 === 0 ? "gerade" : "ungerade")
```
`bedingung ? wennWahr : wennFalsch` wählt einen von zwei Werten.

## Typische Fehler
```js-run
let x = 1
if (x = 2) {
    console.log("x ist jetzt", x)
}
```
Das ist kein Fehler für JavaScript, aber falsch: `=` weist zu, die Bedingung ist dann wahr. Gemeint war `===`.

## Verstehst du es?
1. Wie viele Zweige einer Kette laufen höchstens?
2. Was passiert ohne `break` im `switch`?
3. Bestimmt die Einrückung den Block?

Antworten: einer. Der nächste Fall läuft mit. Nein, die Klammern.

## Zusammenfassung und weiter
`if` entscheidet. Als Nächstes wiederholst du.

=== l09
## Lernziel
Du wiederholst, solange eine Bedingung gilt, und sorgst für ein sicheres Ende.

## while
```js-run
let zahl = 1
while (zahl <= 3) {
    console.log("Durchgang", zahl)
    zahl++
}
console.log("Fertig")
```
| Prüfung | `zahl` | wahr? | danach |
|---|---|---|---|
| 1 | 1 | ja | 2 |
| 2 | 2 | ja | 3 |
| 3 | 3 | ja | 4 |
| 4 | 4 | nein | Ende |

Es braucht **Startwert**, **Bedingung** und **Änderung**. Fehlt die Änderung, läuft die Schleife endlos. Dann hilft der Stopp-Knopf.

## Bis zur richtigen Eingabe
```js-run
let passwort = input("Passwort: ")
while (passwort !== "geheim") {
    console.log("Falsch.")
    passwort = input("Passwort: ")
}
console.log("Willkommen!")
```
```eingabe
1234
geheim
```

## do ... while
Hier läuft der Block **mindestens einmal**, geprüft wird danach:
```js-run
let wahl
do {
    wahl = input("0 beendet: ")
} while (wahl !== "0")
console.log("Ende")
```
```eingabe
5
0
```
`wahl` wird **vor** dem `do` angelegt, damit die Bedingung sie sieht.

## Summieren
```js-run
let summe = 0
let zahl = Number(input("Zahl (0 beendet): "))
while (zahl !== 0) {
    summe += zahl
    zahl = Number(input("Zahl (0 beendet): "))
}
console.log("Summe:", summe)
```
```eingabe
4
6
0
```

## break und continue
```js-run
while (true) {
    const wort = input("Wort: ")
    if (wort === "ende") break
    if (wort === "") continue
    console.log(wort.toUpperCase())
}
```
```eingabe
hallo

ende
```
`break` verlässt die Schleife, `continue` beginnt den nächsten Durchgang.

## Typische Fehler
`let summe = 0` innerhalb der Schleife setzt die Summe bei jedem Durchgang zurück.

## Verstehst du es?
1. Wie oft läuft `while (false)`?
2. Wie oft mindestens `do ... while`?
3. Was macht `continue`?

Antworten: nie. Einmal. Es springt zur nächsten Prüfung.

## Zusammenfassung und weiter
`while` für offene Anzahl. Als Nächstes wird gezählt.

=== l10
## Lernziel
Du wiederholst eine bekannte Anzahl von Malen und läufst durch die Zeichen eines Textes.

## Die for-Schleife
```js-run
for (let i = 0; i < 3; i++) {
    console.log("Runde", i)
}
```
```muster
for (start; bedingung; schritt) {
    befehle
}
```
| Teil | wann | hier |
|---|---|---|
| Start | einmal am Anfang | `let i = 0` |
| Bedingung | vor jedem Durchgang | `i < 3` |
| Schritt | nach jedem Durchgang | `i++` |

## Andere Schritte
```js-run
for (let i = 10; i > 0; i -= 3) {
    console.log(i)
}
```

## Summe
```js-run
const n = Number(input("Bis: "))
let summe = 0
for (let zahl = 1; zahl <= n; zahl++) {
    summe += zahl
    console.log(zahl, summe)
}
```
```eingabe
4
```
Jede Zeile zeigt Zahl und bisherige Summe. Mit `<=` gehört `n` dazu.

## for ... of
```js-run
for (const zeichen of "Hi!") {
    console.log(zeichen)
}
```
`for ... of` liefert nacheinander die Elemente. Nicht verwechseln mit `for ... in`, das Schlüssel liefert.

## Verschachtelt
```js-run
for (let zeile = 1; zeile <= 3; zeile++) {
    let text = ""
    for (let spalte = 0; spalte < zeile; spalte++) {
        text += "*"
    }
    console.log(text)
}
console.log("*".repeat(4))
```
Die innere Schleife läuft in jedem äußeren Durchgang vollständig. `repeat` ist die kurze Form.

## Typische Fehler
`<` statt `<=` lässt den letzten Wert aus.
```js-fehler
for (const i = 0; i < 3; i++) {
    console.log(i)
}
```
Der Zähler ändert sich, deshalb `let`.

## Verstehst du es?
1. Wie oft läuft `for (let i = 2; i < 6; i++)`?
2. Wann läuft der Schritt?
3. Was liefert `for ... of` bei Text?

Antworten: viermal. Nach jedem Durchgang. Die einzelnen Zeichen.

## Zusammenfassung und weiter
`for` zählt, `for ... of` geht durch. Als Nächstes sicherst du Umwandlungen ab.

=== l28
## Lernziel
Du wandelst gezielt zwischen Text, Zahl und Wahrheitswert um, kennst die Fallen und erkennst ungültige Eingaben.

## Das Problem
Eingaben sind Text. JavaScript wandelt an manchen Stellen von selbst um, und das Ergebnis überrascht.

## Automatische Umwandlung
```js-run
console.log("5" + 1)
console.log("5" - 1)
console.log("5" * "2")
console.log(true + 1)
```
| Ausdruck | was passiert | Ergebnis |
|---|---|---|
| `"5" + 1` | Zahl wird Text | `"51"` |
| `"5" - 1` | Text wird Zahl | `4` |
| `"5" * "2"` | beide werden Zahl | `10` |

Verlass dich nicht darauf. Wandle **ausdrücklich** um.

## Number, parseInt, parseFloat
```js-run
console.log(Number("42"), Number("2.5"), Number("12px"))
console.log(parseInt("12px", 10), parseInt("3.9", 10), parseFloat("3.9m"))
console.log(Number(""), Number("  "), parseInt("", 10))
console.log(Number(true), Number(null), Number(undefined))
```
| Eingabe | `Number` | `parseInt` | `parseFloat` |
|---|---|---|---|
| `"42"` | 42 | 42 | 42 |
| `"3.9"` | 3.9 | 3 | 3.9 |
| `"12px"` | NaN | 12 | 12 |
| `""` | 0 | NaN | NaN |

- `Number` verlangt, dass der **ganze** Text eine Zahl ist. Ein leerer Text ergibt allerdings 0.
- `parseInt` und `parseFloat` lesen von vorn, solange es passt, und ignorieren den Rest.
- Das zweite Argument von `parseInt` ist die Basis.

## Zur ganzen Zahl
```js-run
console.log(Math.trunc(3.9), Math.trunc(-3.9))
console.log(Math.floor(3.9), Math.floor(-3.9))
console.log(Math.ceil(3.1), Math.round(2.5), Math.round(-2.5))
```
| Funktion | Richtung |
|---|---|
| `Math.trunc` | Nachkommastellen abschneiden |
| `Math.floor` | nach unten |
| `Math.ceil` | nach oben |
| `Math.round` | zur nächsten, bei der Hälfte nach oben |

## Zu Text
```js-run
console.log(String(42) + "!")
console.log((255).toString(16), (10).toString(2))
console.log(parseInt("ff", 16), parseInt("1010", 2))
```
`toString(basis)` schreibt eine Zahl in einem anderen Zahlensystem, `parseInt` liest es zurück. Das brauchst du bei IP-Adressen und Farben.

## Wahr oder falsch
```js-run
console.log(Boolean(0), Boolean(""), Boolean(NaN))
console.log(Boolean(null), Boolean(undefined))
console.log(Boolean("false"), Boolean("0"), Boolean([]))
```
Falsch sind nur `false`, `0`, `""`, `null`, `undefined` und `NaN`. Alles andere ist wahr, auch der Text `"false"`. Antworten prüfst du deshalb durch Vergleich: `antwort === "ja"`.

## Eingaben sicher prüfen
```js-run
const text = input("Zahl: ").trim()
const zahl = Number(text)
if (text === "" || Number.isNaN(zahl)) {
    console.log("Keine Zahl:", text)
} else {
    console.log("Doppelt:", zahl * 2)
}
```
```eingabe
zwölf
```
Zwei Prüfungen sind nötig: Leer ergibt bei `Number` die 0, Unsinn ergibt `NaN`. Für ganze Zahlen gibt es `Number.isInteger(zahl)`.

## Nachfragen, bis es passt
```js-run
let anzahl
while (true) {
    const text = input("Anzahl: ").trim()
    anzahl = Number(text)
    if (text !== "" && Number.isInteger(anzahl)) break
    console.log("Bitte eine ganze Zahl.")
}
console.log("Verstanden:", anzahl)
```
```eingabe
viele
2.5
3
```

## try ist hier nicht nötig
`Number` wirft bei Unsinn **keinen** Fehler. `try` und `catch` helfen deshalb hier nicht, du prüfst das Ergebnis mit `Number.isNaN`.

## Typische Fehler
- `if (zahl === NaN)` ist immer falsch.
- `if (text)` hält `"0"` für wahr, `if (zahl)` hält die Zahl `0` für falsch.

## Verstehst du es?
1. Was ergibt `"10" - "4"`?
2. Was ergibt `Number("")`?
3. Ist `Boolean("0")` wahr?

Antworten: 6. 0. Ja.

## Zusammenfassung und weiter
Wandle ausdrücklich um und prüfe das Ergebnis. Als Nächstes sammelst du Werte in **Arrays**.

=== l11
## Lernziel
Du speicherst viele Werte in einem Array, greifst darauf zu und gehst sie durch.

## Ein Array
```js-run
const farben = ["rot", "gelb", "blau"]
console.log(farben)
console.log(farben[0])
console.log(farben[farben.length - 1])
console.log(farben.length)
```
Ein **Array** ist eine geordnete Liste. Eckige Klammern, Kommas zwischen den **Elementen**. `console.log` zeigt Arrays in der Form `[ 'rot', 'gelb' ]`.

| Index | 0 | 1 | 2 |
|---|---|---|---|
| Wert | rot | gelb | blau |

## Ändern trotz const
```js-run
const farben = ["rot", "gelb"]
farben[1] = "grün"
console.log(farben)
```
`const` hält den Namen am selben Array fest. Der **Inhalt** darf sich ändern.

## Alle durchgehen
```js-run
const preise = [3, 5, 2]
let summe = 0
for (const preis of preise) {
    summe += preis
}
console.log("Summe:", summe)
```
| Durchgang | `preis` | `summe` danach |
|---|---|---|
| 1 | 3 | 3 |
| 2 | 5 | 8 |
| 3 | 2 | 10 |

Mit Index, wenn du die Position brauchst:
```js-run
const farben = ["rot", "gelb"]
for (let i = 0; i < farben.length; i++) {
    console.log(i + 1, farben[i])
}
```

## Suchen und Extremwerte
```js-run
const noten = [2, 1, 4, 3]
console.log(noten.includes(4), noten.indexOf(4))
console.log(Math.min(...noten), Math.max(...noten))
console.log(noten.slice(1, 3))
```
`...noten` heißt **Spread**: Die Elemente werden einzeln als Argumente übergeben.

## Typische Fehler
```js-run
const farben = ["rot"]
console.log(farben[3])
```
Kein Absturz, sondern `undefined`. Der größte gültige Index ist `length - 1`.

## Verstehst du es?
1. Welcher Index hat das fünfte Element?
2. Darf man bei `const a = []` Elemente ergänzen?
3. Was liefert `indexOf` ohne Treffer?

Antworten: 4. Ja. -1.

## Zusammenfassung und weiter
Arrays sammeln, `for ... of` geht durch. Als Nächstes veränderst du sie.

=== l12
## Lernziel
Du fügst hinzu, entfernst, sortierst, zerlegst Texte und setzt sie zusammen.

## Wachsen und schrumpfen
```js-run
const liste = []
liste.push("Brot")
liste.push("Käse")
liste.unshift("Milch")
console.log(liste)
const letztes = liste.pop()
const erstes = liste.shift()
console.log(liste, letztes, erstes)
```
| Methode | Wirkung | Rückgabe |
|---|---|---|
| `push(x)` | hinten anhängen | neue Länge |
| `pop()` | hinten entfernen | das Element |
| `unshift(x)` | vorn einfügen | neue Länge |
| `shift()` | vorn entfernen | das Element |
| `splice(i, n)` | ab `i` `n` Stück entfernen | die entfernten |

```js-run
const a = ["a", "b", "c", "d"]
a.splice(1, 2)
console.log(a)
```

## Sortieren
```js-run
const zahlen = [10, 2, 33]
console.log([...zahlen].sort())
console.log([...zahlen].sort((a, b) => a - b))
console.log(zahlen)
```
Ohne Angabe sortiert `sort` die Werte **als Text**, deshalb steht 10 vor 2. Für Zahlen gibst du die Vergleichsregel `(a, b) => a - b` mit. Absteigend: `b - a`. `sort` ändert das Array selbst, `[...zahlen]` ist eine Kopie.

## split und join
```js-run
const zeile = "3 7 12"
const teile = zeile.split(" ")
console.log(teile)
let summe = 0
for (const teil of teile) {
    summe += Number(teil)
}
console.log(summe)
console.log(["a", "b", "c"].join(", "))
```
`split` liefert Texte. `join` setzt mit dem Trennzeichen zusammen.

## Zwei Namen, ein Array
```js-run
const a = [1, 2]
const b = a
b.push(3)
console.log(a)
const c = [...a]
c.push(4)
console.log(a, c)
```
`b = a` kopiert nicht. Eine Kopie macht `[...a]`.

## Typische Fehler
```js-run
let a = [3, 1]
a = a.push(2)
console.log(a)
```
`push` liefert die Länge, nicht das Array.

## Verstehst du es?
1. Was liefert `"a;b".split(";")`?
2. Wie sortierst du Zahlen richtig?
3. Was gibt `pop` zurück?

Antworten: das Array mit `a` und `b`. Mit `(a, b) => a - b`. Das entfernte Element.

## Zusammenfassung und weiter
Arrays wachsen mit `push`, Texte werden mit `split` zu Arrays. Als Nächstes findest du Werte über Namen: **Objekte**.
