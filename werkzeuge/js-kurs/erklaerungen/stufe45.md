=== l20
## Lernziel
Du wandelst Daten in JSON-Text um und liest JSON-Text wieder ein.

## Das Problem
Objekte leben nur, solange das Programm läuft. Zum Speichern oder Verschicken braucht man Text in einem festen Format: **JSON**.

## Schreiben und lesen
```js-run
const person = { name: "Ada", alter: 36, tags: ["a", "b"] }
const text = JSON.stringify(person)
console.log(text)
console.log(typeof text)
const zurueck = JSON.parse(text)
console.log(zurueck.name, zurueck.alter + 1)
```
| Funktion | Richtung |
|---|---|
| `JSON.stringify` | Wert zu Text |
| `JSON.parse` | Text zu Wert |

## Regeln im JSON-Text
| JSON verlangt | nicht erlaubt |
|---|---|
| Schlüssel in `"` | `{name: 1}` |
| Texte in `"` | `'Ada'` |
| kein Komma am Ende | `[1, 2,]` |

## Lesbar ausgeben
```js-run
console.log(JSON.stringify({ a: 1, b: [2, 3] }, null, 2))
```
Das dritte Argument ist die Einrückung.

## Was verloren geht
```js-run
const daten = {
    x: undefined,
    f: () => 1,
    wann: new Date(Date.UTC(2026, 0, 1)),
    n: NaN,
}
console.log(JSON.stringify(daten))
```
`undefined` und Funktionen verschwinden, ein Datum wird Text, `NaN` wird `null`.

## Ungültiger Text
```js-run
try {
    JSON.parse("{'a': 1}")
} catch (e) {
    console.log("Kein gültiges JSON:", e.name)
}
```

## Typische Fehler
```js-run
const text = '{"preis": 5}'
console.log(text.preis)
console.log(JSON.parse(text).preis)
```
Solange es Text ist, hat er keine Eigenschaften.

## Verstehst du es?
1. Was liefert `JSON.stringify`?
2. Welche Anführungszeichen verlangt JSON?
3. Was wirft `JSON.parse` bei Unsinn?

Antworten: Text. Doppelte. Einen `SyntaxError`.

## Zusammenfassung und weiter
`stringify` verpackt, `parse` packt aus. Als Nächstes schreibst du den Text in eine Datei.

=== l21
note: Dateien gibt es in JSLab und Node.js, nicht im Browser. Die Übungen arbeiten in einem eigenen Arbeitsordner.
---
## Lernziel
Du schreibst Textdateien, liest sie wieder und speicherst Daten als JSON.

## Das Modul fs
```js-run
const fs = require("fs")
fs.writeFileSync("gruss.txt", "Hallo\nWelt\n")
const inhalt = fs.readFileSync("gruss.txt", "utf8")
console.log(inhalt)
```
| Teil | Bedeutung |
|---|---|
| `require("fs")` | lädt das eingebaute Modul für Dateien |
| `writeFileSync(name, text)` | schreibt, ersetzt vorhandenen Inhalt |
| `readFileSync(name, "utf8")` | liest als Text |
| `existsSync(name)` | gibt es die Datei? |

JSLab stellt genau diese drei Funktionen bereit, nur im Arbeitsordner. Node.js bietet viele mehr.

## Zeilen verarbeiten
```js-run
const fs = require("fs")
fs.writeFileSync("zahlen.txt", "4\n8\n15\n")
const zeilen = fs.readFileSync("zahlen.txt", "utf8").trim().split("\n")
console.log(zeilen)
console.log(zeilen.map(Number).reduce((a, b) => a + b, 0))
```
`trim` entfernt den letzten Umbruch, sonst entsteht eine leere Zeile.

## Anhängen
Du liest den alten Inhalt, ergänzt ihn und schreibst alles neu:
```js-run
const fs = require("fs")
let log = fs.existsSync("log.txt") ? fs.readFileSync("log.txt", "utf8") : ""
log += "neuer Eintrag\n"
fs.writeFileSync("log.txt", log)
console.log(fs.readFileSync("log.txt", "utf8").trim())
```

## JSON speichern
```js-run
const fs = require("fs")
const stand = { spieler: "Mia", punkte: 12 }
fs.writeFileSync("stand.json", JSON.stringify(stand))
const geladen = JSON.parse(fs.readFileSync("stand.json", "utf8"))
console.log(geladen.spieler, geladen.punkte + 1)
```

## Datei fehlt
```js-run
const fs = require("fs")
try {
    fs.readFileSync("gibtsnicht.txt", "utf8")
} catch (e) {
    console.log("Datei nicht lesbar")
}
console.log(fs.existsSync("gibtsnicht.txt"))
```

## Typische Fehler
Ein Objekt direkt schreiben ergibt keinen brauchbaren Inhalt. Wandle es vorher mit `JSON.stringify` um.

## Verstehst du es?
1. Was passiert beim erneuten Schreiben derselben Datei?
2. Wozu `"utf8"`?
3. Gibt es `fs` im Browser?

Antworten: der Inhalt wird ersetzt. Damit Text statt Rohdaten gelesen wird. Nein.

## Zusammenfassung und weiter
Daten überdauern in Dateien. Als Nächstes baust du eigene Baupläne: **Klassen**.

=== l22
## Lernziel
Du definierst eine Klasse und erzeugst daraus mehrere Objekte.

## Das Problem
Zehn Konten sollen alle denselben Aufbau haben. Jedes Objekt von Hand zu schreiben ist fehleranfällig.

## Klasse und Objekt
```js-run
class Hund {
    constructor(name, alter) {
        this.name = name
        this.alter = alter
    }
}

const a = new Hund("Rex", 3)
const b = new Hund("Bella", 5)
console.log(a.name, a.alter)
console.log(b.name, b.alter)
```
| Teil | Bedeutung |
|---|---|
| `class Hund` | der **Bauplan**, Name groß geschrieben |
| `constructor` | läuft beim Erzeugen, Name ist fest |
| `this` | das Objekt, das gerade gebaut wird |
| `this.name = name` | der Parameter wird als Eigenschaft gespeichert |
| `new Hund(...)` | erzeugt eine **Instanz** |

## Jede Instanz ist eigenständig
```js-run
class Zaehler {
    constructor() {
        this.stand = 0
    }
}
const x = new Zaehler()
const y = new Zaehler()
x.stand += 5
console.log(x.stand, y.stand)
console.log(x instanceof Zaehler)
```

## Objekte in Arrays
```js-run
class Ware {
    constructor(name, preis) {
        this.name = name
        this.preis = preis
    }
}
const korb = [new Ware("Brot", 3), new Ware("Käse", 5)]
console.log(korb.map((w) => w.name).join(", "))
console.log(korb.reduce((s, w) => s + w.preis, 0))
```

## Klasse oder einfaches Objekt?
Für **ein** Datenpaket reicht `{ }`. Eine Klasse lohnt sich bei vielen gleich aufgebauten Objekten mit eigenem Verhalten.

## Typische Fehler
```js-fehler
class Hund {
    constructor(name) {
        this.name = name
    }
}
const a = Hund("Rex")
```
Ohne `new` geht es nicht. Und ohne `this.` wird nichts am Objekt gespeichert.

## Verstehst du es?
1. Wann läuft der `constructor`?
2. Wofür steht `this`?
3. Teilen zwei Instanzen ihre Eigenschaften?

Antworten: bei `new`. Für das aktuelle Objekt. Nein.

## Zusammenfassung und weiter
Klassen sind Baupläne. Als Nächstes bekommen sie Verhalten.

=== l23
## Lernziel
Du gibst Klassen Methoden, die mit den eigenen Daten arbeiten.

## Methoden
```js-run
class Konto {
    constructor(inhaber) {
        this.inhaber = inhaber
        this.stand = 0
    }

    einzahlen(betrag) {
        this.stand += betrag
    }

    info() {
        return `${this.inhaber}: ${this.stand} €`
    }
}

const k = new Konto("Ada")
k.einzahlen(50)
k.einzahlen(20)
console.log(k.info())
```
Eine Methode steht ohne das Wort `function` in der Klasse. Der Aufruf `k.einzahlen(50)` setzt `this` auf `k`.

## Regeln absichern
```js-run
class Konto {
    constructor() {
        this.stand = 100
    }

    abheben(betrag) {
        if (betrag > this.stand) {
            return false
        }
        this.stand -= betrag
        return true
    }
}
const k = new Konto()
console.log(k.abheben(150), k.stand)
console.log(k.abheben(40), k.stand)
```
Die Methode meldet mit ihrem Rückgabewert, ob es geklappt hat.

## Private Werte
```js-run
class Tresor {
    #inhalt = 0

    fuellen(x) {
        this.#inhalt += x
    }

    get inhalt() {
        return this.#inhalt
    }
}
const t = new Tresor()
t.fuellen(7)
console.log(t.inhalt)
```
`#` macht eine Eigenschaft **privat**. `get` liest sie wie eine Eigenschaft, ohne Klammern.

## Typische Fehler
```js-fehler
class A {
    constructor() {
        this.wert = 1
    }
    zeige() {
        console.log(wert)
    }
}
new A().zeige()
```
In Methoden brauchst du `this.wert`.
```js-run
class B {
    constructor() {
        this.n = 5
    }
    hole() {
        return this?.n
    }
}
const b = new B()
const lose = b.hole
console.log(b.hole(), lose())
```
Löst du eine Methode vom Objekt, geht `this` verloren.

## Verstehst du es?
1. Wie greifst du in einer Methode auf eine Eigenschaft zu?
2. Was bewirkt `#`?
3. Mit oder ohne Klammern liest man einen `get`?

Antworten: mit `this.`. Privat machen. Ohne.

## Zusammenfassung und weiter
Methoden halten Daten und Verhalten zusammen. Als Nächstes erbt eine Klasse von einer anderen.

=== l24
## Lernziel
Du baust eine Klasse auf einer anderen auf und überschreibst Methoden.

## Das Problem
Hund und Katze haben beide einen Namen und stellen sich vor. Gemeinsames soll nur einmal da stehen.

## extends
```js-run
class Tier {
    constructor(name) {
        this.name = name
    }
    laut() {
        return "..."
    }
    vorstellen() {
        return `${this.name} sagt ${this.laut()}`
    }
}

class Hund extends Tier {
    laut() {
        return "Wuff"
    }
}

console.log(new Hund("Rex").vorstellen())
console.log(new Tier("Unbekannt").vorstellen())
```
- `extends` heißt: `Hund` bekommt alles von `Tier`.
- `laut` wird in `Hund` **überschrieben**.
- `vorstellen` ruft über `this` die passende Version auf.

## super
```js-run
class Fahrzeug {
    constructor(marke) {
        this.marke = marke
    }
    info() {
        return this.marke
    }
}

class Lkw extends Fahrzeug {
    constructor(marke, last) {
        super(marke)
        this.last = last
    }
    info() {
        return `${super.info()} (${this.last} t)`
    }
}

console.log(new Lkw("MAN", 12).info())
```
`super(...)` ruft den Konstruktor der Basisklasse, `super.info()` deren Methode.

## Gemeinsam behandeln
```js-run
class Form {
    flaeche() { return 0 }
}
class Quadrat extends Form {
    constructor(a) { super(); this.a = a }
    flaeche() { return this.a * this.a }
}
class Rechteck extends Form {
    constructor(a, b) { super(); this.a = a; this.b = b }
    flaeche() { return this.a * this.b }
}
const formen = [new Quadrat(3), new Rechteck(2, 5)]
for (const f of formen) {
    console.log(f.flaeche(), f instanceof Form)
}
```

## Wann nicht vererben?
Vererbung passt bei „ist ein": Ein Hund **ist ein** Tier. Bei „hat ein" (Auto hat einen Motor) speicherst du das Objekt als Eigenschaft.

## Typische Fehler
```js-fehler
class A { constructor() { this.x = 1 } }
class B extends A {
    constructor() {
        this.y = 2
    }
}
new B()
```
Vor dem ersten `this` muss `super()` stehen.

## Verstehst du es?
1. Was macht `extends`?
2. Wann brauchst du `super()`?
3. Welche Methode gewinnt, wenn beide Klassen sie haben?

Antworten: übernimmt die Basisklasse. In einem eigenen Konstruktor vor `this`. Die der abgeleiteten.

## Zusammenfassung und weiter
`extends` übernimmt, Überschreiben passt an. Nun folgen drei Projekte.

=== l25
## Lernziel
Du planst ein kleines Programm, zerlegst es in Funktionen und testest Randfälle.

## Der Auftrag
Noten eingeben, bis eine leere Zeile kommt. Danach Anzahl, Durchschnitt und beste Note ausgeben.

## Erst planen
| Schritt | Mittel |
|---|---|
| Eingaben sammeln | `while` und Array |
| ungültige abweisen | `Number.isInteger` |
| Durchschnitt | Funktion mit `reduce` |
| beste Note | `Math.min` |
| leere Liste | eigener Fall |

## Teil für Teil
```js-run
function durchschnitt(noten) {
    return noten.reduce((a, b) => a + b, 0) / noten.length
}
console.log(durchschnitt([2, 3]))
```
Teste die Funktion zuerst mit festen Werten.

## Das ganze Programm
```js-run
function istNote(zahl) {
    return Number.isInteger(zahl) && zahl >= 1 && zahl <= 6
}

const noten = []
while (true) {
    const text = input("Note (leer = fertig): ").trim()
    if (text === "") break
    const zahl = Number(text)
    if (istNote(zahl)) {
        noten.push(zahl)
    } else {
        console.log("Bitte 1 bis 6.")
    }
}

if (noten.length === 0) {
    console.log("Keine Noten.")
} else {
    const schnitt = noten.reduce((a, b) => a + b, 0) / noten.length
    console.log("Anzahl:", noten.length)
    console.log("Schnitt:", schnitt.toFixed(2))
    console.log("Beste:", Math.min(...noten))
}
```
```eingabe
2
neun
1

```

## Testfälle
| Eingabe | erwartet |
|---|---|
| sofort leer | „Keine Noten." |
| `0` oder `7` | Hinweis, nicht gezählt |
| `2.5` | Hinweis |
| Wort | Hinweis |

## Erweiterungen
Schlechteste Note, Speichern als JSON, Gewichtung je Note.

## Typische Fehler
Ohne die Prüfung auf eine leere Liste kommt `NaN` heraus, weil `0 / 0` gerechnet wird.

## Verstehst du es?
1. Warum eine eigene Funktion `istNote`?
2. Was ergibt `Math.min()` ohne Zahlen?
3. Warum zuerst mit festen Werten testen?

Antworten: die Regel steht an einer Stelle. `Infinity`. So findest du Fehler ohne Tippen.

## Zusammenfassung und weiter
Planen, in Teile zerlegen, Randfälle prüfen. Als Nächstes ein Spiel.

=== l26
## Lernziel
Du verbindest Zufall, Schleife und Eingabeprüfung zu einem Spiel.

## Der Auftrag
Der Computer wählt eine Zahl von 1 bis 10. Du rätst, er antwortet „zu klein" oder „zu groß".

## Ablauf
1. Geheimzahl erzeugen.
2. Tipp einlesen und prüfen.
3. Versuche zählen.
4. Vergleichen und antworten.
5. Bei Treffer beenden.

## Das Programm
```js-run
const geheim = Math.floor(Math.random() * 10) + 1
let versuche = 0
let tipp = 0

while (tipp !== geheim) {
    tipp = Number(input("Dein Tipp: "))
    if (!Number.isInteger(tipp) || tipp < 1 || tipp > 10) {
        console.log("Bitte 1 bis 10.")
        continue
    }
    versuche++
    if (tipp < geheim) {
        console.log("Zu klein.")
    } else if (tipp > geheim) {
        console.log("Zu groß.")
    }
}
console.log(`Richtig! Versuche: ${versuche}`)
```
```eingabe
x
5
8
7
```
Beim Treffer wird die Bedingung falsch und die Schleife endet.

## Warum diese Reihenfolge?
Die Prüfung steht **vor** dem Zählen, damit ungültige Eingaben nicht als Versuch gelten.

## Besser raten
Wer immer die Mitte wählt, halbiert den Bereich. Für 1 bis 10 reichen vier Versuche. Dieses Verfahren heißt **binäre Suche**.

## Erweiterungen
Höchstzahl an Versuchen, neue Runde, Bestwert in einer Datei.

## Typische Fehler
Die Geheimzahl innerhalb der Schleife zu erzeugen ändert sie bei jedem Tipp.

## Verstehst du es?
1. Wozu `continue`?
2. Warum `let tipp = 0` als Start?
3. Was passiert bei der Eingabe `x`?

Antworten: ungültige Runde überspringen. Damit die Bedingung beim ersten Mal wahr ist. `NaN`, also Hinweis.

## Zusammenfassung und weiter
Ein Spiel ist Schleife, Zustand und Prüfung. Zum Schluss eine kleine Verwaltung.

=== l27
## Lernziel
Du baust ein Menüprogramm mit Funktionen und Daten und lernst den Weg in den Browser kennen.

## Der Auftrag
Eine Einkaufsliste mit Hinzufügen, Entfernen, Anzeigen und Beenden.

## Daten und Funktionen
```js-run
const liste = []

function hinzufuegen(ware) {
    if (ware === "" || liste.includes(ware)) return false
    liste.push(ware)
    return true
}

function entfernen(ware) {
    const stelle = liste.indexOf(ware)
    if (stelle === -1) return false
    liste.splice(stelle, 1)
    return true
}

console.log(hinzufuegen("Milch"), hinzufuegen("Milch"))
console.log(entfernen("Brot"), entfernen("Milch"), liste)
```
Die Funktionen melden mit `true` oder `false`, ob etwas geschah. Ausgegeben wird an anderer Stelle.

## Das Menü
```js-run
const liste = []
let laeuft = true

while (laeuft) {
    const wahl = input("1 neu, 2 zeigen, 0 Ende: ").trim()
    switch (wahl) {
        case "1":
            liste.push(input("Ware: ").trim())
            break
        case "2":
            console.log(liste.length ? liste.join(", ") : "(leer)")
            break
        case "0":
            laeuft = false
            break
        default:
            console.log("Unbekannte Wahl.")
    }
}
console.log("Tschüss!")
```
```eingabe
1
Brot
2
9
0
```

## Dieselbe Logik im Browser
Im Browser gibt es kein `input`. Dort liest du aus Eingabefeldern und zeigst Ergebnisse auf der Seite. Die Seite als Baum von Elementen heißt **DOM**.
```javascript
const feld = document.querySelector("#ware")
const knopf = document.querySelector("#dazu")
const ausgabe = document.querySelector("#liste")

knopf.addEventListener("click", () => {
    const eintrag = document.createElement("li")
    eintrag.textContent = feld.value.trim()
    ausgabe.appendChild(eintrag)
    feld.value = ""
})
```
Dazu gehört diese HTML-Datei:
```html
<input id="ware">
<button id="dazu">Hinzufügen</button>
<ul id="liste"></ul>
<script src="liste.js"></script>
```
| Teil | Bedeutung |
|---|---|
| `document.querySelector` | findet ein Element |
| `addEventListener("click", ...)` | führt die Funktion beim Klick aus |
| `textContent` | der angezeigte Text |
| `feld.value` | der Inhalt des Eingabefelds |

Speichere beide Dateien in einem Ordner (`liste.js` und `index.html`) und öffne `index.html` im Browser. JSLab selbst hat **kein** DOM, deshalb wird dieser Teil hier nicht ausgeführt.

## Erweiterungen
Speichern als JSON, Mengen je Ware mit einem Objekt, sortierte Anzeige.

## Typische Fehler
Ohne `break` im `switch` läuft der nächste Fall mit.

## Verstehst du es?
1. Warum trennt man Funktionen und Ausgabe?
2. Was ist das DOM?
3. Gibt es `document` in JSLab?

Antworten: wiederverwendbar und leichter zu testen. Die Seite als Baum von Elementen. Nein.

## Zusammenfassung
Du kennst Ausgabe, Eingabe, Umwandlung, Entscheidungen, Schleifen, Arrays, Objekte, Funktionen, Fehlerbehandlung, JSON, Dateien und Klassen. Übe nun mit den freien Aufgaben.
