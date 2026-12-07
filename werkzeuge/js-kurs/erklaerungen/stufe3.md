=== l13
## Lernziel
Du speicherst zusammengehörige Werte unter Namen und gehst alle Einträge durch.

## Das Problem
Bei einem Array findest du Werte über die Position. Zu einer Person gehören aber Name, Alter und Ort: Die will man über **Namen** ansprechen.

## Ein Objekt
```js-run
const person = { name: "Ada", alter: 36 }
console.log(person.name)
console.log(person["alter"])
console.log(person)
```
```muster
const name = { schluessel: wert, schluessel: wert }
```
| Teil | Bedeutung |
|---|---|
| `{ }` | das Objekt |
| `name:` | der **Schlüssel**, auch Eigenschaft genannt |
| `"Ada"` | der **Wert** |
| `person.name` | Zugriff mit Punkt |
| `person["alter"]` | Zugriff mit Text, nötig bei Namen aus Variablen |

## Ändern, ergänzen, löschen
```js-run
const lager = { Apfel: 5 }
lager.Birne = 2
lager.Apfel += 3
delete lager.Birne
console.log(lager)
```
Wie bei Arrays gilt: `const` schützt den Namen, nicht den Inhalt.

## Gibt es den Schlüssel?
```js-run
const preise = { Brot: 3 }
const ware = input("Ware: ")
if (ware in preise) {
    console.log(preise[ware], "Euro")
} else {
    console.log("Haben wir nicht.")
}
console.log(preise.Milch)
console.log(preise.Milch ?? 0)
```
```eingabe
Brot
```
Ein fehlender Schlüssel ergibt `undefined`. `??` setzt dann einen Ersatzwert ein.

## Alle Einträge
```js-run
const lager = { Apfel: 5, Birne: 0 }
console.log(Object.keys(lager))
console.log(Object.values(lager))
for (const [ware, menge] of Object.entries(lager)) {
    console.log(`${ware}: ${menge}`)
}
```
`const [ware, menge]` verteilt ein Paar auf zwei Namen. Das heißt **Destructuring**.

## Zählen
```js-run
const zaehler = {}
for (const zeichen of "anna") {
    zaehler[zeichen] = (zaehler[zeichen] ?? 0) + 1
}
console.log(zaehler)
```

## Array oder Objekt?
| Frage | Nimm |
|---|---|
| Reihenfolge zählt, viele gleiche Dinge | Array |
| Zugriff über Namen | Objekt |
| viele Dinge mit mehreren Eigenschaften | Array aus Objekten |

## Typische Fehler
```js-fehler
const daten = {}
console.log(daten.adresse.ort)
```
`daten.adresse` ist `undefined`, davon kann man nichts lesen.

## Verstehst du es?
1. Wann brauchst du `objekt[name]` statt `objekt.name`?
2. Was ergibt ein fehlender Schlüssel?
3. Was liefert `Object.entries`?

Antworten: wenn der Schlüssel in einer Variablen steht. `undefined`. Paare aus Schlüssel und Wert.

## Zusammenfassung und weiter
Objekte ordnen Werte über Namen. Als Nächstes gibst du eigenen Befehlen einen Namen.

=== l14
## Lernziel
Du schreibst Funktionen mit Parametern und rufst sie mehrfach auf.

## Das Problem
Dieselben Befehle an mehreren Stellen zu kopieren heißt: Jede Änderung musst du überall nachziehen.

## Definieren und aufrufen
```js-run
function begruessen() {
    console.log("Hallo!")
    console.log("Schön, dass du da bist.")
}

begruessen()
begruessen()
```
| Teil | Bedeutung |
|---|---|
| `function` | hier folgt eine Funktion |
| `begruessen` | der Name, frei gewählt |
| `( )` | die Parameterliste |
| `{ }` | der Funktionskörper |

Die Definition führt noch nichts aus, erst der **Aufruf** mit Klammern.

## Parameter
```js-run
function begruessen(name) {
    console.log(`Hallo ${name}!`)
}

begruessen("Ada")
begruessen("Ben")
```
`name` ist der **Parameter**, ein Platzhalter. `"Ada"` ist das **Argument**, der echte Wert.

```js-run
function rechteck(breite, hoehe = 1, zeichen = "#") {
    for (let i = 0; i < hoehe; i++) {
        console.log(zeichen.repeat(breite))
    }
}

rechteck(3, 2)
rechteck(4)
rechteck(2, 1, "*")
```
Die Zuordnung geschieht nach Reihenfolge. `= 1` ist ein **Vorgabewert**.

## Zu wenige Argumente
```js-run
function zeigen(a, b) {
    console.log(a, b)
}
zeigen("nur eins")
zeigen("eins", "zwei", "drei")
```
JavaScript meldet das nicht: Fehlendes ist `undefined`, Überzähliges wird ignoriert.

## Pfeilfunktionen
```js-run
const hallo = (name) => {
    console.log("Hallo", name)
}
hallo("Pia")
```
Das ist eine zweite Schreibweise für Funktionen. Du brauchst sie später oft.

## Typische Fehler
```js-run
function melden() {
    console.log("Meldung")
}
melden
console.log("Nichts passiert")
```
Ohne Klammern wird die Funktion nur genannt, nicht ausgeführt.

## Verstehst du es?
1. Wann läuft der Körper?
2. Was ist ein Argument?
3. Was bekommt ein nicht übergebener Parameter?

Antworten: beim Aufruf. Der übergebene Wert. `undefined` oder den Vorgabewert.

## Zusammenfassung und weiter
Funktionen vermeiden Wiederholung. Als Nächstes liefern sie Ergebnisse.

=== l15
## Lernziel
Du gibst Ergebnisse mit `return` zurück und unterscheidest das von der Ausgabe.

## return
```js-run
function quadrat(x) {
    return x * x
}

const ergebnis = quadrat(4)
console.log(ergebnis)
console.log(quadrat(2) + quadrat(3))
```
`return` beendet die Funktion und reicht den Wert an die Stelle des Aufrufs.

## Ausgeben ist nicht zurückgeben
```js-run
function zeigeDoppelt(x) {
    console.log(x * 2)
}
function doppelt(x) {
    return x * 2
}

const a = zeigeDoppelt(5)
const b = doppelt(5)
console.log(a, b)
```
| | `console.log` | `return` |
|---|---|---|
| für wen | den Menschen | das Programm |
| weiter rechnen? | nein | ja |

Ohne `return` liefert eine Funktion `undefined`.

## return beendet sofort
```js-run
function note(punkte) {
    if (punkte >= 90) return "sehr gut"
    if (punkte >= 50) return "bestanden"
    return "nicht bestanden"
}
console.log(note(95))
console.log(note(10))
```

## Mehrere Werte
```js-run
function teile(sekunden) {
    return { minuten: Math.floor(sekunden / 60), rest: sekunden % 60 }
}
const { minuten, rest } = teile(135)
console.log(minuten, rest)
```
Du gibst ein Objekt zurück und verteilst es auf Namen.

## Kurze Pfeilfunktion
```js-run
const mwst = (netto) => netto * 0.19
console.log(mwst(100))
```
Ohne geschweifte Klammern wird der Ausdruck **automatisch** zurückgegeben. Mit `{ }` brauchst du `return`.

## Typische Fehler
```js-run
const falsch = (x) => { x * 2 }
console.log(falsch(4))

function auch() {
    return
    "Wert"
}
console.log(auch())
```
Klammern ohne `return` und ein Umbruch direkt nach `return` ergeben `undefined`.

## Verstehst du es?
1. Was liefert eine Funktion ohne `return`?
2. Läuft Code nach `return` im selben Block?
3. Was gibt `(a) => a + 1` zurück?

Antworten: `undefined`. Nein. `a + 1`.

## Zusammenfassung und weiter
`return` liefert Werte, ausgegeben wird außen. Als Nächstes geht es darum, wo Namen gelten.

=== l16
## Lernziel
Du weißt, in welchem Bereich ein Name sichtbar ist, und übergibst Werte sauber.

## Blöcke
```js-run
let aussen = "A"
if (true) {
    const innen = "B"
    console.log(aussen, innen)
}
console.log(aussen)
```
`let` und `const` gelten nur innerhalb der `{ }`, in denen sie stehen. Das heißt **Gültigkeitsbereich** oder Scope.

```js-fehler
for (let i = 0; i < 2; i++) {
    const quadrat = i * i
}
console.log(quadrat)
```

## Von innen nach außen sehen
| Stelle | sieht `aussen` | sieht `innen` |
|---|---|---|
| im Block | ja | ja |
| außerhalb | ja | nein |

## Funktionen
```js-run
let punkte = 0

function erhoehen(stand) {
    return stand + 1
}

punkte = erhoehen(punkte)
punkte = erhoehen(punkte)
console.log(punkte)
```
Parameter und Namen in der Funktion sind **lokal**. Werte gehen als Argument hinein und mit `return` heraus. Eine Funktion darf äußere Variablen auch direkt ändern, das macht Programme aber schwer nachvollziehbar.

## Verdecken
```js-run
const name = "außen"
function test() {
    const name = "innen"
    console.log(name)
}
test()
console.log(name)
```
Ein innerer Name mit gleichem Wort verdeckt den äußeren.

## Arrays als Argument
```js-run
function ergaenzen(liste) {
    liste.push("neu")
}
const dinge = []
ergaenzen(dinge)
console.log(dinge)
```
Bei Arrays und Objekten erhält die Funktion **dasselbe** Objekt. Änderungen am Inhalt wirken außen.

## Typische Fehler
```js-run
let summe = 0
function addiere(x) {
    let summe = 0
    summe += x
}
addiere(5)
console.log(summe)
```
Das `let` in der Funktion legt eine zweite Variable an. Die äußere bleibt 0.

## Verstehst du es?
1. Ist ein `const` aus einem `if` außerhalb sichtbar?
2. Wie kommt ein Ergebnis aus der Funktion?
3. Sieht die Funktion Änderungen am übergebenen Array?

Antworten: nein. Mit `return`. Ja, und ihre Änderungen sieht man außen.

## Zusammenfassung und weiter
Halte Werte lokal. Als Nächstes fängst du Fehler ab.

=== l17
## Lernziel
Du liest Fehlermeldungen, fängst Fehler mit `try` ab und meldest eigene.

## Eine Meldung lesen
```js-fehler
const person = null
console.log(person.name)
```
| Fehlerart | typische Ursache |
|---|---|
| `SyntaxError` | Schreibweise ungültig |
| `ReferenceError` | Name unbekannt |
| `TypeError` | Wert passt nicht zur Aktion |
| `RangeError` | Wert außerhalb des Erlaubten |

Zuerst Art und Text lesen, dann die genannte Zeile ansehen.

## try und catch
```js-run
const text = input("JSON: ")
try {
    const daten = JSON.parse(text)
    console.log("Gelesen:", daten)
} catch (fehler) {
    console.log("Ungültig:", fehler.name)
}
console.log("Weiter geht es.")
```
```eingabe
{kaputt
```
Tritt in `try` ein Fehler auf, springt das Programm in `catch`. `fehler.name` nennt die Art, `fehler.message` den Text.

## Was keinen Fehler auslöst
```js-run
console.log(Number("abc"))
console.log(1 / 0)
console.log([1, 2][9])
```
Diese Fälle liefern `NaN`, `Infinity` oder `undefined`. `catch` hilft nicht, du prüfst mit `if`.

## Eigene Fehler
```js-run
function wurzel(x) {
    if (x < 0) {
        throw new Error("Zahl darf nicht negativ sein")
    }
    return Math.sqrt(x)
}

try {
    console.log(wurzel(9))
    console.log(wurzel(-1))
} catch (fehler) {
    console.log(fehler.message)
}
```
`throw` bricht ab und reicht den Fehler an das nächste `catch`.

## finally
```js-run
try {
    console.log("Versuch")
    throw new Error("Pech")
} catch (e) {
    console.log("Gefangen:", e.message)
} finally {
    console.log("Läuft immer")
}
```

## if oder try?
| Fall | Mittel |
|---|---|
| Eingabe könnte keine Zahl sein | `Number.isNaN` prüfen |
| Wert könnte fehlen | mit `if` oder `??` prüfen |
| Funktion kann einen Fehler werfen | `try` |

## Typische Fehler
Ein leeres `catch {}` versteckt Fehler. Gib mindestens eine Meldung aus.

## Verstehst du es?
1. Wann läuft `catch`?
2. Wirft `Number("x")` einen Fehler?
3. Womit löst du selbst einen Fehler aus?

Antworten: wenn in `try` ein Fehler geworfen wird. Nein. Mit `throw`.

## Zusammenfassung und weiter
`try` für geworfene Fehler, `if` für ungültige Werte. Als Nächstes kommt `Math`.

=== l18
## Lernziel
Du nutzt die Funktionen von `Math` und erzeugst Zufallszahlen in einem Bereich.

## Math
```js-run
console.log(Math.sqrt(16))
console.log(Math.abs(-7))
console.log(Math.max(3, 9, 2), Math.min(3, 9, 2))
console.log(Math.round(Math.PI * 100) / 100)
console.log(Math.pow(2, 8))
```
`Math` ist fest eingebaut, du musst nichts laden.

| Funktion | Zweck |
|---|---|
| `round`, `floor`, `ceil`, `trunc` | runden |
| `sqrt`, `pow` | Wurzel, Potenz |
| `abs` | Betrag |
| `max`, `min` | größter, kleinster Wert |
| `random` | Zufallszahl von 0 bis unter 1 |

## Zufall im Bereich
```muster
Math.floor(Math.random() * anzahl) + start
```
```js-run
const wurf = Math.floor(Math.random() * 6) + 1
console.log(wurf >= 1 && wurf <= 6)
const farben = ["rot", "grün", "blau"]
const wahl = farben[Math.floor(Math.random() * farben.length)]
console.log(farben.includes(wahl))
```
| Schritt | Bereich beim Würfel |
|---|---|
| `Math.random()` | 0 bis unter 1 |
| `* 6` | 0 bis unter 6 |
| `Math.floor` | 0, 1, 2, 3, 4, 5 |
| `+ 1` | 1 bis 6 |

JSLab startet die Zufallsfolge beim Prüfen immer gleich, damit deine Ausgabe vergleichbar ist. Im Browser ist jeder Lauf anders.

## Datum
```js-run
const tag = new Date(2026, 0, 31)
console.log(tag.getFullYear(), tag.getMonth(), tag.getDate())
```
Achtung: Monate zählen ab 0, Januar ist 0.

## Typische Fehler
```js-run
console.log(Math.max([1, 5, 3]))
console.log(Math.max(...[1, 5, 3]))
```
`max` erwartet einzelne Zahlen. Ein Array verteilst du mit `...`.

## Verstehst du es?
1. Kann `Math.random()` genau 1 sein?
2. Wie würfelst du 1 bis 20?
3. Welche Monatszahl hat März?

Antworten: nein. `Math.floor(Math.random() * 20) + 1`. 2.

## Zusammenfassung und weiter
`Math` rechnet, `random` würfelt. Als Nächstes verarbeitest du Arrays in einem Schritt.

=== l19
## Lernziel
Du wandelst Arrays mit `map` um, wählst mit `filter` aus und fasst mit `reduce` zusammen.

## Erst als Schleife
```js-run
const zahlen = [1, 2, 3]
const doppelt = []
for (const z of zahlen) {
    doppelt.push(z * 2)
}
console.log(doppelt)
```

## map
```js-run
const zahlen = [1, 2, 3]
console.log(zahlen.map((z) => z * 2))
console.log(zahlen)
```
`map` ruft die Funktion für jedes Element auf und baut aus den Rückgaben ein **neues** Array. Eine Funktion, die du einer anderen übergibst, heißt **Callback**.

## filter und find
```js-run
const preise = [5, 20, 8, 30]
console.log(preise.filter((p) => p > 10))
console.log(preise.find((p) => p > 10))
console.log(preise.some((p) => p > 25), preise.every((p) => p > 3))
```
| Methode | liefert |
|---|---|
| `map` | gleich viele, umgewandelte Elemente |
| `filter` | nur die passenden, als Array |
| `find` | das erste passende oder `undefined` |
| `some` / `every` | `true` oder `false` |

## reduce
```js-run
const summe = [4, 6, 10].reduce((bisher, z) => bisher + z, 0)
console.log(summe)
```
| Schritt | `bisher` | `z` | Ergebnis |
|---|---|---|---|
| 1 | 0 | 4 | 4 |
| 2 | 4 | 6 | 10 |
| 3 | 10 | 10 | 20 |

Die `0` am Ende ist der Startwert.

## Verketten
```js-run
const waren = [
    { name: "Stift", preis: 2 },
    { name: "Tasche", preis: 25 },
]
const teuer = waren
    .filter((w) => w.preis > 10)
    .map((w) => w.name)
console.log(teuer.join(", "))
```

## Schleife oder Methode?
| Ziel | Mittel |
|---|---|
| neue Werte aus allen | `map` |
| Auswahl | `filter` |
| nur ausgeben oder vorzeitig abbrechen | `for ... of` |

## Typische Fehler
```js-run
console.log(["1", "2", "3"].map(parseInt))
console.log(["1", "2", "3"].map(Number))
```
`map` übergibt auch den Index, den `parseInt` als Basis missversteht. Nimm `Number`.

## Verstehst du es?
1. Ändert `map` das Original?
2. Was liefert `find` ohne Treffer?
3. Wozu der Startwert bei `reduce`?

Antworten: nein. `undefined`. Er ist der erste Zwischenstand, auch bei leerem Array.

## Zusammenfassung und weiter
`map`, `filter`, `reduce` beschreiben, was entstehen soll. Als Nächstes speicherst du Daten als **JSON**.
